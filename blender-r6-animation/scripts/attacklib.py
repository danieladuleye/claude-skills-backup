"""Pose-to-pose attacks on the IK rig.

An attack is a list of (frame, {channel: (a, b, c)}) key poses. Every channel axis becomes a
monotone spline through its keys (holds and extremes ease in/out, nothing overshoots between
keys), then a light non-cyclic filter rounds the corners without moving the impact frames much.
Feet are IK targets on the ground (z = lowest edge of the leg block, 0 = planted), so crouches
bend the knees instead of sinking the legs.

Channels: torso (pitch +back, yaw +left, roll +left), hip (x, y up, z +back), head (pitch +up,
yaw +left, roll), ra/la (forward-raise, twist, out), rf/lf (x outward for rf / -x outward for lf,
y forward, z up).
"""
from ikbake import bake_ik
from layers import Clip, sample

CHANNELS = ("torso", "hip", "head", "ra", "la", "rf", "lf")


def stance(boss=True, **over):
    """Neutral standing pose the attacks start and end in (legs a little short of straight)."""
    base = {
        "torso": (-5, 0, 0),
        "hip": (0, -0.09, 0),
        "head": (-10 if boss else -2, 0, 0),
        "ra": (6, 0, 8),
        "la": (6, 0, 8),
        "rf": (0.06, 0.28, 0.0),
        "lf": (-0.06, 0.28, 0.0),
    }
    base.update(over)
    return base


class Attack(Clip):
    """Clip whose channels are filtered once over the whole (non-cyclic) clip."""

    def __init__(self, length, keys, smooth=1, sharp=()):
        super().__init__(length)
        self.keys = sorted(keys, key=lambda k: k[0])
        self.smooth = smooth
        # Frames kept unfiltered (impacts): the filter fades out around them.
        self.sharp = sharp
        for channel in CHANNELS:
            for axis in range(3):
                # A later key at the same frame overrides an earlier one (e.g. a feet-only key on f0).
                pts = {f: body[channel][axis] for f, body in self.keys if channel in body}
                if not pts:
                    continue
                self.set(channel, axis, sorted(pts.items()))
        self._rows = {}

    def _filtered(self, channel):
        if channel not in self._rows:
            n = self.length
            rows = [Clip._raw(self, channel, f) for f in range(n + 1)]
            for _ in range(self.smooth):
                out = []
                for f in range(n + 1):
                    near = [rows[max(0, min(n, f + d))] for d in (-2, -1, 0, 1, 2)]
                    blend = tuple((near[0][k] + 4 * near[1][k] + 6 * near[2][k] + 4 * near[3][k] + near[4][k]) / 16
                                  for k in range(3))
                    keep = max([1 - abs(f - s) / 3 for s in self.sharp] + [0.0])
                    out.append(tuple(rows[f][k] * keep + blend[k] * (1 - keep) for k in range(3)))
                rows = out
            self._rows[channel] = rows
        return self._rows[channel]

    def value(self, channel, frame):
        return self._filtered(channel)[int(round(frame))]


def bake_attack(name, length, keys, smooth=1, sharp=()):
    from poselib import call

    for side in ("Left Leg", "Right Leg"):
        call("anim.set_object_property", object_name=side, key="IK/FK", value=1.0)
    clip = Attack(length, keys, smooth, sharp)
    bake_ik(name, clip)
    return clip


def merge(base, **over):
    out = dict(base)
    out.update(over)
    return out
