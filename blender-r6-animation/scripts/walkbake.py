"""ikbake for walks: same lowest-edge foot solve, plus a straight trailing leg.

The R6 IK knee bends forward, so a trailing leg's shin tilts more than its thigh; with the
lowest-edge solve that is self-reinforcing (more tilt -> ankle lifts -> more bend) and the back
leg folds instead of staying straight like a real walk's push-off. Here, while a foot is behind
the hip and on/near the ground, its ankle is pulled down along the hip->ankle line until the leg
reaches EXT of its length (the toe corner may dip a few hundredths into the ground). The
correction is weighted smoothly and cyclically filtered, so it never pops.
"""
import math

from ikbake import clip_pose
from poselib import ARM, call
from rigidlegs import leg_lows

LENGTH = 1.905
EXT = 0.975


def _smoothstep(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def _cyclic_filter(row, passes=2):
    n = len(row)
    for _ in range(passes):
        row = [(row[(i - 2) % n] + 4 * row[(i - 1) % n] + 6 * row[i] + 4 * row[(i + 1) % n] + row[(i + 2) % n]) / 16
               for i in range(n)]
    return row


def _solve_edges(clip, frame, values, passes=4):
    wanted = {"Right": values["rf"][2], "Left": values["lf"][2]}
    softness = {side: 0.02 + min(0.3, max(0.0, wanted[side] - 0.02) * 2.0) for side in wanted}
    for _ in range(passes):
        call("anim.key_pose", armature=ARM, frame=frame, bones=clip_pose(clip, values))
        lows = leg_lows(frame, softness)
        worst = 0.0
        for side, channel in (("Right", "rf"), ("Left", "lf")):
            error = lows[side] - wanted[side]
            values[channel][2] -= error
            worst = max(worst, abs(error))
        if worst < 0.002:
            break
    return wanted


def bake_walk(name, clip, ext=EXT):
    n = clip.length
    call("anim.new_action", armature=ARM, name=name, frame_start=0, frame_end=n)
    solved, corrections = [], {"rf": [0.0] * n, "lf": [0.0] * n}
    for frame in range(n):
        values = {key: list(clip.value(key, frame)) for key in clip.tracks}
        wanted = _solve_edges(clip, frame, values)
        info = call("anim.get_pose_info", armature=ARM, frame=frame,
                    bones=["RightUpperLeg", "RightLowerLeg", "LeftUpperLeg", "LeftLowerLeg"])
        for side, channel in (("Right", "rf"), ("Left", "lf")):
            hip, ankle = info[f"{side}UpperLeg"]["head"], info[f"{side}LowerLeg"]["tail"]
            weight = 1 - _smoothstep((wanted[side] - 0.06) / 0.16)
            horizontal = math.hypot(hip[0] - ankle[0], hip[1] - ankle[1])
            reach = (ext * LENGTH) ** 2 - horizontal ** 2
            if weight <= 0 or reach <= 0:
                continue
            straight_z = hip[2] - math.sqrt(reach)
            corrections[channel][frame] = weight * min(0.0, straight_z - ankle[2])
        solved.append(values)
    for channel in corrections:
        corrections[channel] = _cyclic_filter(corrections[channel])
    for frame in range(n + 1):
        values = solved[frame % n]
        for channel in corrections:
            values[channel][2] += corrections[channel][frame % n]
        call("anim.key_pose", armature=ARM, frame=frame, bones=clip_pose(clip, values))
        for channel in corrections:
            values[channel][2] -= corrections[channel][frame % n]
    call("anim.finalize_action", armature=ARM, cyclic=True)
    return {channel: [round(v, 3) for v in row] for channel, row in corrections.items()}
