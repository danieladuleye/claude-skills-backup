"""Locomotion for rigid R6 legs (a 1x1x2 block hinged at the centre of its top face).

Stance: the block rolls heel edge -> flat sole -> toe edge. Its angle is solved every frame so the
edge in contact stays fixed to the ground, which slides back at the cycle's ground speed.
Swing: authored keys (leg angle + shin fold for clearance), velocity-matched to the stance ends.
Height: after posing, the real leg meshes are measured and the pelvis is moved so the support leg's
lowest corner sits exactly on the ground (no sinking, no hovering).
"""
import math

from layers import Smooth, sample
from poselib import ARM, call

LEG = 2.0
HALF_DEPTH = 0.5


def roll_offset(theta):
    """Contact edge position relative to the hip, minus the sole length once on the toe (monotone in theta)."""
    if theta >= 0:
        return LEG * math.sin(theta) - HALF_DEPTH * math.cos(theta)
    return LEG * math.sin(theta) + HALF_DEPTH * math.cos(theta) - 2 * HALF_DEPTH


def solve_theta(target):
    lo, hi = math.radians(-80), math.radians(80)
    for _ in range(60):
        mid = (lo + hi) / 2
        if roll_offset(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


class Gait:
    """One leg's cycle: stance from frame 0 (heel strike at contact_deg) to toe-off at toe_deg, then swing."""

    def __init__(self, period, contact_deg, toe_deg, ground_speed, swing_keys, knee_keys):
        self.period = period
        self.start = roll_offset(math.radians(contact_deg))
        self.end = roll_offset(math.radians(-toe_deg))
        self.speed = ground_speed
        self.stance = (self.start - self.end) / ground_speed
        toe_rate = self._stance_angle(self.stance) - self._stance_angle(self.stance - 0.5)
        strike_rate = self._stance_angle(0.5) - self._stance_angle(0.0)
        swing = [(self.stance, -toe_deg, toe_rate * 2)] + list(swing_keys) + [(period, contact_deg, strike_rate * 2)]
        self.swing = Smooth(swing)
        self.knee = Smooth([(self.stance, 0.0, 0.0)] + list(knee_keys) + [(period, 0.0, 0.0)])

    def _stance_angle(self, t):
        return math.degrees(solve_theta(self.start - self.speed * t))

    def at(self, frame):
        """(leg angle forward-positive in degrees, shin fold degrees, is_planted)."""
        t = frame % self.period
        if t <= self.stance:
            return self._stance_angle(t), 0.0, True
        return sample(self.swing, t), sample(self.knee, t), False


# The visible R6 leg follows the shin bone: at rest the shin runs from z 1.291 (head) to 0.093 (tail)
# and the 2-stud block spans z 0..2 around it, so the sole centre sits 1.291 down the shin axis.
SOLE_FROM_SHIN_HEAD = 1.291


def leg_lows(frame, softness=None):
    """Lowest corner height of each leg block at `frame`, computed from the evaluated shin bones.

    (Mesh bounding boxes read through the RPC are cached and lag the pose, so they are not used.)
    """
    info = call("anim.get_pose_info", armature=ARM, bones=["RightLowerLeg", "LeftLowerLeg"], frame=frame)
    lows = {}
    for side in ("Right", "Left"):
        head, tail = info[f"{side}LowerLeg"]["head"], info[f"{side}LowerLeg"]["tail"]
        axis = [tail[i] - head[i] for i in range(3)]
        length = math.sqrt(sum(v * v for v in axis))
        axis = [v / length for v in axis]
        sole_z = head[2] + SOLE_FROM_SHIN_HEAD * axis[2]
        # Smoothed |tilt|: the lowest edge flips heel <-> toe as the shin passes vertical; a hard abs()
        # makes a solved foot target jump there. Airborne feet use a wide blend, planted ones a tight one.
        eps = (softness or {}).get(side, 0.02)
        tilt = math.sqrt(axis[1] * axis[1] + eps * eps) - eps
        lows[side] = sole_z - HALF_DEPTH * tilt
    return lows


def bake_rigid(name, clip, right, left, left_offset, flight_lift=0.0, passes=3):
    """Bake `clip` (torso/arms/head/hip x,z) with rigid legs from two Gaits; pelvis height is solved.

    Support frames: the pelvis moves until the lowest planted corner sits on the ground.
    Flight frames (run): the pelvis follows a smooth arc between the neighbouring support heights,
    raised by `flight_lift` at the middle of the flight.
    """
    call("anim.new_action", armature=ARM, name=name, frame_start=0, frame_end=clip.length)
    frames = list(range(clip.length + 1))
    legs, heights = {}, {}
    for frame in frames:
        r = right.at(frame)
        l = left.at(frame - left_offset)
        legs[frame] = (r, l)
        if not (r[2] or l[2]):
            continue
        height = clip.value("hip", frame)[1]
        for _ in range(passes):
            call("anim.key_pose", armature=ARM, frame=frame, bones=_pose(clip, frame, r, l, height))
            lows = leg_lows(frame)
            planted = [lows[side] for side, leg in (("Right", r), ("Left", l)) if leg[2]]
            height -= min(planted)
        heights[frame] = height
    # The last frame is the first frame of the next cycle.
    if clip.length in heights and 0 in heights:
        heights[clip.length] = heights[0]
        r, l = legs[clip.length]
        call("anim.key_pose", armature=ARM, frame=clip.length, bones=_pose(clip, clip.length, r, l, heights[0]))
    support = sorted(heights)
    for frame in frames:
        if frame in heights:
            continue
        before = max([f for f in support if f < frame], default=support[-1] - clip.period)
        after = min([f for f in support if f > frame], default=support[0] + clip.period)
        h0 = heights[before % clip.period if before not in heights else before]
        h1 = heights[after % clip.period if after not in heights else after]
        t = (frame - before) / (after - before)
        heights[frame] = h0 + (h1 - h0) * t + flight_lift * math.sin(math.pi * t)
        r, l = legs[frame]
        call("anim.key_pose", armature=ARM, frame=frame, bones=_pose(clip, frame, r, l, heights[frame]))
    call("anim.finalize_action", armature=ARM, cyclic=True)
    return [(f, round(heights[f], 3), round(legs[f][0][0], 1), legs[f][0][2], round(legs[f][1][0], 1), legs[f][1][2]) for f in frames]


def swing_clearance(clip, frames):
    """Lowest corner of each leg per frame (after baking) -- a swinging leg must stay above 0."""
    out = []
    for frame in frames:
        lows = leg_lows(frame)
        out.append((frame, round(lows["Right"], 3), round(lows["Left"], 3)))
    return out


def _pose(clip, frame, right_leg, left_leg, height):
    from poselib import pose

    values = {key: clip.value(key, frame) for key in ("torso", "hip", "head", "ra", "la", "rl", "ll")}
    hip = (values["hip"][0], height, values["hip"][2])
    return pose(torso=values["torso"], hip=hip, head=values["head"], ra=values["ra"], la=values["la"],
                rl=(-right_leg[0], values["rl"][1], values["rl"][2]),
                ll=(-left_leg[0], values["ll"][1], values["ll"][2]),
                rk=(right_leg[1], 0, 0), lk=(left_leg[1], 0, 0))
