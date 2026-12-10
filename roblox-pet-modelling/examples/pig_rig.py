# pig rig + anims. run after pig_build.py. knees on every leg, flickable ears, tail.
# signature: quick short-stepped TROT (diagonal pairs together) with a bouncy head; idle = sniff the ground with a
# snout wiggle, ear flops, tail wiggle, a little happy hop.
import bpy, bmesh, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
R = math.radians; G = -1.72; KNEE = -1.25
for n in ("PG_Rig", "PG_Rig_Walk", "Pig_Walk"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
pg = bpy.data.objects["Pig"]; me = pg.data
ad = bpy.data.armatures.new("PG_Rig"); rig = bpy.data.objects.new("PG_Rig", ad); pg.users_collection[0].objects.link(rig)
rig.matrix_world = pg.matrix_world.copy(); rig.show_in_front = True
for o in bpy.context.selected_objects: o.select_set(False)
bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode="EDIT")
eb = ad.edit_bones
def B(n, h, t, par=None):
    b = eb.new(n); b.head = h; b.tail = t; b.roll = 0
    if par: b.parent = eb[par]
B("root", (0,G+0.1,0), (0,G+0.1,0.8)); B("body", (0,-0.2,0), (0,0.9,0), "root")
B("head", (0,0.0,-1.5), (0,0.0,-3.0), "body"); B("snout", (0,-0.33,-2.96), (0,-0.33,-3.46), "head")
B("tail", (0,0.55,1.7), (0,1.0,2.2), "body")
B("ear.L", (-0.62,0.92,-2.1), (-0.8,1.4,-2.15), "head"); B("ear.R", (0.62,0.92,-2.1), (0.8,1.4,-2.15), "head")
LEGS = {"FL": (-0.62,-0.925), "FR": (0.62,-0.925), "BL": (-0.62,1.275), "BR": (0.62,1.275)}
for n, (x, z) in LEGS.items():
    B(n+"_up", (x,-0.75,z), (x,KNEE,z), "body"); B(n+"_lo", (x,KNEE,z), (x,G,z), n+"_up")
bpy.ops.object.mode_set(mode="OBJECT")

for g in list(pg.vertex_groups): pg.vertex_groups.remove(g)
names = ["body","head","snout","tail","ear.L","ear.R"] + [n+s for n in LEGS for s in ("_up","_lo")]
Gr = {n: pg.vertex_groups.new(name=n) for n in names}
bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); seen = set()
for v in bm.verts:
    if v.index in seen: continue
    st = [v]; s = []; seen.add(v.index)
    while st:
        x = st.pop(); s.append(x)
        for e in x.link_edges:
            y = e.other_vert(x)
            if y.index not in seen: seen.add(y.index); st.append(y)
    c = sum((q.co for q in s), s[0].co * 0) / len(s)
    if c.z > 1.68 and c.y > 0.4: n = "tail"
    elif c.y < -0.75 and abs(c.x) > 0.2:
        leg = ("F" if c.z < 0.2 else "B") + ("L" if c.x < 0 else "R")
        for q in s:
            t = min(1, max(0, (KNEE + 0.05 - q.co.y) / 0.1))
            if t < 0.999: Gr[leg+"_up"].add([q.index], 1 - t, "REPLACE")
            if t > 0.001: Gr[leg+"_lo"].add([q.index], t, "REPLACE")
        continue
    elif c.y > 0.9 and abs(c.x) > 0.4 and c.z < -1.7: n = "ear.L" if c.x < 0 else "ear.R"
    elif c.z < -2.94 and c.y < 0.1: n = "snout"
    elif c.z < -1.5: n = "head"
    else: n = "body"
    Gr[n].add([q.index for q in s], 1.0, "REPLACE")
bm.free()
pg.parent = rig; pg.matrix_parent_inverse = rig.matrix_world.inverted()
for m in list(pg.modifiers): pg.modifiers.remove(m)
pg.modifiers.new("Armature", "ARMATURE").object = rig

# --- trot: 20 frames, diagonal pairs together (FL+BR, FR+BL). stance 11f straight leg sweeping back, swing folds the knee
C, ST = 20, 11; S = R(22)
def up_at(t): return -S + 2*S*t/ST if t < ST else S - 2*S*(t-ST)/(C-ST)
def lo_at(t):
    if t < ST: return 0.0
    u = (t - ST) / (C - ST)
    return R(58) * math.sin(math.pi * u / 0.85) if u < 0.85 else 0.0
keys = {}
for n, ph in (("FL",0),("BR",0),("FR",10),("BL",10)):
    keys[(n+"_up","rotation_euler",0)] = [(f, up_at((f+ph) % C)) for f in range(0, C+1)]
    keys[(n+"_lo","rotation_euler",0)] = [(f, lo_at((f+ph) % C)) for f in range(0, C+1)]
keys.update({
 ("body","rotation_euler",2): wave(R(2.5),C,0,C),
 ("head","rotation_euler",0): wave(R(5),C//2,-0.6,C),     # bouncy head, a beat after each footfall
 ("ear.L","rotation_euler",0): wave(R(12),C//2,-0.2,C),   # floppy ears bounce later still
 ("ear.R","rotation_euler",0): wave(R(12),C//2,-0.25,C),
 ("tail","rotation_euler",2): wave(R(20),C,0.8,C),
})
walk = make_action(rig, "PG_Walk", C, keys)
idle = make_action(rig, "PG_Idle", 144, {
 ("head","rotation_euler",0): [(0,0),(20,0),(30,R(14)),(70,R(14)),(80,0),(144,0)],        # head down to sniff the ground
 ("snout","location",1): [(0,0)] + [(f, 0.03*((f//3)%2)) for f in range(30,70,3)] + [(72,0),(144,0)],   # snout wiggle while sniffing
 ("ear.L","rotation_euler",0): [(0,0),(30,R(10)),(70,R(10)),(80,0),(100,0),(103,R(-16)),(107,R(8)),(111,0),(144,0)],
 ("ear.R","rotation_euler",0): [(0,0),(30,R(10)),(70,R(10)),(80,0),(118,0),(121,R(-16)),(125,R(8)),(129,0),(144,0)],
 ("tail","rotation_euler",2): [(0,0),(8,R(22)),(12,R(-22)),(16,R(22)),(20,0),(88,0),(91,R(25)),(94,R(-25)),(97,R(25)),(100,0),(144,0)],
 ("root","location",2): [(0,0),(84,0),(86,-0.06),(90,0.32),(94,0),(96,-0.05),(100,0),(144,0)],                # happy hop
 ("body","rotation_euler",0): [(0,0),(84,0),(90,R(-4)),(96,R(2)),(100,0),(144,0)],
})
fcs = list(walk.fcurves) if hasattr(walk,"fcurves") and len(walk.fcurves) else [fc for l in walk.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
for fc in fcs:
    if "_up" in fc.data_path:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"
        fc.update()
col = pg.users_collection[0]
r2 = rig.copy(); r2.name = "PG_Rig_Walk"; col.objects.link(r2); r2.animation_data_clear()
c2 = pg.copy(); c2.name = "Pig_Walk"; col.objects.link(c2); c2.parent = r2
c2.matrix_parent_inverse = pg.matrix_parent_inverse.copy(); c2.modifiers["Armature"].object = r2
r2.location.x = rig.location.x + 5
loop(rig, idle, 3); loop(r2, walk, 15)
sc = bpy.context.scene
fc = [f for f in fcs if f.data_path == 'pose.bones["root"].location' and f.array_index == 2][0]
g0 = min((pg.matrix_world @ v.co).z for v in pg.data.vertices)
def low():
    lo = []
    for fr in range(C+1):
        sc.frame_set(fr); e = c2.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh()
        lo.append(min((e.matrix_world @ v.co).z for v in m.vertices) - g0); e.to_mesh_clear()
    return lo
for it in range(3):
    lo = low(); cur = [fc.evaluate(fr) for fr in range(C+1)]
    while len(fc.keyframe_points): fc.keyframe_points.remove(fc.keyframe_points[0])
    for fr in range(C+1): fc.keyframe_points.insert(fr, cur[fr] + lo[fr])
    fc.update()
GROUND_ERR = [round(x, 3) for x in low()]
sc.frame_set(0)
