# auto-trace: read a pack model's welded components, rebuild each with my own primitives (hulls / chains / split hulls),
# colour from the median of its texture. per-model overrides handle bent or notched parts.
import bpy, bmesh, numpy as np
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())

def components(orig):
    me = orig.data
    tex = [n.image for s in orig.material_slots for n in s.material.node_tree.nodes if n.type == "TEX_IMAGE" and n.image and "diff" in n.image.name][0]
    px = np.array(tex.pixels[:]).reshape(tex.size[1], tex.size[0], 4)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.003); bm.verts.ensure_lookup_table()
    uvl = bm.loops.layers.uv.active; seen = set(); out = []
    for v in bm.verts:
        if v.index in seen: continue
        st = [v]; s = []; seen.add(v.index)
        while st:
            x = st.pop(); s.append(x)
            for e in x.link_edges:
                y = e.other_vert(x)
                if y.index not in seen: seen.add(y.index); st.append(y)
        fs = {f for p in s for f in p.link_faces}; cols = []
        for f in fs:
            uvs = [l[uvl].uv for l in f.loops]; cu = sum(u.x for u in uvs) / len(uvs); cv = sum(u.y for u in uvs) / len(uvs)
            cols.append(px[min(px.shape[0]-1, int(cv*px.shape[0])), min(px.shape[1]-1, int(cu*px.shape[1])), :3])
        m = np.median(np.array(cols), 0)
        pts = sorted({(round(p.co.x, 4), round(p.co.y, 4), round(p.co.z, 4)) for p in s})
        # thin plates (membranes, fins, ears): keep the real outline = boundary loop of the big flat cap faces
        ext = [max(q[i] for q in pts) - min(q[i] for q in pts) for i in range(3)]
        thin = min(range(3), key=lambda i: ext[i])
        loop = None
        if ext[thin] < 0.2 and sorted(ext)[1] > 0.6:
            cap = [f for f in fs if f.normal[thin] < -0.9]
            from collections import Counter
            cnt = Counter(e for f in cap for e in f.edges)
            bnd = [e for e, k in cnt.items() if k == 1]
            adj = {}
            for e in bnd:
                a, b = e.verts; adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
            if adj and all(len(v_) == 2 for v_ in adj.values()):
                start = next(iter(adj)); lp = [start]; prev = None; cur = start
                while True:
                    nxt = [n for n in adj[cur] if n is not prev][0]
                    if nxt is start: break
                    prev, cur = cur, nxt; lp.append(cur)
                if len(lp) == len(adj): loop = [tuple(v_.co) for v_ in lp]
        polys = [[tuple(v_.co) for v_ in f.verts] for f in fs]
        pcols = []   # per-face colour: their texture paints several tones inside one piece (nostrils, muzzle, brows)
        for f in fs:
            uvs = [l[uvl].uv for l in f.loops]; cu = sum(u.x for u in uvs) / len(uvs); cv = sum(u.y for u in uvs) / len(uvs)
            cc = px[int((cv % 1.0)*px.shape[0]) % px.shape[0], int((cu % 1.0)*px.shape[1]) % px.shape[1], :3]
            pcols.append("#%02x%02x%02x" % tuple(int(x*255) for x in cc))
        out.append({"pts": pts, "polys": polys, "pcols": pcols, "col": "#%02x%02x%02x" % tuple(int(c*255) for c in m), "thin": thin, "loop": loop,
                    "t0": min(q[thin] for q in pts), "t1": max(q[thin] for q in pts)})
    bm.free(); return out

def autotrace(orig, name, coll_name, offset_x, overrides=None):
    """overrides(comp, p) -> True if it built the component itself"""
    coll = bpy.data.collections.get(coll_name) or bpy.data.collections.new(coll_name)
    if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
    p = Pet(); comps = components(orig)
    # pack eyes = a small plate with a smaller pupil nested inside it and further forward (-Z). force white / black.
    boxes = [c for c in comps if len(c["pts"]) == 8 and min(q[0] for q in c["pts"]) > 0.01]
    def bb(c): return [(min(q[i] for q in c["pts"]), max(q[i] for q in c["pts"])) for i in range(3)]
    for a in boxes:
        A = bb(a)
        for b in boxes:
            if a is b: continue
            Bb = bb(b)
            inside = all(Bb[i][0] >= A[i][0] - 1e-3 and Bb[i][1] <= A[i][1] + 1e-3 for i in (0, 1))
            if inside and Bb[2][0] < A[2][0] - 1e-3 and (A[0][1] - A[0][0]) < 0.9:
                a["col"] = "#f1f1f3"; a["percol"] = False; b["col"] = "#121216"; b["percol"] = False
    for c in comps:
        xs = [q[0] for q in c["pts"]]
        if max(xs) < -0.01: continue                       # mirrored copy of a one-sided part - built via mirror
        if overrides and overrides(c, p): continue
        one = min(xs) > 0.01
        if c.get("loop"):                                   # outline plate: extrude the real (concave-safe) outline
            for sg in ([1, -1] if one else [1]):
                vs = []
                for co in c["loop"]:
                    q = list(co); q[c["thin"]] = c["t0"]; q[0] *= sg; vs.append(p.bm.verts.new(q))
                if sg == -1: vs.reverse()
                f = p.bm.faces.new(vs)
                r = bmesh.ops.extrude_face_region(p.bm, geom=[f])
                nv = [g for g in r["geom"] if isinstance(g, bmesh.types.BMVert)]
                for v in nv: v.co[c["thin"]] = c["t1"]
                faces = list({ff for v in vs + nv for ff in v.link_faces})
                bmesh.ops.recalc_face_normals(p.bm, faces=faces); p._tag(faces, c["col"])
            continue
        if not convex_ok(c):
            # non-convex piece a hull would fill in (finger frames etc): rebuild it from its own polygons
            for sg in ([1, -1] if one else [1]):
                vmap = {}
                fl = []
                for poly, pc in zip(c["polys"], c.get("pcols") or [c["col"]]*len(c["polys"])):
                    vs = []
                    for co in poly:
                        k = (round(sg*co[0], 4), round(co[1], 4), round(co[2], 4))
                        if k not in vmap: vmap[k] = p.bm.verts.new(k)
                        vs.append(vmap[k])
                    if sg == -1: vs.reverse()
                    try:
                        f = p.bm.faces.new(vs); p._tag([f], pc if c.get("percol", True) else c["col"])
                    except ValueError: pass
            continue
        p.hull(c["pts"], c["col"], mirror=one)
    M = orig.matrix_world.copy(); M.translation.x += offset_x
    ob = p.build(name, coll, M)
    return ob, comps

def transfer_colours(mine, orig, push=0.02):
    """give every face of my rebuild the colour of the nearest face on the original (sampled from their texture).
    both meshes are in the same pack frame. hand-picked palettes drift; this matches them exactly."""
    from mathutils.bvhtree import BVHTree
    ome = orig.data
    tex = [n.image for s in orig.material_slots for n in s.material.node_tree.nodes if n.type == "TEX_IMAGE" and n.image and "diff" in n.image.name][0]
    px = np.array(tex.pixels[:]).reshape(tex.size[1], tex.size[0], 4); uv = ome.uv_layers.active.data
    ocol = []
    for p in ome.polygons:
        cu = sum(uv[l].uv.x for l in p.loop_indices) / p.loop_total; cv = sum(uv[l].uv.y for l in p.loop_indices) / p.loop_total
        c = px[int((cv % 1.0)*px.shape[0]) % px.shape[0], int((cu % 1.0)*px.shape[1]) % px.shape[1], :3]
        ocol.append([x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c])     # store linear
    # v2: match PIECE to PIECE first (each of my islands was traced from one original island), then face to face inside it.
    # v1 matched faces globally and eyes grabbed the head colour behind them.
    def islands(me):
        bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); seen = set(); out = []
        for f in bm.faces:
            if f.index in seen: continue
            isl = [f.index]; st = [f]; seen.add(f.index)
            while st:
                g = st.pop()
                for v in g.verts:
                    for h in v.link_faces:
                        if h.index not in seen: seen.add(h.index); isl.append(h.index); st.append(h)
            out.append(isl)
        bm.free(); return out
    from mathutils import Vector
    oisl = islands(ome); trees = []
    for isl in oisl:
        vids = sorted({v for fi in isl for v in ome.polygons[fi].vertices}); vm = {v: i for i, v in enumerate(vids)}
        trees.append((BVHTree.FromPolygons([ome.vertices[v].co[:] for v in vids], [[vm[v] for v in ome.polygons[fi].vertices] for fi in isl]), isl,
                      [ome.vertices[v].co.copy() for v in vids]))
    me = mine.data; at = me.attributes["partcol"]
    for isl in islands(me):
        vs = sorted({v for fi in isl for v in me.polygons[fi].vertices}); vm = {v: i for i, v in enumerate(vs)}
        pts = [me.vertices[v].co for v in vs]
        mytree = BVHTree.FromPolygons([p[:] for p in pts], [[vm[v] for v in me.polygons[fi].vertices] for fi in isl])
        # two-way distance: an eye plate is close to the head's surface, but the head is NOT close to the eye plate
        def score(t):
            a = sum((t[0].find_nearest(p)[3] or 9) for p in pts) / len(pts)
            b = sum((mytree.find_nearest(q)[3] or 9) for q in t[2]) / len(t[2])
            return a + b
        best = min(trees, key=score)
        tree, oi = best[0], best[1]
        for fi in isl:
            p = me.polygons[fi]; hit = tree.find_nearest(p.center + p.normal * push)
            if hit[2] is not None: at.data[fi].color = (*ocol[oi[hit[2]]], 1.0)

def convex_ok(c, tol=0.025):   # 0.06 let jagged feather tips / ear tufts get smoothed into hulls (owl)
    """is a convex hull a faithful stand-in? sample the hull's face centres against the original piece's surface"""
    from mathutils.bvhtree import BVHTree
    vs = sorted({co for poly in c["polys"] for co in poly}); idx = {co: i for i, co in enumerate(vs)}
    tree = BVHTree.FromPolygons([tuple(v) for v in vs], [[idx[co] for co in poly] for poly in c["polys"]])
    b = bmesh.new(); hv = [b.verts.new(q) for q in c["pts"]]
    if len(hv) < 4: b.free(); return True
    try:
        r = bmesh.ops.convex_hull(b, input=hv)
    except Exception:
        b.free(); return True
    fs = [g for g in r["geom"] if isinstance(g, bmesh.types.BMFace)]
    worst = max((tree.find_nearest(f.calc_center_median())[3] or 0) for f in fs) if fs else 0
    b.free(); return worst < tol


def project_texture(mine, orig, img_name, S=512, rim=True):
    """copy the original's painted texture (spots, tips, hooves) onto my UVs: per texel -> 3D point -> nearest point on the
    original -> its UV -> its pixel. STUDY TRACES ONLY - shipped pets get our own texture (see SKILL.md own-design rule)."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    from mathutils.geometry import barycentric_transform
    tex = [n.image for s in orig.material_slots for n in s.material.node_tree.nodes if n.type == "TEX_IMAGE" and n.image and "diff" in n.image.name][0]
    TP = np.array(tex.pixels[:]).reshape(tex.size[1], tex.size[0], 4)
    om = orig.data; om.calc_loop_triangles(); ouv = om.uv_layers.active.data
    ot = [(t.vertices[:], t.loops[:]) for t in om.loop_triangles]
    # piece-to-piece: each of my islands only samples the original island it was traced from (layered eye plates,
    # ears behind heads etc. otherwise steal each other's pixels)
    def isl_of(mesh_tris_vs):
        par = {}
        def find(a):
            while par.setdefault(a, a) != a: a = par[a]
            return a
        for vs in mesh_tris_vs:
            for b in vs[1:]: par[find(b)] = find(vs[0])
        return find
    # pack meshes are unwelded (every face owns its verts): group by POSITION, not index
    key = [tuple(round(c, 3) for c in v.co) for v in om.vertices]
    ofind = isl_of([[key[v] for v in t[0]] for t in ot]); groups = {}
    for i, t in enumerate(ot): groups.setdefault(ofind(key[t[0][0]]), []).append(i)
    otrees = []
    for k, idx in groups.items():
        vids = sorted({v for i in idx for v in ot[i][0]}); vm = {v: j for j, v in enumerate(vids)}
        otrees.append((BVHTree.FromPolygons([om.vertices[v].co[:] for v in vids], [[vm[v] for v in ot[i][0]] for i in idx]), idx, [om.vertices[v].co.copy() for v in vids]))
    me = mine.data; me.calc_loop_triangles(); uv = me.uv_layers.active.data
    mfind = isl_of([t.vertices[:] for t in me.loop_triangles]); mgroups = {}
    for t in me.loop_triangles: mgroups.setdefault(mfind(t.vertices[0]), []).append(t)
    pick = {}
    for k, tris in mgroups.items():
        vids = sorted({v for t in tris for v in t.vertices}); vm = {v: j for j, v in enumerate(vids)}; pts = [me.vertices[v].co for v in vids]
        mt = BVHTree.FromPolygons([p[:] for p in pts], [[vm[v] for v in t.vertices] for t in tris])
        def score(T):
            a = sum((T[0].find_nearest(p)[3] or 9) for p in pts) / len(pts)
            b = sum((mt.find_nearest(q)[3] or 9) for q in T[2]) / len(T[2]); return a + b
        best = min(otrees, key=score)
        for t in tris: pick[t.index] = best
    out = np.zeros((S, S, 3)); have = np.zeros((S, S), bool)
    for t in me.loop_triangles:
        U = [Vector((uv[l].uv.x * S, uv[l].uv.y * S, 0)) for l in t.loops]; P = [me.vertices[v].co for v in t.vertices]
        d = (U[1] - U[0]).cross(U[2] - U[0]).z
        if abs(d) < 1e-9: continue
        n = me.polygons[t.polygon_index].normal
        for y in range(int(max(0, min(u.y for u in U))), int(min(S - 1, max(u.y for u in U)) + 1) + 1):
            for x in range(int(max(0, min(u.x for u in U))), int(min(S - 1, max(u.x for u in U)) + 1) + 1):
                q = Vector((x + 0.5, y + 0.5, 0))
                a = (U[1] - q).cross(U[2] - q).z / d; b = (U[2] - q).cross(U[0] - q).z / d
                if min(a, b, 1 - a - b) < -0.02: continue
                p = barycentric_transform(q, U[0], U[1], U[2], P[0], P[1], P[2])
                T = pick[t.index]; hit = T[0].find_nearest(p + n * 0.01)
                if hit[2] is None: continue
                vi, li = ot[T[1][hit[2]]]; o = [om.vertices[v].co for v in vi]; ou = [Vector((ouv[l].uv.x, ouv[l].uv.y, 0)) for l in li]
                w = barycentric_transform(hit[0], o[0], o[1], o[2], ou[0], ou[1], ou[2])
                out[y, x] = TP[int((w.y % 1.0) * TP.shape[0]) % TP.shape[0], int((w.x % 1.0) * TP.shape[1]) % TP.shape[1], :3]   # pack UVs WRAP past 0..1; have[y, x] = True
    for _ in range(6):                                     # grow into the gutters
        m = ~have
        if not m.any(): break
        acc = np.zeros_like(out); cnt = np.zeros((S, S))
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            acc += np.roll(np.roll(out, dy, 0), dx, 1) * np.roll(np.roll(have, dy, 0), dx, 1)[..., None]; cnt += np.roll(np.roll(have, dy, 0), dx, 1)
        f = m & (cnt > 0); out[f] = acc[f] / cnt[f][:, None]; have |= f
    rgb = out
    if rim:
        rm = rim_mask(mine, S, max(1.8, S * 0.013)); warm = np.minimum(1, rgb * np.array([1.55, 1.42, 1.25]) + 0.05)
        rgb = rgb * (1 - 0.45 * rm[..., None]) + warm * (0.45 * rm[..., None])
    img = bpy.data.images[img_name]
    if tuple(img.size) != (S, S): img.scale(S, S)
    img.pixels[:] = np.dstack([rgb, np.ones((S, S))]).ravel(); return img
