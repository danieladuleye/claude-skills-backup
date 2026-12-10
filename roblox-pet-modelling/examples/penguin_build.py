# penguin v6 - details copied from the PACK CHICKEN's actual pieces (measured from its mesh), not invented:
# eyes = white plate ~0.02 proud + black square pupil proud of the plate; beak = chunky slightly tapered block
# starting inside the head; feet = back bar + centre toe + two V-splayed side toes; colour regions FLUSH (no framed panels)
import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
ref = bpy.data.objects["Animalchicken1"]
coll = bpy.data.collections.get("Penguin_Design") or bpy.data.collections.new("Penguin_Design")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

BLACK = "#2a2f3c"; BLACK2 = "#232733"; BELLY = "#efede6"; FACE = "#e4e2db"; EYEW = "#ffffff"; PUPIL = "#141418"
BEAK = "#f39a2b"; BEAK2 = "#d9781d"; FOOT = "#ec962c"; G = -1.38
p = Pet()
# body: chicken two-shell construction; belly = the outer shell's front face painted white, flush
p.prism_x([(-1.2,-0.4),(-1.2,0.36),(-1.02,0.55),(0.12,0.55),(0.3,0.38),(0.3,-0.45),(0.12,-0.63),(-1.0,-0.63)], -0.56, 0.56, BLACK)
# belly: white only in the middle of the front - black frames it down both sides like a real penguin
p.last = list(p.bm.faces)
p.knife(p.last, [((0.36,0,0),(1,0,0)), ((-0.36,0,0),(1,0,0)), ((0,-0.86,0),(0,1,0)), ((0,-0.02,0),(0,1,0))],
        lambda c: BELLY if (c.z < -0.6 and abs(c.x) < 0.36 and -0.86 < c.y < -0.02) else BLACK)   # black border all round
p.prism_x([(-1.25,-0.34),(-1.25,0.42),(-1.08,0.6),(0.16,0.6),(0.34,0.43),(0.34,-0.38),(0.16,-0.56),(-1.08,-0.56)], -0.47, 0.47, BLACK2)
# head block; face = flush light front region under a black cap (knife lines, nothing sunk or raised)
# head v10: not a plain block - tapers like the owl/parrot heads (wide jaw, narrower crown) with a bevelled top
def ring(y, w, z0, z1): return [(x, y, z) for x in (-w, w) for z in (z0, z1)]
p.hull(ring(0.22,0.66,-0.62,0.38) + ring(1.0,0.62,-0.61,0.35) + ring(1.24,0.48,-0.48,0.24), BLACK)
p.knife(p.last, [((0,1.0,0),(0,1,0)), ((0.5,0,0),(1,0,0)), ((-0.5,0,0),(1,0,0))],
        lambda c: FACE if (c.z < -0.58 and c.y < 1.0 and abs(c.x) < 0.5) else BLACK)
FZ = -0.62
# eyes: chicken construction - white plate 0.02 proud, black square pupil proud of the plate
# cute eyes: bigger, lower, wider apart, sparkle + blush (chicken plate/pupil construction kept)
# eyes: back to the chicken construction (user preferred it) - no blush, no sparkle
p.box((0.1,0.42), (0.62,0.97), (FZ-0.02,FZ+0.06), EYEW, mirror=True)        # sit inside the face (below the bevel)
p.box((0.15,0.37), (0.66,0.9), (FZ-0.04,FZ+0.02), PUPIL, mirror=True)
# beak: chicken construction - chunky block, wider than tall, slight taper, starts inside the head, darker underside
# beak v7: the PARROT's construction (cross-section chain, top sloping down, tip curling under), made longer/lower for a penguin
# beak v8: the long hooked beak read "alpha male" - cute = tiny stubby wedge, set low between the eyes (owl-wedge scale)
# beak v9: middle ground - small & simple like the pack's, but a real forward-pointing penguin beak
p.hull(sym([(0.17,0.4,-0.55),(0.17,0.59,-0.55),(0.07,0.44,-0.98),(0.07,0.52,-0.98)]), BEAK)
p.hull(sym([(0.13,0.33,-0.55),(0.13,0.4,-0.55),(0.05,0.41,-0.9),(0.05,0.44,-0.9)]), BEAK2)
# flipper panels
p.hull([(0.5,0.28,-0.34),(0.62,0.28,-0.34),(0.5,0.28,0.3),(0.62,0.28,0.3),(0.56,-0.85,-0.18),(0.66,-0.85,-0.18),(0.56,-0.85,0.22),(0.66,-0.85,0.22)], BLACK, mirror=True)
# feet: the chicken's foot (back bar, centre toe, V-splayed side toes), shifted forward under the body; legs hidden
dz, dy = -0.38, -0.05
def F(pts): return [(x, y+dy, z+dz) for x, y, z in pts]
p.hull(F([(x,y,z) for x in (0.19,0.43) for y in (-1.33,-1.2) for z in (0.1,0.34)]), BEAK2, mirror=True)        # back bar
p.hull(F([(x,y,z) for x in (0.24,0.38) for y in (-1.33,-1.19) for z in (-0.2,0.44)]), FOOT, mirror=True)       # centre toe
p.hull(F([(0.09,-1.31,-0.12),(0.09,-1.21,-0.12),(0.21,-1.31,-0.19),(0.21,-1.21,-0.19),(0.24,-1.31,0.27),(0.24,-1.21,0.27),(0.36,-1.31,0.2),(0.36,-1.21,0.2)]), FOOT, mirror=True)
p.hull(F([(0.25,-1.31,0.2),(0.25,-1.21,0.2),(0.37,-1.31,0.27),(0.37,-1.21,0.27),(0.41,-1.31,-0.19),(0.41,-1.21,-0.19),(0.53,-1.31,-0.12),(0.53,-1.21,-0.12)]), FOOT, mirror=True)
p.hull(F([(x,y,z) for x in (0.2,0.41) for y in (-1.28,-0.9) for z in (0.12,0.33)]), FOOT, mirror=True)         # short leg stub
p.hull(sym([(0.2,-1.05,0.5),(0.2,-0.8,0.55),(0.1,-1.2,0.85),(0.1,-1.08,0.85)]), BLACK)                       # tail wedge

M = ref.matrix_world.copy(); M.translation.x = 140; M.translation.y = 0
pg = p.build("Penguin", coll, M)
img = uv_and_paint(pg, "Penguin_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\penguin_design\Penguin_Painted.png"; img.file_format = "PNG"; img.save()
