# Rig, channels, library and previews

## The rig (aeresei's R6 IK/FK v2.2.2)

- Faces +Y in Blender (Roblox -Z), Z up, 1 stud = 1 unit, ground at z = 0. Right side is +X.
- Armature object `__PrimaryArmature`; visible part meshes `Torso_MBlocky`, `Head_MBlocky`, `Right Arm_MBlocky`,
  `Left Arm_MBlocky`, `Right Leg_MBlocky`, `Left Leg_MBlocky` (check the names in your file).
- Hip joints z 1.998 at x +-0.499; thigh 0.707 (knee rest z 1.291); shin 1.198 (ankle / IK target rest z 0.093);
  total leg 1.905. LowerTorso pivot z 2.177, shoulders z 3.653.
- The visible leg block follows the **shin bone**: top 0.709 above the knee, sole 1.291 below. Block depth 1 - a
  tilted block drops a corner by `0.5*|sin(tilt)|`.
- Legs switch IK/FK with the custom property `IK/FK` on objects "Left Leg"/"Right Leg" (1 = IK). Use IK; rigid FK legs
  read as Minecraft.
- The head is already world-stabilised by the rig; add only small head pitch.
- The IK knee always bends forward and snaps at extension 1.0.

## Channels (`poselib.pose`)

| channel | meaning |
|---|---|
| `torso` (LowerTorso-FK rot) | (pitch +back, yaw +left, roll +left), degrees |
| `hip` (LowerTorso-FK loc) | (x, y up, z +back) - forward is **negative z** |
| `head` | (pitch +up, yaw +left, roll) |
| `ra` / `la` | (X forward-raise: 0 down, 90 forward, 180 up, negative = back; twist; out, outward positive) |
| `rf` / `lf` | IK foot offsets (x, y forward, z = lowest edge of the block above ground after baking); `lf` is mirrored with `scaled(shift(..., H, P), -1)` |

`pose(..., stable_arms=True)` makes the arms cancel torso yaw and roll and follow only pitch.

## Bundled library (`scripts/`)

- `layers.py` - `Smooth` (Catmull-Rom keys, optional `(frame, value, slope)` pinned slope), plain lists = monotone
  Hermite (no overshoot), `sample`, `shift`, `scaled`, `Clip` (channels x 3 axes, cyclic `smooth_passes` filter).
- `poselib.py` - pose maths (`pose`, `leg_local`, `arm_local`, `mirror`).
- `ikbake.py` - `bake_ik(name, clip)`: per frame, key the pose, measure the lowest leg-block edges, move the IK
  targets until the edges match the authored foot z, re-key. For runs.
- `walkbake.py` - `bake_walk(name, clip, ext)`: `bake_ik` plus planted ankles pulled down the hip->ankle line until the
  leg reaches `ext`; fixes the bent back leg of walks. Not for crouches.
- `attacklib.py` - `stance(boss)`, `Attack(length, keys, smooth, sharp)`, `bake_attack`, `merge`.

- `rpc.py` - the socket client (`setup.md`).
- `rigidlegs.py` - `leg_lows`: the lowest corner height of each leg block from the shin bones (tilt smoothed so the
  heel/toe switch does not pop).

Run scripts from a scratch copy; renders land next to them.

## Previews

- Colours: right leg red, left leg blue, right arm coral, left arm light blue, torso yellow, head grey, ground dark.
- Cameras that worked: three-quarter yaw 72 elev 11 lens 50 width 8.5; yaw 35 elev 14 lens 50 width 8; side ortho
  yaw 90 elev 4 width 8; whole body yaw 35 elev 12 lens 50 width 11.
- GIFs at 60 fps, two views side by side for attacks, a hold on the last frame. With ffmpeg use
  `-fps_mode passthrough`.
- Name every sent version with a new prefix so old GIFs are not mistaken for new ones.
