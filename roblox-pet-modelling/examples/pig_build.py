# pig v1 - custom pet built from PIG_DESIGN.md (real photos + low-poly pigs + pack cow/bear/capybara/gorilla faces).
# local coords: x side, y up, z length (head toward -z). ground G.
import bpy, os
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
ref = bpy.data.objects["Animalcow1"]
coll = bpy.data.collections.get("Pig_Design") or bpy.data.collections.new("Pig_Design")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

BODY = "#f2a7b0"; BELLY = "#f8c8ce"; SNOUT = "#e88896"; NOSTRIL = "#5a2b33"; LIP = "#c9707e"
HOOF = "#6b4a4a"; EARIN = "#dc7d8c"; WHITE = "#f6f6f6"; PUPIL = "#1b1416"
G = -1.72   # v2.1: shorter legs, a pig's belly sits low
p = Pet()
# body: chamfered barrel, lighter belly by knife cut
# v2: plump - shorter and taller with rounder chamfers (v1 was a long flat brick)
p.prism_x([(-0.95,-1.3),(-1.0,1.2),(-0.8,1.62),(-0.3,1.86),(0.45,1.88),(0.92,1.52),(1.08,0.9),(1.1,-0.5),(0.98,-1.2),(0.58,-1.6),(-0.4,-1.66),(-0.8,-1.5)], -1.2, 1.2, BODY)
p.last = list(p.bm.faces)
p.knife(p.last, [((0,-0.55,0),(0,1,0))], lambda c: BELLY if c.y < -0.55 else BODY)
# head: big chamfered block, overlaps the body front so it's one mass
p.hull(sym([(0.8,1.0,-1.45),(0.97,0.85,-1.45),(0.97,-0.8,-1.45),(0.8,-0.92,-1.55),
            (0.8,0.98,-2.95),(0.97,0.83,-3.0),(0.97,-0.78,-3.0),(0.8,-0.88,-2.95)]), BODY)
# snout: darker pink block protruding from the lower front face (pack cow construction), flat front
p.hull(sym([(0.58,0.06,-2.96),(0.58,-0.74,-2.96),(0.53,0.03,-3.46),(0.53,-0.7,-3.46),(0.46,0.1,-3.42),(0.46,-0.76,-3.42)]), SNOUT)
p.box((0.12,0.3), (-0.52,-0.14), (-3.475,-3.44), NOSTRIL, mirror=True)     # two tall nostrils
p.box((-0.5,0.5), (-0.7,-0.64), (-3.47,-3.44), LIP)                          # lip line along the bottom
# eyes: on the head FRONT above the snout. v2: the INNER side is taller so the top edge slopes down outward
# (v1's outer-taller frames read as an angry frown). pupil inset toward the inner-lower corner = friendly
p.hull([(0.26,0.16,-3.02),(0.26,0.7,-3.02),(0.72,0.22,-3.02),(0.72,0.6,-3.02),
        (0.26,0.16,-2.99),(0.26,0.7,-2.99),(0.72,0.22,-2.99),(0.72,0.6,-2.99)], WHITE, mirror=True)
p.hull([(0.33,0.22,-3.035),(0.33,0.6,-3.035),(0.6,0.26,-3.035),(0.6,0.53,-3.035),
        (0.33,0.22,-3.0),(0.33,0.6,-3.0),(0.6,0.26,-3.0),(0.6,0.53,-3.0)], PUPIL, mirror=True)
# ears: v2 big floppy flaps (v1's read as horns): wide root in the head top, up and out, then folding FORWARD over the brow
p.hull([(0.32,0.92,-2.4),(0.96,0.88,-2.4),(0.32,0.92,-1.78),(0.96,0.88,-1.78),
        (0.5,1.42,-2.3),(1.08,1.34,-2.3),(0.5,1.44,-2.0),(1.08,1.36,-2.0)], BODY, mirror=True)
p.hull([(0.5,1.42,-2.3),(1.08,1.34,-2.3),(0.5,1.44,-2.0),(1.08,1.36,-2.0),
        (0.62,1.12,-2.98),(1.02,1.04,-2.98),(0.62,1.2,-2.9),(1.02,1.12,-2.9)], BODY, mirror=True)
# darker pink inner face on the underside of the folded flap
p.hull([(0.56,1.36,-2.32),(1.02,1.29,-2.32),(0.66,1.08,-2.9),(0.98,1.01,-2.9),
        (0.56,1.33,-2.3),(1.02,1.26,-2.3),(0.66,1.05,-2.86),(0.98,0.98,-2.86)], EARIN, mirror=True)# legs: stubby columns with a knee ring, split dark hooves
for z0, z1 in ((-1.25,-0.6), (0.95,1.6)):
    for sg in (1, -1):
        p.box((sg*0.3, sg*0.95), (G+0.22,-0.7), (z0,z1), BODY)
        p.knife(p.last, [((0,-1.25,0),(0,1,0))], lambda c: BODY)
    p.box((0.3,0.6), (G,G+0.22), (z0-0.04,z1), HOOF, mirror=True)
    p.box((0.65,0.95), (G,G+0.22), (z0-0.04,z1), HOOF, mirror=True)
# tail: small curl at the top of the rump, rooted inside the body
for a, b in (((0,0.55,1.7),(0,0.7,2.12)), ((0,0.7,2.12),(0,1.0,2.22)), ((0,1.0,2.22),(0,1.1,1.98)), ((0,1.1,1.98),(0,0.9,1.92))):
    p.hull([(x, a[1]+dy, a[2]+dz) for x in (-0.1,0.1) for dy in (-0.08,0.08) for dz in (-0.08,0.08)] +
           [(x, b[1]+dy, b[2]+dz) for x in (-0.1,0.1) for dy in (-0.08,0.08) for dz in (-0.08,0.08)], BODY)

M = ref.matrix_world.copy(); M.translation.x = 110; M.translation.y = 0
pg = p.build("Pig", coll, M)
img = uv_and_paint(pg, "Pig_Painted")
d = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\pig_design"; os.makedirs(d, exist_ok=True)
img.filepath_raw = d + r"\Pig_Painted.png"; img.file_format = "PNG"; img.save()
