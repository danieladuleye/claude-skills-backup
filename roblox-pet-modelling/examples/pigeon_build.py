import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
orig = bpy.data.objects["Animalpigeon1"]
coll = bpy.data.collections.get("Pigeon_Trace") or bpy.data.collections.new("Pigeon_Trace")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)

def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]
def chain(p, levels, col):
    for a, b in zip(levels, levels[1:]): p.hull(sym(a + b), col)
def mx(pts): return [(-x, y, z) for x, y, z in pts]

BODY = "#313139"; HEAD = "#dbdacd"; BEAK = "#e78a21"; RED = "#c9504a"; PINK = "#efb6ad"
LEG = "#2a2a33"; THIGH = "#393d49"; WING = "#2f343b"; PANEL = "#6b7079"; WHITE = "#f4f4f4"; PUPIL = "#181926"
p = Pet()
# body: 8-sided side profile pushed out to +-0.47
p.prism_x([(0.17,-1.39),(0.34,-0.6),(-0.03,-0.26),(-0.54,0.68),(-0.73,0.69),(-0.84,0.0),(-0.72,-1.17),(-0.38,-1.41)], -0.47, 0.47, BODY)
# head flares out toward the top
p.hull(sym([(0.43,0.22,-1.43),(0.58,1.21,-1.43),(0.43,0.22,-0.43),(0.58,1.21,-0.43)]), HEAD)
# hooked beak: base -> mid -> front -> hook tip, one hull per step so the hook stays open underneath
chain(p, [[(0.145,0.341,-1.511),(0.145,0.707,-1.327),(0.145,0.33,-1.337)],
          [(0.095,0.33,-1.665),(0.145,0.742,-1.667)],
          [(0.059,0.233,-1.747),(0.059,0.289,-1.889),(0.095,0.493,-1.852)],
          [(0.0,0.135,-1.821)]], BEAK)
# tail feathers kink at the middle
chain(p, [[(0.22,-0.68,0.4),(0.22,-0.53,0.43)], [(0.24,-0.77,0.86),(0.24,-0.61,0.86)], [(0.31,-0.44,1.71),(0.31,-0.65,1.74)]], RED)
chain(p, [[(0.27,-0.45,0.52),(0.27,-0.61,0.53)], [(0.29,-0.4,0.98),(0.29,-0.57,1.02)], [(0.38,0.01,1.79),(0.38,-0.2,1.89)]], RED)
# wings: two convex halves each (the top edge has a notch), outer face gets a real inset panel
wa = [(0.54,-0.38,-1.12),(0.69,-0.35,-1.12),(0.48,0,-1.1),(0.62,0.03,-1.1),(0.59,-0.62,-0.95),(0.73,-0.59,-0.95),(0.45,0.12,-0.55),(0.6,0.14,-0.55),(0.5,-0.14,-0.31),(0.64,-0.11,-0.31),(0.6,-0.7,-0.13),(0.75,-0.67,-0.13)]
wb = [(0.5,-0.14,-0.31),(0.64,-0.11,-0.31),(0.6,-0.7,-0.13),(0.75,-0.67,-0.13),(0.59,-0.62,0.35),(0.73,-0.6,0.35),(0.56,-0.49,0.35),(0.71,-0.46,0.35)]
for side in (1, -1):
    for pts in (wa, wb):
        p.hull(pts if side == 1 else mx(pts), WING)
        outer = [f for f in p.last if f.normal.x * side > 0.85]
        if outer: p.inset(outer, 0.05, -0.012, PANEL, WING)
p.box((0.04,0.44), (-0.92,-0.51), (-0.77,-0.37), THIGH, mirror=True)
p.box((0.16,0.33), (-1.16,-0.88), (-0.66,-0.49), LEG, mirror=True)
p.hull([(0.09,-1.21,-0.92),(0.39,-1.21,-0.92),(0.09,-1.07,-0.92),(0.39,-1.07,-0.92),(0.36,-1.2,-0.41),(0.12,-1.2,-0.41),(0.12,-1.08,-0.41),(0.36,-1.08,-0.41)], PINK, mirror=True)
p.box((0.04,0.31), (0.63,0.97), (-1.48,-1.40), WHITE, mirror=True)
p.box((0.08,0.26), (0.66,0.89), (-1.50,-1.44), PUPIL, mirror=True)

M = orig.matrix_world.copy()
pg = p.build("PG_Traced", coll, M)
img = uv_and_paint(pg, "PG_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\pigeon_trace\PG_Painted.png"; img.file_format = "PNG"; img.save()
