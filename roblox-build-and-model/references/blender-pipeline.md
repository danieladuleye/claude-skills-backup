# Blender-to-Roblox Pipeline

Use this reference for modeling, shading, UVs, materials, pivots, export, and Studio import.

## Contents

- File setup
- Modeling workflow
- Hard-surface shading
- Organic and stylized modeling
- Low-poly modeling
- UV and texture strategies
- Materials
- Pivots and modular assets
- Export
- Studio import
- Common failures

## File setup

- Use a known unit convention and document how Blender units map to studs.
- Keep a Roblox character or dimension cage in a non-export collection.
- Name collections by role: `Reference`, `Export`, `Collision`, `Preview`, and asset families.
- Keep preview cameras, lights, grounds, and turntables outside export collections.
- Set a clear forward direction and apply it consistently across the kit.

Roblox and Blender use different up axes. Prefer the current Creator Hub workflow:

- Blender-to-Studio import: set Studio Importer `World Forward` to `Front`, `World Up` to `Top`, and `Scale Unit` to `Stud`.
- FBX export: use `Apply Scalings = FBX Unit Scale`; use a tested Z-forward/Y-up configuration for the project.
- For Studio-to-Blender reference imports, use the Creator Hub's current import-axis settings and verify with an asymmetrical test object.

Do a one-cube round trip before producing a large kit.

## Modeling workflow

1. Build a dimension cage or import the Studio greybox.
2. Block the silhouette with primitives.
3. Lock proportions and interaction points.
4. Add supporting forms and construction logic.
5. Add bevels, facets, cut lines, and tertiary detail only where visible.
6. Remove hidden or redundant geometry.
7. Prepare normals and UVs.
8. Set the logical origin/pivot.
9. Audit and export a single test asset.
10. Verify in Studio before batch export.

Apply scale before evaluating bevel widths or normal behavior.

## Hard-surface shading

For a stylized or realistic hard-surface asset:

- use real bevel geometry on exposed edges that must catch highlights
- limit bevels by angle, weight, or vertex group
- keep bevel width proportional to asset scale
- use a small segment count for graphic/chunky work and more only when the camera can see the curvature
- use Harden Normals or a controlled normal workflow when it preserves broad flat faces
- mark sharp edges and use smooth-by-angle intentionally

Inspect:

- face orientation
- pinching at multi-edge intersections
- bevel overlap
- thin sliver faces
- shading across large planar faces
- silhouette at the intended distance

Do not rely on a Weighted Normal modifier to repair broken topology. It changes shading, not geometry.

## Organic and stylized modeling

Use:

- Icospheres or low-resolution UV spheres for faceted masses
- proportional editing for broad taper and bend
- curves converted to meshes for branches, cables, horns, and handles
- lattice, simple deform, or controlled displacement for coherent exaggeration
- voxel/remesh only when its topology supports the intended static form

Preserve gesture:

- establish the primary flow line
- taper away from structural roots or grips
- cluster secondary forms
- keep negative spaces open
- vary repeated forms without changing their shared style grammar

For foliage cards:

- use alpha textures carefully
- control normals to achieve the intended lighting
- verify alpha edges and texture filtering in Studio
- reduce transparency overlap
- reserve double-sided rendering for cases with clear visual value

## Low-poly modeling

- Start from the silhouette and plane structure.
- Use the minimum segments needed for the intended contour.
- Dissolve edges that do not change silhouette, UV boundary, material boundary, deformation, or shading.
- Choose flat versus smooth shading per surface family.
- Triangulate late enough to keep editing manageable but before final triangle budgeting.
- Check the actual triangulated result; Roblox budgets triangles, not Blender quads.
- Use Decimate on imported/sculpted/dense sources only when it preserves form. Manually repair silhouette and shading afterward.

The current Roblox general specification allows no more than 20,000 triangles per individual mesh. Projects should usually set lower targets based on camera distance, reuse count, and device density.

## UV and texture strategies

### Palette atlas

Use for flat or gently graded stylized assets:

- map small UV islands to controlled color swatches or gradients
- reuse one atlas across many meshes
- keep swatches padded to avoid filtering bleed
- preserve consistent meaning for common materials

### Trim sheet

Use for modular architecture:

- reserve rows/columns for edges, panels, seams, rails, and wear bands
- avoid one-off contextual details
- keep module UV scale consistent
- reuse one SurfaceAppearance across the kit

### Tileable material

Use for broad terrain and architecture:

- keep distinctive marks evenly distributed
- avoid a large unique feature that reveals repetition
- maintain real or stylized material scale
- use small decals or props to break repetition where justified

### Unique unwrap

Use for hero props, hand-painted assets, or baked maps:

- mark seams along hidden or natural material breaks
- unwrap in logical sections
- minimize distortion
- keep padding between islands
- preserve consistent texel density
- test with a checker texture

Smart UV Project is a starting point, not a universal finish.

## Materials

Roblox supports:

- native Part materials and MaterialVariants
- basic mesh textures
- SurfaceAppearance maps for color, normal, roughness, metalness, and current emissive support

Procedural Blender node graphs do not automatically become Roblox materials. Bake or convert procedural results to supported image maps.

For PBR:

- keep albedo mostly free of baked directional light
- use normal maps for fine surface relief, not silhouette
- use roughness to describe material response
- use metalness as a material classification, not a generic shine control
- test under several lighting conditions

For stylized textures:

- paint broad value and hue variation first
- use edge accents selectively
- keep a consistent brush/noise scale
- avoid conflicting baked light directions

## Pivots and modular assets

Choose a pivot that makes placement obvious:

- floor prop: bottom contact point
- wall prop: rear mounting plane
- hanging prop: suspension point
- door/gate: hinge axis
- tool/weapon: grip or attachment reference
- modular architecture: shared lower-forward corner or declared connection origin

Keep all kit pivots consistent. A correct pivot is part of the asset, not cleanup.

## Export

Before export:

- select only intended objects
- apply required modifiers
- apply object scale
- inspect normals
- triangulate and count
- verify UVs and material slots
- verify origin and world orientation
- remove preview-only objects from the export
- keep names stable

For FBX:

- prefer current Roblox Creator Hub settings
- set Path Mode to Copy and embed supported textures when appropriate
- use FBX Unit Scale
- disable Add Leaf Bones for rigs
- export selected objects

Use glTF when it better preserves the asset's supported hierarchy/material data and the project has tested the round trip.

## Studio import

In the Importer:

- inspect hierarchy, dimensions, triangle counts, and warnings
- choose `Import Only As Model` for multi-object assets that should remain grouped
- enable `Insert Using Scene Position` only when scene coordinates are intentional
- set creator ownership correctly
- verify forward/up and Stud scale
- avoid `Merge Meshes` when separate material, collision, or customization control is required
- import one canonical repeated asset and duplicate it in Studio

After import:

- verify size with the character rig
- verify pivot and orientation
- inspect normals, UVs, textures, and material response
- configure collision and render fidelity
- anchor static assets
- keep a simple gameplay collision shell when needed
- test on a low graphics quality level

## Common failures

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Asset is huge/tiny | Unit or FBX scaling mismatch | Repeat the one-cube round trip and use current Creator Hub settings |
| Asset rotated | Forward/up mismatch | Correct Importer axes; test with asymmetrical marker |
| Faces invisible | Flipped normals or zero-thickness geometry | Recalculate outside; add thickness; inspect face orientation |
| Lumpy hard surface | Unapplied scale, smooth shading, or bad topology | Apply scale; mark sharp; revise normals/topology |
| Texture missing | Unsupported/procedural material or unembedded image | Bake/export supported maps and reconnect in Studio |
| Blurry alpha edge | Filtering/bleed or low resolution | Add padding, fix alpha edge colors, test import |
| Doorway collision blocked | Visual mesh collision too coarse | Use separate collision Parts or an appropriate fidelity |
| Repeated asset performs poorly | Same source imported repeatedly with unique IDs | Import once, duplicate in Studio, and share textures |
| Decimated mesh looks melted | Automatic reduction damaged silhouette/planes | Rebuild or manually retopologize important areas |

