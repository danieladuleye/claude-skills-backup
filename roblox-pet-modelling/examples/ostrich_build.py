import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
orig = bpy.data.objects["Animalostrich1"]
coll = bpy.data.collections.get("Ostrich_Trace") or bpy.data.collections.new("Ostrich_Trace")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

BODY = "#3a3231"; BODY2 = "#332b2a"; CHEST = "#2a2322"; WING = "#5a514e"; SKIN = "#d9a0a3"; LEG = "#dc9290"
TOE = "#b56d73"; BEAK = "#e48d8b"; BEAK2 = "#c47a7a"; TAIL = "#c98385"; WHITE = "#f2f2f2"; PUPIL = "#3a2c2b"
p = Pet()
# body: two overlapping chamfered shells (same trick as the chicken)
p.prism_x([(-0.65,-0.83),(0.44,-0.83),(0.44,0.79),(0.2,1.07),(-0.88,1.07),(-0.88,-0.55)], -0.8, 0.8, BODY)
p.prism_x([(-0.69,-0.94),(0.51,-0.94),(0.51,0.86),(0.25,1.18),(-0.96,1.18),(-0.96,-0.62)], -0.68, 0.68, BODY2)
p.prism_x([(-0.21,-1.17),(0.47,-1.17),(0.47,-0.76),(-0.5,-0.76),(-0.5,-0.95)], -0.29, 0.29, CHEST)
# stepped wing panel on each side
p.prism_x([(0.21,-0.6),(0.21,0.19),(-0.02,0.23),(-0.02,0.41),(-0.28,0.43),(-0.36,0.75),(-0.69,0.75),(-0.7,-0.36),(-0.36,-0.63)], 0.66, 0.9, WING, mirror=True)
p.hull(sym([(0.28,-0.54,1.02),(0.28,-0.2,1.02),(0.46,-0.64,1.7),(0.46,-0.1,1.7)]), TAIL)
# long neck, head, two-part beak, eyes
p.box((-0.2,0.2), (0.47,1.85), (-1.17,-0.76), SKIN)
p.box((-0.4,0.4), (1.48,2.28), (-1.43,-0.63), SKIN)
p.hull(sym([(0.16,1.69,-1.7),(0.16,1.85,-1.7),(0.22,1.69,-1.26),(0.22,1.85,-1.26)]), BEAK)
p.hull(sym([(0.13,1.59,-1.66),(0.13,1.73,-1.66),(0.18,1.59,-1.29),(0.18,1.73,-1.29)]), BEAK2)
p.box((0.06,0.27), (1.91,2.18), (-1.44,-1.38), WHITE, mirror=True)
p.box((0.09,0.23), (1.93,2.11), (-1.46,-1.41), PUPIL, mirror=True)
# legs: thigh + shin, foot = centre plate + pad + two angled toes
p.box((0.19,0.52), (-1.42,-0.91), (-0.04,0.29), LEG, mirror=True)
p.box((0.24,0.48), (-2.22,-1.33), (0.0,0.24), LEG, mirror=True)
p.box((0.28,0.44), (-2.28,-2.12), (-0.37,0.38), LEG, mirror=True)
p.box((0.22,0.5), (-2.28,-2.14), (-0.02,0.26), LEG, mirror=True)
p.hull([(0.24,-2.26,-0.35),(0.24,-2.14,-0.35),(0.1,-2.26,-0.27),(0.1,-2.14,-0.27),(0.42,-2.26,0.1),(0.42,-2.14,0.1),(0.28,-2.26,0.18),(0.28,-2.14,0.18)], TOE, mirror=True)
p.hull([(0.47,-2.26,-0.35),(0.47,-2.14,-0.35),(0.61,-2.26,-0.27),(0.61,-2.14,-0.27),(0.29,-2.26,0.1),(0.29,-2.14,0.1),(0.43,-2.26,0.18),(0.43,-2.14,0.18)], TOE, mirror=True)

M = orig.matrix_world.copy(); M.translation.x += 3.2
os_ = p.build("OS_Traced", coll, M)
img = uv_and_paint(os_, "OS_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\ostrich_trace\OS_Painted.png"; img.file_format = "PNG"; img.save()
