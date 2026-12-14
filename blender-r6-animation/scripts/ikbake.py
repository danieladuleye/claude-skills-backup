"""Bake a layered clip with IK legs whose 2-stud blocks never sink into the ground.

The visible R6 leg follows the shin, so a tilted shin drops one bottom edge below the IK foot
point. The clip's foot z channel is therefore read as the height of the block's LOWEST EDGE above
the ground (0 while planted); every frame the real block is measured (rigidlegs.leg_lows) and the
IK target is moved until that edge sits exactly at the authored height. Smooth authored curves stay
smooth, and nothing sinks.
"""
from layers import sample
from poselib import ARM, call
from rigidlegs import leg_lows

def bake_ik(name, clip, passes=4):
    call("anim.new_action", armature=ARM, name=name, frame_start=0, frame_end=clip.length)
    targets = []
    for frame in range(clip.length + 1):
        values = {key: list(clip.value(key, frame)) for key in clip.tracks}
        wanted = {"Right": values["rf"][2], "Left": values["lf"][2]}
        # Wide edge blend once a foot is clearly off the ground (see rigidlegs.leg_lows).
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
        call("anim.key_pose", armature=ARM, frame=frame, bones=clip_pose(clip, values))
        targets.append((frame, round(values["rf"][2], 3), round(values["lf"][2], 3)))
    call("anim.finalize_action", armature=ARM, cyclic=bool(clip.period))
    return targets


def _inside(t, start, end, period):
    if start <= end:
        return start <= t <= end
    return t >= start or t <= end


def clip_pose(clip, values):
    from poselib import pose

    return pose(**{key: tuple(value) for key, value in values.items()}, stable_arms=getattr(clip, "stable_arms", False))
