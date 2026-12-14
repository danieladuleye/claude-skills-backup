"""Layered keying: every body channel gets its own key timing (offsets, drag, overlap),
then the channels are sampled per frame into full rig poses and keyed into Blender.

A channel is a list of (frame, value) keys. Interpolation is monotone cubic Hermite, so
there is no accidental overshoot -- overshoot only exists where it is keyed on purpose.
Cyclic channels wrap at `period` so loops stay seamless (velocity continuous across the seam).
"""
import os

from PIL import Image

from poselib import ARM, PREVIEW, call, pose

CHANNELS = {
    "torso": 3, "hip": 3, "head": 3, "ra": 3, "la": 3, "rl": 3, "ll": 3, "rf": 3, "lf": 3, "rk": 3, "lk": 3,
}


def _hermite_slopes(xs, ys):
    n = len(xs)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1):
        if d[i - 1] * d[i] <= 0:
            m[i] = 0.0
        else:
            w1 = 2 * (xs[i + 1] - xs[i]) + (xs[i] - xs[i - 1])
            w2 = (xs[i + 1] - xs[i]) + 2 * (xs[i] - xs[i - 1])
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    return m, d


class Smooth(list):
    """Key list interpolated with Catmull-Rom slopes (continuous velocity through extremes).

    Monotone keys flatten every extreme on every axis separately, which reads as a stutter on
    paths like a foot arc; Smooth keys keep the motion flowing. A key may be (frame, value, slope)
    to pin its velocity, e.g. a planted foot leaving the ground at ground speed.
    """


def sample(keys, frame, period=None):
    """keys: [(frame, value[, slope])]. Cyclic when period is given."""
    smooth = isinstance(keys, Smooth)
    keys = sorted(keys)
    if period:
        frame = frame % period
        # Pad with keys from the neighbouring cycles so slopes at the seam match.
        body = [k for k in keys if k[0] < period]
        before = [(k[0] - period,) + tuple(k[1:]) for k in body[-2:]]
        after = [(k[0] + period,) + tuple(k[1:]) for k in body[:2]]
        keys = before + body + after
    xs = [k[0] for k in keys]
    ys = [k[1] for k in keys]
    if frame <= xs[0]:
        return ys[0]
    if frame >= xs[-1]:
        return ys[-1]
    m, d = _hermite_slopes(xs, ys)
    if smooth:
        for i in range(1, len(xs) - 1):
            m[i] = (ys[i + 1] - ys[i - 1]) / (xs[i + 1] - xs[i - 1])
    if not period:
        m[0] = 0.0
        m[-1] = 0.0
    for i, key in enumerate(keys):
        if len(key) > 2:
            m[i] = key[2]
    for i in range(len(xs) - 1):
        if xs[i] <= frame <= xs[i + 1]:
            h = xs[i + 1] - xs[i]
            t = (frame - xs[i]) / h
            h00 = 2 * t ** 3 - 3 * t ** 2 + 1
            h10 = t ** 3 - 2 * t ** 2 + t
            h01 = -2 * t ** 3 + 3 * t ** 2
            h11 = t ** 3 - t ** 2
            return h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1]
    return ys[-1]


def linear(f0, f1, v0, v1, step=2):
    """Evenly spaced keys so the monotone spline stays straight (planted feet move at ground speed)."""
    frames = list(range(f0, f1, step)) + [f1]
    return [(f, v0 + (v1 - v0) * (f - f0) / (f1 - f0)) for f in frames]


def shift(keys, offset, period):
    """Same curve, delayed by `offset` frames (wrapped into the cycle)."""
    out = [((k[0] + offset) % period,) + tuple(k[1:]) for k in keys if k[0] < period]
    out.sort()
    out.append((period,) + tuple(out[0][1:]))
    return type(keys)(out) if isinstance(keys, Smooth) else out


def scaled(keys, factor):
    """Same curve with every value (and pinned slope) multiplied, e.g. mirrored with -1."""
    out = [(k[0],) + tuple(v * factor for v in k[1:]) for k in keys]
    return type(keys)(out) if isinstance(keys, Smooth) else out


class Clip:
    """channel name -> list of 3 key lists (one per axis), constant axes given as numbers."""

    def __init__(self, length, period=None):
        self.length = length
        self.period = period
        self.tracks = {}

    def set(self, channel, axis, keys):
        self.tracks.setdefault(channel, [0.0, 0.0, 0.0])[axis] = keys

    smooth_passes = 0

    def _raw(self, channel, frame):
        axes = self.tracks.get(channel, [0.0, 0.0, 0.0])
        return tuple(a if isinstance(a, (int, float)) else sample(a, frame, self.period) for a in axes)

    def value(self, channel, frame):
        """Sampled channel; with smooth_passes on a cyclic clip, each pass is a cyclic [1 4 6 4 1]/16
        filter that softens acceleration spikes at keys (a straight-line planted foot stays straight)."""
        if not (self.smooth_passes and self.period):
            return self._raw(channel, frame)
        cache = self.__dict__.setdefault("_cache", {})
        if channel not in cache:
            n = self.period
            rows = [self._raw(channel, f) for f in range(n)]
            for _ in range(self.smooth_passes):
                rows = [tuple((rows[(f - 2) % n][k] + 4 * rows[(f - 1) % n][k] + 6 * rows[f][k]
                               + 4 * rows[(f + 1) % n][k] + rows[(f + 2) % n][k]) / 16 for k in range(3))
                        for f in range(n)]
            cache[channel] = rows
        return cache[channel][int(round(frame)) % self.period]

    def pose_at(self, frame):
        return pose(**{name: self.value(name, frame) for name in CHANNELS})


def bake(name, clip, step=1, cyclic=False):
    frames = list(range(0, clip.length + 1, step))
    if frames[-1] != clip.length:
        frames.append(clip.length)
    call("anim.new_action", armature=ARM, name=name, frame_start=0, frame_end=clip.length)
    for frame in frames:
        call("anim.key_pose", armature=ARM, frame=frame, bones=clip.pose_at(frame))
    call("anim.finalize_action", armature=ARM, cyclic=cyclic)


def gif(name, length, view="three_quarter", step=2, size=300, fps=60, loops=3, frame_width=6.5):
    out_dir = os.path.join(PREVIEW, name, "gif")
    frames = list(range(0, length, step)) if loops else list(range(0, length + 1, step))
    written = call("anim.render_frames", frames=frames, out_dir=out_dir, view=view, size=size, frame_width=frame_width, target_height=2.2)["written"]
    images = [Image.open(p).convert("P", palette=Image.ADAPTIVE) for p in written]
    path = os.path.join(PREVIEW, f"{name}_{view}.gif")
    images[0].save(path, save_all=True, append_images=images[1:], duration=int(1000 * step / fps), loop=0)
    return path
