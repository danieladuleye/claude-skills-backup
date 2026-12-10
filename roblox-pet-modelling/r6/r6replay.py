# put R6 rigs on the real Motor6D pivots, and drive them from solved part CFrames (Roblox space)
import bpy
from mathutils import Matrix, Vector

PIV = {'Root': (0, 0, 38.5), 'Head': (0, 0, 39.5), 'RArm': (1, 0, 39.0), 'LArm': (-1, 0, 39.0),
       'RLeg': (1, 0, 37.5), 'LLeg': (-1, 0, 37.5)}
KEYMAP = {'T': 'Root', 'H': 'Head', 'RA': 'RArm', 'LA': 'LArm', 'RL': 'RLeg', 'LL': 'LLeg'}
REST = {'T': (0, 0, 0), 'H': (0, 1.5, 0), 'RA': (1.5, 0, 0), 'LA': (-1.5, 0, 0), 'RL': (0.5, -2, 0), 'LL': (-0.5, -2, 0)}
P = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))   # roblox -> blender axes


def fix_pivots(name):
    ar = bpy.data.objects['R6Arm_' + name]
    bpy.context.view_layer.objects.active = ar
    bpy.ops.object.mode_set(mode='EDIT')
    for bn, (x, y, z) in PIV.items():
        eb = ar.data.edit_bones[bn]; eb.head = (x, y, z); eb.tail = (x, y, z + 0.6); eb.roll = 0
    bpy.ops.object.mode_set(mode='OBJECT')


def to_world(ar, c):
    """roblox part cframe (relative to HRP) -> blender world 4x4 of that part"""
    pos = Vector((c[0], c[1], c[2])); R = Matrix(((c[3], c[4], c[5]), (c[6], c[7], c[8]), (c[9], c[10], c[11])))
    base = Vector((ar.location.x, ar.location.y, 3.0))
    M = (P @ R @ P.transposed()).to_4x4(); M.translation = base + P @ pos
    return M


def mirror_pose(p):
    S = Matrix(((-1, 0, 0), (0, 1, 0), (0, 0, 1)))
    sw = {'RA': 'LA', 'LA': 'RA', 'RL': 'LL', 'LL': 'RL'}
    out = {}
    for k, c in p.items():
        R = Matrix(((c[3], c[4], c[5]), (c[6], c[7], c[8]), (c[9], c[10], c[11])))
        R2 = S @ R @ S
        out[sw.get(k, k)] = [-c[0], c[1], c[2]] + [R2[i][j] for i in range(3) for j in range(3)]
    return out


def apply_pose(name, pose, frame):
    ar = bpy.data.objects['R6Arm_' + name]
    A = ar.matrix_world
    order = ['T', 'H', 'RA', 'LA', 'RL', 'LL']
    for k in order:
        bn = KEYMAP[k]; pb = ar.pose.bones[bn]; pb.rotation_mode = 'QUATERNION'
        rest_world = Matrix.Translation(Vector((ar.location.x, ar.location.y, 3.0)) + P @ Vector(REST[k]))
        delta = to_world(ar, pose[k]) @ rest_world.inverted()
        pb.matrix = A.inverted() @ delta @ A @ ar.data.bones[bn].matrix_local
        bpy.context.view_layer.update()
        pb.keyframe_insert('location', frame=frame); pb.keyframe_insert('rotation_quaternion', frame=frame)


def replay(name, seq, cycle, fps=30, mirror_second_half=False):
    ar = bpy.data.objects['R6Arm_' + name]; ar.animation_data_clear()
    act = bpy.data.actions.new('R6_' + name + '_ref'); ar.animation_data_create(); ar.animation_data.action = act
    keys = [(t, p) for t, p in seq]
    if mirror_second_half:
        half = cycle / 2
        keys += [(t + half, mirror_pose(p)) for t, p in seq if t + half <= cycle + 1e-3]
    for t, p in keys:
        apply_pose(name, p, round(t * fps, 2))
    return act
