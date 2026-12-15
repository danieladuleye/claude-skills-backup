# blender -b file --python parts_dump.py -- obj out.json : welded components of a pack mesh in its LOCAL frame (Y up, -Z fwd)
import bpy, bmesh, sys, json
a = sys.argv[sys.argv.index("--") + 1:]
o = bpy.data.objects[a[0]]
bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.003)
uv = bm.loops.layers.uv.active
img = None
for m in o.data.materials:
    for n in (m.node_tree.nodes if m and m.use_nodes else []):
        if n.type == "TEX_IMAGE" and n.image and "diff" in n.image.name: img = n.image
px = list(img.pixels) if img else None; W, H = (img.size if img else (0, 0))
def col(f):
    if not px: return None
    u = sum(l[uv].uv.x for l in f.loops) / len(f.loops); v = sum(l[uv].uv.y for l in f.loops) / len(f.loops)
    x = int((u % 1) * W) % W; y = int((v % 1) * H) % H; i = (y * W + x) * 4
    return "#%02x%02x%02x" % tuple(int(min(1, max(0, px[i + k])) ** (1 / 2.2) * 255) for k in range(3))
seen = set(); out = []
for f in bm.faces:
    if f in seen: continue
    st = [f]; comp = []; seen.add(f)
    while st:
        g = st.pop(); comp.append(g)
        for e in g.edges:
            for h in e.link_faces:
                if h not in seen: seen.add(h); st.append(h)
    vs = {v for g in comp for v in g.verts}
    mn = [round(min(v.co[i] for v in vs), 3) for i in range(3)]; mx = [round(max(v.co[i] for v in vs), 3) for i in range(3)]
    big = max(comp, key=lambda g: g.calc_area())
    out.append({"faces": len(comp), "verts": len(vs), "min": mn, "max": mx, "col": col(big),
                "pts": [[round(c, 3) for c in v.co] for v in vs] if len(vs) <= 40 else None})
out.sort(key=lambda p: (-p["max"][1]))
json.dump(out, open(a[1], "w"))
print("PARTS", len(out))
