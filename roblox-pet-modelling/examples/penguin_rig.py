import bpy, bmesh, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
R = math.radians; G = -1.38
for n in ("PN_Rig", "PN_Rig_Walk", "Penguin_Walk"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
pg = bpy.data.objects["Penguin"]; me = pg.data
ad = bpy.data.armatures.new("PN_Rig"); rig = bpy.data.objects.new("PN_Rig", ad); pg.users_collection[0].objects.link(rig)
rig.matrix_world = pg.matrix_world.copy(); rig.show_in_front = True
for o in bpy.context.selected_objects: o.select_set(False)
bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode="EDIT")
eb = ad.edit_bones
def B(n, h, t, par=None):
    b = eb.new(n); b.head = h; b.tail = t; b.roll = 0
    if par: b.parent = eb[par]
B("root", (0,G,0), (0,G,0.6)); B("body", (0,-1.1,0), (0,0.6,0), "root"); B("head", (0,0.22,-0.1), (0,1.24,-0.1), "body")
for s, x in (("L",-1), ("R",1)):
    B("flip."+s, (x*0.5,0.28,0), (x*0.6,-0.85,0.02), "body")
    B("foot."+s, (x*0.28,-1.15,-0.4), (x*0.28,G,-0.4), "root")      # feet on root: body rolls over planted feet
bpy.ops.object.mode_set(mode="OBJECT")
for g in list(pg.vertex_groups): pg.vertex_groups.remove(g)
Gr = {n: pg.vertex_groups.new(name=n) for n in ("body","head","flip.L","flip.R","foot.L","foot.R")}
bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); seen = set()
for v in bm.verts:
    if v.index in seen: continue
    st = [v]; s = []; seen.add(v.index)
    while st:
        x = st.pop(); s.append(x)
        for e in x.link_edges:
            y = e.other_vert(x)
            if y.index not in seen: seen.add(y.index); st.append(y)
    c = sum((q.co for q in s), s[0].co * 0) / len(s); X = [q.co.x for q in s]; one = min(X) > 0.01 or max(X) < -0.01
    span = max(X) - min(X)
    if one and abs(c.x) > 0.5 and -0.9 < c.y < 0.2: n = "flip." + ("L" if c.x < 0 else "R")
    elif one and c.y < -1.1: n = "foot." + ("L" if c.x < 0 else "R")
    elif span > 1.1 and c.y < 0.5:   # the body hull: its neck top blends into the head bone so the head turns cleanly
        for q in s:
            w = min(1, max(0, (q.co.y - 0.5) / 0.38))
            if w > 0.001: Gr["head"].add([q.index], w, "REPLACE")
            if w < 0.999: Gr["body"].add([q.index], 1 - w, "REPLACE")
        continue
    elif c.y > 0.3: n = "head"          # 0.45 left the lower beak on the body (it stayed put when the head turned)
    else: n = "body"
    Gr[n].add([q.index for q in s], 1.0, "REPLACE")
bm.free()
pg.parent = rig; pg.matrix_parent_inverse = rig.matrix_world.inverted()
for m in list(pg.modifiers): pg.modifiers.remove(m)
pg.modifiers.new("Armature", "ARMATURE").object = rig
# measure flipper-out direction
def cen(grp):
    e = pg.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); gi = pg.vertex_groups[grp].index
    ps = [m.vertices[v.index].co.copy() for v in me.vertices if any(x.group == gi for x in v.groups)]; e.to_mesh_clear(); return sum(ps, ps[0]*0) / len(ps)
a = cen("flip.L"); rig.pose.bones["flip.L"].rotation_euler[2] = R(20); bpy.context.view_layer.update(); b = cen("flip.L")
rig.pose.bones["flip.L"].rotation_euler[2] = 0; bpy.context.view_layer.update()
OUT = 1 if (b - a).x < 0 else -1

walk = make_action(rig, "PN_Walk", 24, {
 ("body","rotation_euler",2): wave(R(10),24,0,24),                     # the waddle: roll onto the planted foot
 ("body","rotation_euler",1): wave(R(6),24,-1.2,24),                   # twist toward the step
 ("head","rotation_euler",2): wave(R(-7),24,0.35,24),                  # head counters, a touch late
 ("foot.R","location",1): [(0,0),(3,-0.05),(6,-0.15),(9,-0.05),(12,0),(24,0)],   # lift the off-side foot
 ("foot.L","location",1): [(0,0),(12,0),(15,-0.05),(18,-0.15),(21,-0.05),(24,0)],
 ("flip.L","rotation_euler",2): wave(OUT*R(7),12,0,24,OUT*R(16)),     # flippers out for balance
 ("flip.R","rotation_euler",2): wave(-OUT*R(7),12,3.14,24,-OUT*R(16)),
})
idle = make_action(rig, "PN_Idle", 150, {
 ("root","location",2): [(0,0),(88,0),(92,-0.35),(96,-0.4),(100,0),(103,0.04),(107,0),(150,0)],     # happy little hop
 ("body","rotation_euler",0): [(0,0),(86,R(-6)),(90,R(5)),(100,R(-4)),(106,0),(150,0)],
 ("head","rotation_euler",1): [(0,0),(14,0),(16,R(30)),(34,R(30)),(36,R(-22)),(50,R(-22)),(52,0),(150,0)],
 ("head","rotation_euler",2): [(0,0),(118,0),(122,R(14)),(136,R(14)),(140,0),(150,0)],
 ("flip.L","rotation_euler",2): [(0,0),(60,0),(63,OUT*R(45)),(66,OUT*R(8)),(69,OUT*R(45)),(72,OUT*R(8)),(75,OUT*R(40)),(80,0),
                                  (90,OUT*R(30)),(98,OUT*R(30)),(104,0),(150,0)],
 ("flip.R","rotation_euler",2): [(0,0),(60,0),(63,-OUT*R(45)),(66,-OUT*R(8)),(69,-OUT*R(45)),(72,-OUT*R(8)),(75,-OUT*R(40)),(80,0),
                                  (90,-OUT*R(30)),(98,-OUT*R(30)),(104,0),(150,0)],
})
col = pg.users_collection[0]
r2 = rig.copy(); r2.name = "PN_Rig_Walk"; col.objects.link(r2); r2.animation_data_clear()
p2 = pg.copy(); p2.name = "Penguin_Walk"; col.objects.link(p2); p2.parent = r2
p2.matrix_parent_inverse = pg.matrix_parent_inverse.copy(); p2.modifiers["Armature"].object = r2
r2.location.x = rig.location.x + 3.2
loop(rig, idle, 3); loop(r2, walk, 19)
# ground lock: lowest point on the floor every frame (the roll lifts and sinks the feet)
sc = bpy.context.scene
fcs = list(walk.fcurves) if hasattr(walk,"fcurves") and len(walk.fcurves) else [fc for l in walk.layers for s_ in l.strips for cb in s_.channelbags for fc in cb.fcurves]
fc = [f for f in fcs if f.data_path == 'pose.bones["root"].location' and f.array_index == 2][0]
g0 = min((pg.matrix_world @ v.co).z for v in me.vertices)
def low():
    out = []
    for f in range(25):
        sc.frame_set(f); e = p2.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh()
        out.append(min((e.matrix_world @ v.co).z for v in m.vertices) - g0); e.to_mesh_clear()
    return out
for it in range(3):
    lo = low(); cur = [fc.evaluate(f) for f in range(25)]
    while len(fc.keyframe_points): fc.keyframe_points.remove(fc.keyframe_points[0])
    for f in range(25): fc.keyframe_points.insert(f, cur[f] + lo[f])
    fc.update()
GROUND = [round(x, 3) for x in low()]; OUTSIGN = OUT
sc.frame_set(0)
