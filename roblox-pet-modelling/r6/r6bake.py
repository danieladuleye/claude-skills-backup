# bake a pose function onto an R6 rig in brainrot_study.blend (needs r6solve, r6replay, r6keys exec'd first)
import bpy, math
GROUND = -3.0


def leg_low(c):
    return min(c[1] + c[6] * x + c[7] * y + c[8] * z for x in (-.5, .5) for y in (-1, 1) for z in (-.5, .5))


def plant_pose(p, legs):
    p = dict(p)
    for _ in range(4):
        s = solve(p)
        for leg in legs:
            low = leg_low(s['RL' if leg == 'Right Leg' else 'LL'])
            v = list(p[leg]); v[4] -= (low - GROUND); p[leg] = tuple(v)
    return p


def bake(fn, L, ground=lambda t: ['Right Leg', 'Left Leg'], loop=True, fps=30):
    n = int(round(L * fps)); seq = []
    for i in range(n + 1):
        t = i / fps; tt = 0.0 if (loop and i == n) else t
        p = fn(tt); g = ground(tt)
        if g: p = plant_pose(p, g)
        seq.append((t, solve(p)))
    return seq


def clone_rig(dst, x, src='Idle'):
    if 'R6Arm_' + dst in bpy.data.objects:
        return
    a = bpy.data.objects['R6Arm_' + src]; m = bpy.data.objects['R6_' + src]
    a2 = a.copy(); a2.data = a.data.copy(); a2.animation_data_clear(); a2.name = 'R6Arm_' + dst
    bpy.context.scene.collection.objects.link(a2)
    m2 = m.copy(); m2.data = m.data.copy(); m2.name = 'R6_' + dst
    bpy.context.scene.collection.objects.link(m2)
    m2.parent = a2; m2.modifiers['Armature'].object = a2
    m2.matrix_parent_inverse = m.matrix_parent_inverse.copy()
    a2.location.x = x; a2.location.y = a.location.y


def install(name, seq, L, loop):
    replay(name, seq, L)
    act = bpy.data.objects['R6Arm_' + name].animation_data.action
    act.use_frame_range = True; act.frame_start = 0; act.frame_end = int(round(L * 30)); act.use_cyclic = loop
    for fc in fcurves(act):
        for k in fc.keyframe_points:
            k.interpolation = 'LINEAR'
        if loop and not any(m.type == 'CYCLES' for m in fc.modifiers):
            fc.modifiers.new('CYCLES')
        fc.update()
