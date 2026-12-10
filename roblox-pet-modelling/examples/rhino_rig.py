# rhino rig + anims. run after rhino_build.py. knees on every leg, flickable ears, jaw.
# signature behaviour: heavy 4-beat walk (LH, LF, RH, RF) with a low head that bobs twice per cycle;
# idle = slow side-to-side head sway, ear flicks, a snort (head jerks up then drops).
import bpy, bmesh, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
R = math.radians; G = -2.3; KNEE = -1.5
for n in ("RH_Rig", "RH_Rig_Walk", "Rhino_Walk"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
rh = bpy.data.objects["Rhino"]; me = rh.data
ad = bpy.data.armatures.new("RH_Rig"); rig = bpy.data.objects.new("RH_Rig", ad); rh.users_collection[0].objects.link(rig)
rig.matrix_world = rh.matrix_world.copy(); rig.show_in_front = True
for o in bpy.context.selected_objects: o.select_set(False)
bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode="EDIT")
eb = ad.edit_bones
def B(n, h, t, par=None):
    b = eb.new(n); b.head = h; b.tail = t; b.roll = 0
    if par: b.parent = eb[par]
B("root", (0,G+0.1,0), (0,G+0.1,0.8)); B("body", (0,-0.2,0), (0,0.9,0), "root")
B("neck", (0,0.1,-1.55), (0,0.2,-2.1), "body"); B("head", (0,0.1,-2.15), (0,0.1,-3.2), "neck")
B("jaw", (0,-1.15,-3.55), (0,-1.15,-4.15), "head"); B("tail", (0,0.25,1.97), (0,-0.5,2.22), "body")
B("ear.L", (-0.62,0.98,-2.15), (-0.95,1.6,-1.96), "head"); B("ear.R", (0.62,0.98,-2.15), (0.95,1.6,-1.96), "head")
LEGS = {"FL": (-0.65,-0.975), "FR": (0.65,-0.975), "BL": (-0.65,1.225), "BR": (0.65,1.225)}
for n, (x, z) in LEGS.items():
    B(n+"_up", (x,-0.75,z), (x,KNEE,z), "body"); B(n+"_lo", (x,KNEE,z), (x,G,z), n+"_up")
bpy.ops.object.mode_set(mode="OBJECT")

for g in list(rh.vertex_groups): rh.vertex_groups.remove(g)
names = ["body","neck","head","jaw","tail","ear.L","ear.R"] + [n+s for n in LEGS for s in ("_up","_lo")]
Gr = {n: rh.vertex_groups.new(name=n) for n in names}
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
    if c.z > 1.85: n = "tail"
    elif c.y < -0.75 and abs(c.x) > 0.2 and c.z > -1.7:
        leg = ("F" if c.z < 0 else "B") + ("L" if c.x < 0 else "R")
        for q in s:
            t = min(1, max(0, (KNEE + 0.05 - q.co.y) / 0.1))
            if t < 0.999: Gr[leg+"_up"].add([q.index], 1 - t, "REPLACE")
            if t > 0.001: Gr[leg+"_lo"].add([q.index], t, "REPLACE")
        continue
    elif c.y > 0.9 and -2.35 < c.z < -1.8 and abs(c.x) > 0.4: n = "ear.L" if c.x < 0 else "ear.R"
    elif c.z < -3.45 and c.y < -1.0: n = "jaw"
    elif c.z < -2.1: n = "head"
    elif c.z < -1.4: n = "neck"
    else: n = "body"
    Gr[n].add([q.index for q in s], 1.0, "REPLACE")
bm.free()
rh.parent = rig; rh.matrix_parent_inverse = rig.matrix_world.inverted()
for m in list(rh.modifiers): rh.modifiers.remove(m)
rh.modifiers.new("Armature", "ARMATURE").object = rig

# --- walk: 40 frames, 4-beat lateral sequence. stance 24f = straight leg sweeping back at constant speed,
# swing 16f = lower leg folds (short, heavy step), straightens before contact
C, ST = 40, 24; S = R(15)
def up_at(t):
    return -S + 2*S*t/ST if t < ST else S - 2*S*(t-ST)/(C-ST)
def lo_at(t):
    if t < ST: return 0.0
    u = (t - ST) / (C - ST)
    return R(48) * math.sin(math.pi * u / 0.85) if u < 0.85 else 0.0
keys = {}
for n, ph in (("BL",0),("FL",10),("BR",20),("FR",30)):
    keys[(n+"_up","rotation_euler",0)] = [(f, up_at((f+ph) % C)) for f in range(0, C+1, 2)]
    keys[(n+"_lo","rotation_euler",0)] = [(f, lo_at((f+ph) % C)) for f in range(0, C+1, 2)]
keys.update({
 ("body","rotation_euler",2): wave(R(3),C,0,C),           # weight rolls onto each side
 ("body","rotation_euler",1): wave(R(2.5),C,0.5,C),       # hips/shoulders twist a touch
 ("neck","rotation_euler",0): wave(R(4),C//2,-0.7,C),     # heavy head bobs twice per cycle, a beat late
 ("head","rotation_euler",0): wave(R(-2.5),C//2,-0.3,C),
 ("head","rotation_euler",2): wave(R(3),C,1.0,C),
 ("ear.L","rotation_euler",2): wave(R(6),C//2,0.4,C),
 ("ear.R","rotation_euler",2): wave(R(-6),C//2,0.9,C),
 ("tail","rotation_euler",2): wave(R(14),C,1.4,C),
})
walk = make_action(rig, "RH_Walk", C, keys)
idle = make_action(rig, "RH_Idle", 160, {
 ("neck","rotation_euler",1): wave(R(9),160,0,160),                       # slow look side to side
 ("head","rotation_euler",2): wave(R(3),80,0.6,160),
 ("neck","rotation_euler",0): [(0,0),(70,0),(74,R(-9)),(78,R(5)),(84,R(3)),(96,0),(160,0)],   # snort: up, drop
 ("jaw","location",0): [(0,0),(72,0),(75,0.05),(80,0),(160,0)],
 ("ear.L","rotation_euler",2): [(0,0),(30,0),(32,R(-22)),(35,R(10)),(38,0),(118,0),(120,R(-18)),(123,0),(160,0)],
 ("ear.R","rotation_euler",2): [(0,0),(52,0),(54,R(22)),(57,R(-10)),(60,0),(136,0),(138,R(16)),(141,0),(160,0)],
 ("root","location",2): wave(-0.02,80,0,160),
 ("tail","rotation_euler",2): [(0,0),(20,0),(23,R(20)),(27,R(-16)),(31,R(8)),(35,0),(108,0),(111,R(-18)),(115,R(12)),(119,0),(160,0)],
})
fcs = list(walk.fcurves) if hasattr(walk,"fcurves") and len(walk.fcurves) else [fc for l in walk.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
for fc in fcs:
    if "_up" in fc.data_path:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"
        fc.update()

col = rh.users_collection[0]
r2 = rig.copy(); r2.name = "RH_Rig_Walk"; col.objects.link(r2); r2.animation_data_clear()
c2 = rh.copy(); c2.name = "Rhino_Walk"; col.objects.link(c2); c2.parent = r2
c2.matrix_parent_inverse = rh.matrix_parent_inverse.copy(); c2.modifiers["Armature"].object = r2
r2.location.x = rig.location.x + 5
loop(rig, idle, 3); loop(r2, walk, 15)
sc = bpy.context.scene
fc = [f for f in fcs if f.data_path == 'pose.bones["root"].location' and f.array_index == 2][0]
g0 = min((rh.matrix_world @ v.co).z for v in rh.data.vertices)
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
