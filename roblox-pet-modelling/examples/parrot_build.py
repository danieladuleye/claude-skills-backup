import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
orig = bpy.data.objects["Animalparrot1"]
coll = bpy.data.collections.get("Parrot_Trace") or bpy.data.collections.new("Parrot_Trace")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]
def mx(pts): return [(-x, y, z) for x, y, z in pts]

GREEN = "#3f8a3a"; GREEN2 = "#2f6f33"; PANEL = "#5fae52"; TAIL = "#2e6e34"; RED = "#c0463a"; RED2 = "#a83a30"
BEAK = "#e8b030"; LEG = "#e0a83a"; WHITE = "#f2f2f2"; PUPIL = "#181818"
p = Pet()
p.prism_x([(0.23,-1.58),(0.43,-0.65),(-0.01,-0.27),(-0.6,0.84),(-0.82,0.85),(-0.96,0.04),(-0.82,-1.32),(-0.41,-1.61)], -0.56, 0.56, GREEN)
# long tapering tail: 14 cross-sections
secs = [(0.53,0.14,-0.84,-0.56),(0.75,0.13,-0.84,-0.58),(0.96,0.12,-0.84,-0.59),(1.17,0.1,-0.79,-0.58),(1.33,0.09,-0.75,-0.58),(1.46,0.07,-0.72,-0.57),
        (1.64,0.06,-0.65,-0.53),(1.75,0.05,-0.61,-0.51),(1.83,0.05,-0.58,-0.49),(1.91,0.04,-0.55,-0.47),(1.98,0.04,-0.53,-0.46),(2.05,0.03,-0.5,-0.44),
        (2.1,0.03,-0.48,-0.43),(2.16,0.02,-0.46,-0.42)]
for (z0,w0,a0,b0),(z1,w1,a1,b1) in zip(secs, secs[1:]):
    p.hull(sym([(w0,a0,z0),(w0,b0,z0),(w1,a1,z1),(w1,b1,z1)]), TAIL)
# head: tapered block + tapered stepped crown
p.hull(sym([(0.61,0.2,-1.64),(0.45,1.25,-1.64),(0.61,0.2,-0.59),(0.45,1.25,-0.59)]), RED)
p.hull(sym([(0.47,0.58,-1.51),(0.35,1.39,-1.51),(0.47,0.58,-0.71),(0.35,1.39,-0.71)]), RED2)
# hooked beak: three segments so the hook stays open underneath
p.hull(sym([(0.17,0.42,-1.52),(0.17,0.86,-1.51),(0.17,0.43,-1.73),(0.17,0.9,-1.91),(0.11,0.42,-1.91)]), BEAK)
p.hull(sym([(0.17,0.9,-1.91),(0.11,0.42,-1.91),(0.11,0.61,-2.13),(0.07,0.37,-2.17)]), BEAK)
p.hull(sym([(0.07,0.37,-2.17),(0.07,0.3,-2.0),(0.0,0.19,-2.09),(0.11,0.42,-1.91)]), BEAK)
# eyes
p.box((0.05,0.37), (0.76,1.17), (-1.69,-1.6), WHITE, mirror=True)
p.box((0.09,0.31), (0.8,1.08), (-1.71,-1.65), PUPIL, mirror=True)
# wings: notched plate in two convex halves, outer face gets a real inset panel
wa = [(0.64,-0.41,-1.26),(0.81,-0.38,-1.26),(0.56,0.03,-1.25),(0.72,0.06,-1.25),(0.69,-0.69,-1.06),(0.86,-0.66,-1.06),(0.53,0.17,-0.6),(0.7,0.2,-0.6),(0.59,-0.13,-0.32),(0.75,-0.1,-0.32),(0.71,-0.79,-0.11),(0.88,-0.76,-0.11)]
wb = [(0.59,-0.13,-0.32),(0.75,-0.1,-0.32),(0.71,-0.79,-0.11),(0.88,-0.76,-0.11),(0.66,-0.54,0.45),(0.83,-0.51,0.45),(0.69,-0.7,0.46),(0.86,-0.67,0.46)]
for side in (1, -1):
    for pts in (wa, wb):
        p.hull(pts if side == 1 else mx(pts), GREEN2)
        outer = [f for f in p.last if f.normal.x * side > 0.85]
        if outer: p.inset(outer, 0.05, -0.012, PANEL, GREEN2)
# legs
p.box((0.05,0.52), (-1.04,-0.57), (-0.86,-0.39), GREEN2, mirror=True)
p.box((0.18,0.38), (-1.32,-1.0), (-0.73,-0.52), LEG, mirror=True)
p.hull([(0.11,-1.39,-1.04),(0.46,-1.39,-1.04),(0.11,-1.22,-1.04),(0.46,-1.22,-1.04),(0.14,-1.37,-0.44),(0.43,-1.37,-0.44),(0.14,-1.24,-0.44),(0.43,-1.24,-0.44)], LEG, mirror=True)

M = orig.matrix_world.copy(); M.translation.x += 3.4
pr = p.build("PR_Traced", coll, M)
img = uv_and_paint(pr, "PR_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\parrot_trace\PR_Painted.png"; img.file_format = "PNG"; img.save()
