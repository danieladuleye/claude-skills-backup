# axolotl - custom (not in the pack). built on the frog's construction (wide flat head block, framed eyes on the
# front, lighter belly) + the goldfish's fins (thin lighter plates). axolotl signature: 3 feathery gill stalks per side
# fanning from the back corners of the head, wide smile, long finned tail, stubby legs with little fingers.
import bpy, math
from mathutils import Vector
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py", encoding="utf-8").read())
ref = bpy.data.objects["Animalfrog1"]
coll = bpy.data.collections.get("Axolotl_Design") or bpy.data.collections.new("Axolotl_Design")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

PINK = "#f4a3b6"; BELLY = "#fbd3dc"; GILL = "#d94a78"; FRILL = "#f27fa2"; FIN = "#f590ad"; FRECKLE = "#e5869f"
MOUTH = "#7d3346"; WHITE = "#f4f4f4"; PUPIL = "#1a1214"; TOE = "#fbd6de"
p = Pet()
# head: wide, flat, slightly bevelled at the front
p.hull(sym([(0.86,-0.36,-0.55),(0.86,0.44,-0.55),(0.86,-0.36,-1.42),(0.8,0.4,-1.42),(0.74,-0.3,-1.6),(0.68,0.26,-1.6)]), PINK)
for f in p.last:
    if f.normal.y < -0.7: p._tag([f], BELLY)
# body + belly
p.hull(sym([(0.62,-0.4,-0.62),(0.62,0.3,-0.62),(0.6,-0.4,0.9),(0.58,0.28,0.9),(0.5,-0.32,1.05),(0.5,0.22,1.05)]), PINK)
for f in p.last:
    if f.normal.y < -0.7: p._tag([f], BELLY)
# tail: long taper (fins added as thin plates)
p.hull(sym([(0.48,-0.3,0.95),(0.46,0.2,0.95),(0.1,-0.12,2.35),(0.08,0.04,2.35)]), PINK)
# fin: one continuous plate from mid-back over the tail tip and back along the underside
p.prism_x([(0.28,0.25),(0.4,0.7),(0.42,1.2),(0.36,1.7),(0.24,2.15),(0.05,2.55),(-0.18,2.4),(-0.36,1.95),(-0.42,1.45),(-0.36,1.05),(-0.2,1.3),(-0.12,1.9),(0.02,2.3),(0.12,1.9),(0.2,1.3),(0.24,0.7),(0.2,0.3)], -0.06, 0.06, FIN)
# mouth: a long smile with upturned corners
p.box((-0.46,0.46), (-0.15,-0.1), (-1.63,-1.58), MOUTH)
p.box((0.46,0.56), (-0.11,-0.03), (-1.62,-1.57), MOUTH, mirror=True)
# eyes: small framed, set wide
p.box((0.34,0.72), (-0.01,0.37), (-1.635,-1.59), WHITE, mirror=True)
p.box((0.41,0.65), (0.05,0.31), (-1.66,-1.63), PUPIL, mirror=True)
# freckles on the back and head top
for x, z in ((0.25,-1.1),(-0.35,-0.85),(0.1,-0.2),(-0.3,0.35),(0.3,0.6)):
    p.box((x-0.07,x+0.07), (0.42 if z < -0.55 else 0.28, 0.46 if z < -0.55 else 0.32), (z-0.07,z+0.07), FRECKLE)
# gills: 3 stalks per side fanning out from the back corner of the head, frills on each
def gill(base, d, length, sg):
    d = Vector(d).normalized(); tip = Vector(base) + d * length
    t = d.cross(Vector((0, 0, 1)));  t = t.normalized() if t.length > 1e-3 else Vector((0, 1, 0))
    s = d.cross(t).normalized()
    sq = lambda c, r: [tuple(c + t * r * a + s * r * b) for a in (-1, 1) for b in (-1, 1)]
    p.hull(sq(Vector(base), 0.075) + sq(tip, 0.04), GILL)
    for k in (0.3, 0.55, 0.8):                                    # frills: little flat fans along the back edge
        c = Vector(base) + d * length * k
        back = (s * 0.0 + Vector((0, 0, 1))).normalized()
        p.hull([tuple(c + d * 0.07 + t * 0.02), tuple(c - d * 0.07 + t * 0.02), tuple(c + d * 0.07 - t * 0.02), tuple(c - d * 0.07 - t * 0.02),
                tuple(c + back * 0.22 + t * 0.015), tuple(c + back * 0.22 - t * 0.015)], FRILL)
for sg in (1, -1):
    for dy, dz, ln in ((0.75, 0.35, 0.62), (0.15, 0.45, 0.6), (-0.4, 0.4, 0.55)):
        gill((sg * 0.82, 0.08 + 0.12 * (dy > 0) - 0.1 * (dy < -0.1), -0.68), (sg * 0.55, dy, dz), ln, sg)
# stubby legs with little fingers, splayed outwards (they paddle)
for z in (-0.38, 0.62):
    p.hull(sym([(0.56,-0.32,z-0.12),(0.56,-0.12,z-0.12),(0.56,-0.32,z+0.12),(0.56,-0.12,z+0.12),
                (0.92,-0.5,z-0.1),(0.92,-0.36,z-0.1),(0.92,-0.5,z+0.1),(0.92,-0.36,z+0.1)]), PINK)
    for dz in (-0.09, 0.0, 0.09):
        p.box((0.92, 1.04), (-0.5, -0.43), (z + dz - 0.03, z + dz + 0.03), TOE, mirror=True)

M = ref.matrix_world.copy()
ax = p.build("Axolotl", coll, M)
img = uv_and_paint(ax, "Axolotl_Painted", size=512, painted="flat")   # painted mode greyed the pinks
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\axolotl_design\Axolotl_Painted.png"; img.file_format = "PNG"; img.save()
