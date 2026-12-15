# headless close-up renders of named objects: blender -b file.blend --python closeup.py -- out_prefix res focus obj1 [obj2 ...]
# focus: "all" or "head" (top-front 45% of the object). views: front, q (3/4 front-left), side (left), top. Textured EEVEE, flat studio light.
import bpy, sys, math
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
prefix, res, focus, names = a[0], int(a[1]), a[2], a[3:]
scn = bpy.context.scene
for o in scn.objects:
    o.hide_render = o.name not in names
scn.render.engine = "BLENDER_EEVEE"
scn.render.resolution_x = scn.render.resolution_y = res
scn.render.film_transparent = False
scn.view_settings.view_transform = "Standard"
w = scn.world or bpy.data.worlds.new("W"); scn.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.44, 0.48, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
sun = bpy.data.objects.new("_sun", bpy.data.lights.new("_sun", "SUN")); scn.collection.objects.link(sun)
sun.data.energy = 2.5; sun.rotation_euler = (math.radians(45), 0, math.radians(-35))
for name in names:
    o = bpy.data.objects[name]
    dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg)
    pts = [o.matrix_world @ v.co for v in ev.data.vertices]
    mn = Vector([min(p[i] for p in pts) for i in range(3)]); mx = Vector([max(p[i] for p in pts) for i in range(3)])
    if focus == "head":                       # pack animals face +Y in world here
        mn.y = mx.y - (mx.y - mn.y) * 0.45; mn.z = mn.z + (mx.z - mn.z) * 0.35
        sel = [p for p in pts if p.y >= mn.y and p.z >= mn.z]
        mn = Vector([min(p[i] for p in sel) for i in range(3)]); mx = Vector([max(p[i] for p in sel) for i in range(3)])
    c = (mn + mx) / 2; size = max(mx - mn)
    for view, d in (("front", Vector((0, 1, 0.15))), ("q", Vector((-0.8, 1, 0.35))), ("side", Vector((-1, 0, 0.05))), ("top", Vector((0, 0.2, 1)))):
        cd = bpy.data.cameras.new("c"); cd.type = "ORTHO"; cd.ortho_scale = size * 1.25
        cam = bpy.data.objects.new("c", cd); scn.collection.objects.link(cam)
        cam.location = c + d.normalized() * size * 4
        cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
        scn.camera = cam; scn.render.filepath = f"{prefix}_{name}_{focus}_{view}.png"
        bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(cam)
