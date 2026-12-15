# blender -b file --python anim_frames.py -- prefix res view obj f1 f2 ... : textured EEVEE frames of one deformed mesh,
# camera fixed on the rest-pose bounds so motion is visible. views: side, q, front
import bpy, sys, math
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]
prefix, res, view, name, frames = a[0], int(a[1]), a[2], a[3], [int(x) for x in a[4:]]
scn = bpy.context.scene; o = bpy.data.objects[name]
for x in scn.objects: x.hide_render = x is not o
scn.render.engine = "BLENDER_EEVEE"; scn.render.resolution_x = scn.render.resolution_y = res
scn.view_settings.view_transform = "Standard"
w = scn.world; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.44, 0.48, 1)
sun = bpy.data.objects.new("_sun", bpy.data.lights.new("_sun", "SUN")); scn.collection.objects.link(sun)
sun.data.energy = 2.5; sun.rotation_euler = (math.radians(45), 0, math.radians(-35))
pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
c = sum(pts, Vector()) / 8; size = max((max(p[i] for p in pts) - min(p[i] for p in pts)) for i in range(3))
d = {"side": Vector((-1, 0, 0.05)), "q": Vector((-0.8, 1, 0.35)), "front": Vector((0, 1, 0.15))}[view]
cd = bpy.data.cameras.new("c"); cd.type = "ORTHO"; cd.ortho_scale = size * 1.3
cam = bpy.data.objects.new("c", cd); scn.collection.objects.link(cam)
cam.location = c + d.normalized() * size * 4; cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler(); scn.camera = cam
for f in frames:
    scn.frame_set(f); scn.render.filepath = f"{prefix}_{view}_{f:03d}.png"; bpy.ops.render.render(write_still=True)
