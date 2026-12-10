# hedgehog - custom (not in the pack). built on the guinea pig's construction: rounded body hull, overlapping head
# block, framed eyes on the head front, a separate muzzle, short legs on lighter feet. hedgehog signature on top:
# a quill mantle with a hood over the forehead, swept-back two-tone spikes, a pointed snout with a black nose.
import bpy, math
from mathutils import Vector
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py", encoding="utf-8").read())
ref = bpy.data.objects["Animalguineapig1"]
coll = bpy.data.collections.get("Hedgehog_Design") or bpy.data.collections.new("Hedgehog_Design")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

QUILL = "#5e3f2b"; QTIP = "#f1dfbb"; MANTLE = "#4e3424"; FACE = "#f1d3a1"; BELLY = "#e3c49a"
NOSE = "#161212"; WHITE = "#f4f4f4"; PUPIL = "#16120f"; EARIN = "#e7a3a3"; LEG = "#5b3f2d"; FOOT = "#d2a28c"
G = -1.6
p = Pet()
# body: low, round, pale underneath (only the belly shows below the mantle)
p.hull(sym([(0.85,-1.1,-0.9),(0.85,-1.1,1.3),(0.7,-1.32,-0.7),(0.7,-1.32,1.1),(0.88,0.0,-1.0),(0.88,0.0,1.4),(0.6,0.45,-0.8),(0.6,0.45,1.2)]), BELLY)
# quill mantle: a bigger rounded shell over the back, sides and rump
p.hull(sym([(1.0,-0.8,-1.0),(1.0,-0.8,1.55),(1.02,-0.3,1.78),(0.96,0.25,-1.15),(0.96,0.25,1.6),(0.72,0.82,-0.98),(0.72,0.82,1.3),(0.36,1.04,-0.6),(0.36,1.04,0.95)]), MANTLE)
# head: cream face block + tapered snout + black nose tip
p.hull(sym([(0.72,-0.55,-0.9),(0.72,0.55,-0.9),(0.72,-0.55,-1.75),(0.68,0.5,-1.75)]), FACE)
p.hull(sym([(0.34,-0.47,-1.74),(0.32,0.12,-1.74),(0.14,-0.34,-2.42),(0.12,-0.06,-2.42)]), FACE)
p.box((-0.12,0.12), (-0.34,-0.04), (-2.5,-2.38), NOSE)
# hood: the mantle laps forward over the forehead, a little peak in the middle
p.hull(sym([(0.66,0.42,-0.95),(0.62,0.78,-0.92),(0.5,0.5,-1.42),(0.44,0.72,-1.3),(0.0,0.66,-1.5),(0.0,0.86,-1.32)]), MANTLE)
# eyes on the face front (pack style: white frame, big pupil)
p.box((0.13,0.6), (-0.07,0.42), (-1.79,-1.74), WHITE, mirror=True)
p.box((0.21,0.53), (-0.01,0.37), (-1.82,-1.79), PUPIL, mirror=True)
# small round ears peeking out in front of the hood, pink inside
p.hull([(0.6,0.3,-1.3),(0.6,0.62,-1.3),(0.6,0.3,-1.08),(0.6,0.62,-1.08),(0.98,0.42,-1.26),(0.98,0.68,-1.26),(1.02,0.5,-1.12),(1.0,0.62,-1.12)], FACE, mirror=True)   # v2: sticks out sideways past the hood
for f in p.last:
    if f.normal.z < -0.6: p._tag([f], EARIN)
# quills: swept-back spikes over the mantle, cream tips
def quill(base, out, size=0.15, length=0.62):
    # v2: sits ON the shell (v1 was buried = nubs), two pieces so the cream tip actually shows
    d = (out * 0.55 + Vector((0, 0.2, 0.8))).normalized()
    t1 = out.cross(Vector((0, 0, 1)))
    if t1.length < 1e-3: t1 = Vector((1, 0, 0))
    t1.normalize(); t2 = d.cross(t1).normalized()
    b = base - out * 0.08; m = base + d * length * 0.58
    sq = lambda c, s: [c + t1 * s * sx + t2 * s * sy for sx in (-1, 1) for sy in (-1, 1)]
    p.hull([tuple(q) for q in sq(b, size) + sq(m, size * 0.5)], QUILL)
    p.hull([tuple(q) for q in sq(m, size * 0.5) + [base + d * length]], QTIP)
C = Vector((0, -0.15, 0.3)); RAD = Vector((0.98, 1.12, 1.42))
rows = [-0.95, -0.62, -0.3, 0.02, 0.34, 0.66, 0.98, 1.3, 1.58]
for ri, zr in enumerate(rows):
    off = 0.5 if ri % 2 else 0.0
    for k in range(-3, 4):
        a = math.radians((k + off) * 24)
        if abs(a) > math.radians(78): continue
        zz = (zr - C.z) / RAD.z
        if abs(zz) >= 0.97: continue
        r = math.sqrt(1 - zz * zz)
        pos = Vector((C.x + RAD.x * r * math.sin(a), C.y + RAD.y * r * math.cos(a), zr))
        if pos.y < -0.55: continue
        n = Vector(((pos.x - C.x) / RAD.x ** 2, (pos.y - C.y) / RAD.y ** 2, (pos.z - C.z) / RAD.z ** 2)).normalized()
        quill(pos, n)
# legs: short dark blocks on pale feet
for z0, z1 in ((-0.78, -0.42), (0.82, 1.18)):
    p.box((0.38, 0.72), (G + 0.15, -0.95), (z0, z1), LEG, mirror=True)
    p.box((0.36, 0.74), (G, G + 0.16), (z0 - 0.14, z1), FOOT, mirror=True)
# tail nub
p.hull(sym([(0.1,-0.4,1.75),(0.1,-0.2,1.75),(0.07,-0.36,1.98),(0.07,-0.24,1.98)]), MANTLE)

M = ref.matrix_world.copy()
hh = p.build("Hedgehog", coll, M)
img = uv_and_paint(hh, "Hedgehog_Painted", size=512)
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\hedgehog_design\Hedgehog_Painted.png"; img.file_format = "PNG"; img.save()
