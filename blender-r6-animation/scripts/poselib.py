"""Pose helpers for the R6 IK/FK rig, driven over the Blender MCP socket.

Rig conventions (measured with probes):
  torso  LowerTorso-FK  rot [pitch +back, yaw +left, roll +left], loc [x, y up, z +back]
  head   Head           rot [pitch +up, yaw +left, roll]
  arms   *UpperArm      rot X + raises forward; right Z - = outward, left Z + = outward
  legs   *UpperLeg      rot X + swings back; right Z + = outward, left Z - = outward
"""
import math
import os

from PIL import Image, ImageDraw

from rpc import call

ARM = "__PrimaryArmature"
ROOT = os.path.dirname(os.path.abspath(__file__))
PREVIEW = os.path.join(ROOT, "anim", "prev")


def _mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def _t(a):
    return [[a[j][i] for j in range(3)] for i in range(3)]


def _euler(deg):
    """Blender XYZ euler -> matrix (Rz @ Ry @ Rx)."""
    x, y, z = (math.radians(v) for v in deg)
    rx = [[1, 0, 0], [0, math.cos(x), -math.sin(x)], [0, math.sin(x), math.cos(x)]]
    ry = [[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]]
    rz = [[math.cos(z), -math.sin(z), 0], [math.sin(z), math.cos(z), 0], [0, 0, 1]]
    return _mul(rz, _mul(ry, rx))


def _to_euler(m):
    y = math.asin(max(-1.0, min(1.0, -m[2][0])))
    if abs(m[2][0]) < 0.9999:
        x = math.atan2(m[2][1], m[2][2])
        z = math.atan2(m[1][0], m[0][0])
    else:
        x = math.atan2(-m[1][2], m[1][1])
        z = 0.0
    return [round(math.degrees(v), 3) for v in (x, y, z)]


# Bone rest bases (columns = local X, Y, Z in world): torso points up, legs point down.
TORSO_BASIS = _t([[1, 0, 0], [0, 0, 1], [0, -1, 0]])
LEG_BASIS = _t([[-1, 0, 0], [0, 0, -1], [0, -1, 0]])


def leg_local(torso, wanted):
    """Leg rotation that lands the leg at `wanted` (leg-space euler as if the torso were upright)."""
    torso_world = _mul(TORSO_BASIS, _mul(_euler(torso), _t(TORSO_BASIS)))
    wanted_world = _mul(LEG_BASIS, _mul(_euler(wanted), _t(LEG_BASIS)))
    local = _mul(_t(LEG_BASIS), _mul(_t(torso_world), _mul(wanted_world, LEG_BASIS)))
    return _to_euler(local)


# Arms hang down like the legs but their X axis points the other way (X + raises them forward).
ARM_BASIS = _t([[1, 0, 0], [0, 0, -1], [0, 1, 0]])


def arm_local(torso, wanted):
    """Arm rotation that follows only the torso pitch: twist and lean-sideways of the torso are cancelled,
    so the arms keep their direction while the body turns under them."""
    torso_world = _mul(TORSO_BASIS, _mul(_euler(torso), _t(TORSO_BASIS)))
    pitch_world = _mul(TORSO_BASIS, _mul(_euler((torso[0], 0, 0)), _t(TORSO_BASIS)))
    local = _mul(_t(ARM_BASIS), _mul(_t(torso_world), _mul(pitch_world, _mul(ARM_BASIS, _euler(wanted)))))
    return _to_euler(local)


def pose(torso=(0, 0, 0), hip=(0, 0, 0), head=(0, 0, 0), ra=(0, 0, 0), la=(0, 0, 0), rl=(0, 0, 0), ll=(0, 0, 0),
         rf=None, lf=None, rk=(0, 0, 0), lk=(0, 0, 0), stable_arms=False):
    """Full-body pose. Arms/legs given as (forward/back, twist, out/in) with outward always positive.

    Legs inherit the torso pitch, so their swing is given relative to the world and the
    torso pitch is folded back in here; a forward lean then keeps the feet under the body.
    With stable_arms the arms ignore the torso's twist and side lean (they still follow its pitch).
    """
    right_arm = [ra[0], ra[1], -ra[2]]
    left_arm = [la[0], la[1], la[2]]
    if stable_arms:
        right_arm = arm_local(torso, right_arm)
        left_arm = arm_local(torso, left_arm)
    return {
        "LowerTorso-FK": {"rot": list(torso), "loc": list(hip)},
        "Head": {"rot": list(head)},
        "RightUpperArm": {"rot": right_arm},
        "LeftUpperArm": {"rot": left_arm},
        "RightUpperLeg": {"rot": leg_local(torso, (rl[0], rl[1], rl[2]))},
        "LeftUpperLeg": {"rot": leg_local(torso, (ll[0], ll[1], -ll[2]))},
        "RightLowerArm": {"rot": [0, 0, 0]},
        "LeftLowerArm": {"rot": [0, 0, 0]},
        # FK knee bend (X + folds the shin back); the visible R6 leg follows the shin.
        "RightLowerLeg": {"rot": list(rk)},
        "LeftLowerLeg": {"rot": list(lk)},
        # IK foot targets (x, y forward, z up), world-anchored; only used while legs are in IK mode.
        "RightLeg-IK": {"loc": list(rf or (0, 0, 0))},
        "LeftLeg-IK": {"loc": list(lf or (0, 0, 0))},
    }


NEUTRAL = pose()


def mirror(p):
    """Swap left/right sides and flip yaw/roll so a pose plays on the other side."""
    def flip(rot):
        return [rot[0], -rot[1], -rot[2]]

    out = {
        "LowerTorso-FK": {"rot": flip(p["LowerTorso-FK"]["rot"]), "loc": [-p["LowerTorso-FK"]["loc"][0]] + p["LowerTorso-FK"]["loc"][1:]},
        "Head": {"rot": flip(p["Head"]["rot"])},
        "RightLowerArm": {"rot": [0, 0, 0]},
        "LeftLowerArm": {"rot": [0, 0, 0]},
    }
    for a, b in (("RightLeg-IK", "LeftLeg-IK"),):
        out[a] = {"loc": [-p[b]["loc"][0]] + p[b]["loc"][1:]}
        out[b] = {"loc": [-p[a]["loc"][0]] + p[a]["loc"][1:]}
    for a, b in (("RightUpperArm", "LeftUpperArm"), ("RightUpperLeg", "LeftUpperLeg")):
        out[a] = {"rot": flip(p[b]["rot"])}
        out[b] = {"rot": flip(p[a]["rot"])}
    return out


def build(name, keys, cyclic=False, interpolation="BEZIER"):
    """keys: list of (frame, pose) or (frame, pose, interpolation)."""
    frames = [k[0] for k in keys]
    call("anim.new_action", armature=ARM, name=name, frame_start=min(frames), frame_end=max(frames))
    for key in keys:
        frame, body = key[0], key[1]
        mode = key[2] if len(key) > 2 else interpolation
        call("anim.key_pose", armature=ARM, frame=frame, bones=body, interpolation=mode)
    call("anim.finalize_action", armature=ARM, cyclic=cyclic)
    return frames


def sheet(name, frames, views=("side", "front", "three_quarter"), size=220):
    """Render frames from each view and stitch them into one labelled contact sheet."""
    out_dir = os.path.join(PREVIEW, name)
    rows = []
    for view in views:
        written = call("anim.render_frames", frames=list(frames), out_dir=out_dir, view=view, size=size)["written"]
        rows.append(written)
    width = size * len(frames)
    canvas = Image.new("RGB", (width, size * len(rows)), "black")
    draw = ImageDraw.Draw(canvas)
    for r, paths in enumerate(rows):
        for c, path in enumerate(paths):
            canvas.paste(Image.open(path).convert("RGB"), (c * size, r * size))
            draw.text((c * size + 4, r * size + 4), f"f{frames[c]}", fill="yellow")
    path = os.path.join(PREVIEW, f"{name}.png")
    canvas.save(path)
    return path
