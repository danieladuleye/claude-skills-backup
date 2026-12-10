import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
orig = bpy.data.objects["Animalsnail1"]
coll = bpy.data.collections.get("Snail_Trace") or bpy.data.collections.new("Snail_Trace")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)

SKIN = "#d3a594"; SHELL = "#6e564a"; SPIRAL = "#2e2420"; WHITE = "#ececec"; PUPIL = "#1b1918"
p = Pet()
# slug body: side profile pushed out, plus two little front feet with a notch between them
p.prism_x([(-1.42,-1.75),(-0.63,-1.75),(-0.27,-1.4),(-0.27,1.48),(-0.8,2.0),(-1.42,2.0)], -0.57, 0.57, SKIN)
p.box((0.19,0.57), (-1.42,-1.04), (-2.0,-1.75), SKIN, mirror=True)
# shell: two convex halves meeting at a shallow centre crease
half = [(0.69,-0.81,-0.99),(0.69,1.14,-0.91),(0.69,1.42,-0.07),(0.69,-0.86,0.82),(0.69,-0.61,1.13),(0.69,1.22,1.24),
        (0,-0.76,-0.94),(0,1.09,-0.86),(0,1.37,-0.03),(0,-0.79,0.77),(0,-0.54,1.08),(0,1.18,1.2)]
p.hull(half, SHELL, mirror=True)
# spiral: raised square-spiral strokes standing proud of the shell sides (geometry, not paint)
# their spiral is ONE extruded outline (read from the boundary loop of its cap), not separate strokes
spiral = [(-0.213,-0.538),(1.03,-0.566),(0.997,0.874),(-0.493,0.876),(-0.476,-0.617),(-0.671,-0.808),(-0.654,1.045),(1.164,1.047),
          (1.132,-0.653),(-0.317,-0.681),(-0.317,0.777),(0.827,0.768),(0.854,-0.355),(0.123,-0.349),(0.159,0.13),(0.238,0.124),
          (0.181,-0.3),(0.709,-0.247),(0.736,0.661),(-0.213,0.652)]
p.prism_x(spiral, 0.61, 0.71, SPIRAL, mirror=True)
# eye stalks + sleepy eyes (pink lids over a white eyeball, pupil on the front)
p.box((0.23,0.5), (-0.51,0.54), (-1.59,-1.33), SKIN, mirror=True)
p.box((0.15,0.59), (0.21,0.61), (-1.68,-1.24), WHITE, mirror=True)
p.box((0.13,0.6), (0.2,0.37), (-1.7,-1.23), SKIN, mirror=True)
p.box((0.13,0.6), (0.48,0.66), (-1.7,-1.23), SKIN, mirror=True)
p.box((0.28,0.45), (0.33,0.49), (-1.69,-1.52), PUPIL, mirror=True)

M = orig.matrix_world.copy(); M.translation.x += 3.2
sn = p.build("SN_Traced", coll, M)
img = uv_and_paint(sn, "SN_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\snail_trace\SN_Painted.png"; img.file_format = "PNG"; img.save()
