---
name: roblox-pet-modelling
description: Model, texture, rig and animate blocky Roblox pack-style pets (Daniel's BrainrotPack / Animals style) in Blender through the Blender MCP. Use when tracing a pack animal 1:1, designing a new custom animal in the same style, fixing pet rigs or animations, or texturing pets. Contains the petlib kit, the auto-trace, worked build/rig examples for 13 animals, and the rules learned the hard way.
---

# Roblox pack-style pets

Canonical scene: `C:\Users\Eriol\Videos\brainrot_reverse_engineer\brainrot_study.blend` (one row per animal: original, idle, move).
Kit: `scripts/petlib.py` (Pet builder, painted texture bake, actions), `scripts/autotrace.py` (trace a pack model).
Examples: `examples/*_build.py`, `*_rig.py`. Load in Blender with `exec(open(path).read())`.

## Pack frame
Local Y is up, -Z is forward, the object matrix has a 90 degree X rotation. Build every part in this frame, copy the reference
object's matrix, and offset X. Ground = lowest vertex.

## Tracing a pack animal (target: mean error under 0.005)
1. Render 6 angles of the original. Weld (remove_doubles 0.003) and list connected components with points and sampled colours.
2. Rebuild each component with your own primitives:
   - convex part: `p.hull(points)`
   - bent part (tail, neck, beak, limb): a chain of hulls between consecutive cross-sections
   - thin plate (membrane, fin, spiral, ear): its real outline = the boundary loop of the big cap faces, then extrude
   - notched or overhanging part (split muzzle, brow over nostrils): split hulls
   - a part that is not convex in a way that matters (finger frames): rebuild from its own polygons (`autotrace` does this when
     hull face centres are more than 0.06 from the original surface)
3. `measure()` checks vertex distance only. It cannot see a hull filling a concavity, so ALWAYS check renders as well.
4. Split heights with a tolerance (q.y <= -1.27, not -1.28). Rounded coordinates once dropped a whole shin.
5. Sample colours from their texture per part. Guessed palettes come out too light or grey.

## Custom animals (no source model)
- Before building: render the 2-3 closest pack animals and list their construction, AND look at reference photos.
  Never invent proportions. Penguins v1-v3 failed for this reason; v4 built on the owl/chicken construction worked.
- Pack grammar:
  - big head block, about 1/3 of the height, tapered (owl/parrot), not a plain box
  - eyes on the head front: a white plate 0.02 proud with a black square pupil proud of the plate (chicken)
  - mouths are real jaw gaps; colour splits are knife cuts; panels are insets
  - zig-zag hair tufts in a second tone (llama); split toes
- Copy the reference's piece constructions (beak, feet, eyes) rather than designing details yourself.
- **Choose the closest pack animal by BUILD, not by family.** Examples: a fennec goes on the slim CAT, not the chunky wolf; a platypus goes on the low splay-legged TURTLE.
  Measure its parts with `parts_dump.py` (welded components, bbox, points, sampled colour) and start from those numbers.
- **Write the design file first**, then build (examples: `walk_fix/FENNEC_DESIGN.md`, `PLATYPUS_DESIGN.md`, `examples/PIG_DESIGN.md`).
- **Paint like the pack: flat per face.** Their textures give each face one tone (tops lighter, undersides darker) plus a thin light rim.
  Write a per-face normal tone into `partcol` (`pack_tone`, in `walk_fix/fennec_v4_build.py`), then call `uv_and_paint(painted="flat", rim=True)`.
  The AO "painted" mode smudges overlapping blocks into blotches.
- Split toes are their own islands. `add_level_paws` now takes every piece that touches the ground as the paw; before, the toes stayed on the shin and swung off.

## Texture
`uv_and_paint(ob, name)`, painted mode:
- per-part top-to-bottom gradient, plus AO, plus warm lights and cool shadows
- shading normalised so the chosen colour is the average
- no grain on whites
Float bakes are linear and must be converted to sRGB, otherwise everything turns rusty.

## Rig
- Make bones and weights per island centroid. Then verify: every face part must follow the head (0 stray verts). Skulls fused
  into the torso need a positional head blend.
- Measure every axis in code (`best_axis`: rotate 25 degrees on each axis and keep the one that moves the tip most in the
  wanted direction). Track the TIP, not the centroid, or you pick a twist.
- Joints:
  - Pivot exactly at the centre of the shared vertex ring between the two pieces (measure it). An off-centre knee tears the leg.
  - Blend only a narrow band at the ring (about 0.08).
- Wings hinge on the top inner edge and get a LIMIT_ROTATION so they can never enter the body.
- The mesh must stay aligned to its rig. If someone moves a mesh, reset `mesh.matrix_world = rig.matrix_world`.

## Animation (per species, never one template)
- Legs need knees: during the swing the lower limb folds (sine over about 85% of the swing). During stance the leg sweeps back
  with LINEAR interpolation so the planted foot does not slide.
- Ground-lock every looping move AND idle: key the root height per frame so the lowest point is exactly 0.
- Weight shift happens BEFORE a leg lifts. Overlap: the head lags the body; tails are an S-wave with the tip lagging.
- Species behaviour:
  - chicken: hold-and-thrust head
  - pigeon: head bob
  - camel: pace (same-side legs together) and chewing
  - whale: vertical fluke beat
  - fish: floats, wave from the body, fins in sync
  - frog: hop with landing squash
  - seal: galumph wave, flipper clap
  - snail: muscle-wave crawl, shy stalk retract
  - koala: nod off, then jolt awake
  - gorilla: knuckle-walk, chest-beat with elbows
  - lion: lateral-sequence prowl, punchy roar, paw lick
  - bat: FLY and HOVER, not a walk
- Fliers and swimmers hover (root raised) instead of walking.

## Make every pet our own (Daniel, 2026-12-10)
Traces are for LEARNING the pack's construction. Anything we keep or ship must not be a 1:1 copy of the pack creator's work (legal risk). After the faithful trace + study, make an "own" version per animal: change proportions (head/body/leg ratios), re-cut the silhouette, redesign signature details (ears, horns, tails, markings, eye shape), use our own palette and our own painted texture (no projected/copied pixels from their texture). Keep the pack STYLE, change the DESIGN. The traced copies stay as study reference only, never exported.

## Alternate pack and custom animals (Daniel, 2026-12-10)
Interleave: after a pack animal, do one NOT in the pack (own design built on the closest pack animal's construction + real reference study), then a pack one, and so on. Don't neglect this; he won't keep reminding. Design changes must be real geometry changes (new parts, re-cut shapes, bent/segmented forms), never just a rotated or scaled existing piece - that reads as a bug, not a design.

## Legs need joints
Every walking pet gets knee/wrist/hock joints: petlib add_joint(mesh, rig, 'fleg_L', 'fshin_L', cut_y) per leg per mesh, then fold the lower bone during swing (paw back), straight in stance. One-piece rigid legs read stiff (Daniel, 2026-12-10).

## Walks use IK + level paws (2026-12-10)
Never FK-swing rigid legs + ground-lock the root (jittery, paws tilt/slide/sink). Do: add_joint per leg -> add_leg_ik (measures pole angles) -> add_level_paws (paw = own bone copying the unrotated ik target) -> ik_walk (planted stance, arcing swing, toe curl, small double bob). Check: lowest point = 0 every frame.

## CORRECTION 2026-12-10: walks = fk_walk, NOT ik_walk
Daniel rejected the IK walks as wobbly (knees flex under the body bob while planted). The look he approves (lion/camel/ostrich) is FK: leg swings stiff from the hip, straight while planted, lower joint folds only in the air. Use petlib fk_walk. Keep add_joint (narrow zone) + add_level_paws, and the ankle MUST sit straight under the knee (pack paws stick forward; ankle at the paw centre tilts the shin and the paw swings off sideways + sinks). Always check: lowest point = 0 every frame, and a side-on legs close-up strip.
