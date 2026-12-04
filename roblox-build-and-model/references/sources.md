# Research Sources

Accessed 2026-07-28. This is a curated, expandable corpus rather than a claim that the internet has a finite “complete” set of Roblox building instruction.

## Evidence policy

- Tier A: current Roblox Creator Hub or Blender manual. Use for platform limits, APIs, import/export, rendering, and tool behavior.
- Tier B: substantial DevForum tutorials and experienced creator walkthroughs. Use for workflows and heuristics; recheck dated engine claims.
- Tier C: Reddit discussions and community feedback. Use for vocabulary, failure patterns, audience perception, and leads; do not treat as technical authority.
- Video transcripts are summarized, not copied. Validate version-sensitive claims against Tier A sources.

## Roblox Creator Hub

1. [Parts](https://create.roblox.com/docs/parts) — primitives, transforms, assemblies, and the boundary between Parts and imported meshes.
2. [Models](https://create.roblox.com/docs/parts/models) — model organization, upload/reuse, streaming and level-of-detail context.
3. [Solid modeling](https://create.roblox.com/docs/parts/solid-modeling) — Union, Intersect, Negate, Separate, and watertight geometry.
4. [Pivot tools](https://create.roblox.com/docs/studio/pivot-tools) — interactive pivots, snapping, PrimaryPart behavior, and pivot properties.
5. [Importer](https://create.roblox.com/docs/studio/importer) — supported formats, hierarchy, transform, geometry, and import settings.
6. [Blender](https://create.roblox.com/docs/art/blender) — axis, scale, UV, texture, and Blender/Studio round-trip guidance.
7. [Custom 3D assets](https://create.roblox.com/docs/art/modeling) — MeshPart workflow and custom asset overview.
8. [General modeling specifications](https://create.roblox.com/docs/art/modeling/specifications) — current 20,000-triangle-per-mesh limit, watertight geometry, thickness, and topology guidance.
9. [Export settings](https://create.roblox.com/docs/art/modeling/export-requirements) — FBX export, embedded textures, unit scale, and rig export.
10. [Assign textures in Blender and Maya](https://create.roblox.com/docs/art/modeling/assign-textures) — supported material connections for import.
11. [PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance) — SurfaceAppearance and supported color, normal, roughness, metalness, and emissive maps.
12. [Material references](https://create.roblox.com/docs/art/modeling/material-reference) — physically plausible roughness/metalness examples.
13. [Environmental art curriculum](https://create.roblox.com/docs/tutorials/curriculums/environmental-art) — end-to-end greybox, asset, assembly, worldbuilding, and optimization workflow.
14. [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment) — layout, elevation, sight lines, orientation, and continuous playtesting.
15. [Develop polished assets](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets) — mood boards, tileables, trim sheets, modular kits, pivots, and silhouette-led props.
16. [Assemble an asset library](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library) — MaterialVariants, SurfaceAppearance packages, imports, collision fidelity, and render fidelity.
17. [Construct your world](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/construct-your-world) — greybox replacement, terrain, contextual materials, and removal of excess geometry.
18. [Assemble modular environments](https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments) — visual variation, alternate materials, repetition reduction, and prop dressing.
19. [Lighting and effects](https://create.roblox.com/docs/environment) — global light, atmosphere, sky, clouds, and post-processing.
20. [Global lighting](https://create.roblox.com/docs/environment/lighting) — Realistic versus Soft lighting and current lighting properties.
21. [Enhance indoor environments with realistic lighting](https://create.roblox.com/docs/tutorials/use-case-tutorials/lighting/enhance-indoor-environments) — motivated global/local indoor lighting and performance.
22. [Light sources](https://create.roblox.com/docs/effects/light-sources) — PointLight, SpotLight, SurfaceLight, and light guides.
23. [Design for performance](https://create.roblox.com/docs/performance-optimization/design) — baseline devices, project-derived budgets, streaming, materials, and reuse.
24. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) — instancing requirements, duplicate ID pitfalls, collision memory, shadows, textures, and map imports.
25. [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) — frame time, render versus job bottlenecks, mobile profiling, and captures.
26. [CollisionFidelity](https://create.roblox.com/docs/reference/engine/enums/CollisionFidelity) — Box, Hull, Default, and PreciseConvexDecomposition.
27. [MeshPart](https://create.roblox.com/docs/reference/engine/classes/MeshPart) — RenderFidelity and mesh behavior.
28. [3D art in Roblox](https://create.roblox.com/docs/art) — official art-learning index and project files.

## Blender manual

29. [Mesh primitives](https://docs.blender.org/manual/en/latest/modeling/meshes/primitives.html) — primitive starting geometry.
30. [Bevel modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/bevel.html) — controlled edge bevels, limits, profiles, and hardened normals.
31. [Decimate modifier](https://docs.blender.org/manual/en/5.0/modeling/modifiers/generate/decimate.html) — collapse, planar, and unsubdivide reduction behavior.
32. [Remeshing](https://docs.blender.org/manual/en/dev/modeling/meshes/retopology.html) — voxel/quad remesh use cases and limitations.
33. [UV unwrapping](https://docs.blender.org/manual/en/4.4/modeling/meshes/uv/unwrapping/index.html) — seams and unwrap entrypoint.
34. [UV layout workflow](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/workflows/layout.html) — multi-step unwrap, projections, and packing.

## Roblox Developer Forum

35. [Building Tips and Tricks Guide](https://devforum.roblox.com/t/building-tips-and-tricks-guide/20964) — broad Studio building topics, grids, triangles, terrain, and realistic building; old claims require current-doc verification.
36. [Building Optimisation: Tips and Tricks](https://devforum.roblox.com/t/building-optimisation-tips-and-tricks/235059) — rendering/physics/material cost categories and the principle of measuring parts versus meshes/unions.
37. [Low-Polying Tutorial for Beginners](https://devforum.roblox.com/t/low-polying-tutorial-for-beginners-low-poly-basics/235354) — early Blender low-poly and import workflow; interface details are dated.
38. [Tips and Introductory Towards Roblox Building](https://devforum.roblox.com/t/tips-and-introductory-towards-roblox-building/1826639) — Studio interface, transform, and snap-to-grid basics.
39. [Tips for Building](https://devforum.roblox.com/t/building-tips-for-building/302748) — planning, references, practice, tools, and progressive detail.
40. [How to Make Evenly-Built Structures](https://devforum.roblox.com/t/how-to-make-evenly-built-structures-on-roblox/889685) — center-based radial construction and consistent arcs.
41. [How To Make Blocky Builds Like Mugen](https://devforum.roblox.com/t/how-to-make-blocky-builds-like-mugen/2420976) — repeated blocks, controlled rotation/scale, gaps, and declared increments; author marks it outdated.
42. [Guide to Making Old Roblox-Like Builds Accurately](https://devforum.roblox.com/t/guide-to-making-old-roblox-like-builds-accurately/2766043) — era-specific BrickColors, materials, and surfaces.
43. [Roblox Classic Building Guide](https://devforum.roblox.com/t/roblox-classic-building-guide/3297677) — form factors, surface cohesion, and classic construction references.
44. [How Do You Make Old Roblox Textures Like Studs?](https://devforum.roblox.com/t/how-do-you-make-old-roblox-textures-like-studs/2918381) — current access to legacy surfaces.
45. [How to Achieve a Cartoony Styled Game](https://devforum.roblox.com/t/how-to-achieve-a-cartoony-styled-game/530900) — simple shape, contrast, outlines, SmoothPlastic, and playful distortion.
46. [Tips to Make More Photorealistic Builds](https://devforum.roblox.com/t/tips-to-make-more-photorealistic-builds/580758) — consistency among geometry, texture, and the elements of art.
47. [How to Achieve Such Realism](https://devforum.roblox.com/t/how-to-achieve-such-realism/3665681) — PBR, local fill-light discussion, and limitations; treat light-spam advice cautiously.
48. [Building and Showcase Tips](https://devforum.roblox.com/t/building-and-showcase-tips-update/639045) — atmosphere, composition, references, and lighting restraint; lighting technology names have since changed.
49. [How Do You Build Low Poly on Roblox?](https://devforum.roblox.com/t/how-do-you-build-low-poly-on-roblox/1279267) — community correction that low-poly and cartoony/flat-shaded are not synonyms.
50. [Sizes for a Low-Poly House in Blender](https://devforum.roblox.com/t/sizes-for-low-poly-house-in-blender/1128052) — use a Roblox character as a scale reference.

## Community discussions

51. [Any Tips for Building?](https://www.reddit.com/r/robloxgamedev/comments/1u0ch0k/any_tips_for_building/) — 2026 discussion of learning blocky and realistic extremes, hotkeys, references, greyboxing, and Blender.
52. [How Can I Effectively Recreate Roblox's Classic Style?](https://www.reddit.com/r/robloxgamedev/comments/1v881s6/how_can_i_effectively_recreate_robloxs_classic/) — historical-media research and old-tool limitation awareness.
53. [Why Is Everyone Using Studs?](https://www.reddit.com/r/robloxgamedev/comments/1uvzwgt/why_is_everyone_using_studs/) — audience criticism of indiscriminate studs and discussion of top-surface/grid/rotation logic.
54. [Using Studs Doesn't Necessarily Have to Be Bad](https://www.reddit.com/r/robloxgamedev/comments/1pkzb7u/using_studs_doesnt_necessarily_have_to_be_bad/) — studs as one surface in a broader style system.
55. [Creating a Classic(ish) Style Roblox Game](https://www.reddit.com/r/robloxgamedev/comments/1lcl495/) — one-stud grid and Lego-like connection logic.
56. [Anyone Know What These Building Styles Are Called?](https://www.reddit.com/r/robloxgamedev/comments/16rg09b/) — community vocabulary distinguishing stud/classic and pixel/voxel.
57. [Learning Blender for Roblox Dev](https://www.reddit.com/r/robloxgamedev/comments/1nbwp98/) — positive feedback plus the warning that generic low-poly assets lack identity.
58. [What Should I Use Blender For?](https://www.reddit.com/r/robloxgamedev/comments/1ksnmvo/) — anecdotal hybrid split: Blender for props, Studio for larger layout/architecture.
59. [Is There a Point in Building?](https://www.reddit.com/r/robloxgamedev/comments/1arzoq3/) — both parts and meshes can be efficient or inefficient.
60. [A Complete Map in Blender: Inefficient or Not?](https://www.reddit.com/r/robloxgamedev/comments/1tqblm1/) — community concern about whole-map imports, editability, and polycount.
61. [Voxel Chest/Game Discussion](https://www.reddit.com/r/robloxgamedev/comments/12fkn5e/) — audience response to a coherent voxel world, bright palette, and all-cube asset language.

## Videos reviewed through captions/transcripts

62. [The Ultimate Beginner Guide to Roblox Studio](https://www.youtube.com/watch?v=p005iduooyw) — SmartyRBX; Studio UI, transforms, building basics, terrain, and introductory advanced tools.
63. [Roblox Studio Building Tutorial: Basics](https://www.youtube.com/watch?v=EAtKeffHRRI) — BONES; transforms, increments, base parts, anchoring, CSG, and practical construction.
64. [Roblox Studio Building Tutorial: Environmental Art](https://www.youtube.com/watch?v=-DoOf32pkPo) — BONES; form/style references, asset gathering, terrain blockout, normalization, rock layering, color, and foliage.
65. [Roblox Studio Building Tutorial: Advanced](https://www.youtube.com/watch?v=B9nvNMNUiBE) — BONES; modular assets, wedges, bridges, texture grouping, and Studio asset workflows.
66. [The Ultimate Stylized Tutorial for Roblox Studio](https://www.youtube.com/watch?v=YG-IZoKAaQI) — DatBoiEle; reference-driven form, custom materials, Blender details, neutral-lighting construction, and colored-light finish.
67. [How to Make Realistic Interiors](https://www.youtube.com/watch?v=VqyUKv509ok) — DatBoiEle; asset sourcing, light/dark composition, color theory, custom shadow cards, and local light treatment.
68. [Ultimate Blender Modeling Guide for Noobs](https://www.youtube.com/watch?v=W337AL7n3dc) — SmartyRBX; modeling controls, low-poly tree, normals, modifiers, palette UVs, and FBX export.
69. [4 Essential Blender Tips for Roblox Studio](https://www.youtube.com/watch?v=2n41VvZRULc) — Clonemace; import, material segmentation, decimation cautions, and reference-image proportion practice.
70. [How to Make Thousands of Unique Buildings Fast](https://www.youtube.com/watch?v=7eig2-b_0N0) — RoBuilder; procedural/modular building variation in Blender.
71. [How to Make Stylized Trees and Assets](https://www.youtube.com/watch?v=0_lkryX-CgM) — DatBoiEle; foliage cards, normals, alpha textures, stylized lights, rock modifiers, UVs, and edge accents.
72. [How to Make Any Game Realistic](https://www.youtube.com/watch?v=3bd8b-89GUI) — DatBoiEle; reference matching, third-party assets, PBR terrain materials, details, motion, and lighting.
73. [Low Poly Building: Blender Tutorial](https://www.youtube.com/watch?v=QHWAbVSkYic) — Ryan King Art; primitive-based construction, repeated modules, normals, and material variants.

## Additional deep-dive sources

74. [CFrames](https://create.roblox.com/docs/workspace/cframes) — current local/world positioning, Euler rotations in radians, `lookAt`, `ToWorldSpace`, and relative transforms.
75. [Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts) — current transform, anchoring, and multi-angle inspection fundamentals.
76. [Roblox Classic Building Guide](https://devforum.roblox.com/t/roblox-classic-building-guide/3297677) — form factors, part cohesion, classic references, 90-degree defaults, and construction-logic exceptions.
77. [Changes to Part Surfaces](https://devforum.roblox.com/t/changes-to-part-surfaces/334420) — legacy surface behavior, Plastic-only surface visuals, and the modern separation between surface appearance and joining.
78. [What are Studs, Inlets, and Universal for?](https://devforum.roblox.com/t/what-are-studs-inlets-and-universal-for/621924) — historical connection relationships and the current limitations of deprecated surface joints.
79. [Any advice on this classic Roblox build?](https://devforum.roblox.com/t/any-advice-on-this-classic-roblox-build/3408413) — selective stud placement and evidence that classic construction included cylinders, wedges, spheres, and older meshes.
80. [I CSG'ed Shedletsky's mansion](https://devforum.roblox.com/t/i-csged-shedletskys-mansion/11950) — mansion-scale part-count and CSG discussion; useful as a historical lead, with current performance claims requiring measurement.
81. [How can I effectively recreate Roblox's classic style?](https://www.reddit.com/r/robloxgamedev/comments/1v881s6/how_can_i_effectively_recreate_robloxs_classic/) — current community emphasis on researching the chosen era and avoiding studs on every surface.

82. [Classic style village build](https://devforum.roblox.com/t/classic-style-village-build/2898702) — 2024 showcase of coherent studs, blocky silhouettes, half-timber hierarchy, stepped grounds, and part-built trees.
83. [Latest Studbuild showcase](https://devforum.roblox.com/t/latest-studbuild-showcase-super-duper-retroslop/4208465) — 2026 showcase demonstrating that current stud-build can combine dense structural craft, layered verandas, modern lighting, interiors, and a strong environmental composition.
84. [Guide of how to improve your buildings](https://devforum.roblox.com/t/guide-of-how-to-improve-your-buildings-long/1606301) — references, numerical building tools, F3X, Archimedes, GapFill, Model Reflect, part counting, and progressive craft.
85. [Building Tools by F3X source](https://github.com/kohls-admin/F3X-Building-Tools/blob/development/README.md) — move/resize/rotate transform spaces, adjustable increments, edge rotation, surface/material tools, grouping, cloning, and undo.
86. [Archimedes](https://create.roblox.com/store/asset/144938633/Archimedes) — official plugin description for axis-selected, angle-controlled arc and circle generation.
87. [Stravant GapFill & Extrude](https://create.roblox.com/store/asset/165687726/Stravant-GapFill-Extrude) — official plugin description for edge-to-edge fill and face extrusion.
88. [Stravant ResizeAlign source](https://github.com/stravant/roblox-resizealign) — source of truth for face-driven resize and alignment behavior.
89. [GapFill v1.3](https://devforum.roblox.com/t/gapfill-v13-now-supports-unions-and-meshparts/1817053) — current support notes for generated fills across Parts, UnionOperations, and MeshParts.
90. [ResizeAlign v1.3](https://devforum.roblox.com/t/resizealign-v13-rounded-join-dragger-mode/1815331) — current face-selection and rounded-join workflow.
91. [Solid modeling](https://create.roblox.com/docs/parts/solid-modeling) — current Studio and GeometryService union, subtraction, intersection, source/result behavior, watertightness, fidelity, and triangle constraints.
92. [Greybox a playable area](https://create.roblox.com/docs/tutorials/curriculums/core/building/greybox-a-playable-area) — current reference for simple-shape planning, explicit transforms, alignment, organization, CSG, and playtesting before polish.

## Corpus lessons

The most repeated, cross-source lessons are:

- reference before detail
- greybox before polish
- use the player for scale
- design the silhouette and large/medium/small hierarchy
- create reusable canonical modules
- use pivots and grid discipline
- distinguish artistic style from polygon count
- build cleanly before lighting
- reuse mesh and texture IDs
- use simple collision
- test multiple angles and real gameplay
- measure performance on a baseline device
