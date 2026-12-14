# Setup

## Blender and the rig

- Blender 4.x or 5.x (developed on 5.2 LTS).
- The rig: **"R6 IK/FK Blender Rig" v2.2.2 by aeresei** (Roblox DevForum). Open it, then save a working copy as the
  game's animation `.blend`. Credit aeresei if you share renders or files made with it.
- In that file, give the six visible part meshes preview materials on **slot 0** (slot 1 is ignored and renders grey),
  add a dark ground plane in the visible collection, and use Workbench with `color_type = MATERIAL`.
- Python with Pillow for preview sheets and GIFs.

## The socket add-on

The scripts talk to Blender over a local socket: `127.0.0.1:8765`, each message a 4-byte big-endian length followed by
JSON `{"request_id", "cmd", "args", "timeout_seconds"}`, reply `{"status": "ok", "result": ...}` or an error. The
original setup used the "Blender AI MCP" add-on, which runs such a server and lets you register extra handlers; any
add-on that does the same works. New handlers need a Blender restart.

The library expects these narrow commands (plain data in, plain data out, nothing that evaluates caller code). If
they are missing, implement them as a small handlers module and register each one:

| command | does |
|---|---|
| `anim.open_blend(filepath)` / `anim.save_blend(filepath)` | open / save-as (absolute `.blend` path) |
| `anim.new_action(armature, name, frame_start, frame_end, fps=60)` | create or replace an action and assign it |
| `anim.use_action(armature, name)` | switch the active action |
| `anim.reset_pose(armature)` | all pose bones to rest |
| `anim.key_pose(armature, frame, bones={bone: {rot: [x,y,z] deg, loc: [x,y,z]}}, interpolation)` | key one frame |
| `anim.finalize_action(armature, cyclic)` | auto-clamped handles, Cycles modifier when cyclic |
| `anim.set_object_property(object_name, key, value)` | set a custom property, e.g. `IK/FK` |
| `anim.get_pose_info(armature, bones, frame)` | world head/tail and local rot/loc of bones at a frame |
| `anim.pose_track(armature, bones, frames)` | world head/tail of bones for many frames, keyed by frame string |
| `anim.object_track(objects, frames)` | flat world 4x4 matrices of objects per frame (the exporter) |
| `anim.render_frames(frames, out_dir, view, size, target_height, frame_width, yaw, elevation, lens)` | Workbench PNGs from a temporary camera; returns `{"written": [paths]}` |
| `anim.sync_preview_colors(prefix)` | copy material base colour to viewport colour |

The bundled `scripts/rpc.py` exposes `call(cmd, timeout=600, **args)` over that protocol.
