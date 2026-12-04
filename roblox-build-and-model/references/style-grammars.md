# Style Grammars

Use this reference to convert a vague style name into construction rules. Treat every entry as a starting grammar, then adapt it to the user's references and game.

## Contents

- Style contract
- Cross-style controls
- Stylized and cartoony
- Blocky
- Classic and studded
- Voxel
- Low-poly
- Realistic and photoreal
- Hand-painted
- Retro 3D and PS1-inspired
- Sci-fi modular
- Organic and fantasy
- Toy, miniature, and diorama
- Mixing styles

## Style contract

Record these fields before modeling:

| Field | Decision |
| --- | --- |
| Reference | Images, game, creator, historical era, or invented direction |
| Silhouette | Rectilinear, tapered, chunky, spindly, curved, stepped, asymmetrical |
| Proportion | Literal, compressed, elongated, top-heavy, oversized focal feature |
| Edge language | Sharp, one-cut chamfer, broad bevel, rounded, broken, stair-stepped |
| Grid | Freeform or fixed unit; allowed move and rotation increments |
| Surface | Native material, flat color, palette atlas, hand-painted, trim sheet, PBR |
| Palette | Dominant, supporting, accent, neutral, and value range |
| Detail | Density, minimum readable feature size, focal distribution |
| Lighting | Soft/flat, graphic hard-shadow, realistic, colored, emissive |
| Variation | Allowed transform, module, damage, color, and prop changes |
| Budget | Target devices, triangle/instance/texture targets, collision method |

## Cross-style controls

Most visual styles are combinations of independent controls:

- polygon density
- shape abstraction
- proportion exaggeration
- edge softness
- surface complexity
- texture resolution
- material realism
- palette saturation
- value contrast
- lighting realism
- grid visibility
- intentional imperfection

Changing one control does not automatically change the others. A low-triangle mesh can use realistic PBR. A dense mesh can be cartoony. A studded build can be historically accurate or a modern graphic remix.

## Stylized and cartoony

Core grammar:

- Start with an unmistakable silhouette and exaggerate the feature that explains the asset.
- Use a small family of related curves and angles rather than random deformation.
- Keep large value groups readable; reserve accents for focal features.
- Use controlled asymmetry to add character without damaging usability.
- Choose one edge language and repeat it across the kit.
- Build cleanly under neutral lighting before adding colored shadows or post-processing.

Useful variants:

- graphic/angular: hard planes, diagonal cuts, narrow palette, strong cast shadows
- chunky: oversized masses, broad bevels, short supports, large handles and trims
- whimsical: tilted axes, tapered walls, uneven roof rhythm, playful color
- soft toy: rounded masses, low contrast, broad material highlights, limited sharp detail
- hand-painted stylized: simple geometry plus painted gradients, edge wear, and focal marks

Common failures:

- calling any bright, textureless model “stylized”
- rounding every edge equally
- using lighting and saturation to hide weak shape design
- adding noise everywhere instead of designing focal detail
- using a different exaggeration rule for every asset

## Blocky

Core grammar:

- Expose the construction unit through parts, slabs, stepped curves, and repeated modules.
- Use a declared grid, often 0.5 or 1 stud for classic block construction and a project-specific smaller unit for dense modern work.
- Prefer 90-degree rotation for strict block styles; declare any smaller angle family.
- Build curves as deliberate steps or faceted rings.
- Create variety through color blocking, silhouette breaks, setbacks, and module rhythm.
- Use large parts first, then smaller blocks only where they clarify material, function, or focus.

Controlled irregularity:

- duplicate a module, then vary scale, offset, or rotation within a narrow rule
- keep contact surfaces and gameplay paths aligned
- avoid random gaps or rotations that make the object look broken unintentionally

Common failures:

- confusing many tiny blocks with detail
- abandoning the grid for a few decorative elements
- leaving side and rear faces as flat extrusions
- repeating identical modules without silhouette or color variation

## Classic and studded

First choose an era or declare “neo-classic.” Authenticity is constraint-driven.

Historical recreation:

- Research period screenshots, videos, free models, available BrickColors, materials, surfaces, and tool limitations.
- Use a coarse grid and era-appropriate rotation increments.
- For form-factor-era work, distinguish the historical vertical families: Brick at 1.2 studs, Symmetric at 1 stud, and Plate at 0.4 studs. Do not claim strict period accuracy while using arbitrary vertical increments.
- Treat Studs, Inlets, Welds, Universals, and Smooth surfaces as construction language, not wallpaper.
- Place studs where the chosen era and physical block logic support them; do not smear the same stud texture over every face.
- Remember that legacy stud, inlet, weld, universal, and glue visuals render on Plastic parts. Treat them as visual language in modern work, not as a dependable physics-joining system.
- Keep forms and color selection simpler than a modern build pretending to be old.
- Avoid features, materials, lighting, or mesh detail that did not belong to the target era unless explicitly reinterpreting it.

Neo-classic:

- Preserve block logic, readable joints, and strong BrickColor-like palette.
- Allow modern lighting, selective bevels, cleaner collision, and updated scale only if written into the style contract.
- Use studs as rhythm and emphasis, mixed with smooth/weld/inlet surfaces.
- Keep a coarse structural bay grid. If fine offsets are required for window trim or z-fighting prevention, declare and isolate them instead of silently abandoning the grid.
- Default architecture to 90-degree transforms. Allow a smaller rotation family only when its construction logic is visible, such as native wedges, hinged gates, radial fountains, or octagonal gazebos.
- Classic Roblox was not made only from rectangular blocks; period builds also used cylinders, spheres, wedges, and older meshes. Use them deliberately without losing the grid logic.

Common failures:

- “retroslop”: modern geometry plus indiscriminate studs
- mixing several historical eras without intent
- using modern micro-detail while claiming strict classic accuracy
- ignoring top/bottom connection logic

## Voxel

Core grammar:

- Choose one base cell size and align every visible voxel to it.
- Use integer cell dimensions and 90-degree rotation.
- Design clusters and negative space; avoid uniformly noisy surfaces.
- Use a limited material or pixel palette with consistent face resolution.
- Keep lighting and normals crisp unless a soft-voxel variant is declared.
- Use larger clusters for primary forms, medium clusters for plane changes, and isolated cells only for accents.

Production:

- For a small prop, parts can be appropriate.
- For a dense static prop, merge cells by material or use a chunked/greedy mesh.
- For large destructible systems, separate the visual representation from the logical voxel data.
- Avoid one fully featured BasePart per tiny static cell at world scale.

Common failures:

- varying voxel size without a hierarchy rule
- smoothing a silhouette that should reveal the grid
- adding high-resolution textures that fight the cell size
- mistaking blockiness alone for coherent voxel art

## Low-poly

Low-poly describes economical geometry. Define the visual treatment separately.

Core grammar:

- Spend polygons on silhouette, major plane changes, deformation, and readable shadows.
- Remove hidden or redundant topology without flattening the identity.
- Decide which edges are intentionally faceted and which are smooth-by-angle.
- Prefer authored planes to indiscriminate decimation.
- Use a palette atlas, vertex color, flat materials, hand-painted texture, or PBR according to the art direction.
- Evaluate from the gameplay camera; extra topology that never changes the visible result is suspect.

Variants:

- flat-faceted: hard normals and visible plane rhythm
- smooth economical: low topology with selective smooth shading and controlled sharp edges
- palette low-poly: tiny UV islands mapped to a shared color atlas
- baked low-poly: high-poly normals/details baked to a lower mesh

Common failures:

- equating low-poly with pastel SmoothPlastic
- destroying silhouette with Decimate
- smoothing every face and creating lumpy shading
- using too many materials on one economical mesh

## Realistic and photoreal

Core grammar:

- Match real scale and proportion before surface detail.
- Bevel physically exposed edges at a scale consistent with the object.
- Use correct albedo, normal, roughness, metalness, and emissive behavior.
- Maintain consistent texel density and material scale across neighboring assets.
- Use motivated light sources and realistic global lighting; add fill only to solve a specific readability or engine limitation.
- Include structural logic: thickness, joints, supports, fasteners, wear zones, drainage, and construction seams.
- Break perfect repetition through plausible material and prop variation.

Optimization grammar:

- Use modular kits, tileable materials, trim sheets, and shared SurfaceAppearance packages.
- Reuse meshes and textures instead of importing the same object repeatedly.
- Use simplified collision shells.
- Reserve dense geometry and large textures for close, focal, or interactive assets.

Common failures:

- using high-resolution textures on low-quality geometry with razor edges
- adding random grime without material or story logic
- stacking many local lights to fake global illumination without profiling
- mixing incompatible texel densities and PBR values
- downloading assets without verifying license, topology, scale, or triangle count

## Hand-painted

Core grammar:

- Let texture carry gradients, material breakup, edge accents, and focal storytelling.
- Keep lighting information subtle enough to work under the game's actual lights.
- Exaggerate broad color shifts more than tiny noise.
- Place seams in low-visibility or low-stretch areas.
- Keep a consistent texel density and brush scale.
- Reuse a controlled palette across the asset family.

Common failures:

- baking a conflicting light direction into every surface
- painting uniform noise over the whole object
- hiding an unreadable silhouette behind texture

## Retro 3D and PS1-inspired

Declare which limitations are aesthetic:

- low vertex count and visible vertex movement
- affine-like texture distortion or low-resolution texture filtering
- short draw distance, fog, banded lighting, or palette limits
- pixel density and texture atlas rules
- hard shading and simple material response

Do not combine every retro artifact automatically. Preserve input readability, accessibility, and platform stability.

## Sci-fi modular

- Establish a kit unit and repeated structural bays.
- Separate primary hull, secondary frames, tertiary panels, and emissive accents.
- Use a restrained accent color and meaningful light placement.
- Keep greebles clustered near functional zones and silhouette breaks.
- Use trim sheets and reusable panel modules.
- Preserve clean gameplay navigation and avoid collision on decorative cables, vents, and ribs.

## Organic and fantasy

- Establish growth, gravity, erosion, or craft logic.
- Use curved gesture lines and tapered forms.
- Cluster roots, rocks, branches, mushrooms, or ornaments rather than distributing them evenly.
- Layer large forms first, then medium overlaps, then sparse accents.
- Vary repeated assets through rotation and scale, but protect recognizable silhouettes.
- Use color gradients and material transitions to explain age, moisture, heat, magic, or exposure.

## Toy, miniature, and diorama

- Exaggerate material thickness and simplify joints.
- Keep bevels broad enough to read as molded or painted.
- Use clean color blocking and a limited surface vocabulary.
- Treat bases, cutaway edges, and backdrop transitions as designed elements.
- Keep detail readable at the expected camera distance.

## Mixing styles

Mix styles by assigning roles, not by averaging everything:

- silhouette from one style
- surface treatment from another
- lighting from a third
- grid or historical constraints from a fourth

Write the combination explicitly, for example:

> Neo-classic Roblox construction on a 1-stud grid, chunky stylized proportions, selective studs/weld surfaces, hand-painted palette texture, and soft modern lighting.

Reject a mixture if its rules conflict with gameplay or each other.

## Current stud-build architecture

Treat current stud-build as a living construction language, not an automatic recreation of 2007 Roblox.

Core grammar:

- Start from a readable architectural type and a measured blockout. Studs do not rescue weak massing.
- Keep the primary shell on a declared grid. A useful default is 1 stud for structure, 0.5 for trim, and 0.25 only for mullions or anti-z-fighting offsets.
- Use studs to reinforce plane rhythm, material separation, roof scale, and intentional block assembly. Do not apply them indiscriminately to every downloaded asset.
- Build the silhouette from unequal but related masses: projections, gables, towers, verandas, chimneys, and roof-height changes.
- Concentrate dense part craft around entrances, roof edges, corners, balconies, and structural transitions.
- Let dark frames or another secondary system explain how lighter wall panels are supported.
- Use actual openings in the shell. Window glass and door leaves must not hide solid wall parts.
- Derive roof rotation from rise/run, close gable faces from the bottom upward, and cover legitimate cross-roof intersections with ridge, fascia, flashing, or a higher roof mass.
- Derive roof width and center from the supporting shell plus the declared eave. Independent roof centering is a sizing error when it leaves a wall outside the roof or creates an unsupported overhang.
- Treat attached roof ends as real ends: add inner/back gables, eave fascias, friezes, shoulder posts, and calculated valleys where required.
- Prefer one strong entrance, one or two hero projections, and controlled window families over a long repeated facade.
- Size story belts from the lower-wall top face to the upper-wall bottom face. A dark horizontal slit is a failed course, not acceptable shadow detail.
- When facade depth changes, close the step with perpendicular returns on every story before adding timber or windows.
- Use repeatable 4-stud or 6-stud interior modules, but resize the final tile to the exact remaining span.

Precision-tool mental models:

- F3X: numeric move/resize/rotate increments, with an explicit choice of world, local, selection-center, or last-selected transform space.
- Archimedes: repeated pieces follow a calculated angle and radius. For rails, paving, or balconies, calculate endpoints or chord length instead of incrementally rotating by eye.
- ResizeAlign: extend a chosen face to a target face while preserving the opposite face.
- GapFill: choose the two structural edges that define the missing surface, then create only the geometry required to bridge them.
- Model Reflect: mirror a proven local module; do not force global symmetry onto an intentionally asymmetric composition.

Part-built evergreen grammar:

- Begin with a narrow, continuous trunk and two to four visible branch directions.
- Establish three to five overlapping canopy tiers with a denser center core before adding irregular outer chunks.
- Reduce canopy width toward the crown and vary tier yaw so the silhouette changes from every elevation.
- Keep vertical and horizontal overlap sufficient to prevent accidental floating foliage.
- Vary a small kit through scale, yaw, branch order, tier width, and two or three greens.
- Use blocks and wedges when the target style is block-built; do not substitute spheres simply because they are fast.

Bottom-up review gate:

1. inspect the foundation and floor-plan outline
2. inspect ground-floor openings and returns
3. inspect upper-floor continuity and stairwell voids
4. inspect story belts face-to-face at close range
5. inspect roof planes, inner/back gables, eaves, friezes, valleys, and seams
6. inspect room ceilings and attic/upward views for exterior sky
7. inspect all elevations before adding foreground landscape
8. probe avatar-width routes and stair headroom
