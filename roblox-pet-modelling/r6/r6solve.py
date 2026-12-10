# R6 Motor6D solver in Roblox space. poses are Motor6D.Transform-style CFrames like KeyframeSequence Poses.
import math
from mathutils import Matrix, Vector


def cfm(x, y, z, r):  # position + 3x3 rows
    M = Matrix(((r[0], r[1], r[2], x), (r[3], r[4], r[5], y), (r[6], r[7], r[8], z), (0, 0, 0, 1)))
    return M


C0 = {
    'Torso': cfm(0, 0, 0, (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    'Head': cfm(0, 1, 0, (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    'Right Arm': cfm(1, .5, 0, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
    'Left Arm': cfm(-1, .5, 0, (0, 0, -1, 0, 1, 0, 1, 0, 0)),
    'Right Leg': cfm(1, -1, 0, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
    'Left Leg': cfm(-1, -1, 0, (0, 0, -1, 0, 1, 0, 1, 0, 0)),
}
C1 = {
    'Torso': cfm(0, 0, 0, (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    'Head': cfm(0, -.5, 0, (-1, 0, 0, 0, 0, 1, 0, 1, 0)),
    'Right Arm': cfm(-.5, .5, 0, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
    'Left Arm': cfm(.5, .5, 0, (0, 0, -1, 0, 1, 0, 1, 0, 0)),
    'Right Leg': cfm(.5, 1, 0, (0, 0, 1, 0, 1, 0, -1, 0, 0)),
    'Left Leg': cfm(-.5, 1, 0, (0, 0, -1, 0, 1, 0, 1, 0, 0)),
}


def angles(rx, ry, rz):  # CFrame.Angles = Rx * Ry * Rz (degrees in)
    rx, ry, rz = math.radians(rx), math.radians(ry), math.radians(rz)
    return (Matrix.Rotation(rx, 4, 'X') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rz, 4, 'Z'))


def pose_cf(p):  # p = (rx,ry,rz, x,y,z)
    M = angles(p[0], p[1], p[2]); M.translation = Vector((p[3], p[4], p[5])); return M


SHORT = {'Torso': 'T', 'Head': 'H', 'Right Arm': 'RA', 'Left Arm': 'LA', 'Right Leg': 'RL', 'Left Leg': 'LL'}


def solve(poses):
    """poses: {'Torso':(rx,ry,rz,x,y,z), ...} -> {'T':[12 comps], ...} part cframes relative to HRP"""
    z = (0, 0, 0, 0, 0, 0)
    T = C0['Torso'] @ pose_cf(poses.get('Torso', z)) @ C1['Torso'].inverted()
    parts = {'Torso': T}
    for n in ('Head', 'Right Arm', 'Left Arm', 'Right Leg', 'Left Leg'):
        parts[n] = T @ C0[n] @ pose_cf(poses.get(n, z)) @ C1[n].inverted()
    out = {}
    for n, M in parts.items():
        out[SHORT[n]] = [M[0][3], M[1][3], M[2][3]] + [M[i][j] for i in range(3) for j in range(3)]
    return out


def lerp_pose(a, b, t):
    out = {}
    for k in set(a) | set(b):
        pa = a.get(k, (0,) * 6); pb = b.get(k, (0,) * 6)
        out[k] = tuple(pa[i] + (pb[i] - pa[i]) * t for i in range(6))
    return out


def ease(t):  # sine in-out, the Roblox "Sine InOut"
    return 0.5 - 0.5 * math.cos(math.pi * t)


def sample(keys, fps=30, loop=True):
    """keys: [(time_s, poses)] sorted; last key may equal first for a loop. returns [(t, solved)] every 1/fps"""
    end = keys[-1][0]; n = int(round(end * fps)); seq = []
    for i in range(n + 1):
        t = i / fps
        for j in range(len(keys) - 1):
            if keys[j][0] <= t <= keys[j + 1][0] + 1e-9:
                a, b = keys[j], keys[j + 1]; u = (t - a[0]) / max(1e-9, b[0] - a[0]); break
        seq.append((t, solve(lerp_pose(a[1], b[1], ease(u)))))
    return seq
