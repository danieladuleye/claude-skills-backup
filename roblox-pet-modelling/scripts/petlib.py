# pet building kit - built up from the chicken, used for every pack animal after it
import bpy, bmesh, math, numpy as np
from mathutils import Vector

import os
SP = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.expanduser(r"~\.claude\skills\roblox-pet-modelling\scripts")

def hexcol(h):
    # attribute colours are linear; hex is sRGB. skipping this bleached every pet
    h = h.lstrip("#"); s = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in s) + (1.0,)

class Pet:
    """collects parts into one bmesh; each face remembers its colour"""
    def __init__(self):
        self.bm = bmesh.new(); self.cols = []

    def _tag(self, faces, col):
        for f in faces: self.cols.append((f, hexcol(col)))

    def hull(self, pts, col, mirror=False):
        sets = [pts] + ([[(-x, y, z) for x, y, z in pts]] if mirror else [])
        for s in sets:
            vs = [self.bm.verts.new(p) for p in s]
            r = bmesh.ops.convex_hull(self.bm, input=vs)
            # convex_hull leaves unused interior verts behind, drop them
            junk = list({v for v in r["geom_interior"] + r["geom_unused"] if isinstance(v, bmesh.types.BMVert)})
            if junk: bmesh.ops.delete(self.bm, geom=junk, context="VERTS")
            fs = [g for g in r["geom"] if isinstance(g, bmesh.types.BMFace)]
            self._tag(fs, col); self.last = fs

    def knife(self, part_faces, cuts, paint):
        """knife-cut one part with planes [(co, no), ...] then colour its faces by centre: paint(center)->hex.
        this is how the pack does mouths and two-tone heads: cut lines in the same mesh, not extra parts"""
        seed = part_faces[0].verts[0]
        for co, no in cuts:
            geom = self._island(seed)
            bmesh.ops.bisect_plane(self.bm, geom=geom, plane_co=co, plane_no=no, clear_inner=False, clear_outer=False)
        faces = [g for g in self._island(seed) if isinstance(g, bmesh.types.BMFace)]
        self.cols = [(f, c) for f, c in self.cols if f.is_valid and f not in set(faces)]
        for f in faces: self.cols.append((f, hexcol(paint(f.calc_center_median()))))

    def inset(self, faces, thickness, depth, inner_col, rim_col):
        """real inset panel (rim + recessed middle) - for wing panels, chest patches, anything that reads as a step in the model"""
        r = bmesh.ops.inset_region(self.bm, faces=faces, thickness=thickness, depth=depth, use_even_offset=True)
        self._tag(faces, inner_col); self._tag(r["faces"], rim_col)

    def _island(self, seed):
        seen = {seed}; st = [seed]
        while st:
            v = st.pop()
            for e in v.link_edges:
                o = e.other_vert(v)
                if o not in seen: seen.add(o); st.append(o)
        edges = {e for v in seen for e in v.link_edges}; faces = {f for v in seen for f in v.link_faces}
        return list(seen) + list(edges) + list(faces)

    def box(self, x, y, z, col, mirror=False):
        pts = [(a, b, c) for a in x for b in y for c in z]
        self.hull(pts, col, mirror)

    def prism_x(self, prof_yz, x0, x1, col, mirror=False):
        """concave-safe: profile in the YZ plane, extruded from x0 to x1"""
        for sgn in ([1, -1] if mirror else [1]):
            a, b = sgn * x0, sgn * x1
            vs = [self.bm.verts.new((a, y, z)) for y, z in prof_yz]
            f = self.bm.faces.new(vs)
            r = bmesh.ops.extrude_face_region(self.bm, geom=[f])
            nv = [g for g in r["geom"] if isinstance(g, bmesh.types.BMVert)]
            for v in nv: v.co.x = b
            faces = list({ff for v in vs + nv for ff in v.link_faces})
            bmesh.ops.recalc_face_normals(self.bm, faces=faces)
            self._tag(faces, col)

    def build(self, name, coll, matrix):
        old = bpy.data.objects.get(name)
        if old: bpy.data.objects.remove(old, do_unlink=True)
        me = bpy.data.meshes.new(name)
        cmap = {f: c for f, c in self.cols if f.is_valid}
        self.bm.faces.index_update(); self.bm.verts.index_update()
        order = [cmap.get(f, (1, 0, 1, 1)) for f in self.bm.faces]
        # height inside each part (0 bottom .. 1 top, up = local Y) - drives the painted per-part gradient
        hloc = [0.5] * len(self.bm.verts); seen = set()
        for v in self.bm.verts:
            if v in seen: continue
            isl = [v]; st = [v]; seen.add(v)
            while st:
                x = st.pop()
                for e in x.link_edges:
                    o = e.other_vert(x)
                    if o not in seen: seen.add(o); st.append(o); isl.append(o)
            lo = min(q.co.y for q in isl); hi = max(q.co.y for q in isl)
            for q in isl: hloc[q.index] = (q.co.y - lo) / (hi - lo) if hi - lo > 1e-5 else 0.5
        self.bm.to_mesh(me); self.bm.free()
        at = me.attributes.new("partcol", "FLOAT_COLOR", "FACE")
        for i, c in enumerate(order): at.data[i].color = c
        ha = me.attributes.new("hloc", "FLOAT", "POINT")
        for i, h in enumerate(hloc): ha.data[i].value = h
        ob = bpy.data.objects.new(name, me); coll.objects.link(ob); ob.matrix_world = matrix
        return ob

def rim_mask(ob, size, width):
    """per-pixel 0..1: how close a texel is to its face's border in UV space (1 = on the edge)"""
    me = ob.data; uv = me.uv_layers.active.data; mask = np.zeros((size, size))
    # only REAL edges get a rim: skip edges shared with a coplanar neighbour (triangle diagonals inside a flat face)
    owners = {}
    for p in me.polygons:
        vs = list(p.vertices)
        for i in range(len(vs)): owners.setdefault(frozenset((vs[i], vs[(i + 1) % len(vs)])), []).append(p.index)
    def soft(p, i):
        vs = list(p.vertices); k = frozenset((vs[i], vs[(i + 1) % len(vs)]))
        return any(q != p.index and me.polygons[q].normal.dot(p.normal) > 0.999 for q in owners.get(k, []))
    for p in me.polygons:
        pts = np.array([[uv[l].uv.x * size, uv[l].uv.y * size] for l in p.loop_indices])
        x0, y0 = np.floor(pts.min(0)).astype(int); x1, y1 = np.ceil(pts.max(0)).astype(int)
        x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, size - 1), min(y1, size - 1)
        if x1 < x0 or y1 < y0: continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        P = np.stack([gx, gy], -1); inside = np.ones(gx.shape, bool); dmin = np.full(gx.shape, 1e9)
        area = 0.0
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]; area += a[0] * b[1] - b[0] * a[1]
        sgn = 1 if area >= 0 else -1
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]; e = b - a; L = max(np.hypot(*e), 1e-6)
            cross = (e[0] * (P[..., 1] - a[1]) - e[1] * (P[..., 0] - a[0])) * sgn
            inside &= cross >= -1e-6
            if soft(p, i): continue
            t = np.clip(((P[..., 0] - a[0]) * e[0] + (P[..., 1] - a[1]) * e[1]) / (L * L), 0, 1)
            d = np.hypot(P[..., 0] - (a[0] + t * e[0]), P[..., 1] - (a[1] + t * e[1])); dmin = np.minimum(dmin, d)
        r = np.where(inside, np.clip(1 - dmin / width, 0, 1), 0)
        sub = mask[y0:y1 + 1, x0:x1 + 1]; np.maximum(sub, r, out=sub)
    return mask

def uv_and_paint(ob, img_name, size=256, sat=1.0, painted=True, rim=True):
    """smart UV, bake base + light in cycles, grade to the pack look"""
    sc = bpy.context.scene
    for o in bpy.context.selected_objects: o.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.04 if size >= 512 else 0.02)
    bpy.ops.object.mode_set(mode="OBJECT")
    saved = {o.name: o.hide_render for o in bpy.data.objects}
    for o in bpy.data.objects:
        if o.type == "MESH": o.hide_render = o is not ob
    def bake(kind, emit, attr="partcol"):
        m = bpy.data.materials.get("PL_Bake") or bpy.data.materials.new("PL_Bake"); m.use_nodes = True
        nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new("ShaderNodeOutputMaterial")
        at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = attr
        if emit:
            e = nt.nodes.new("ShaderNodeEmission"); nt.links.new(at.outputs["Color"], e.inputs[0]); nt.links.new(e.outputs[0], out.inputs[0])
        else:
            d = nt.nodes.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (1, 1, 1, 1); nt.links.new(d.outputs[0], out.inputs[0])
        im = bpy.data.images.new("_pl_" + kind + attr, size, size, float_buffer=True)
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = im; nt.nodes.active = t
        ob.data.materials.clear(); ob.data.materials.append(m)
        bpy.ops.object.bake(type=kind)
        a = np.array(im.pixels[:]).reshape(size, size, 4); bpy.data.images.remove(im); return a
    bg = sc.world.node_tree.nodes["Background"]; old = (tuple(bg.inputs[0].default_value), bg.inputs[1].default_value)
    bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = 0.8
    sd = bpy.data.lights.new("PL_Sun", "SUN"); sd.energy = 2.2; sd.angle = math.radians(25)
    sun = bpy.data.objects.new("PL_Sun", sd); sc.collection.objects.link(sun)
    # light from above and the pet's front, in world space
    sun.rotation_euler = (math.radians(35), 0, math.radians(200))
    eng = sc.render.engine; sc.render.engine = "CYCLES"; sc.cycles.samples = 96
    b = sc.render.bake; b.margin = max(4, size // 48); b.use_pass_direct = b.use_pass_indirect = True; b.use_pass_color = False
    base = bake("EMIT", True); light = bake("DIFFUSE", False)
    # float bakes come back LINEAR; the final image is sRGB. writing linear into it made everything rusty-dark
    to_srgb = lambda a: np.where(a <= 0.0031308, a * 12.92, 1.055 * np.power(np.clip(a, 0, None), 1 / 2.4) - 0.055)
    base[..., :3] = to_srgb(base[..., :3]); light[..., :3] = to_srgb(light[..., :3])
    hl = bake("EMIT", True, "hloc")[..., 0] if "hloc" in ob.data.attributes else np.full((size, size), 0.5)
    bpy.data.objects.remove(sun); bpy.data.lights.remove(sd)
    bg.inputs[0].default_value, bg.inputs[1].default_value = old; sc.render.engine = eng
    for n, h in saved.items():
        if n in bpy.data.objects: bpy.data.objects[n].hide_render = h
    def blur(a, k):
        P = np.pad(a, k, mode="edge")
        return sum(P[k+dy:k+dy+size, k+dx:k+dx+size] for dy in range(-k, k+1) for dx in range(-k, k+1)) / (2*k+1)**2
    Lb = blur(light[..., :3].mean(-1), 2)
    if painted == "flat":
        # traced animals: their sampled tones already carry the lighting - don't light them twice,
        # just a soft per-part gradient like their hand paint
        rgb = base[..., :3] * (0.93 + 0.12 * np.clip(hl, 0, 1))[..., None]
    elif painted:
        # painted look: deep occlusion + light-top/dark-bottom gradient on every part + warm lights / cool shadows + brush grain
        ao = np.clip((Lb - 0.15) / 0.85, 0, 1) ** 1.3
        # v2 after the camel went rusty: shallower occlusion, gentler cool shift - keep the pack's light, airy paint
        s = (0.70 + 0.30 * ao) * (0.84 + 0.24 * np.clip(hl, 0, 1))
        covered = base[..., 3] > 0.5 if base.shape[-1] == 4 else np.ones(s.shape, bool)
        s = s / max(1e-6, float(s[covered].mean()))        # chosen colour = the average, shading goes both ways
        rgb = base[..., :3] * s[..., None] * 1.03
        t = np.clip((s - 0.72) / 0.3, 0, 1)[..., None]
        rgb *= np.array([0.97, 0.99, 1.03]) * (1 - t) + np.array([1.03, 1.01, 0.97]) * t
        rng = np.random.default_rng(7); grain = blur(rng.normal(0, 1, (size, size)), 3)
        # grain reads as dirt on whites -> fade it out on bright, unsaturated colours
        mx = base[..., :3].max(-1); satv = (mx - base[..., :3].min(-1)) / np.maximum(mx, 1e-6)
        clean = np.clip((mx - 0.7) / 0.25, 0, 1) * np.clip(1 - satv / 0.25, 0, 1)
        rgb *= (1 + 0.035 * (1 - clean) * grain / max(1e-6, grain.std()))[..., None]
    else:
        shade = (0.70 + 0.30 * np.clip((Lb - 0.25) / 0.75, 0, 1) ** 1.8)[..., None]
        rgb = base[..., :3] * shade * 1.08
    if sat != 1.0:
        v = rgb.max(-1, keepdims=True); rgb = v - (v - rgb) * sat
    rgb = np.clip(rgb, 0, 1)
    if rim:
        # the pack's signature: a thin lighter rim painted along every face edge
        rm = rim_mask(ob, size, max(1.8, size * 0.013))
        warm = np.minimum(1, rgb * np.array([1.55, 1.42, 1.25]) + 0.05)      # their rims read warmer + brighter
        rgb = rgb * (1 - 0.45 * rm[..., None]) + warm * (0.45 * rm[..., None])
    img = bpy.data.images.get(img_name) or bpy.data.images.new(img_name, size, size)
    if tuple(img.size) != (size, size): img.scale(size, size)
    img.pixels[:] = np.concatenate([rgb, np.ones((size, size, 1))], -1).ravel()
    mat = bpy.data.materials.get(img_name + "_Mat") or bpy.data.materials.new(img_name + "_Mat"); mat.use_nodes = True
    nt = mat.node_tree; bs = nt.nodes.get("Principled BSDF")
    tn = nt.nodes.get("Atlas") or nt.nodes.new("ShaderNodeTexImage"); tn.name = "Atlas"; tn.image = img
    nt.links.new(tn.outputs[0], bs.inputs["Base Color"]); bs.inputs["Roughness"].default_value = 0.8
    ob.data.materials.clear(); ob.data.materials.append(mat)
    return img

def unify_flat_faces(ob, dot=0.999):
    """triangulated sources: average colour over each flat face (coplanar connected tris) so no half-light / half-dark triangles"""
    me = ob.data; at = me.attributes["partcol"]
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); seen = set()
    for f in bm.faces:
        if f.index in seen: continue
        grp = [f]; st = [f]; seen.add(f.index)
        while st:
            g = st.pop()
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen and h.normal.dot(f.normal) > dot:
                        seen.add(h.index); grp.append(h); st.append(h)
        if len(grp) > 1:
            area = sum(g.calc_area() for g in grp) or 1
            col = [sum(at.data[g.index].color[i] * g.calc_area() for g in grp) / area for i in range(3)]
            for g in grp: at.data[g.index].color = (*col, 1.0)
    bm.free()

def fix_stray_whites(ob, min_island=6, lum=0.78):   # 40 skipped the lion's small leg pieces (white outer sides)
    """a face sampled from a texture gap comes out white; on big pieces (not eyes) give it the piece's dominant colour"""
    me = ob.data; at = me.attributes["partcol"]
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); seen = set(); n = 0
    for f in bm.faces:
        if f.index in seen: continue
        isl = [f]; st = [f]; seen.add(f.index)
        while st:
            g = st.pop()
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen: seen.add(h.index); isl.append(h); st.append(h)
        if len({v for g in isl for v in g.verts}) < min_island: continue
        cols = [tuple(round(c, 3) for c in at.data[g.index].color[:3]) for g in isl]
        dom = max(set(cols), key=cols.count)
        for g, c in zip(isl, cols):
            if sum(c) / 3 > lum ** 2.2 and c != dom: at.data[g.index].color = (*dom, 1.0); n += 1
    bm.free(); return n

def quantize_palette(ob, k=6, iters=12):
    """snap per-face colours to k clean tones. sampled colours carry the source's baked light; leaving them raw = blotchy"""
    at = ob.data.attributes["partcol"]; n = len(at.data)
    lin = np.array([at.data[i].color[:3] for i in range(n)])
    srgb = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)
    uniq = np.unique(np.round(srgb, 3), axis=0); k = min(k, len(uniq))
    cent = uniq[np.linspace(0, len(uniq) - 1, k).astype(int)].copy()
    for _ in range(iters):
        lab = np.argmin(((srgb[:, None, :] - cent[None]) ** 2).sum(-1), 1)
        for j in range(k):
            if (lab == j).any(): cent[j] = srgb[lab == j].mean(0)
    lab = np.argmin(((srgb[:, None, :] - cent[None]) ** 2).sum(-1), 1)
    out = cent[lab]
    keep = (srgb.mean(1) > 0.75) | (srgb.mean(1) < 0.07)       # eyes / pupils / highlights keep their own colour
    out[keep] = srgb[keep]
    out_lin = np.where(out <= 0.04045, out / 12.92, ((out + 0.055) / 1.055) ** 2.4)
    for i in range(n): at.data[i].color = (*out_lin[i], 1.0)
    return ["#%02x%02x%02x" % tuple(int(c * 255) for c in cc) for cc in cent]

def make_action(rig, name, length, keys):
    """keys: {(bone, 'rotation_euler'|'location', axis): [(frame, value), ...]}; every bone gets rest keys so nothing leaks"""
    P = rig.pose.bones
    a = bpy.data.actions.get(name)
    if a: bpy.data.actions.remove(a)
    a = bpy.data.actions.new(name); a.use_fake_user = True
    rig.animation_data_create(); ad = rig.animation_data
    mutes = [t.mute for t in ad.nla_tracks]
    for t in ad.nla_tracks: t.mute = True
    ad.action = a
    for pb in P:
        pb.rotation_mode = "XYZ"; pb.rotation_euler = (0, 0, 0); pb.location = (0, 0, 0)
        for f in (0, length): pb.keyframe_insert("rotation_euler", frame=f); pb.keyframe_insert("location", frame=f)
    for (b, path, i), pts in keys.items():
        for f, v in pts: getattr(P[b], path)[i] = v; P[b].keyframe_insert(path, index=i, frame=f)
        getattr(P[b], path)[i] = 1.0 if path == "scale" else 0.0   # scale rests at 1, not 0
    ad.action = None
    for t, m in zip(ad.nla_tracks, mutes): t.mute = m
    a.frame_range = (0, length); return a

def wave(amp, period, phase, length, off=0.0, step=4):
    """smooth looping sine keys - period must divide length"""
    return [(f, off + amp * math.sin(2 * math.pi * f / period + phase)) for f in range(0, length + 1, step)]

def loop(obj, action, reps):
    obj.animation_data_create(); ad = obj.animation_data; ad.action = None
    for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
    st = ad.nla_tracks.new().strips.new(action.name, 0, action); st.repeat = reps
    return st

def measure(orig, mine, n=4000):
    """mean/max distance orig->mine surface (local frames assumed identical up to translation)"""
    from mathutils.bvhtree import BVHTree
    dg = bpy.context.evaluated_depsgraph_get()
    def tree(o):
        bm = bmesh.new(); bm.from_object(o, dg); return BVHTree.FromBMesh(bm), [v.co.copy() for v in bm.verts]
    to, vo = tree(orig); tm, vm = tree(mine)
    d1 = [tm.find_nearest(p)[3] for p in vo]; d2 = [to.find_nearest(p)[3] for p in vm]
    return {"orig_to_mine_mean": round(sum(d1)/len(d1), 4), "orig_to_mine_max": round(max(d1), 3), "mine_to_orig_max": round(max(d2), 3)}


def add_joint(ob, rig, parent_bone, child_bone, cut_y, blend=0.5):
    """split a one-piece limb at cut_y (local up axis) into an upper + lower bone. the cut ring gets shared weight so it bends
    like a joint instead of hinging two boxes. the parent bone is shortened to the joint. call on every mesh that uses this rig."""
    import bmesh
    from mathutils import Vector
    gp = ob.vertex_groups[parent_bone]
    gc = ob.vertex_groups.get(child_bone) or ob.vertex_groups.new(name=child_bone)
    bm = bmesh.new(); bm.from_mesh(ob.data); dl = bm.verts.layers.deform.verify()
    limb = [v for v in bm.verts if gp.index in v[dl] and v[dl][gp.index] > 0.5]
    faces = list({f for v in limb for f in v.link_faces}); edges = list({e for f in faces for e in f.edges})
    res = bmesh.ops.bisect_plane(bm, geom=faces + edges + limb, plane_co=(0, cut_y, 0), plane_no=(0, 1, 0))
    ring = [g for g in res["geom_cut"] if isinstance(g, bmesh.types.BMVert)]
    limb = [v for v in bm.verts if gp.index in v[dl] and v[dl][gp.index] > 0.4] + ring
    # narrow joint zone: two more cuts at +-zone so the blocks stay rigid and only a thin band bends
    # (one 0.5 ring on an end-verts-only block shears the whole block = "wobbly paper legs")
    zone = 0.07
    for py in (cut_y + zone, cut_y - zone):
        faces = list({f for v in limb for f in v.link_faces}); edges = list({e for f in faces for e in f.edges})
        bmesh.ops.bisect_plane(bm, geom=faces + edges + list(set(limb)), plane_co=(0, py, 0), plane_no=(0, 1, 0))
        limb = list({v for f in faces for v in f.verts} | {v for v in bm.verts if gp.index in v[dl]})
    for v in set(limb):
        y = v.co.y; a = 1.0 if y >= cut_y + zone - 1e-4 else (0.0 if y <= cut_y - zone + 1e-4 else 0.5 + 0.5 * (y - cut_y) / zone)
        if gp.index in v[dl]: del v[dl][gp.index]
        if gc.index in v[dl]: del v[dl][gc.index]
        if a > 0: v[dl][gp.index] = a
        if a < 1: v[dl][gc.index] = 1 - a
    xs = [v.co.x for v in ring] or [0]; zs = [v.co.z for v in ring] or [0]
    knee = Vector((sum(xs) / len(xs), cut_y, sum(zs) / len(zs)))
    low = min((v.co for v in limb), key=lambda c: c.y)
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    if child_bone not in rig.data.bones:
        for o in bpy.context.selected_objects: o.select_set(False)
        bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT")
        eb = rig.data.edit_bones; p = eb[parent_bone]
        knee.x = p.head.x                    # keep the whole leg chain in one front/back plane (a leaning thigh swings the paw SIDEWAYS)
        c = eb.new(child_bone); c.head = knee; c.tail = Vector((knee.x, low.y, knee.z)); c.roll = 0; p.roll = 0
        p.tail = knee; c.parent = p; c.use_connect = False
        bpy.ops.object.mode_set(mode="OBJECT")
    return knee


def add_leg_ik(rig, legs, pole_dist=2.0):
    """legs: {upper_bone: (shin_bone, 'front'|'hind')}. adds ik_<upper> target at the paw + pole_<upper>, IK chain 2 on the shin.
    targets have no parent, so the body/root can move while paws stay planted. front joints point forward, hind joints back."""
    from mathutils import Vector
    for o in bpy.context.selected_objects: o.select_set(False)
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT"); eb = rig.data.edit_bones
    for up, (sh, kind) in legs.items():
        s = eb[sh]; paw = s.tail.copy(); jt = s.head.copy()
        for n, h in (("ik_" + up, paw), ("pole_" + up, Vector((jt.x, jt.y, jt.z + (-pole_dist if kind == "front" else pole_dist))))):
            b = eb.get(n) or eb.new(n); b.head = h; b.tail = h + Vector((0, 0.25, 0)); b.roll = 0; b.parent = None; b.use_deform = False
    bpy.ops.object.mode_set(mode="OBJECT")
    for up, (sh, kind) in legs.items():
        pb = rig.pose.bones[sh]
        for c in list(pb.constraints): pb.constraints.remove(c)
        c = pb.constraints.new("IK"); c.target = rig; c.subtarget = "ik_" + up; c.pole_target = rig; c.pole_subtarget = "pole_" + up
        c.chain_count = 2; c.use_tail = True
    # pick the pole angle that bends each joint the right way (measured, not guessed)
    best = {}
    for up, (sh, kind) in legs.items():
        pb = rig.pose.bones[sh]; ik = rig.pose.bones["ik_" + up]; want = -1 if kind == "front" else 1
        rest = rig.data.bones[sh].head_local.z; score = {}
        for ang in (-90, 90, 0, 180):
            pb.constraints[0].pole_angle = math.radians(ang); ik.location = (0, 0.35, 0)   # lift the paw: joint must flex
            bpy.context.view_layer.update(); dz = pb.head.z - rest
            straight = abs((pb.tail - pb.head).normalized().x)                          # penalise sideways splay
            score[ang] = want * dz - straight
        ik.location = (0, 0, 0); best[up] = max(score, key=score.get); pb.constraints[0].pole_angle = math.radians(best[up])
    bpy.context.view_layer.update(); return best

def ik_walk(rig, name, N, legs, phases, stride, lift, stance=0.62, bob=0.03, extra=None, toe=22):
    """planted-foot walk: paw targets slide back linearly on the ground in stance (=the ground moving), arc forward in swing.
    legs/phases: {upper_bone: phase}. extra(K, R, L, f, t) adds body/head/tail keys. -Z is forward."""
    AX = {pb.name: {a: max(((i, 1 if pb.bone.matrix_local.to_3x3().col[i][k] > 0 else -1, abs(pb.bone.matrix_local.to_3x3().col[i][k])) for i in range(3)), key=lambda q: q[2])[:2] for a, k in (("X", 0), ("Y", 1), ("Z", 2))} for pb in rig.pose.bones}
    def R(K, b, A, pts):
        i, s = AX[b][A]; K.setdefault((b, "rotation_euler", i), []).extend((f, s * math.radians(v)) for f, v in pts)
    def L(K, b, A, pts):
        i, s = AX[b][A]; K.setdefault((b, "location", i), []).extend((f, s * v) for f, v in pts)
    K = {}
    for f in range(N + 1):
        t = f / N
        for up, ph in phases.items():
            u = (t - ph) % 1
            if u < stance: z = -stride / 2 + stride * (u / stance); y = 0.0
            else:
                w = (u - stance) / (1 - stance); z = stride / 2 - stride * (1 - math.cos(math.pi * w)) / 2
                y = lift * math.sin(math.pi * w) ** 0.8
            L(K, "ik_" + up, "Z", [(f, z)]); L(K, "ik_" + up, "Y", [(f, y)])
            roll = toe * math.sin(math.pi * (u - stance) / (1 - stance)) if u >= stance else 0.0
            R(K, "ik_" + up, "X", [(f, roll)])                      # paw curls in the swing, flat in stance
        L(K, "root", "Y", [(f, -bob * (0.5 + 0.5 * math.cos(4 * math.pi * t)))])     # dips as weight lands, twice per cycle
        if extra: extra(K, R, L, f, t)
    a = make_action(rig, name, N, K)
    for fc in fcurves_of(a):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    return a

def fcurves_of(a):
    if hasattr(a, "fcurves") and len(a.fcurves): return list(a.fcurves)
    out = []
    for l in a.layers:
        for st in l.strips:
            for cb in st.channelbags: out += list(cb.fcurves)
    return out


def add_level_paws(rig, meshes, legs):
    """paws stay level: the lowest separate piece of each shin becomes paw_<upper>, its own bone that copies the (unrotated) ik
    target's rotation. the shin now ends at the ankle and the ik target sits at the ankle. run after add_leg_ik."""
    import bmesh
    from mathutils import Vector
    ank = {}
    for ob in meshes:
        for up, (sh, kind) in legs.items():
            gs = ob.vertex_groups[sh]; gp = ob.vertex_groups.get("paw_" + up) or ob.vertex_groups.new(name="paw_" + up)
            bm = bmesh.new(); bm.from_mesh(ob.data); dl = bm.verts.layers.deform.verify(); seen = set(); comps = []
            for v in bm.verts:
                if v in seen or gs.index not in v[dl] or v[dl][gs.index] < 0.99: continue
                I = [v]; st = [v]; seen.add(v)
                while st:
                    g = st.pop()
                    for e in g.link_edges:
                        w = e.other_vert(g)
                        if w not in seen: seen.add(w); I.append(w); st.append(w)
                comps.append(I)
            # every separate piece touching the ground is paw (split toes are their own islands; taking only the
            # lowest one left the toes on the shin and they swung off the palm - platypus v3, 2026-12-15)
            low = min(min(x.co.y for x in I) for I in comps)
            paw = [v for I in comps if min(x.co.y for x in I) <= low + 0.03 for v in I]
            for v in paw: del v[dl][gs.index]; v[dl][gp.index] = 1.0
            top = max(v.co.y for v in paw); ank[up] = Vector((sum(v.co.x for v in paw) / len(paw), top, sum(v.co.z for v in paw) / len(paw)))
            ank[up + "_low"] = min(v.co.y for v in paw)
            bm.to_mesh(ob.data); bm.free(); ob.data.update()
    for o in bpy.context.selected_objects: o.select_set(False)
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT"); eb = rig.data.edit_bones
    for up, (sh, kind) in legs.items():
        s = eb[sh]; a = Vector((s.head.x, ank[up].y, s.head.z)); ank[up] = a   # ankle straight UNDER the knee, not at the paw centre (paws stick forward -> tilted shins, paws swing off + sink)
        s.tail = a
        ik = eb["ik_" + up]; ik.head = a; ik.tail = a + Vector((0, 0.25, 0))
        p = eb.get("paw_" + up) or eb.new("paw_" + up); p.head = a; p.tail = a + Vector((0, 0.25, 0)); p.roll = 0          # same rest orientation as the ik target, so copying its rotation is exact
        p.parent = s; p.use_connect = False
    bpy.ops.object.mode_set(mode="OBJECT")
    for up in legs:
        pb = rig.pose.bones["paw_" + up]
        for c in list(pb.constraints): pb.constraints.remove(c)
        c = pb.constraints.new("COPY_ROTATION"); c.target = rig; c.subtarget = "ik_" + up
        c.target_space = "WORLD"; c.owner_space = "WORLD"



def fk_walk(rig, name, N, legs, phases, amp=15, fold=(45, 35), toe=15, stance=0.62, extra=None, lift=0.0):
    """THE method that looked right on the lion/camel/ostrich: each leg swings STIFF from the hip, straight while planted,
    the lower joint folds only in the air. no IK (IK flexes knees under the body bob = wobble). paws stay level (paw bone
    copies the static ik_ target). body height is computed smoothly from the most upright planted leg - no per-frame
    ground-lock jitter. legs: {upper: (shin, 'front'|'hind', hip_to_ankle_length)}."""
    for up, (sh, kind, Ln) in legs.items():
        pb = rig.pose.bones[sh]
        for c in pb.constraints:
            if c.type == "IK": c.mute = True
    AX = {pb.name: {a: max(((i, 1 if pb.bone.matrix_local.to_3x3().col[i][k] > 0 else -1, abs(pb.bone.matrix_local.to_3x3().col[i][k])) for i in range(3)), key=lambda q: q[2])[:2] for a, k in (("X", 0), ("Y", 1), ("Z", 2))} for pb in rig.pose.bones}
    def R(K, b, A, pts):
        i, s = AX[b][A]; K.setdefault((b, "rotation_euler", i), []).extend((f, s * math.radians(v)) for f, v in pts)
    def L(K, b, A, pts):
        i, s = AX[b][A]; K.setdefault((b, "location", i), []).extend((f, s * v) for f, v in pts)
    K = {}
    for f in range(N + 1):
        t = f / N; planted = []
        for up, (sh, kind, Ln) in legs.items():
            u = (t - phases[up]) % 1
            if u < stance:
                th = amp * (1 - 2 * u / stance); fo = 0.0; roll = 0.0; planted.append((th, Ln))
            else:
                w = (u - stance) / (1 - stance); th = -amp * math.cos(math.pi * w); fo = math.sin(math.pi * w); roll = toe * fo
            R(K, up, "X", [(f, th)])                                         # +X swings the paw forward
            R(K, sh, "X", [(f, -(fold[0] if kind == "front" else fold[1]) * fo)])
            R(K, "ik_" + up, "X", [(f, roll)])                              # paw curl in the air, flat when planted
            L(K, up, "Y", [(f, lift * fo)])                                 # short legs: the fold alone barely clears the ground = "ice skating"
        # body sits on the most upright planted leg
        drop = min(Ln * (1 - math.cos(math.radians(th))) for th, Ln in planted) if planted else 0.0
        L(K, "root", "Y", [(f, -drop)])
        if extra: extra(K, R, L, f, t)
    a = make_action(rig, name, N, K)
    for fc in fcurves_of(a):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    return a

def build_quadruped(src, mesh_name, rig_name, bones, owner, cuts, legs=None):
    """one call = the whole proven rig: bones from a dict {name: (head, tail, parent)}, rigid per-island weights via
    owner(min, max) -> bone, then per-leg tight joints (cuts = {'fleg': y, 'bleg': y}), planar leg chains, level paws.
    legs default = fleg/bleg L/R with fshin/bshin. returns rig."""
    import bmesh
    legs = legs or {"fleg_L": ("fshin_L", "front"), "fleg_R": ("fshin_R", "front"), "bleg_L": ("bshin_L", "hind"), "bleg_R": ("bshin_R", "hind")}
    coll = src.users_collection[0]
    me = bpy.data.objects.get(mesh_name)
    if me is None: me = src.copy(); me.data = src.data.copy(); me.name = mesh_name; coll.objects.link(me)
    o = bpy.data.objects.get(rig_name)
    if o: bpy.data.objects.remove(o, do_unlink=True)
    arm = bpy.data.armatures.new(rig_name); rig = bpy.data.objects.new(rig_name, arm); coll.objects.link(rig); rig.matrix_world = me.matrix_world.copy()
    for x in bpy.context.selected_objects: x.select_set(False)
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT")
    for n, (h, t, p) in bones.items(): b = arm.edit_bones.new(n); b.head = h; b.tail = t; b.roll = 0
    for n, (h, t, p) in bones.items():
        if p: arm.edit_bones[n].parent = arm.edit_bones[p]
    bpy.ops.object.mode_set(mode="OBJECT")
    for vg in list(me.vertex_groups): me.vertex_groups.remove(vg)
    for m in list(me.modifiers): me.modifiers.remove(m)
    G = {n: me.vertex_groups.new(name=n) for n in bones}
    bm = bmesh.new(); bm.from_mesh(me.data); seen = set(); tally = {}
    for v in bm.verts:
        if v in seen: continue
        I = [v]; st = [v]; seen.add(v)
        while st:
            g = st.pop()
            for e in g.link_edges:
                w = e.other_vert(g)
                if w not in seen: seen.add(w); I.append(w); st.append(w)
        mn = [min(x.co[i] for x in I) for i in range(3)]; mx = [max(x.co[i] for x in I) for i in range(3)]
        b = owner(mn, mx); tally[b] = tally.get(b, 0) + 1; G[b].add([x.index for x in I], 1.0, "REPLACE")
    bm.free(); md = me.modifiers.new("Armature", "ARMATURE"); md.object = rig; me.matrix_world = rig.matrix_world.copy()
    for up, (sh, kind) in legs.items(): add_joint(me, rig, up, sh, cuts["fleg" if kind == "front" else "bleg"])
    add_leg_ik(rig, legs); add_level_paws(rig, [me], legs)
    rig["tally"] = str(tally); return rig

def leg_lengths(rig, phases):
    b = rig.data.bones
    return {up: (up.replace("leg", "shin"), "front" if up[0] == "f" else "hind", (b[up].head_local - b[up.replace("leg", "shin")].tail_local).length) for up in phases}