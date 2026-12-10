import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
orig = bpy.data.objects["Animalfrog1"]
coll = bpy.data.collections.get("Frog_Trace") or bpy.data.collections.new("Frog_Trace")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

DARK = "#3a6820"; MID = "#4b7c2c"; LIGHT = "#7aa257"; FOOT = "#a9c78d"; WHITE = "#f2f2f2"; PUPIL = "#181818"; NOSE = "#22401a"
p = Pet()
p.prism_x([(0.09,-0.61),(0.09,0.14),(-0.08,0.65),(-0.77,0.65),(-0.77,-0.34),(-0.5,-0.61)], -0.43, 0.43, MID)
body = list(p.bm.faces)
for f in body:
    if f.normal.z < -0.5: p._tag([f], LIGHT)          # lighter throat on the front face
p.hull(sym([(0.36,-0.81,0.48),(0.36,-0.09,0.48),(0.16,-0.61,0.86),(0.16,-0.3,0.86)]), DARK)     # rump bump
p.box((-0.44,0.44), (0.08,0.54), (-0.85,0.04), DARK)                                              # head
p.box((-0.41,0.41), (-0.14,0.07), (-0.82,0.01), LIGHT)                                            # jaw (gap above = mouth)
p.box((0.05,0.42), (0.42,0.89), (-0.41,-0.25), DARK, mirror=True)                                 # eye bumps
p.box((0.08,0.39), (0.46,0.85), (-0.49,-0.39), WHITE, mirror=True)
p.box((0.12,0.33), (0.5,0.76), (-0.51,-0.44), PUPIL, mirror=True)
p.box((0.11,0.22), (0.27,0.4), (-0.86,-0.83), NOSE, mirror=True)
# front legs: bent, two convex halves
up = [(-0.09,-0.58),(-0.33,-0.54),(0.02,-0.48),(-0.57,-0.47),(-0.57,-0.26),(-0.05,-0.18),(-0.33,-0.17)]
lo = [(-0.57,-0.47),(-0.8,-0.49),(-0.8,-0.31),(-0.57,-0.26)]
for prof in (up, lo):
    p.hull([(x, y, z) for x in (0.36, 0.63) for y, z in prof], MID, mirror=True)
p.box((0.33,0.64), (-0.89,-0.79), (-0.64,-0.26), FOOT, mirror=True)                              # front feet
# back legs: chunky tapered thighs + pointed feet
p.hull([(0.41,-0.33,0.16),(0.71,-0.33,0.16),(0.46,-0.7,0.21),(0.66,-0.7,0.21),(0.41,-0.11,0.21),(0.71,-0.11,0.21),(0.46,-0.78,0.23),(0.66,-0.78,0.23),
        (0.43,-0.53,0.27),(0.69,-0.53,0.27),(0.46,-0.78,0.52),(0.66,-0.78,0.52),(0.41,-0.09,0.54),(0.71,-0.09,0.54),(0.43,-0.53,0.64),(0.69,-0.53,0.64),
        (0.41,-0.33,0.65),(0.71,-0.33,0.65)], MID, mirror=True)
p.hull([(0.56,-0.89,0.06),(0.56,-0.77,0.06),(0.43,-0.89,0.1),(0.7,-0.89,0.1),(0.43,-0.77,0.1),(0.7,-0.77,0.1),(0.44,-0.89,0.55),(0.68,-0.89,0.55),(0.44,-0.77,0.55),(0.68,-0.77,0.55)], FOOT, mirror=True)

M = orig.matrix_world.copy(); M.translation.x += 3.2
fr = p.build("FR_Traced", coll, M)
img = uv_and_paint(fr, "FR_Painted")
img.filepath_raw = r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\frog_trace\FR_Painted.png"; img.file_format = "PNG"; img.save()
