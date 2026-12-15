# rhino v4 head rebuilt from HEAD_DESIGN.md after a proper reference study (v3 head read as a rat: pointed pink snout, glint eyes)
# rhino v3 (v2 review: plank fold bands, slab neck fold, floating axis-aligned brow/eyes - fixed by shells + side-plane features)
# rhino v2 - custom (not in the pack). built on the pack bull/triceratops/elephant grammar.
# v1 review: grey brick - head too small and melted into the body, tiny eyes, stick ears, plates invisible,
# body long and flat. v2: big chunky head (~1/3 height, near body width), pack eyes, leaf ears,
# shorter taller body with a hump, stubbier legs, raised fold bands for the armour, stronger colour contrast.
import bpy, os
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
ref = bpy.data.objects["Animalbull1"]
coll = bpy.data.collections.get("Rhino_Design") or bpy.data.collections.new("Rhino_Design")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

BODY = "#9aa4b4"; PLATE = "#69728a"; BELLY = "#cfd3dc"; HORN = "#f1e6c8"; HORNB = "#d8c79e"; TOE = "#4f5664"
MOUTH = "#2e2a30"; LIP = "#8f98a8"; WHITE = "#f6f6f6"; PUPIL = "#14110f"; EARIN = "#d9a9b0"; DARK = "#333846"
G = -2.3
p = Pet()
# body: shorter, taller, hump over the shoulders, rump rounds off. points are (height, length); head is -z
p.prism_x([(-1.0,-1.5),(-1.05,1.45),(-0.75,1.9),(0.45,2.0),(0.95,1.45),(1.0,0.5),(1.35,-0.5),(1.2,-1.35),(0.6,-1.8),(-0.45,-1.85)], -1.1, 1.1, BODY)
p.last = list(p.bm.faces)
p.knife(p.last, [((0,0,-0.55),(0,0,1)), ((0,0,1.05),(0,0,1)), ((0,-0.55,0),(0,1,0))],
        lambda c: BELLY if c.y < -0.55 else (PLATE if (c.z < -0.55 or c.z > 1.05) else BODY))
# armour: two chunky shells that overlap the barrel (pack "two-shell" body), slightly wider and taller,
# so the plates read as separate masses in the silhouette, not as stuck-on strips
p.prism_x([(-0.6,-1.55),(1.2,-1.42),(1.42,-0.95),(1.4,-0.5),(1.05,-0.42),(-0.6,-0.5)], -1.17, 1.17, PLATE)
p.prism_x([(-0.6,1.05),(0.97,1.12),(1.04,1.5),(0.5,2.06),(-0.65,2.0)], -1.16, 1.16, PLATE)
# ---- v4 head, built from HEAD_DESIGN.md (real rhino + low-poly rhinos + pack eye study) ----
# neck + hump as ONE mass that sinks into the body and the skull (v4's separate hump floated)
p.hull(sym([(0.95,0.95,-1.3),(0.95,-0.75,-1.6),(0.62,1.3,-1.35),(0.82,1.12,-1.45),(0.6,1.05,-2.05),(0.86,0.82,-2.3),(0.88,-0.92,-2.3)]), BODY)
# ---- v7 head (2026-12-15 remake): Daniel left v6 with "soulless" side eyes and an "ass" jaw/nostrils.
# fresh pack study (bull, cow, bear, gorilla, triceratops close-ups): EVERY pack face puts the eyes on the FRONT of a
# head block, under a brow, above a protruding muzzle block; nostrils are tall dark slots on the muzzle; the jaw sits
# under an overhanging upper lip with a recessed dark mouth line that shows on the front AND the sides.
# skull: chamfered block, front face at z -3.3 carries the eyes
p.hull(sym([(0.74,0.95,-2.1),(0.88,0.8,-2.1),(0.88,-0.72,-2.12),(0.74,0.95,-3.22),(0.88,0.8,-3.3),(0.88,-0.6,-3.3),(0.72,-0.72,-3.3)]), BODY)
# brow ledge: heavy darker slab over the eyes, inner end lower (stern but cute), sits ON the front face
for s in (1, -1):
    p.hull([(s*x, y, z) for x, y in ((0.08,0.74),(0.7,0.8),(0.7,0.95),(0.08,0.88)) for z in (-3.28,-3.42)], PLATE)
# eyes: irregular pack frames (bear/bull): trapezoid, outer edge taller, white plate flush + pupil inset by an even border
for s in (1, -1):
    p.hull([(s*x, y, z) for x, y in ((0.14,0.18),(0.64,0.16),(0.64,0.74),(0.14,0.68)) for z in (-3.29,-3.335)], WHITE)
    p.hull([(s*x, y, z) for x, y in ((0.22,0.24),(0.56,0.23),(0.56,0.66),(0.22,0.61)) for z in (-3.3,-3.355)], PUPIL)
# muzzle: big protruding block from the lower front (bull/cow construction), top slopes down to the nose, flat front
p.hull(sym([(0.8,0.2,-3.2),(0.8,-0.76,-3.2),(0.76,0.05,-3.9),(0.74,-0.08,-4.28),(0.74,-0.76,-4.28),(0.62,0.0,-4.3),(0.62,-0.76,-4.3)]), BODY)
# nostrils: tall dark slots on the muzzle front flanking the horn base (bull) - with front eyes above they read as nostrils
p.box((0.2,0.34), (-0.42,-0.08), (-4.315,-4.28), "#3b404d", mirror=True)
# mouth: recessed dark gap under the overhanging upper lip, visible on the front AND both sides
p.hull(sym([(0.72,-0.72,-3.25),(0.72,-0.86,-3.25),(0.68,-0.72,-4.2),(0.68,-0.86,-4.2),(0.5,-0.72,-4.24),(0.5,-0.86,-4.24)]), MOUTH)
# lower jaw: follows the head silhouette and tapers to a square chin, set back under the lip (overbite)
p.hull(sym([(0.76,-0.84,-3.2),(0.76,-1.22,-3.2),(0.66,-0.84,-4.14),(0.6,-1.2,-4.08),(0.44,-0.84,-4.18),(0.4,-1.18,-4.12)]), LIP)
# horns: big front horn rising from the muzzle top in two segments; second horn on the forehead above the brow
p.hull(sym([(0.32,0.02,-3.7),(0.32,-0.1,-4.22),(0.17,0.72,-3.86),(0.17,0.66,-4.16)]), HORN)
p.hull(sym([(0.17,0.72,-3.86),(0.17,0.66,-4.16),(0.03,1.55,-3.8),(0.03,1.5,-3.92)]), HORN)
p.hull(sym([(0.22,0.92,-2.95),(0.22,0.9,-3.3),(0.04,1.42,-3.08),(0.04,1.4,-3.18)]), HORNB)
# ears: cupped - a thick rim leaf rooted wide into the skull top, the pink bowl recessed into its front face
p.hull([(0.44,0.6,-2.4),(0.8,0.56,-2.4),(0.44,0.6,-2.1),(0.8,0.56,-2.1),
        (0.66,1.08,-2.42),(1.04,1.0,-2.42),(0.66,1.08,-2.12),(1.04,1.0,-2.12),
        (0.8,1.4,-2.36),(1.0,1.36,-2.36),(0.8,1.4,-2.18),(1.0,1.36,-2.18)], BODY, mirror=True)
p.hull([(0.6,0.84,-2.43),(0.82,0.8,-2.43),(0.74,1.08,-2.43),(0.96,1.02,-2.43),(0.84,1.3,-2.43),(0.95,1.28,-2.43),
        (0.62,0.86,-2.34),(0.8,0.82,-2.34),(0.74,1.06,-2.34),(0.94,1.02,-2.34),(0.84,1.26,-2.34),(0.93,1.25,-2.34)], EARIN, mirror=True)# legs: short thick columns, knee ring, three toes + heel pad
for z0, z1 in ((-1.35,-0.6), (0.85,1.6)):
    for sg in (1, -1):
        p.box((sg*0.28, sg*1.02), (G+0.2,-0.7), (z0,z1), BODY)
        p.knife(p.last, [((0,-1.5,0),(0,1,0))], lambda c: BODY)
    for xa, xb in ((0.26,0.48),(0.53,0.76),(0.81,1.04)):
        p.box((xa,xb), (G,G+0.22), (z0-0.14,z0+0.24), TOE, mirror=True)
    p.box((0.28,1.02), (G,G+0.2), (z0+0.24,z1), TOE, mirror=True)
# tail: thin, hangs from the rump, dark tuft
p.hull(sym([(0.1,0.35,1.95),(0.1,0.12,1.98),(0.075,-0.82,2.26),(0.075,-0.7,2.32)]), BODY)   # runs INTO the tuft so there's no chip at the join
p.prism_x([(-0.52,2.14),(-0.52,2.36),(-0.8,2.4),(-0.9,2.3),(-1.02,2.34),(-0.94,2.16),(-0.8,2.1)], -0.12, 0.12, DARK)

M = ref.matrix_world.copy(); M.translation.x = 100; M.translation.y = 0
import sys
NAME = globals().get("RHINO_NAME", "Rhino")
rh = p.build(NAME, coll, M)
exec(open(r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix\packpaint.py").read())
img = pack_paint(rh, "Rhino_Painted_v7", size=1024)
img.filepath_raw = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix\Rhino_Painted_v7.png"; img.file_format = "PNG"; img.save(); img.pack()
