import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
orig = bpy.data.objects["Animalseal1"]
coll = bpy.data.collections.get("Seal_Trace") or bpy.data.collections.new("Seal_Trace")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

BACK = "#4e5470"; BELLY = "#8a8fb0"; FLIP = "#3a3f58"; TAIL = "#5a6080"; MUZ = "#7c82a2"; MUZ2 = "#9a9fbe"
DARK = "#2a2d3c"; WHITE = "#eef0f6"; PUPIL = "#1a1c26"
p = Pet()
# body = two stacked layers of stepped segments (darker back over a lighter belly), tapering into the tail
for (w, y0, y1, z0, z1) in ((0.67,0.23,1.09,-3.94,-3.29), (0.8,0.23,1.25,-3.29,-2.39), (0.95,0.23,1.45,-2.4,0.06), (0.75,0.23,1.19,0.06,1.49)):
    p.box((-w, w), (y0, y1), (z0, z1), BACK)
p.hull(sym([(0.75,0.23,1.49),(0.75,1.19,1.49),(0.43,-0.02,2.85),(0.43,0.53,2.85)]), BACK)
for (w, y0, y1, z0, z1) in ((0.66,-0.63,0.21,-3.88,-3.24), (0.78,-0.79,0.21,-3.24,-2.36), (0.93,-0.98,0.21,-2.37,0.03), (0.73,-0.73,0.21,0.03,1.42)):
    p.box((-w, w), (y0, y1), (z0, z1), BELLY)
p.hull(sym([(0.73,-0.73,1.42),(0.73,0.21,1.42),(0.42,-0.57,2.75),(0.42,-0.03,2.75)]), BELLY)
# tail: stem + two prongs with a V-notch between them
p.hull(sym([(0.46,-0.3,2.68),(0.46,0.29,2.68),(0.8,-0.52,3.73),(0.8,0.51,3.73)]), TAIL)
p.hull([(0,-0.52,3.73),(0,0.51,3.73),(0.8,-0.52,3.73),(0.8,0.51,3.73),(0.51,-0.52,4.41),(0.51,0.51,4.41),(0.8,-0.52,4.41),(0.8,0.51,4.41)], TAIL, mirror=True)
# muzzle: whisker pads split by a centre groove, a lower mouth, chin, nose
p.box((0.03,0.46), (-0.17,0.22), (-4.33,-3.78), MUZ2, mirror=True)
p.box((-0.03,0.03), (-0.18,0.21), (-4.32,-3.8), DARK)
p.hull(sym([(0.45,-0.35,-4.32),(0.14,-0.35,-4.3),(0.4,0.13,-4.3),(0.45,-0.35,-3.79),(0.4,0.13,-3.82)]), MUZ)
p.box((-0.34,0.34), (-0.53,0.16), (-4.25,-3.56), MUZ)
p.box((-0.14,0.14), (0.01,0.29), (-4.41,-4.13), DARK)
# eyes: white plate + pupil proud of it
p.box((0.16,0.54), (0.23,0.62), (-4.01,-3.89), WHITE, mirror=True)
p.box((0.21,0.47), (0.27,0.53), (-4.03,-3.95), PUPIL, mirror=True)
# flippers: angled slabs
p.hull([(1.49,-1.2,-1.82),(1.8,-0.98,-1.82),(0.61,0.02,-1.82),(0.92,0.24,-1.82),(1.66,-1.45,-1.29),(1.97,-1.22,-1.29),(0.61,0.02,-1.29),(0.92,0.24,-1.29),
        (1.13,-0.7,-0.66),(1.44,-0.48,-0.66),(1.3,-0.94,-0.63),(1.61,-0.72,-0.63)], FLIP, mirror=True)

M = orig.matrix_world.copy(); M.translation.x += 5
sl = p.build("SL_Traced", coll, M)
img = uv_and_paint(sl, "SL_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\seal_trace\SL_Painted.png"; img.file_format = "PNG"; img.save()
