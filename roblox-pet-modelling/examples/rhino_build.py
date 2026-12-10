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
MOUTH = "#5b2f3a"; LIP = "#b9a2a6"; WHITE = "#f6f6f6"; PUPIL = "#14110f"; EARIN = "#d9a9b0"; DARK = "#333846"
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
# skull + muzzle share the same side width where they meet and overlap, so there's no seam line by the eye
# v6 head + mouth teardown: v5's jaw was a drawer bolted UNDER a flat-bottomed head (narrower, set back, red stripe between).
# now: ONE head mass whose lower edge IS the mouth line (running back and down into the cheek); the jaw is the wedge
# below that line, exactly as wide as the head and flush with the muzzle front; the mouth is a thin recessed dark gap.
p.hull(sym([(0.72,0.75,-2.15),(0.87,0.6,-2.15),(0.88,-1.0,-2.18),(0.87,-1.25,-2.6),(0.68,0.47,-3.0),(0.87,0.34,-3.0),
            (0.62,0.38,-3.65),(0.83,0.24,-3.65),(0.56,-0.02,-4.26),(0.74,-0.14,-4.33),(0.78,-0.95,-4.33),(0.7,-0.97,-4.34),
            (0.86,-1.3,-3.35)]), BODY)
p.hull(sym([(0.8,-0.97,-4.3),(0.8,-1.06,-4.3),(0.835,-1.28,-3.45),(0.835,-1.34,-3.45)]), MOUTH)    # recessed gap
p.hull(sym([(0.78,-1.04,-4.33),(0.7,-1.04,-4.34),(0.74,-1.36,-4.27),(0.62,-1.42,-4.12),
            (0.83,-1.33,-3.42),(0.8,-1.42,-3.62)]), BODY)                                           # lower jaw, flush sides
# nostrils: commas on the SIDES of the muzzle tip, like a real rhino (on the front face they read as a 2nd pair of eyes)
p.hull([(0.776,-0.22,-4.22),(0.776,-0.3,-4.04),(0.776,-0.46,-4.1),(0.776,-0.4,-4.26),
        (0.8,-0.22,-4.22),(0.8,-0.3,-4.04),(0.8,-0.46,-4.1),(0.8,-0.4,-4.26)], "#4a5160", mirror=True)# horns: the big one at the front top of the muzzle in two segments, the second on the forehead
p.hull(sym([(0.34,0.12,-3.72),(0.34,-0.08,-4.22),(0.18,0.74,-3.86),(0.18,0.7,-4.14)]), HORN)
p.hull(sym([(0.18,0.74,-3.86),(0.18,0.7,-4.14),(0.03,1.5,-3.78),(0.03,1.45,-3.88)]), HORN)
p.hull(sym([(0.24,0.4,-3.05),(0.24,0.38,-3.45),(0.05,0.92,-3.18),(0.05,0.9,-3.3)]), HORNB)
# eyes: pack construction - white plate flush on the flat side, pupil inset with an even border, no glint.
# placed like a real rhino: behind the second horn, mid-height
p.box((0.85,0.884), (-0.26,0.26), (-2.86,-2.42), WHITE, mirror=True)
p.box((0.87,0.888), (-0.19,0.19), (-2.79,-2.49), PUPIL, mirror=True)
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
rh = p.build("Rhino", coll, M)
img = uv_and_paint(rh, "Rhino_Painted")
d = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\rhino_design"; os.makedirs(d, exist_ok=True)
img.filepath_raw = d + r"\Rhino_Painted.png"; img.file_format = "PNG"; img.save()
