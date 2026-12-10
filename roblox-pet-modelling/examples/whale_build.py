import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
orig = bpy.data.objects["Animalwhale1"]
coll = bpy.data.collections.get("Whale_Trace") or bpy.data.collections.new("Whale_Trace")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)

def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]
def chain(p, levels, col):
    # bent parts: one convex hull per pair of neighbouring cross-sections
    for a, b in zip(levels, levels[1:]): p.hull(sym(a + b), col)

HEAD = "#4f5a6c"; TOP = "#31415a"; BODY = "#3a4a62"; BACK = "#314156"; DORS = "#36475d"
TAIL = "#344358"; FLUKE = "#33445a"; FLIP = "#2f3c56"; MOUTH = "#8a2a2a"
p = Pet()
# head = two jaws with a real wedge gap between them (open 0.18 at the nose, closed at z -4.56)
# plus the rear head block. one hull for all of it bulged over the eyes, the nose is narrower than the hull
RED = "#8a2a2a"
p.hull(sym([(0.66,-1.19,-6.05),(0.66,-0.53,-6.05),(0.91,-0.97,-4.56),(0.91,-0.06,-4.56)]), "#314055")   # upper jaw
for f in p.last:
    if f.normal.y < -0.8: p._tag([f], RED)                                                            # roof of the mouth
p.hull(sym([(0.66,-1.85,-6.05),(0.66,-1.37,-6.05),(0.91,-1.88,-4.56),(0.91,-0.97,-4.56)]), "#576070")   # lower jaw
for f in p.last:
    if f.normal.y > 0.8: p._tag([f], RED)                                                             # floor of the mouth
p.hull(sym([(1.02,-1.98,-4.51),(1.02,0.06,-4.51),(1.3,-2.01,-2.84),(1.3,0.59,-2.84),(0.91,-1.88,-4.56),(0.91,-0.06,-4.56)]), "#3a4658")  # rear head
# jaw colour carries back along the rear block: one knife line at the jaw height, two tones
p.knife(p.last, [((0,-0.97,0),(0,1,0))], lambda c: "#576070" if c.y < -0.97 else "#314055")
p.hull(sym([(0.74,-0.1,-4.73),(0.74,0.15,-4.73),(0.84,0.6,-2.44),(0.84,0.85,-2.44)]), TOP)
p.hull(sym([(1.54,0.68,-3.28),(1.54,-2.07,-2.98),(1.54,1.1,-1.23),(1.54,-1.93,-0.56),(1.54,0.6,1),(1.54,-1.56,1.32)]), BODY)
p.hull(sym([(1.21,1.07,-2.81),(1.21,-1.09,-2.57),(1.21,1.4,-1.2),(1.21,-0.98,-0.67),(1.21,1.01,0.56),(1.21,-0.69,0.82)]), BACK)
chain(p, [[(0.47,0.78,-2.57),(0.48,0.7,0.63)], [(0.37,1.75,-1.79),(0.39,1.55,-0.48)], [(0.29,2.55,-1.39),(0.3,2.47,-0.65)],
          [(0.24,3.01,-0.95),(0.26,2.76,-0.59)], [(0.2,3.36,-0.38)]], DORS)
chain(p, [[(1.41,-1.45,0.55),(1.41,0.6,0.84)], [(1.28,-1.49,1.57),(1.2,-1.48,1.58),(1.2,0.22,2.04),(1.28,0.32,2.06)],
          [(0.89,-1.65,2.62),(0.82,-1.65,2.64),(0.82,-0.64,3.27),(0.89,-0.55,3.3)], [(0.45,-2.03,3.71),(0.45,-1.69,4.07)], [(0.29,-2.27,4.38)]], TAIL)
lobe = [(0,-1.8,3.6),(0,-1.53,3.78),(0,-2.39,4.46),(0,-2.12,4.65),(1.57,-2.41,4.48),(1.57,-2.14,4.67),(0.49,-3.1,5.48),(0.49,-2.82,5.67),(2.75,-3.36,5.86),(2.75,-3.08,6.05)]
p.hull(lobe, FLUKE, mirror=True)
# flipper has an elbow, so two convex halves
fa = [(1.15,-1.01,-2.84),(1.26,-0.72,-2.84),(2.46,-1.49,-2.55),(2.57,-1.21,-2.55),(1.31,-1.07,-1.97),(1.42,-0.78,-1.97),(1.88,-1.28,-1.27),(1.99,-0.99,-1.27)]
fb = [(2.46,-1.49,-2.55),(2.57,-1.21,-2.55),(3.61,-1.92,-1.62),(3.71,-1.63,-1.62),(3.79,-1.99,-0.67),(3.9,-1.7,-0.67),(2.73,-1.59,-0.77),(2.84,-1.31,-0.77),(1.88,-1.28,-1.27),(1.99,-0.99,-1.27)]
p.hull(fa, FLIP, mirror=True); p.hull(fb, FLIP, mirror=True)
p.hull([(0.66,-0.97,-5.5),(0.67,-0.66,-5.47),(0.77,-0.97,-5.52),(0.78,-0.66,-5.49),(0.72,-0.9,-4.94),(0.74,-0.45,-4.82),(0.88,-0.9,-4.97),(0.9,-0.45,-4.85)], "#e8ecf0", mirror=True)
p.hull([(0.76,-0.85,-5.35),(0.81,-0.85,-5.36),(0.76,-0.71,-5.34),(0.81,-0.71,-5.35),(0.8,-0.83,-5.08),(0.87,-0.83,-5.1),(0.81,-0.63,-5.03),(0.88,-0.63,-5.04)], "#151b28", mirror=True)

M = orig.matrix_world.copy(); M.translation.x += 9
wh = p.build("WH_Traced", coll, M)
img = uv_and_paint(wh, "WH_Painted")

def rig_whale(wh, rig):
    """re-skin a rebuilt mesh onto WH_Rig: rigid flippers, blended tail joints so the tail bends without cracking"""
    import bmesh
    me = wh.data; wh.matrix_world = rig.matrix_world.copy()
    for g in list(wh.vertex_groups): wh.vertex_groups.remove(g)
    G = {n: wh.vertex_groups.new(name=n) for n in ("body","tail1","tail2","flip.L","flip.R")}
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); seen = set(); fl = {}
    for v in bm.verts:
        if v.index in seen: continue
        st = [v]; s = []; seen.add(v.index)
        while st:
            x = st.pop(); s.append(x)
            for e in x.link_edges:
                y = e.other_vert(x)
                if y.index not in seen: seen.add(y.index); st.append(y)
        if min(abs(q.co.x) for q in s) > 1.1 and max(abs(q.co.x) for q in s) > 2.0:
            for q in s: fl[q.index] = "flip.L" if q.co.x < 0 else "flip.R"
    bm.free()
    ramp = lambda z, a, b: min(1, max(0, (z - a) / (b - a)))
    for v in me.vertices:
        if v.index in fl: G[fl[v.index]].add([v.index], 1.0, "REPLACE"); continue
        t1 = ramp(v.co.z, 0.3, 1.2); t2 = ramp(v.co.z, 2.5, 3.3)
        for n, w in (("body", 1-t1), ("tail1", t1*(1-t2)), ("tail2", t1*t2)):
            if w > 0.001: G[n].add([v.index], w, "REPLACE")
    wh.parent = rig; wh.matrix_parent_inverse = rig.matrix_world.inverted()
    wh.modifiers.new("Armature", "ARMATURE").object = rig
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\whale_trace\WH_Painted.png"; img.file_format = "PNG"; img.save()
