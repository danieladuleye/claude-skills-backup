---
name: roblox-build-and-model
description: Design, build, revise, export, import, and visually validate Roblox environments, structures, props, and model kits made with Studio parts, CSG, terrain, Blender meshes, or hybrid workflows. Use for Roblox building, worldbuilding, architecture, environment art, Blender-to-Roblox modeling, modular kits, classic/studded builds, blocky or voxel work, low-poly, stylized, cartoony, hand-painted, realistic/PBR, retro/PS1, sci-fi, organic, and mixed art styles; also use for scale, pivots, collisions, optimization, import troubleshooting, and style matching.
---

# Roblox Build and Model

Create assets that read clearly in play, obey an explicit art direction, fit Roblox's technical constraints, and survive import, collision, performance, and multi-angle visual checks.

## Start with a build contract

Before creating geometry, record:

- deliverable: prop, structure, modular kit, terrain, set, map, or full environment
- production path: Studio parts, CSG, Blender mesh, terrain, or hybrid
- reference target: supplied images, named game, historical Roblox era, or a new direction
- player scale and critical dimensions in studs
- camera distance and expected viewing angles
- gameplay surfaces, openings, paths, hitboxes, and interaction points
- target devices and expected object density
- style contract:
  - silhouette and shape language
  - literal versus exaggerated proportions
  - sharp, stepped, chamfered, beveled, or rounded edges
  - grid and rotation discipline
  - palette and value grouping
  - surface treatment: native materials, palette texture, hand-painted texture, trim sheet, or PBR
  - detail scale and density
  - lighting intent
  - repetition and variation rules

Read [references/style-grammars.md](references/style-grammars.md) when choosing or matching a visual style. Do not use "low poly" as a complete style description; it is primarily a geometry constraint.

Read [references/measured-place-studies.md](references/measured-place-studies.md) for starting numbers rather than inventing them: wall thickness, story heights, roof pitches, eave overhang, palette width, collision and shadow shares, and the stud surface law. Those values were measured from a 65,000-part reference corpus and three completed builds, and they include a worked accepted-versus-rejected comparison.

## Choose the production path deliberately

Use Studio Parts, WedgeParts, and CornerWedgeParts when:

- dimensions, collision, interaction, or layout need rapid in-engine iteration
- the design is rectilinear, classic, studded, blocky, modular, or intentionally Roblox-native
- surfaces benefit from native materials or easy recoloring
- gameplay shells must remain separate from visual detail

Use CSG when a small number of booleans produces a useful Studio-native shape. Keep source operands recoverable until approval. Avoid stacking complex unions as a substitute for controlled mesh topology.

Use Blender when:

- silhouette, organic form, bevels, normals, UVs, texture baking, or repeated prop production matters
- the same detail would require many tiny parts
- a reusable prop or modular mesh kit is needed

Use Terrain for broad organic landforms and material blending. Use meshes or parts for deliberate silhouettes, cliffs, roots, paths, retaining walls, and focal formations when Terrain alone cannot hold the art direction.

Prefer hybrid construction for most polished games: gameplay-scale architecture and collision in Studio; distinctive props, organic shapes, and repeated detail in Blender.

Read [references/studio-worldbuilding.md](references/studio-worldbuilding.md) for part construction, modularity, terrain, layout, and scene organization. Read [references/blender-pipeline.md](references/blender-pipeline.md) before creating or exporting meshes.

## Build in passes

1. Inspect the exact place, neighboring assets, game scale, lighting, hierarchy, collision groups, and performance context.
2. Collect form references and style references separately. Extract rules; do not merely copy decoration.
3. Write the build and style contracts.
4. Greybox with simple shapes. Validate footprint, circulation, sight lines, camera readability, and interaction before polishing.
5. Establish large, medium, and small forms:
   - large forms define identity and gameplay
   - medium forms explain construction and rhythm
   - small forms reinforce focal areas and material scale
6. Create one canonical prop or module. Verify it before cloning or producing variants.
7. Apply the style pass using the chosen grammar. Preserve coherent edge, palette, surface, and detail rules across every asset.
8. Add controlled variation through transforms, swappable modules, palette shifts, damage states, or prop dressing. Preserve shared mesh and texture IDs when possible.
9. Configure pivots, names, folders, anchoring, collision, rendering, and packaging.
10. Inspect from front, rear, both obliques, above, gameplay camera height, and the intended maximum viewing distance.
11. Playtest and profile on a baseline device or representative low-quality setting.
12. Iterate on the largest visual or gameplay weakness first.

Do not use lighting to rescue weak geometry. Check the asset under neutral/default lighting, then light it for the intended mood.

## Studio construction rules

- Work in local coordinates and use a stable model pivot.
- Keep one canonical version of repeated geometry.
- Use grid increments derived from the smallest module.
- Keep architecture divisible by the kit unit so rotated modules remain aligned.
- Use a Roblox avatar or the project's real character rig for scale.
- Build dedicated, simple collision shells when visual geometry is irregular.
- Make cosmetic detail non-collidable and disable touch/query when it has no gameplay role.
- Anchor static environment art.
- Keep hierarchy semantic: `Shell`, `Roof`, `Modules`, `Props`, `Accents`, `Collision`, and `FX` as applicable.
- Concentrate detail at entrances, corners, silhouette breaks, interaction points, and story beats.
- Treat rear and side elevations as designed surfaces.
- Avoid z-fighting, coplanar overlays, open seams, floating trim, buried props, and accidental scripts.
- Keep historical classic/studded builds era-aware; surface placement, BrickColors, materials, grid size, and rotation limits are part of the style.

## Blender asset rules

- Model at a known stud scale and keep a Roblox character reference in the file when scale is uncertain.
- Apply object scale before bevel, normal, UV, and export decisions.
- Spend triangles on silhouette and shading transitions visible at gameplay distance.
- Keep hard-surface bevel widths consistent with the style and physical scale.
- Choose flat shading, smooth-by-angle, marked sharp edges, or weighted normals intentionally.
- Recalculate outside normals and inspect face orientation.
- Keep geometry watertight and give visible surfaces thickness where Roblox requires it.
- Avoid N-gons in export geometry; triangulate intentionally near the end.
- Keep each individual mesh at or below Roblox's current 20,000-triangle limit. Treat lower budgets as project targets, not platform facts.
- UV unwrap textured meshes. Use shared palette atlases, trim sheets, or tileable materials when the style permits.
- Bake procedural Blender materials before expecting them to appear in Roblox.
- Apply or explicitly preserve modifiers before export.
- Use logical pivots: bottom for floor props, rear face for wall props, hinge for doors, grip/attachment point for tools, and a shared corner/origin for modular kits.
- Export selected assets, embed supported textures when appropriate, and verify orientation and scale in Studio's Importer.
- Import repeated assets once and duplicate them in Studio to preserve instancing opportunities.

Run `scripts/audit_blender_asset.py` through Blender before final export when a `.blend` file is available.

## Style fidelity rules

- Describe the target as a grammar, not a mood word.
- Match silhouette, proportion, edge rhythm, material response, palette/value structure, and detail frequency before matching tiny motifs.
- Distinguish authentic historical recreation from neo-classic reinterpretation.
- Avoid indiscriminate stud textures. Use surfaces according to the chosen era or a declared neo-classic rule.
- Avoid using Decimate as the primary way to create a low-poly style. Design the silhouette and planes first; use decimation only when it preserves them.
- Avoid making every stylized asset rounded, pastel, and textureless. Stylized art can be angular, hand-painted, graphic, chunky, elegant, rough, or realistic in material while exaggerated in form.
- Keep voxel art on a declared grid. At large scale, combine cells into chunks or meshes instead of creating one interactive Part per visible voxel.
- For realism, prioritize correct proportion, bevel scale, roughness/material response, motivated light, and consistent texel density before adding more props.

## Performance and gameplay validation

Read [references/performance-qa.md](references/performance-qa.md) before finalizing a dense environment or imported asset.

At minimum, verify:

- unique versus reused mesh and texture IDs
- triangle counts per mesh and visible scene density
- draw calls on the baseline device
- `RenderFidelity`, `CollisionFidelity`, shadows, transparency, and unnecessary decals
- `CanCollide`, `CanTouch`, and `CanQuery`
- streaming and model level-of-detail strategy for large worlds
- doorways, stairs, ramps, cover, navigation, projectiles, and camera clearance
- frame-time consistency rather than only average FPS

Run `scripts/audit_studio_build.luau` in Studio Edit mode on the selected model, or on Workspace when nothing is selected, for a read-only hierarchy/property audit. Follow it with Render Stats, MicroProfiler, device testing, and visual review; the script cannot measure triangles or draw calls.

Run `scripts/probe_build_gaps.luau` to find holes that a property audit cannot see. It ray-probes the shell: every column enclosed by walls must have a roof above and a floor below. Scope it to the architecture via `SHELL_HINTS` and give it real `FLOOR_DATUMS`; pointed at landscape folders it reports the inside of fountain basins and planters as holes. Treat its counters, not a screenshot, as the evidence that a build has no gaps.

Never claim that parts, unions, or meshes are categorically faster. Measure the real scene and preserve the simplest representation that meets the visual and gameplay requirement.

## Visual review

Capture clean comparisons with equivalent camera, lighting, and graphics settings. Judge:

- silhouette at thumbnail and gameplay distance
- scale relative to the player
- large/medium/small hierarchy
- focal point and visual path
- color and value grouping
- material readability
- repeated-pattern visibility
- unintended tangencies, seams, intersections, and shading artifacts
- consistency with neighboring assets
- readability at low graphics quality

Use the evaluation rubric in [references/training-curriculum.md](references/training-curriculum.md) when practicing or comparing variants.

## Progressive references

- Calibrated defaults measured from real places: [references/measured-place-studies.md](references/measured-place-studies.md)
- Style selection or matching: [references/style-grammars.md](references/style-grammars.md)
- Studio parts, modular kits, terrain, layouts: [references/studio-worldbuilding.md](references/studio-worldbuilding.md)
- Blender modeling, UVs, materials, export/import: [references/blender-pipeline.md](references/blender-pipeline.md)
- Optimization, collisions, profiling, QA: [references/performance-qa.md](references/performance-qa.md)
- Exercises and scoring: [references/training-curriculum.md](references/training-curriculum.md)
- Research provenance and source quality: [references/sources.md](references/sources.md)

## Handoff

Report:

- what was created or changed
- production path and style contract
- dimensions, pivot, hierarchy, and reusable modules
- triangles, materials/textures, and collision strategy
- export/import settings
- visual and gameplay checks performed
- known tradeoffs or remaining risks
