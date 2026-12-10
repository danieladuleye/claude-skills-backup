# idle / jump / crouch idle / crouch walk, authored as R6 Motor6D poses.
# techniques learned from Daniel's AnimationRig saves (not their numbers):
#  - idle barely moves: slow chest lean + sink, legs absorb the sink, arms twisted palms-in, tiny lag
#  - fake knees: slide the leg forward/up in its joint (pos x/y) and rotate it back (Z) so the shin angles back
#  - jump snaps to an air pose in ~0.15s and holds it with drift; crouch = big lean + drop, legs folded, head up
# conventions: Torso X+ lean fwd, Z yaw, pos z- down | Right limb Z+ fwd, pos x+ fwd, y+ up | Left limb mirrored (Z-, x- fwd)
import math

def wave(t, period, phase=0.0):
    return math.sin(2 * math.pi * (t / period - phase))

def mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))

def smooth(u):
    u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)

# ---------------------------------------------------------------- IDLE (3.6s loop, one breath)
def idle(t, L=3.6):
    b = wave(t, L, 0.0)          # chest
    a = wave(t, L, 0.06)         # arms trail
    h = wave(t, L, 0.10)         # head trails more
    return {
        'Torso':     (3.5 + 1.5 * b, 0, 1.5, 0, 0, -0.06 - 0.03 * b),
        'Head':      (1 + 1.2 * h, 0, -1.5, 0, 0, 0),
        'Right Leg': (-2, -8, -3.5 - 1.5 * b, 0.22, 0.06 + 0.03 * b, 0.04),
        'Left Leg':  (-3, 5, 2.5 + 1.5 * b, -0.30, 0.10 + 0.03 * b, 0.0),
        'Right Arm': (-2.5, -9, -2 + 2 * a, -0.03, -0.06, 0),
        'Left Arm':  (-2.5, 11, 1 - 2 * a, -0.05, -0.05, 0),
    }

# ---------------------------------------------------------------- JUMP (0.6s, plays once into the air hold)
def jump(t):
    launch = {  # first frame: still loaded from the push, arms whipping
        'Torso': (9, 0, 0, 0, 0, -0.10), 'Head': (-8, 0, 0, 0, 0, 0),
        'Right Leg': (2, -15, -6, 0.15, 0.05, 0.05), 'Left Leg': (2, 10, 4, -0.18, 0.05, 0.0),
        'Right Arm': (-20, 10, 45, 0.05, -0.4, 0.2), 'Left Arm': (-20, -10, -42, -0.05, -0.35, 0.15),
    }
    air = {     # tucked hold: right knee up (fake bend), left leg trailing, arms up and out
        'Torso': (-4, 0, 2, 0, 0, 0.08), 'Head': (9, 0, -2, 0, 0, 0),
        'Right Leg': (-1, -18, -22, 0.48, 0.22, 0.2), 'Left Leg': (0, 8, 10, -0.22, 0.04, 0.05),
        'Right Arm': (-52, -45, 62, 0.04, -0.1, 0.35), 'Left Arm': (-48, 45, -60, -0.04, -0.12, 0.33),
    }
    u = smooth(t / 0.16)
    p = {k: mix(launch[k], air[k], u) for k in air}
    if t > 0.16:  # slow drift while hanging so the hold isn't frozen
        d = (t - 0.16) / 0.44
        tor = list(p['Torso']); tor[0] -= 2 * d; p['Torso'] = tuple(tor)
        for k, s in (('Right Arm', 1), ('Left Arm', -1)):
            v = list(p[k]); v[2] += s * 6 * d; p[k] = tuple(v)
        hd = list(p['Head']); hd[0] += 3 * d; p['Head'] = tuple(hd)
    return p

# ---------------------------------------------------------------- CROUCH IDLE (1.6s loop)
CROUCH = {
    'Torso':     (23, 0, 6, 0, 0, -0.85),
    'Head':      (-16, 0, -4, 0, 0, 0),
    'Right Leg': (0, -5, 24, 0.6, 1.0, 0.04),     # front leg: slid forward, folded
    'Left Leg':  (-5, -2, 26, -1.05, 0.85, -0.04),  # back leg: tucked under
    'Right Arm': (-3, 2, 30, 0.04, -0.18, 0),
    'Left Arm':  (-8, -8, -32, -0.1, -0.15, 0.02),
}

def crouch_idle(t, L=1.6):
    b = wave(t, L); a = wave(t, L, 0.08); h = wave(t, L, 0.12)
    p = dict(CROUCH)
    p['Torso'] = (23 + 1.5 * b, 0, 6, 0, 0, -0.85 + 0.02 * b)
    p['Head'] = (-16 - 1.2 * h, 0, -4, 0, 0, 0)
    p['Right Arm'] = (-3, 2, 30 + 3 * a, 0.04, -0.18, 0)
    p['Left Arm'] = (-8, -8, -32 - 3 * a, -0.1, -0.15, 0.02)
    return p

# ---------------------------------------------------------------- CROUCH WALK (1.2s loop, two steps)
def crouch_walk(t, L=1.2):
    ph = t / L
    p = {}
    bob = 0.07 * math.cos(4 * math.pi * ph)            # low on each contact
    p['Torso'] = (25 + 1.5 * math.cos(4 * math.pi * ph), 0, 4 * math.sin(2 * math.pi * ph), 0, 0, -0.88 + bob)
    p['Head'] = (-18 - 1.5 * math.cos(4 * math.pi * ph), 0, -3 * math.sin(2 * math.pi * ph), 0, 0, 0)
    for side, s, off in (('Right', 1, 0.0), ('Left', -1, 0.5)):
        q = (ph + off) % 1.0
        c = math.cos(2 * math.pi * q)                   # +1 = foot forward (contact), -1 = foot back
        lift = max(0.0, math.sin(2 * math.pi * q)) ** 1.2   # swing half lifts the foot
        fwd = 0.55 * c                                   # slide forward/back in the hip
        p[side + ' Leg'] = (0, 0, s * (22 + 16 * c), s * (fwd - 0.2), 0.85 + 0.5 * lift, 0)
        p[side + ' Arm'] = (-5, 0, s * (28 - 16 * c), s * 0.05, -0.17, 0)  # arms swing opposite the leg
    return p
