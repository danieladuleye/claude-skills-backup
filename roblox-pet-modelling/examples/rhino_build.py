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
# raised armour fold bands where the plates meet the barrel (real geometry, not paint)
for z in (-0.62, 1.0):
    p.hull(sym([(1.16,-0.5,z-0.07),(1.16,-0.5,z+0.07),(1.06,1.2 if z<0 else 0.95,z-0.07),(1.06,1.2 if z<0 else 0.95,z+0.07),
                (0.3,1.4 if z<0 else 1.07,z-0.07),(0.3,1.4 if z<0 else 1.07,z+0.07)]), PLATE)
# neck: short and thick so the head hangs low and heavy
p.hull(sym([(0.95,0.95,-1.55),(0.95,-0.75,-1.7),(0.85,0.75,-2.15),(0.85,-0.85,-2.2)]), BODY)
p.hull(sym([(1.0,0.82,-1.84),(1.0,-0.82,-1.92),(0.98,0.76,-2.0),(0.98,-0.86,-2.06)]), PLATE)   # neck fold
# head: big block, nearly body-wide, slopes down to a broad snout
p.hull(sym([(0.92,1.0,-2.1),(0.95,-0.95,-2.15),(0.86,0.85,-2.95),(0.78,0.35,-3.75),(0.72,-1.05,-3.85),(0.6,-0.1,-4.25),(0.55,-1.0,-4.3)]), BODY)
# hooked upper lip + lower jaw with a real gap between
p.hull(sym([(0.42,-0.7,-4.25),(0.4,-1.05,-4.3),(0.08,-0.82,-4.6),(0.08,-1.08,-4.52)]), LIP)
p.hull(sym([(0.48,-1.12,-3.6),(0.44,-1.3,-3.65),(0.38,-1.12,-4.15),(0.36,-1.26,-4.1)]), BODY)
p.box((-0.44,0.44), (-1.13,-1.05), (-4.2,-3.6), MOUTH)
# horns: big front horn swept back in two segments, a real second horn behind it
p.hull(sym([(0.34,-0.12,-3.62),(0.34,-0.12,-4.18),(0.2,0.7,-3.8),(0.2,0.7,-4.12)]), HORN)
p.hull(sym([(0.2,0.7,-3.8),(0.2,0.7,-4.12),(0.03,1.55,-3.62),(0.03,1.48,-3.72)]), HORN)
p.hull(sym([(0.26,0.5,-2.95),(0.26,0.45,-3.4),(0.05,1.05,-3.05),(0.05,1.02,-3.18)]), HORNB)
# eyes: pack style - thin white frame, big pupil, on the head front-sides, under a heavy brow
p.box((0.8,0.86), (0.2,0.68), (-3.25,-2.78), WHITE, mirror=True)
p.box((0.83,0.9), (0.25,0.63), (-3.2,-2.86), PUPIL, mirror=True)
p.box((0.78,0.92), (0.68,0.8), (-3.32,-2.72), PLATE, mirror=True)
p.box((0.86,0.91), (0.5,0.6), (-3.2,-3.1), WHITE, mirror=True)          # catch-light
# ears: leaf shaped, flared out and back, pink inner face
p.hull([(0.5,0.95,-2.25),(0.78,0.95,-2.25),(0.5,0.95,-2.05),(0.78,0.95,-2.05),
        (0.8,1.55,-2.0),(1.12,1.45,-2.0),(0.8,1.55,-1.9),(1.12,1.45,-1.9),(1.05,1.75,-1.92)], BODY, mirror=True)
p.hull([(0.62,1.08,-2.27),(0.8,1.08,-2.27),(0.88,1.5,-2.03),(1.02,1.45,-2.03)], EARIN, mirror=True)
# legs: short thick columns, knee ring, three toes + heel pad
for z0, z1 in ((-1.35,-0.6), (0.85,1.6)):
    for sg in (1, -1):
        p.box((sg*0.28, sg*1.02), (G+0.2,-0.7), (z0,z1), BODY)
        p.knife(p.last, [((0,-1.5,0),(0,1,0))], lambda c: BODY)
    for xa, xb in ((0.26,0.48),(0.53,0.76),(0.81,1.04)):
        p.box((xa,xb), (G,G+0.22), (z0-0.14,z0+0.24), TOE, mirror=True)
    p.box((0.28,1.02), (G,G+0.2), (z0+0.24,z1), TOE, mirror=True)
# tail: thin, hangs from the rump, dark tuft
p.hull(sym([(0.1,0.35,1.95),(0.1,0.12,1.98),(0.08,-0.55,2.2),(0.08,-0.38,2.24)]), BODY)
p.prism_x([(-0.52,2.14),(-0.52,2.36),(-0.8,2.4),(-0.9,2.3),(-1.02,2.34),(-0.94,2.16),(-0.8,2.1)], -0.12, 0.12, DARK)

M = ref.matrix_world.copy(); M.translation.x = 100; M.translation.y = 0
rh = p.build("Rhino", coll, M)
img = uv_and_paint(rh, "Rhino_Painted")
d = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\rhino_design"; os.makedirs(d, exist_ok=True)
img.filepath_raw = d + r"\Rhino_Painted.png"; img.file_format = "PNG"; img.save()
