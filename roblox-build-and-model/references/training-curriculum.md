# Training Curriculum and Evaluation

Use this reference to practice the skill, compare variants, and turn mistakes into reusable rules.

## Training loop

For every exercise:

1. choose references and write a style contract
2. make a time-limited greybox
3. capture a neutral-lighting checkpoint
4. finish one canonical asset
5. create controlled variants
6. import and configure collision
7. capture equivalent review views
8. score the result
9. record the three largest mistakes
10. rebuild the weakest area rather than merely adding detail

## Calibration exercises

Create the same simple subject in several styles. Good subjects:

- small house
- market stall
- tree and rock set
- crate or barrel
- sword, hammer, or shovel
- storefront facade
- bridge module

Required passes:

1. strict Studio blocky
2. historically researched classic/studded
3. voxel
4. authored low-poly with flat facets
5. chunky stylized
6. hand-painted stylized
7. realistic/PBR

Holding the subject constant reveals which decisions actually create each style.

## Studio progression

### Level 1: Transform discipline

- build on a declared grid
- use move/scale/rotate tools accurately
- align local axes
- set pivots
- group and name assets

### Level 2: Shape construction

- use Parts, WedgeParts, and CornerWedgeParts
- close roof and arch seams
- construct a radial/faceted form
- use CSG only for a controlled opening

### Level 3: Architecture

- greybox a playable structure
- create a large/medium/small hierarchy
- design all elevations
- separate visual shell and collision

### Level 4: Modular world

- define a kit unit
- create corners, caps, openings, and transitions
- assemble several unique buildings from one kit
- break repetition without unique reimports

### Level 5: Environment

- establish paths and landmarks
- layer terrain, rocks, foliage, and props
- validate sight lines and navigation
- profile a dense view

## Blender progression

### Level 1: Clean prop

- block silhouette
- apply scale
- use controlled bevels
- correct normals
- set pivot
- export/import at correct size

### Level 2: Low-poly kit

- author efficient planes
- choose flat versus smooth-by-angle
- UV to a shared palette
- keep conservative triangle targets

### Level 3: Textured prop

- mark seams
- unwrap and check distortion
- create or bake supported textures
- verify in Studio lighting

### Level 4: Modular architecture

- match Studio grid dimensions
- share pivots and trim sheet
- import once and assemble in Studio

### Level 5: Realistic hero asset

- use correct proportion and bevel scale
- create PBR maps
- build simplified collision
- pass close and gameplay-distance review

## Evaluation rubric

Score 0–4 for each dimension:

| Dimension | 0 | 2 | 4 |
| --- | --- | --- | --- |
| Reference fidelity | unrelated | some motifs match | underlying grammar matches |
| Silhouette | unreadable | recognizable | distinctive at gameplay distance |
| Proportion/scale | broken | usable | intentional and gameplay-correct |
| Form hierarchy | noisy/flat | partial hierarchy | strong large/medium/small read |
| Edge language | inconsistent | mostly coherent | deliberate and style-defining |
| Palette/value | muddy | functional | focal and readable |
| Surface/material | incorrect | adequate | coherent and scale-correct |
| Detail distribution | random | some focal control | purposeful and distance-aware |
| Construction | gaps/artifacts | minor issues | clean from all views |
| Reuse/modularity | unique/repetitive | some reuse | versatile kit with controlled variation |
| Collision/gameplay | blocks play | usable | expectation-matching and tested |
| Performance | unmeasured/bad | acceptable | measured with headroom |

Interpretation:

- 40–48: production-ready after final regression checks
- 30–39: solid; revise the two lowest dimensions
- 20–29: rebuild the weakest large-form or style decision
- below 20: return to reference extraction and greybox

## Error taxonomy

Tag each failure:

- `REF`: misunderstood or weak references
- `SCALE`: wrong dimensions or player relationship
- `SIL`: weak silhouette
- `FORM`: poor hierarchy or construction logic
- `STYLE`: inconsistent grammar
- `SURF`: UV/material/texture issue
- `SHADE`: normals, bevel, or lighting issue
- `MOD`: kit/pivot/reuse issue
- `COL`: collision or navigation issue
- `PERF`: density, memory, draw, physics, or transparency issue
- `QA`: missed angle, device, or regression

Turn repeated errors into a new checklist item or deterministic audit.

## Innovation drills

### Constraint fusion

Combine two compatible grammars:

- classic surfaces + chunky modern proportions
- voxel silhouette + hand-painted face textures
- low-poly geometry + realistic roughness/material values
- realistic architecture + graphic stylized lighting

Write which controls come from each style. Reject an undefined average.

### Kit multiplication

Create five visibly different buildings from:

- three wall modules
- two window modules
- two roof modules
- three prop clusters
- one shared trim sheet

No unique building mesh is allowed.

### Distance ladder

Review at:

- icon/thumbnail distance
- normal gameplay distance
- interaction distance
- close inspection

Assign large, medium, and small details to the distance where they first matter.

### Budget inversion

Make one asset under a severe part/triangle/texture budget. Then spend a modest additional budget only on the changes with the highest silhouette, material, or gameplay value.

## Training record

For each artifact, retain:

- prompt and style contract
- reference links
- neutral and final images
- measurements
- part/mesh/triangle/material counts
- collision approach
- performance capture
- rubric score
- mistakes and next experiment

## House-scale progression gate

After a one-room cabin and before a mansion, require one complete small house with:

- a measured blockout and explicit floor/wall/roof datums
- at least two storeys and one real vertical-circulation void
- a playable stair with tread-by-tread headroom tests
- room partitions whose openings are validated from both adjoining spaces
- a primary entrance and a secondary egress
- a complete room program rather than decorative furniture scattered into empty volume
- player-eye interior captures of every room and circulation junction
- dense wall and roof coverage tests
- a live avatar route through entry, stairs, and egress

Reusable room and furniture helpers must accept a floor datum or a complete local transform. A helper written for one storey must never hide a fixed Y coordinate.

At the end of each furnishing pass:

1. inventory every room folder for parts below its assigned slab
2. verify every furniture foot terminates at the floor datum
3. verify every large footprint is supported by the intended slab
4. inspect stairwell-adjacent furniture and doorways from player eye height
5. rerun clearance volumes with their center at `floorY + avatarHeight / 2`

Do not promote the exercise to mansion scale while any of these checks fail.
