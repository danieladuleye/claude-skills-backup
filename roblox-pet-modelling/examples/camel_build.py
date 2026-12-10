# camel v3 - designed from the pack's style, using what the llama actually does:
# big tall eyes (thin white frame, huge pupil, no brows), zig-zag hair tufts in a second tone,
# stacked offset neck blocks, split two-toe feet, flared tapered ears, protruding snout with a mouth shape
import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
ref = bpy.data.objects["Animalllama1"]
coll = bpy.data.collections.get("Camel_Design") or bpy.data.collections.new("Camel_Design")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

BODY = "#d39a52"; BELLY = "#ecc78c"; FUR = "#a8692f"; SNOUT = "#e9c38a"; TOE = "#e2b47a"
MOUTH = "#5a2a1c"; DARK = "#3b2414"; WHITE = "#f4f4f4"; PUPIL = "#16120f"; EARIN = "#8f5a2a"
G = -2.7
p = Pet()
# body + lighter belly via knife
# v4: deeper body with a chest that bulges forward low (shorter, chunkier legs below it)
p.prism_x([(-1.45,-1.45),(-1.45,1.35),(-1.1,1.7),(0.1,1.7),(0.4,1.4),(0.4,-1.5),(0.05,-1.95),(-0.7,-2.15),(-1.2,-1.85)], -0.88, 0.88, BODY)
p.last = list(p.bm.faces)
p.knife(p.last, [((0,-1.0,0),(0,1,0))], lambda c: BELLY if c.y < -1.0 else BODY)
# hump + shaggy fur cap with a jagged hem (llama fleece trick)
p.hull(sym([(0.72,0.35,-0.95),(0.72,0.35,0.85),(0.62,0.95,-0.75),(0.62,0.95,0.62),(0.48,1.3,-0.42),(0.48,1.3,0.25)]), BODY)
p.prism_x([(1.4,-0.5),(1.4,0.3),(1.05,0.72),(0.78,0.58),(0.9,0.38),(0.66,0.22),(0.8,0.0),(0.6,-0.2),(0.8,-0.4),(0.66,-0.62),(0.95,-0.82),(1.1,-0.78)], -0.66, 0.66, FUR)
# neck: three stacked, offset blocks stepping up and forward
# v4 neck: thick at the base, comes out low from the chest, curves up and forward
# v5: one smooth curve (stacked blocks suit a llama's straight fleecy neck, not a camel's)
# each level = a slanted cross-section (back-of-neck point, throat point) with its half-width
# v6: the 4-step curve read thin and spindly - two THICK segments, sections ~1.2-1.4 deep, throat bulging forward
nk = [(0.66,(0.5,-1.4),(-1.1,-2.2)), (0.64,(1.0,-1.85),(-0.05,-2.95)), (0.6,(2.1,-2.2),(1.25,-3.1))]
for (w0,b0,f0),(w1,b1,f1) in zip(nk, nk[1:]):
    p.hull(sym([(w0,b0[0],b0[1]),(w0,f0[0],f0[1]),(w1,b1[0],b1[1]),(w1,f1[0],f1[1])]), BODY)
# shaggy throat mane, jagged front edge
# (v4 throat mane read as a striped ladder from the front) -> one shaggy chest beard with a jagged hem
p.prism_x([(0.2,-2.25),(0.15,-2.4),(-0.25,-2.42),(-0.55,-2.5),(-0.45,-2.3),(-0.75,-2.34),(-0.62,-2.12),(-0.85,-2.05),(-0.6,-1.9),(-0.2,-1.95)], -0.5, 0.5, FUR)
# head
p.box((-0.64,0.64), (1.35,2.6), (-3.4,-2.25), BODY)
# head tuft: spiky fringe like the llama's
p.prism_x([(2.55,-3.2),(2.55,-2.35),(2.95,-2.38),(2.82,-2.55),(3.12,-2.66),(2.9,-2.82),(3.05,-3.02),(2.82,-3.08),(2.9,-3.25)], -0.5, 0.5, FUR)
# snout: protruding block, real jaw gap, split upper lip, nostrils
p.hull(sym([(0.5,1.66,-4.1),(0.5,2.12,-4.1),(0.5,1.57,-3.38),(0.5,2.2,-3.38)]), SNOUT)
for f in p.last:
    if f.normal.y < -0.8: p._tag([f], MOUTH)
p.hull(sym([(0.45,1.38,-4.0),(0.45,1.53,-4.0),(0.45,1.38,-3.38),(0.45,1.56,-3.38)]), SNOUT)
for f in p.last:
    if f.normal.y > 0.8: p._tag([f], MOUTH)
p.box((-0.035,0.035), (1.64,1.86), (-4.13,-4.08), MOUTH)                  # split lip
p.box((0.14,0.32), (1.9,2.0), (-4.13,-4.08), DARK, mirror=True)           # nostrils
# eyes: tall, thin white frame, huge pupil, no brows
p.box((0.62,0.665), (1.72,2.5), (-3.32,-2.72), WHITE, mirror=True)
p.box((0.645,0.69), (1.79,2.43), (-3.26,-2.78), PUPIL, mirror=True)
# ears: tapered, flared outward, darker inside face
p.hull([(0.34,2.55,-2.62),(0.52,2.55,-2.62),(0.34,2.55,-2.4),(0.52,2.55,-2.4),(0.6,3.0,-2.56),(0.72,3.0,-2.56),(0.6,3.0,-2.46),(0.72,3.0,-2.46)], BODY, mirror=True)
# legs: plain blocks ending in split two-toe feet
for z0, z1 in ((-1.55,-1.2), (0.95,1.3)):
    # v4: chunkier legs (0.44 wide, 0.44 deep)
    for sg in (1, -1):
        # knee: a knife ring across the leg so the rig can bend it smoothly (blended weights on the ring)
        p.box((sg*0.2, sg*0.64), (G+0.2,-1.2), (z0-0.05,z1+0.04), BODY)
        p.knife(p.last, [((0,-1.95,0),(0,1,0))], lambda c: BODY)
    p.box((0.19,0.41), (G,G+0.24), (z0-0.2,z1), TOE, mirror=True)
    p.box((0.43,0.65), (G,G+0.24), (z0-0.2,z1), TOE, mirror=True)
# tail with a dark tuft
p.hull(sym([(0.1,-0.05,1.66),(0.1,0.2,1.66),(0.08,-0.65,2.0),(0.08,-0.48,2.0)]), BODY)
p.prism_x([(-0.6,1.92),(-0.6,2.12),(-0.85,2.16),(-0.95,2.06),(-1.08,2.1),(-1.02,1.96),(-0.9,1.9)], -0.13, 0.13, DARK)

M = ref.matrix_world.copy(); M.translation.x = 92; M.translation.y = 0
cm = p.build("Camel", coll, M)
img = uv_and_paint(cm, "Camel_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\camel_design\Camel_Painted.png"; img.file_format = "PNG"; img.save()
