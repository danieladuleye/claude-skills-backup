# Performance and QA

Use this reference before approving dense maps, repeated assets, imported meshes, complex collision, transparency, or showcase lighting.

## Contents

- Performance principles
- Geometry and instancing
- Collision and physics
- Textures and materials
- Transparency, shadows, and lighting
- Streaming and level of detail
- Measurement
- Visual QA
- Gameplay QA
- Handoff checklist

## Performance principles

- Optimize for a declared baseline device, not a powerful workstation.
- Profile the real scene. Object type alone does not predict total cost.
- Preserve frame-time consistency, memory headroom, and join reliability.
- Remove work that does not change gameplay or the visible frame.
- Reuse assets and texture data.
- Keep gameplay collision simpler than visual geometry.
- Measure before and after a meaningful change.

Roblox documentation gives example scene limits such as 1,000 draw calls and 1,000,000 visible triangles on a particular baseline device; these are examples of deriving a project budget, not universal platform limits.

## Geometry and instancing

- Keep each individual imported mesh at or below 20,000 triangles.
- Set lower project targets based on size, distance, reuse count, and scene density.
- Import repeated meshes once and duplicate them in Studio.
- Reuse the same MeshContent and SurfaceAppearance/TextureContent to preserve instancing.
- Avoid importing a complete map when it turns identical tiles into unique mesh assets.
- Remove hidden greybox and inaccessible excess geometry after final assembly.
- Keep small detail above the minimum visible feature size for the gameplay camera.
- Use MeshPart `RenderFidelity` settings according to gameplay and silhouette needs.

Do not automatically union parts for optimization. A union can add complex generated topology and collision. Compare the real results.

## Collision and physics

For decorative geometry:

- set `CanCollide = false`
- set `CanTouch = false` when no touch behavior exists
- set `CanQuery = false` when raycasts/spatial queries do not need it

For imported or CSG geometry:

- `Box`: lowest-complexity bounding collision; use when the box does not block valid space
- `Hull`: convex hull; useful for many trim and broad prop shapes
- `Default`: voxel-based decomposition; validate holes and cavities
- `PreciseConvexDecomposition`: reserve for cases that need its accuracy

Prefer dedicated invisible Part collision for:

- doorways and arches
- stairs and ramps
- walkable irregular meshes
- dense foliage/rock formations
- complex buildings
- competitive cover and projectile surfaces

Audit anchored state, assemblies, constraints, and accidental moving parts.

## Textures and materials

- Prefer built-in materials when they meet the art direction and save texture memory.
- Share palette atlases, trim sheets, tileable materials, and SurfaceAppearance packages.
- Avoid duplicate textures with different asset IDs.
- Size textures for actual screen coverage; minor assets often need far less than 1024².
- Keep consistent texel density.
- Use decals for unique contextual detail, not as a substitute for every base material.
- Avoid many overlapping decals and textures.
- Test PBR under multiple lighting environments.
- Keep imported content licenses and source attribution records.

## Transparency, shadows, and lighting

- Prefer transparency values of 0 or 1 when possible.
- Reduce layers of partial transparency and foliage-card overlap.
- Consolidate window panes when it does not harm the design.
- Disable `CastShadow` on assets whose shadow does not materially improve the scene.
- Use local lights only where they explain an emitter, guide the player, or solve a deliberate art problem.
- Limit overlapping light ranges and shadow-casting local lights.
- Treat post-processing as a finishing layer.
- Check bloom, sun rays, depth of field, fog, and color correction at low quality and on mobile.

## Streaming and level of detail

For large worlds:

- enable and validate instance streaming where compatible
- design scripts to tolerate streamed-in/out content
- use model level-of-detail options where appropriate
- preserve important landmarks and gameplay objects at required distances
- use imposters/SLIM strategies only after checking the visual transition
- split worlds into places only when the join/memory tradeoff supports it

## Measurement

Use:

- Render Stats and performance summary for visible triangles, draw calls, frame rate, and memory
- Developer Console for memory categories
- MicroProfiler for frame-time spikes and render/physics/script bottlenecks
- device testing for true mobile memory and thermal behavior
- Scene Analysis tools when available

Testing loop:

1. define a baseline camera route and device/quality setting
2. capture frame time, visible triangles, draw calls, and memory
3. make one meaningful optimization
4. repeat the exact route
5. compare both average and worst frames
6. confirm visual/gameplay fidelity did not regress

## Visual QA

Capture:

- neutral-lighting asset review
- intended-lighting review
- front, rear, left/right oblique, top, and gameplay view
- close, normal, and maximum expected distance
- low and high graphics quality

Check:

- silhouette and focal point
- scale and proportion
- large/medium/small hierarchy
- edge-language consistency
- palette/value grouping
- material scale and response
- texture seams and visible tiling
- repeated asset patterns
- shading artifacts and flipped faces
- z-fighting, gaps, floating and buried pieces
- clipping, pop-in, and LOD transitions
- rear/side completeness
- unintended views of sky or exterior voids from inside atriums, stairwells, and roof spaces

## Gameplay QA

Test:

- doors, arches, stairs, ramps, ladders, ledges, and jump arcs
- approach paths and camera clearance
- projectile/raycast impact
- cover edges and peek angles
- NPC navigation and actor collision
- interaction prompts and attachment points
- streaming entry/exit
- destructible or moving assemblies
- multi-flight stairs and vertical routes using intermediate waypoints when a long route cannot be solved in one request
- whether a visual state such as an open or closed gate matches its collision state

The visual shell and gameplay hitbox must agree where users form expectations.

### Interior datum and adjacency QA

For multi-storey interiors:

- parameterize helpers by floor datum; never reuse a ground-floor helper with a hidden fixed Y
- audit each room folder for parts whose lower face falls below its assigned slab
- resize legs/posts between the slab and the supported surface instead of burying them through the floor
- test furniture footprint support at corners, not only at the object pivot
- center avatar overlap boxes at `floorY + avatarHeight / 2`; a camera-height box can miss low blockers
- keep full-height partitions out of stair/ramp/lift circulation volumes
- inspect each doorway from both adjoining rooms at player eye height
- confirm the room on each side of a doorway matches the intended adjacency diagram
- repeat route probes after moving any partition, counter run, bed, sofa, mirror, or other large interior object

## Handoff checklist

- [ ] Style contract recorded
- [ ] Scale reference and critical measurements recorded
- [ ] Pivots and forward direction verified
- [ ] Static geometry anchored
- [ ] Scripts/constraints audited
- [ ] Triangle count checked per mesh
- [ ] UVs and texture IDs verified
- [ ] Duplicate mesh/texture IDs audited
- [ ] Collision shells and fidelity verified
- [ ] Touch/query/collision properties verified
- [ ] Transparency and shadows reviewed
- [ ] Render fidelity and streaming behavior reviewed
- [ ] Multi-angle screenshots reviewed
- [ ] Gameplay path and interaction tests passed
- [ ] Baseline performance recorded
- [ ] Studio returned to Edit mode
