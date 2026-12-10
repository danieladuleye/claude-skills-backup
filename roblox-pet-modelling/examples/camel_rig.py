# camel rig + anims. run after camel_build.py. legs have knees now (upper/lower bones, blended knee ring)
import bpy, bmesh, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
R = math.radians; G = -2.7; KNEE = -1.95
for n in ("CM_Rig", "CM_Rig_Walk", "Camel_Walk"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
cm = bpy.data.objects["Camel"]; me = cm.data
ad = bpy.data.armatures.new("CM_Rig"); rig = bpy.data.objects.new("CM_Rig", ad); cm.users_collection[0].objects.link(rig)
rig.matrix_world = cm.matrix_world.copy(); rig.show_in_front = True
for o in bpy.context.selected_objects: o.select_set(False)
bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode="EDIT")
eb = ad.edit_bones
def B(n, h, t, par=None):
    b = eb.new(n); b.head = h; b.tail = t; b.roll = 0
    if par: b.parent = eb[par]
B("root", (0,G+0.1,0), (0,G+0.1,0.8)); B("body", (0,-0.5,0), (0,0.8,0), "root")
B("neck", (0,-0.6,-1.85), (0,1.4,-2.5), "body"); B("head", (0,1.6,-2.6), (0,2.6,-2.8), "neck")
B("jaw", (0,1.47,-3.38), (0,1.47,-4.0), "head"); B("tail", (0,0.1,1.66), (0,-0.6,2.0), "body")
LEGS = {"FL": (-0.42,-1.37), "FR": (0.42,-1.37), "BL": (-0.42,1.12), "BR": (0.42,1.12)}
for n, (x, z) in LEGS.items():
    B(n+"_up", (x,-1.2,z), (x,KNEE,z), "body"); B(n+"_lo", (x,KNEE,z), (x,G,z), n+"_up")
bpy.ops.object.mode_set(mode="OBJECT")

for g in list(cm.vertex_groups): cm.vertex_groups.remove(g)
names = ["body","neck","head","jaw","tail"] + [n+s for n in LEGS for s in ("_up","_lo")]
Gr = {n: cm.vertex_groups.new(name=n) for n in names}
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
    if c.y < -1.2 and abs(c.x) > 0.1:
        leg = ("F" if c.z < 0 else "B") + ("L" if c.x < 0 else "R")
        for q in s:
            t = min(1, max(0, (KNEE + 0.05 - q.co.y) / 0.1))      # 0 above knee .. 1 below, ring = 0.5
            if t < 0.999: Gr[leg+"_up"].add([q.index], 1 - t, "REPLACE")
            if t > 0.001: Gr[leg+"_lo"].add([q.index], t, "REPLACE")
        continue
    if c.z < -3.3 and c.y < 1.6: n = "jaw"
    elif c.y > 1.55 and c.z < -2.0: n = "head"
    elif c.z < -1.4 and c.y > -1.2: n = "neck"
    elif c.z > 1.6: n = "tail"
    else: n = "body"
    Gr[n].add([q.index for q in s], 1.0, "REPLACE")
bm.free()
cm.parent = rig; cm.matrix_parent_inverse = rig.matrix_world.inverted()
for m in list(cm.modifiers): cm.modifiers.remove(m)
cm.modifiers.new("Armature", "ARMATURE").object = rig

# --- walk: camel PACE (same-side legs together). stance = upper leg sweeps back at constant speed, leg straight.
# swing = lower leg folds back hard (the camel high-step), upper swings forward, leg straightens just before contact
S = R(18)
def up_at(t):   # stance 0-16: constant-speed sweep back; swing 16-32: forward
    return -S + 2*S*t/16 if t < 16 else S - 2*S*(t-16)/16
def lo_at(t):   # fold only during the swing, peaks early (foot lifts high), straight before contact
    if t < 16: return 0.0
    u = (t - 16) / 16
    return R(62) * math.sin(math.pi * u / 0.88) if u < 0.88 else 0.0
keys = {}
for n, ph in (("FL",0),("BL",0),("FR",16),("BR",16)):
    keys[(n+"_up","rotation_euler",0)] = [(f, up_at((f+ph) % 32)) for f in range(0, 33, 2)]
    keys[(n+"_lo","rotation_euler",0)] = [(f, lo_at((f+ph) % 32)) for f in range(0, 33, 2)]
keys.update({
 ("body","rotation_euler",2): wave(R(4),32,0,32),
 ("neck","rotation_euler",0): wave(R(5),16,-0.9,32),     # neck pumps a beat after the footfall (overlap)
 ("head","rotation_euler",0): wave(R(-4),16,-0.4,32),    # head counters so the eyes stay level
 ("tail","rotation_euler",2): wave(R(10),32,1.2,32),
})
walk = make_action(rig, "CM_Walk", 32, keys)
idle = make_action(rig, "CM_Idle", 144, {
 ("jaw","location",0): wave(0.035,24,0,144),
 ("neck","rotation_euler",1): wave(R(8),144,0,144),
 ("head","rotation_euler",2): wave(R(4),72,0.8,144),
 ("neck","rotation_euler",0): [(0,0),(64,0),(76,R(-7)),(92,R(-7)),(104,0),(144,0)],
 ("root","location",2): wave(-0.015,72,0,144),
 ("tail","rotation_euler",2): [(0,0),(40,0),(43,R(18)),(47,R(-16)),(51,R(10)),(55,0),(100,0),(103,R(-18)),(107,R(14)),(111,0),(144,0)],
})
fcs = list(walk.fcurves) if hasattr(walk,"fcurves") and len(walk.fcurves) else [fc for l in walk.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
# linear interpolation on the upper legs so planted feet move back at a constant speed (no easing slide)
for fc in fcs:
    if "_up" in fc.data_path:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"
        fc.update()

col = cm.users_collection[0]
r2 = rig.copy(); r2.name = "CM_Rig_Walk"; col.objects.link(r2); r2.animation_data_clear()
c2 = cm.copy(); c2.name = "Camel_Walk"; col.objects.link(c2); c2.parent = r2
c2.matrix_parent_inverse = cm.matrix_parent_inverse.copy(); c2.modifiers["Armature"].object = r2
r2.location.x = rig.location.x + 5
loop(rig, idle, 3); loop(r2, walk, 15)
# ground-lock: one foot exactly on the floor every frame
sc = bpy.context.scene
fc = [f for f in fcs if f.data_path == 'pose.bones["root"].location' and f.array_index == 2][0]
g0 = min((cm.matrix_world @ v.co).z for v in cm.data.vertices)
def low():
    lo = []
    for fr in range(33):
        sc.frame_set(fr); e = c2.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh()
        lo.append(min((e.matrix_world @ v.co).z for v in m.vertices) - g0); e.to_mesh_clear()
    return lo
for it in range(3):
    lo = low(); cur = [fc.evaluate(fr) for fr in range(33)]
    while len(fc.keyframe_points): fc.keyframe_points.remove(fc.keyframe_points[0])
    for fr in range(33): fc.keyframe_points.insert(fr, cur[fr] + lo[fr])
    fc.update()
GROUND_ERR = [round(x, 3) for x in low()]
sc.frame_set(0)
