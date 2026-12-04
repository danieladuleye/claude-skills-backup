---
name: roblox-build-polished-structures
description: Design, construct, revise, and visually verify polished Roblox Studio structures made from Parts, WedgeParts, and CornerWedgeParts. Use for buildings, bases, lairs, towers, gates, façades, plot structures, modular architecture, footprint or hitbox fitting, material normalization, gap cleanup, collision setup, and requests to make an existing Roblox build larger, less bland, more intricate, or better aligned with a game's visual language.
---

# Roblox Polished Structure Builder

Build architecture as designed massing, not as a pile of decorated boxes. Preserve the game's established scale, palette, readability, and gameplay clearances.

For calibrated starting numbers -- wall thickness, story heights, roof pitches, eave overhang, palette width, collision and shadow shares, the stud surface law, and a worked accepted-versus-rejected comparison -- read [measured-place-studies.md](../roblox-build-and-model/references/measured-place-studies.md). Verify finished geometry with `../roblox-build-and-model/scripts/probe_build_gaps.luau` rather than by eye.

## Workflow

1. Identify and activate the exact Studio place before modifying anything.
2. Inspect the target, neighboring builds, camera distance, plot bounds, hitboxes, local axes, materials, and collision rules.
3. Record the original footprint, pivot, orientation, hierarchy, and gameplay interfaces that must survive.
4. Define the silhouette in local space:
   - Establish front, back, left, right, and ground level.
   - Set exact façade, rear, and side extents.
   - Keep a readable large/medium/small shape hierarchy.
   - Make intentional asymmetry only when it strengthens the theme.
5. Construct one canonical template, inspect it, then clone or transform it to repeated plots.
6. Close visible structural gaps with WedgeParts or CornerWedgeParts. Do not hide open seams with oversized trim.
7. Normalize materials and collision properties.
8. Verify from front, rear, both obliques, and aerial views; run the gap probe; then playtest gameplay contact points.
9. Return Studio to Edit mode and report concrete measurements and checks.

## Shape Standards

- Start with a dominant mass, one or two supporting volumes, and a clear focal entrance.
- Use setbacks, buttresses, parapets, framed recesses, roof tiers, vents, ribs, and inset panels to create depth.
- Avoid uniform detail density. Concentrate detail around entrances, corners, roof breaks, and silhouette transitions.
- Use wedges for sloped shoulders, roof closures, buttress transitions, ramps, and triangular voids.
- Mirror repeated geometry through local transforms, not copied world coordinates.
- Keep thin cosmetic parts slightly offset from their supporting face to prevent z-fighting.
- Make back and side elevations intentional; never leave them as blank extrusions.
- Prefer a smaller number of strong shapes over many tiny parts that disappear at gameplay distance.

## Footprints and Hitboxes

- Treat the intended architectural shell and its gameplay hitbox as one design problem.
- Calculate both in the model's local coordinate system.
- Distinguish shell bounds from stairs, antennas, signs, particles, and decorative overhangs.
- If a structure must fit its hitbox, derive the hitbox from the shell extents:
  - `size = maxExtent - minExtent`
  - `localCenter = (minExtent + maxExtent) / 2`
  - `worldCFrame = modelPivot * CFrame.new(localCenter)`
- Keep front-facing gameplay contact surfaces where pathing or targeting expects them. Add depth toward the rear when expanding a structure unless the gameplay approach is also being redesigned.
- Use dedicated actor collision groups for heroes, enemies, and units. Do not solve actor overlap by enlarging architectural hitboxes.
- Keep cosmetic trim non-collidable. Keep walkable or blocking shell parts collidable only when gameplay requires it.

## Materials

- Honor the project's declared material contract exactly.
- When the contract is `Plastic` with material variant `Universal`, ensure `MaterialService.Universal` exists with `BaseMaterial = Plastic`, then set every built BasePart to:
  - `Material = Enum.Material.Plastic`
  - `MaterialVariant = "Universal"`
- Use color, value contrast, and layered geometry for visual separation when all parts share one material.
- Audit descendants after cloning; do not assume inherited-looking parts have the correct variant.

## Studio Editing Discipline

- Use undo waypoints around a substantial rebuild.
- Replace only the named structure and preserve unrelated user work.
- Keep one canonical model with a stable pivot and organized folders such as `Shell`, `Roof`, `Details`, `Accents`, and `Collision`.
- Anchor static architecture and remove accidental scripts, constraints, unanchored parts, and staging templates.
- Use document-aware script editing for script source. Use scene execution for deterministic instance construction and property edits.
- Before playtesting, verify counts, bounds, materials, anchoring, scripts, and collision settings with an audit command.

## Visual and Gameplay QA

- Capture clean screenshots with gameplay UI temporarily hidden when necessary, restoring its prior state afterward.
- Inspect:
  - front silhouette and entrance readability
  - rear depth and side articulation
  - wedge orientation and sealed seams
  - floating, buried, overlapping, or z-fighting parts
  - plot symmetry and rotated clone alignment
  - hitbox center and dimensions against shell extents
- Playtest path approach, targeting, projectile impact, camera readability, and actor collision.
- Treat pre-existing console warnings separately from regressions introduced by the build.
- Iterate when screenshots expose weak massing or gaps; do not accept a technically valid but visually bland result.
