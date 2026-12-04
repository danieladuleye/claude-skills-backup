---
name: ai-model-pipeline
description: The end-to-end AI-assisted workflow for making Roblox models: a reference from ChatGPT image gen (via the browser pane) or real sources, a build in Blender through the MCP, a scored fidelity loop, then a low-poly bake, rig and import into Studio. Use when Daniel asks to make a model, creature, character, weapon or prop with AI, or for "make it look like this image". Routes to the blender-* and roblox-* skills for each step.
---

# AI model pipeline (reference to Studio)

Assembled 2026-11-25 from what actually works:
- **30dev's** Blender MCP workflow
- **Kale_3D's** hand-modelled pet packs (the look everyone copies)
- **HollyHollers'** scanned-asset library
- our own Blender skills

The AI "monster prompts" in Downloads copy the look but skip the craft, and their results show it. This skill keeps their good parts (numbers, palette roles, feature caps) and adds what they lack: orthographic references, a scored fidelity loop, game budgets, rigging and import.

**Load first:** `blender-core`, then the step skills named below. For Roblox rules, `roblox-sauce`. Never finish without `blender-asset-qa`.

## 0. Decide if AI should make it at all
| Need | Best source |
|---|---|
| Realistic props (furniture, tools, pottery) | Sketchfab scans marked commercial-use (CC-BY: credit in-game). Decimate to budget. Check every licence. |
| Stylised pets or creatures at shop quality | Buy or commission (e.g. Kale_3D-style packs), or a fully guided build here. Hand topology wins for anything that's rigged. |
| Weapons, props, structures | This pipeline does them well. |
| Humanoid anime characters | This pipeline only with heavy iteration. Faces and hair are the hard part; budget the most rounds here. |

## 1. Reference (the step that decides quality)
- **Get orthographic views:** front, side and back, the same scale, a plain grey background and no perspective. One angled hero image isn't enough.
- **Hard-surface items:** also ask for an **exploded diagram** (30dev's trick). It shows every part separately, so the build matches part by part.
- **Where references come from:**
  - **ChatGPT in the browser pane** (Daniel signs in himself).
  - Codex CLI can't generate images headless: it needs an API key.
  - Type the prompt, wait for the image, then **ask Daniel to click the image's download button**. The pane can't save files, and pulling it through ChatGPT's API needs his session token, which is not allowed.
  - Pick it up from `~/Downloads` and keep the prompt next to it in the asset folder.
- **Reference prompt template:**
  "Generate an image: orthographic reference sheet of [ONE-SENTENCE THING], front / side / back views side by side at identical scale, [STYLE: low-poly faceted | voxel | anime cel-shaded], flat even lighting, plain light grey background, no text, no props."
- **Blueprint before building** (borrowed from the monster prompts, filled from the reference):
  - W/H/D ratio
  - 4-5 colour roles as hex (body in 3 shades, contrast, dark details, claws or horns, ONE glow)
  - at most 5-6 hero features with counts
  - a clean silhouette and chest (no random clutter)

## 2. Build in Blender (through the MCP)
- Block out the silhouette first (`blender-workflow-recipes`). Set the camera to the reference angle and fix proportions before adding detail.
- Mirror modifier for symmetry. Parts overlap at the joints, and the feet sit on the ground.
- Style-specific skills:
  - `blender-stylized-npr` (cel and anime)
  - `blender-hardsurface-modeling` (weapons)
  - `hybrid-creature-modeling` (creatures)
  - `blender-sculpting` (organic hero pieces)
- **Never** add the random vertex jitter the monster prompts ask for on anything that will be rigged. It deforms badly.

## 3. Fidelity gate (the loop that makes it good)
- Run `concept-target-visual-gate`: render from the reference angles and have a **fresh subagent score it against the reference** (0-100) on proportions, then shapes, then colours and details.
- Fix the 3 biggest differences and re-render. Loop until the score is **80 or more, at most 4 rounds** (30dev's numbers), then show Daniel the render next to the reference.

## 4. Make it game-ready
- **Budgets:**
  - The official limit is **20,000 triangles per mesh** (Roblox creator-docs, art/modeling/specifications, checked 2026-11-25).
  - Aim for 2-8k for pets and props, under 10k for heroes, and split anything bigger.
  - Rigid accessories have their own budget (check the avatar specs).
- **High-to-low bake:** keep a detailed high-poly, retopologise to low-poly, and bake colour, normals and AO onto it (`blender-retopology-uv`, `blender-texture-baking`). That's how a "high quality" render survives the compression into Roblox.
- **Materials:** Roblox shows no Blender emission or bloom. Glow becomes a Neon part, or an emissive map in SurfaceAppearance. Keep colour zones clean (`blender-pbr-materials`).
- **Rig and animate:**
  - `blender-character-rigging`, `blender-animation`
  - for characters, Daniel's R15 or R6 rigs (memory `use-his-rigs`)
  - only animations his account or group owns will play
- **QA:** `blender-asset-qa` (normals, floating parts, scale, n-gons, UVs, weights). It's mandatory.

## 5. Into Studio
- Export with `roblox-blender-export` (FBX, scale, pivot, origins).
- Upload via the Open Cloud script (memory `gold-bars-game`) or the Studio MCP.
- Check it in Studio under game lighting, at the distance players see it, and on a phone-sized viewport.
- Name parts clearly and set PrimaryPart. Collisions go on a simple hull, not the render mesh.

## What NOT to do
- Don't trust a single AI image for proportions.
- Don't ship decimated "hand-made feel" facets on rigged meshes.
- Don't call it done from a Blender render. It's done when it's in Studio, under game lighting, inside budget.
- Don't use the leaked Throw Food For Animals place's assets (memory `downloaded-ui-kits-2026-11-24`).
