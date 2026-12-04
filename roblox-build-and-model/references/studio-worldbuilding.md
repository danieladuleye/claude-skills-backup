# Studio Building and Worldbuilding

Use this reference for parts, CSG, terrain, modular kits, layout, and Roblox scene organization.

## Contents

- Reference and planning
- Scale
- Greyboxing
- Part construction
- Curves and wedges
- CSG
- Modular kits
- Terrain and natural environments
- Detail and composition
- Scene organization
- Hybrid Studio/Blender workflow

## Reference and planning

Collect two kinds of reference:

- form reference: proportion, construction, anatomy, layout, and physical details
- style reference: palette, edge language, texture treatment, lighting, and abstraction

Extract a short rule set from the references. A mood board is useful only when it changes decisions.

For maps, define:

- player goals and route hierarchy
- landmarks and orientation cues
- sight lines and engagement distances
- peaks, valleys, cover, choke points, and alternate routes
- interactable surfaces and camera clearance
- visual focal points from expected entrances

## Scale

- Place the game's real character rig in the scene.
- Define a door, stair, corridor, counter, cover, and interaction-height standard.
- Preserve gameplay measurements even when visual proportions are exaggerated.
- Distinguish visual shell bounds from steps, signs, antennas, foliage, particles, and collision shells.
- Test camera clipping and readable detail at actual gameplay FOV.

## Greyboxing

Greybox before polishing:

1. Build floor, wall, and major elevation masses with Parts and WedgeParts.
2. Color-code areas only when it helps navigation or team orientation.
3. Walk every route and test the intended game loop.
4. Check choice overload, bottlenecks, dominant sight lines, shortcuts, dead space, and camera problems.
5. Revise until layout changes are cheap.
6. Replace or convert greybox geometry with canonical modules and polished assets.
7. Remove hidden or redundant greybox geometry after replacement.

For a prop or structure, greyboxing still applies: establish bounding box, silhouette, grip/contact points, openings, and pivot before detail.

## Part construction

Work large to small:

- dominant mass
- supporting volumes
- silhouette breaks and focal feature
- structural frames, recesses, roof tiers, buttresses, supports
- trim and accents

Use Parts for clean structural planes and WedgeParts or CornerWedgeParts for roofs, shoulders, ramps, facets, and seam closures.

Keep transform discipline:

- choose move and rotation increments from the style contract
- use local axes
- duplicate from a verified canonical element
- mirror with transforms rather than hand-entered world positions
- move the pivot to the logical placement or rotation point
- distinguish the structural grid from narrowly scoped surface offsets; record both
- compute radial and mirrored layouts from a shared local origin instead of eye-aligning world positions
- keep non-90-degree exceptions tied to visible hinge, slope, or radial construction logic

Avoid:

- detail evenly spread over every surface
- hundreds of tiny parts that disappear at gameplay distance
- coplanar trim and z-fighting
- open triangular seams
- inconsistent wall thickness
- blank side/rear elevations
- floating or buried modules

## Openings and shell closure

- Build window and door bays as actual openings with lower, upper, and side wall segments. Do not paste transparent panes or doors over a fully solid wall.
- Check the shell from inside as well as outside. Atriums, stairwells, roof gaps, and upper rear elevations can expose missing wall sections that exterior beauty shots hide.
- Make visual state agree with collision. A non-colliding gate should read as open; a visually closed gate should block or animate.
- For a multi-story structure, test every vertical transition in stages: approach, first step, mid-flight, landing, and departure. A one-shot path request can fail even when each physical transition works.
- After procedural construction, audit for exact duplicate transforms, zero-size parts, off-grid structural parts, and off-axis architecture outside declared exceptions.

## Curves and wedges

Choose the curve language:

- strict block: step the curve on the grid
- faceted stylized: use a small number of deliberate segments
- smooth architecture: use a reusable radial module or Blender mesh

For radial part construction:

1. Define center, radius, segment count, and local forward direction.
2. Build one segment at a known angle.
3. Rotate duplicates around the shared center.
4. Close residual gaps with correctly oriented wedges or a final custom segment.
5. Inspect normals/surfaces and collision at the seam.

Do not hide bad math with oversized trim.

## CSG

Use Union, Intersect, and Negate when they solve a small, controlled shape problem.

- Keep source operands until the design is approved.
- Prefer simple watertight operands.
- Inspect generated shading, materials, collision, and triangle density.
- Set `UsePartColor` or material/color properties intentionally.
- Avoid repeatedly unioning already complex results.
- Do not assume a union is more performant than the source parts or a mesh; profile it.
- For a frequently reused complex object, consider rebuilding clean topology in Blender.

## Modular kits

A modular kit needs:

- a smallest grid unit
- dimensions divisible by that unit
- consistent forward and up axes
- consistent corner, bottom, or connection pivots
- naming that communicates role and variant
- straight, inside-corner, outside-corner, end-cap, opening, elevation, and transition pieces as needed

Recommended workflow:

1. Derive the kit from the verified greybox.
2. Make one canonical wall/floor/trim bay.
3. Test rotation, mirroring, and snapping.
4. Create variants by swapping controlled submodules.
5. Assemble a short test corridor or facade before producing the full kit.
6. Remove hidden geometry only after adjacency rules are stable.
7. Reuse mesh and texture IDs.

Use a kit matrix:

| Family | Required pieces |
| --- | --- |
| Wall | straight, end, inside corner, outside corner |
| Opening | door, wide door, window, service opening |
| Elevation | stair/ramp bay, upper transition, lower transition |
| Trim | straight, corner, cap, broken/damaged |
| Floor/roof | center, edge, corner, slope, drain/opening |

## Terrain and natural environments

Build natural scenes in layers:

1. block broad landforms
2. establish playable paths and boundaries
3. smooth or erode only where the style needs it
4. paint broad material regions
5. define cliff edges, banks, or roots with large repeated assets
6. add medium overlaps and transitions
7. add sparse small accents

Placement rules:

- use large rocks to define the formation, then medium and small rocks to normalize transitions
- rotate and scale shared assets to reveal different silhouettes
- cluster trees and plants according to exposure, moisture, slope, or story
- protect paths, jump arcs, and camera lines
- avoid identical repeated orientation
- avoid uniform random scatter

Terrain is not automatically free. Profile voxel memory, rendering, water, and object density. Do not hollow terrain blindly; measure the result.

## Detail and composition

Use a large/medium/small hierarchy. At each camera distance, at least one level should read.

Concentrate detail near:

- entrances and interaction points
- corners and roof changes
- focal props and landmarks
- material transitions
- damage or story beats
- silhouette transitions

Use negative space. An empty plane can make a detailed focal element legible.

For repeated props:

- prepare 2–4 silhouettes or rotation states
- vary scale within a small band
- use a few material/color states
- add rare “hero” variants
- keep distribution tied to world logic

## Scene organization

Use stable semantic folders or Models:

- `Greybox`
- `Architecture/Shell`
- `Architecture/Modules`
- `Props`
- `Foliage`
- `Accents`
- `Collision`
- `Lighting`
- `FX`
- `AssetLibrary`

Before handoff:

- anchor static geometry
- remove accidental scripts, constraints, and unanchored parts
- verify pivots and PrimaryParts where used
- verify model names and variant suffixes
- separate collision shells from visual meshes
- package reusable assets
- leave edit mode, not a running play session

## Hybrid Studio/Blender workflow

Use Studio as the source of truth for gameplay layout and Blender as the source of truth for mesh shape.

1. Greybox in Studio with exact stud dimensions.
2. Export or recreate a dimension cage in Blender.
3. Model the visual asset without changing required openings or contact points.
4. Export each reusable module once.
5. Import through Studio's Importer with consistent scale/orientation settings.
6. Reconstruct the scene in Studio from reusable assets rather than importing the entire map as unique meshes.
7. Keep simple Part-based collision and invisible gameplay helpers when appropriate.
8. Compare the polished result against the original greybox bounds and playtest.

## Surgical layer validation for Part architecture

For a structure where alignment quality is a primary requirement, make each construction layer independently inspectable.

1. Store the design brief, reference roles, grid, scale contract, and floor plan in stable project notes or model attributes.
2. Build a disposable measured blockout and inspect front, rear, side, oblique, and aerial views.
3. Archive the accepted blockout before final construction so its bounds remain available for comparison.
4. Rebuild deterministically to a pass number: foundation, ground shell, upper shell, roof, exterior craft, interior, and grounds.
5. At each pass, count parts, reject unanchored static geometry, and verify that visual-only detail has collision disabled.
6. Do not allow windows, frames, foliage, or dressing to hide unresolved wall, roof, or floor gaps.
7. Probe avatar-sized boxes through entrances, important doorways, aisles, and every stair step. Separate headroom tests from legitimate foot contact with floors and landings.
8. If unrelated scripts in a shared training place prevent a clean live play session, preserve user content, report the external obstruction, and run deterministic geometry/collision probes against the new model.

For CSG:

- use it only when the silhouette or cut would be materially harder to express with primitives
- keep source operands in a named archive until the result is approved
- wrap asynchronous operations in `pcall`
- make the output's collision and render fidelity explicit
- never union an entire building merely to reduce the instance count

## Face-derived sizing and shell closure

Treat boundaries as the source of truth for every architectural part.

- For a span from face `a` to face `b`, use `center = (a + b) / 2` and `size = b - a`. Add a small declared overlap only when it prevents precision slits without changing the silhouette.
- When one facade changes depth, create the perpendicular return on every occupied story. A floor slab or trim beam visible through the offset is evidence of a missing shell part.
- Validate story courses as three intervals: lower wall top, bridge/belt extent, and upper wall bottom. A trim course passes only when it touches or deliberately overlaps both wall bands.
- Tile floors and ceilings by advancing from the minimum boundary to `min(current + module, maximum)`. Resize the final row and column to the remainder; never leave a fractional gap or overrun because a nominal tile was cloned unchanged.
- Keep the exterior finish plane consistent. If a floor, roof, or beam ends behind the wall face, add a deliberate fascia, frieze, or closure instead of exposing the inset edge.

## Complete roof assemblies

A pair of sloped planes is not a finished roof.

- Derive a roof center and width from the supporting shell extents plus the declared eave overhang.
- Close both visible and attached ends. A wing that joins another mass still needs an inner gable or another explicit attic closure.
- Add eave fascia on the low edges, rake fascia or edge timber on gable slopes, ridge caps, friezes where walls stop below eaves, and shoulder posts where diagonal timbers terminate.
- At cross roofs, solve the intersection of the two plane equations. Place valley flashing along those calculated three-dimensional endpoints rather than rotating a strip by eye.
- Inspect roof junctions from rooms and attics. Use upward and outward ray probes in addition to exterior screenshots.

## Interior-program gate

Do not call a large furnished volume complete because it contains one table or sofa.

For each room, establish:

1. entrance and unobstructed circulation
2. a grounding element such as a rug, floor pattern, or platform
3. a focal function such as dining, reading, sleeping, working, or gathering
4. seating appropriate to that function
5. storage or a wall anchor
6. task or practical lighting
7. sparse secondary dressing

For multi-story interiors, also verify stair arrival, landing departure, gallery rails, ceiling closure, and views toward every roof intersection.

## Reference-pack dissection

Downloaded assets are evidence, not authority.

- Inventory every root and measure class mix, bounds, size frequencies, grid fit, rotation families, repeated signatures, studs, anchoring, collision, transparency, and hierarchy.
- Separate form lessons from production defaults. A useful silhouette can still ship with scripts, arbitrary micro-dimensions, unanchored parts, or all-collidable decoration.
- Detect duplicate packs before treating repetition as independent evidence.
- Prefer construction rules supported by several clean references: exact modular dimensions, cardinal shells, repeated canonical modules, deliberate openings, and semantic families.
- Retain negative lessons. Unanchored static kits, collision-heavy foliage, all-face stud wallpaper, default naming, and hundreds of invisible micro-parts belong on the rejection checklist.
