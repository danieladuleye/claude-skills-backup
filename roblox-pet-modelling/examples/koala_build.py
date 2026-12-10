import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
orig = bpy.data.objects["Animalkoala1"]
coll = bpy.data.collections.get("Koala_Trace") or bpy.data.collections.new("Koala_Trace")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

# palette sampled from their texture per part (my first guesses were far too light and grey)
BODY = "#3e3d4c"; CHEST = "#5d5e73"; HEAD = "#4c4a57"; LEG = "#353446"; FOOT = "#43455a"; NOSE = "#282732"
CHEEK = "#b07c81"; WHITE = "#f0f0f0"; PUPIL = "#16151c"; EARIN = "#55536a"
p = Pet()
p.prism_x([(0.67,-0.45),(-0.71,1.03),(-1.11,0.99),(-1.41,0.53),(-0.8,-0.57),(-0.14,-0.75)], -0.58, 0.58, BODY)
for f in list(p.bm.faces):
    if f.normal.z < -0.8: p._tag([f], CHEST)
p.box((-0.19,0.19), (-0.95,-0.57), (0.79,1.17), BODY)                                                    # tail stub
p.hull(sym([(0.46,-0.03,-1.01),(0.7,0.18,-1.01),(0.61,1.16,-1.01),(0.46,-0.03,0.18),(0.7,0.18,0.18),(0.61,1.16,0.18)]), HEAD)
p.box((-0.15,0.15), (0.32,0.78), (-1.17,-0.95), NOSE)
p.hull([(0.53,0.27,-1.03),(0.27,0.31,-1.03),(0.56,0.47,-1.03),(0.31,0.51,-1.03),(0.53,0.27,-0.96),(0.27,0.31,-0.96),(0.56,0.47,-0.96),(0.31,0.51,-0.96)], CHEEK, mirror=True)
p.box((0.24,0.55), (0.62,1.02), (-1.04,-0.95), WHITE, mirror=True)
p.box((0.28,0.49), (0.66,0.93), (-1.06,-1.0), PUPIL, mirror=True)
# ears: angled thick slabs with a recessed lighter inner panel
for sg in (1, -1):
    p.hull([(sg*x, y, z) for (x, y) in ((0.71,0.8),(0.2,0.97),(0.9,1.4),(0.4,1.56)) for z in (-0.52,-0.27)], HEAD)
    p.inset([f for f in p.last if f.normal.z < -0.9], 0.07, -0.04, EARIN, HEAD)
# legs + feet
p.hull([(0.43,-0.25,-0.61),(0.87,-0.25,-0.61),(0.43,-0.65,-0.54),(0.87,-0.65,-0.54),(0.45,-1.41,-0.46),(0.85,-1.41,-0.46),(0.43,-0.07,-0.45),(0.87,-0.07,-0.45),
        (0.45,-1.41,-0.17),(0.85,-1.41,-0.17),(0.43,-0.07,-0.08),(0.87,-0.07,-0.08),(0.43,-0.19,0.04),(0.87,-0.19,0.04),(0.43,-0.65,0.06),(0.87,-0.65,0.06)], LEG, mirror=True)
p.hull([(0.45,-0.79,0.32),(0.87,-0.79,0.32),(0.52,-1.3,0.38),(0.8,-1.3,0.38),(0.45,-0.5,0.38),(0.87,-0.5,0.38),(0.52,-1.42,0.41),(0.8,-1.42,0.41),
        (0.52,-1.42,0.81),(0.8,-1.42,0.81),(0.45,-0.47,0.83),(0.87,-0.47,0.83),(0.48,-1.06,0.97),(0.84,-1.06,0.97),(0.45,-0.79,0.99),(0.87,-0.79,0.99)], LEG, mirror=True)
p.hull([(x,y,z) for y in (-1.56,-1.39) for (x,z) in ((0.64,-0.77),(0.38,-0.71),(0.89,-0.71),(0.35,-0.54),(0.92,-0.54),(0.41,-0.09),(0.87,-0.09))], FOOT, mirror=True)
p.hull([(x,y,z) for y in (-1.56,-1.39) for (x,z) in ((0.67,0.17),(0.48,0.23),(0.85,0.23),(0.46,0.4),(0.87,0.4),(0.5,0.85),(0.83,0.85))], FOOT, mirror=True)

M = orig.matrix_world.copy(); M.translation.x += 3.2
ko = p.build("KO_Traced", coll, M)
img = uv_and_paint(ko, "KO_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\koala_trace\KO_Painted.png"; img.file_format = "PNG"; img.save()
