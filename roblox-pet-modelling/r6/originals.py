# my own R6 animations, no reference keys. principles: anticipation, fast action / slow settle,
# overlap (head + free arm trail), weight shift with planted feet, fake knees by sliding legs.
# axes (derived from the Motor6D frames): arm/leg X- = raise outward, Z+ = swing forward (right) / Z- (left),
#   Y = twist along the limb. Torso X+ lean fwd, Z = yaw (+ turns the chest left), pos z- = down.
import math

def ease_io(u):
    u = max(0.0, min(1.0, u)); return 0.5 - 0.5 * math.cos(math.pi * u)

def ease_out(u):
    u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3

def back_out(u, s=1.7):  # overshoots then settles
    u = max(0.0, min(1.0, u)) - 1; return u * u * ((s + 1) * u + s) + 1

STAND = {
    'Torso': (3, 0, 0, 0, 0, -0.05), 'Head': (1, 0, 0, 0, 0, 0),
    'Right Leg': (-2, -6, -2, 0.12, 0.04, 0), 'Left Leg': (-2, 6, 2, -0.12, 0.04, 0),
    'Right Arm': (-3, -8, -1, 0, 0, 0), 'Left Arm': (-3, 8, 1, 0, 0, 0),
}

def blend(a, b, u):
    return {k: tuple(x + (y - x) * u for x, y in zip(a[k], b[k])) for k in a}

def track(keys, t):
    """keys: [(time, pose, easing_fn)] — easing_fn shapes the move INTO that key"""
    if t <= keys[0][0]: return dict(keys[0][1])
    for (t0, p0, _), (t1, p1, f) in zip(keys, keys[1:]):
        if t <= t1: return blend(p0, p1, f((t - t0) / (t1 - t0)))
    return dict(keys[-1][1])

def with_(base, **ch):
    p = dict(base)
    for k, v in ch.items(): p[k.replace('_', ' ')] = v
    return p

# ------------------------------------------------ WAVE (2.4s loop)
UP = with_(STAND,
    Torso=(1, 0, 6, 0, 0, -0.03), Head=(-3, 0, 4, 0, 0, 0),
    Right_Arm=(-138, 8, 14, 0, 0.05, 0), Left_Arm=(-4, 10, 3, 0, 0, 0),
    Right_Leg=(-2, -6, -2, 0.12, 0.02, 0), Left_Leg=(-4, 10, 4, -0.18, 0.12, 0))
WAVE_KEYS = [
    (0.00, STAND, ease_io),
    (0.14, with_(STAND, Right_Arm=(-8, -10, -14, 0, 0, 0), Torso=(5, 0, -3, 0, 0, -0.07)), ease_io),  # dip back before the raise
    (0.42, UP, back_out),
    (2.00, UP, ease_io),
    (2.40, STAND, ease_io),
]

def wave(t):
    p = track(WAVE_KEYS, t)
    w = 0.0
    if 0.38 < t < 2.05:   # the wave itself: hand rocks, forearm-less so the whole arm swings from the shoulder
        env = ease_io((t - 0.38) / 0.2) * ease_io((2.05 - t) / 0.2)
        w = env * math.sin(2 * math.pi * 2.6 * (t - 0.38))
        lag = env * math.sin(2 * math.pi * 2.6 * (t - 0.38) - 0.9)
        ra = list(p['Right Arm']); ra[0] += 14 * w; ra[2] += 5 * lag; p['Right Arm'] = tuple(ra)
        hd = list(p['Head']); hd[2] += 3 * lag; p['Head'] = tuple(hd)
        to = list(p['Torso']); to[2] += 2 * lag; p['Torso'] = tuple(to)
    return p

# ------------------------------------------------ PUNCH (right cross, 0.9s, plays once)
GUARD = with_(STAND,
    Torso=(9, 0, -18, 0, 0, -0.18), Head=(-7, 0, 14, 0, 0, 0),
    Right_Arm=(-12, 0, 62, 0.05, 0.05, -0.1), Left_Arm=(-12, 0, -70, -0.05, 0.05, -0.1),
    Right_Leg=(-4, -12, -14, -0.2, 0.16, 0), Left_Leg=(-3, 10, -12, -0.35, 0.18, 0))
WIND = with_(GUARD,
    Torso=(7, 0, -32, 0, 0, -0.22), Head=(-6, 0, 24, 0, 0, 0),
    Right_Arm=(-8, 0, 25, 0, 0, 0.1), Left_Arm=(-14, 0, -78, -0.05, 0.05, -0.15))
HIT = with_(GUARD,
    Torso=(16, 0, 28, 0, 0, -0.26), Head=(-10, 0, -20, 0, 0, 0),
    Right_Arm=(-4, 0, 96, 0.1, 0.1, -0.55), Left_Arm=(-10, 0, -40, 0, 0, 0.05),
    Right_Leg=(-4, -24, -20, -0.32, 0.22, 0), Left_Leg=(-3, 4, -16, -0.42, 0.26, 0))
PUNCH_KEYS = [
    (0.00, GUARD, ease_io),
    (0.16, WIND, ease_io),       # anticipation: load the right side back
    (0.22, HIT, ease_out),       # 2 frames: snap
    (0.34, with_(HIT, Torso=(18, 0, 33, 0, 0, -0.28)), ease_out),   # follow-through
    (0.62, with_(GUARD, Torso=(10, 0, -8, 0, 0, -0.2)), ease_io),
    (0.90, GUARD, ease_io),
]
def punch(t): return track(PUNCH_KEYS, t)

# ------------------------------------------------ CHEER (1.2s loop: two hops of the arms, knees pump)
def cheer(t, L=1.2):
    ph = t / L
    beat = 0.5 - 0.5 * math.cos(4 * math.pi * ph)           # 0 high .. 1 low, twice per loop
    late = 0.5 - 0.5 * math.cos(4 * math.pi * (ph - 0.06))   # arms land a beat late
    head = 0.5 - 0.5 * math.cos(4 * math.pi * (ph - 0.09))
    p = dict(STAND)
    p['Torso'] = (2 + 6 * beat, 0, 4 * math.sin(2 * math.pi * ph), 0, 0, -0.05 - 0.28 * beat)
    p['Head'] = (-8 + 7 * head, 0, -3 * math.sin(2 * math.pi * ph), 0, 0, 0)
    p['Right Arm'] = (-128 + 20 * late, 0, 12 - 8 * late, 0, 0.05, 0)
    p['Left Arm'] = (-128 + 20 * late, 0, -12 + 8 * late, 0, 0.05, 0)
    p['Right Leg'] = (-4, -8, -3 + 10 * beat, 0.12 + 0.12 * beat, 0.04, 0)   # folds a bit as the body drops
    p['Left Leg'] = (-4, 8, 3 - 10 * beat, -0.12 - 0.12 * beat, 0.04, 0)
    return p
