# Measured Place Studies

Calibrated defaults derived by dissecting two real Studio places on 2026-08-20. Every number here was measured, not estimated. Use these to turn the qualitative rules in the other references into concrete starting values.

Sources:

- `AI Building & Model Training` (place 94550637642478) — 65,772-part reference corpus plus three completed builds and one rejected build.
- `LimonkowyTemplate.rbxl` — a purchased modern tycoon template, 9,000-part plot map.

The two places sit at opposite poles of Roblox art direction. Decide which pole a job belongs to before choosing any number below.

## Contents

- The two poles
- Corpus-wide constants
- Surface policy (the stud law)
- Architecture dimensions
- Roof pitches
- Grid discipline as a quality test
- Palette structure
- Collision and shadow budgets
- Case study: accepted vs rejected
- Modular plot construction
- Rejection checklist from measured defects

## The two poles

| Control | Classic stud (training place) | Modern tycoon (Limonkowy) |
| --- | --- | --- |
| Dominant class | `Part` 94% | `Part` 82%, `UnionOperation` 14%, `MeshPart` 4% |
| Material | `Plastic` 95%+ | `Plastic` 96%, `Neon` for signage/FX |
| Palette width | 5–20 BrickColors per build | 44 BrickColors in one map |
| Saturation | muted earth tones | maximum saturation |
| Surfaces | Studs 27–100% of faces | Smooth 59%, Studs 27%, Universal 14% |
| Massing | asymmetric, multi-gable | one simple gable per building |
| Detail location | entrances, gables, corners | none; detail lives in props and UI |
| Reads at | walking distance | medium-to-far, in motion |
| Lighting | near-default | full graded stack |

Neither is more correct. A cosy/nostalgic game takes the left column. A front-page simulator takes the right. Mixing them without writing down which control comes from which pole produces the incoherence visible in the rejected build below.

Limonkowy's graded lighting stack, for reference: `Brightness 2.5`, `ClockTime 14.5`, `Ambient (0.66, 0.12, 1.0)` — a strong purple — with `OutdoorAmbient (1.0, 0.80, 0.78)` warm, `ShadowSoftness 0.2`, `EnvironmentDiffuseScale 0.796`, `EnvironmentSpecularScale 0.01`, plus Bloom `intensity 0.95 / size 35 / threshold 2.06`, ColorCorrection `brightness 0.2 / tint (0.92, 1, 1)`, SunRays `intensity 0.04`, Atmosphere `density 0.1 / haze 1 / glare 0.45`. The coloured ambient pair is what produces the candy look; it is not achievable with default lighting.

## Corpus-wide constants

Measured across 65,772 parts of reference assets:

- `Plastic` 95.4%. Every other material combined is under 5%. **In classic stud work, visual separation comes from colour and geometry, never from material variety.**
- Anchored 97.4%.
- The three completed builds are 100% `Plastic` and 100% anchored. Zero exceptions.
- Dimension frequency, most common first: `1`, `2`, `0.5`, `1.2`, `3`, `0.1`, `4`, `1.5`, `0.3`, `0.4`, `5`, `1.6`, `6`, `8`.
  - `1.2` and `0.4` are the historical Brick and Plate heights and they survive into current stud work.
  - `0.1` is the thinnest trim that appears in volume; below that, parts z-fight.
- Rotation families are overwhelmingly 90° multiples: `0/0/0`, `0/±90/0`, `0/180/0`, `0/0/90`. Non-cardinal rotations belong to roofs and scattered decor only.

## Surface policy (the stud law)

Measured across 3,094 parts in the three completed builds.

**`BottomSurface` is `Studs` on 0% of parts. Zero. In all three builds.** The underside is never studded — it is never seen, and studding it causes z-fighting where parts stack. This is the one universal surface rule.

Beyond that there are three valid policies. Pick one per build and hold it:

| Policy | Top | Sides | Example |
| --- | --- | --- | --- |
| Full-stud | 96% | 92% | Blackpine_Hall |
| Top-weighted | 84% | 33% | Simple_Stud_House |
| Minimal accent | 34% | 13–17% | Simple_Stud_Cabin |

Top-weighted means studs on upward-facing surfaces — decks, sills, ledges, roof planes, dentil courses — with vertical faces mostly smooth.

**Stud application tracks part thickness, not colour.** Studded-part rate by minimum thickness in Blackpine_Hall:

| Min thickness | Studded |
| --- | --- |
| < 0.3 | 11% |
| 0.3 – 0.6 | 99% |
| 0.6 – 1.0 | 100% |
| 1.0 – 2.0 | 99% |
| ≥ 2.0 | 99% |

Rule: **studs go on parts ≥ 0.3 studs thick; thinner slivers stay Smooth.** A stud on a 0.1-stud sliver reads as an artifact and z-fights against whatever it sits on.

Glass is always Smooth. Every glazing colour measured (`Pastel Blue`, `Light blue`) is 0% studded across all builds.

A trap worth naming: **studs disappear on dark colours and pop on light ones.** Blackpine's dark timber frame is 82% studded but reads as smooth in a screenshot, while the cream infill beside it reads as obviously studded. The framed-panel look comes from that value difference, not from selective surfacing. Do not "fix" a dark member by removing its studs — you will only create inconsistency that shows at close range.

## Architecture dimensions

Recorded in the completed builds' own design briefs and confirmed against geometry.

Two-storey house (`Simple_Stud_House`, 966 parts, 82 × 49 × 80 bounding box):

- ground floor occupies Y `2.8` → `15.5` (12.7 studs)
- story belt occupies Y `15.5` → `16.7` (**1.2 studs — the Brick height**)
- upper floor occupies Y `16.7` → `29.5` (12.8 studs)
- doors `7` wide × `10.7` tall minimum
- windows `6–7` wide × `8` tall
- stair rise solved exactly to the upper floor datum, never approximated

One-room cabin (`Simple_Stud_Cabin`, 179 parts, 30 × 20 × 42):

- main shell `24 × 18`
- porch adds `6` studs forward
- roof half-span derived from the shell plus a **`1.5`-stud eave**

Grid contract used by both: **`1` stud structure, `0.5` trim, `0.25` mullions and anti-z-fighting offsets.**

Wall thickness across the whole reference corpus is overwhelmingly **`1` stud**, with `0.5` for interior partitions and thin trim. This held in every house reference measured.

Whole-house footprints in the corpus cluster at **26–37 studs wide × 20–26 tall** for a standalone dwelling. With a 5-stud avatar that is roughly 6–7 avatars wide and 4–5 tall.

Repeated element counts from Blackpine_Hall show where craft actually goes: `0.75 × 8 × 0.75` posts appear 114 times, `6 × 0.45 × 6` floor tiles 112 times, `0.8 × 3 × 0.8` balusters 52 times, `0.35 × 6.5 × 0.5` window mullions 35 times. **A polished build is a small number of canonical small members repeated many times**, not many unique parts.

## Roof pitches

Measured from part tilt angles:

- **45°** is the default gable and the most common angle in the corpus.
- **30–38°** is the standard domestic range. `Simple_Stud_Cabin` uses 32° for the main roof and 38° for a secondary; `Simple_Stud_House` uses 16° (porch), 31°, 37°, 41°.
- **A porch or veranda roof always sits shallower than the main roof it attaches to.** 16° against 31–41° in the measured house.
- **Gambrel/barn** is a two-slope roof: steep lower at **64°**, shallow upper at **23°** (measured on `Stud barn`).

Derive the angle from rise/run against the actual shell width plus eave, then rotate. Do not rotate by eye and resize to fit.

## Grid discipline as a quality test

Take every part position, subtract a reference part's position, and histogram the fractional remainder. This cleanly separates careful builds from freehand ones, and it is the fastest quality signal available.

Clean references, ~97% of coordinates land in {0, 0.25, 0.5, 0.75}:

- `house` — 10 buckets, dominated by 0 / 0.25 / 0.5 / 0.75
- `Empty stud house` — 323 of 339 coordinates on the quarter grid
- `Jungle House` — 129 of 132

Freehand references, 19–20 scattered buckets with no dominant value: `Stud House`, `Studded Cabin`, `Tiny House`, `Studded Desert House`.

**Any residue bucket outside {0, 0.25, 0.5, 0.75} is a defect.** Run this test on your own output before review. Note that measuring against the model pivot gives a false negative — an ungrouped model's pivot sits at the bounding-box centre, which is itself often off-grid. Always measure relative to a structural part.

## Palette structure

Per-build colour counts and the share held by the dominant colour:

| Build | Colours | Dominant share |
| --- | --- | --- |
| Studded Cabin | 6 | Reddish brown 77% |
| Jungle House | 4 | Earth orange 82% |
| Studded Desert House | 2 | Daisy orange 52% |
| Simple_Stud_Cabin | 13 | Reddish brown 56% |
| Blackpine_Hall | 20 | Cocoa 36% |
| Simple_Stud_House | 26 | Cocoa 39% |

Rule: **one dominant colour holding 35–80% of parts, one or two supports, and two to four accents used sparingly.** Blackpine's only saturated accents are a gold door ornament and orange tower shutters; everything else is cream, dark brown, dark green, and stone.

The corpus-wide favourites, in order: `Earth green`, `Shamrock`, `Dark stone grey`, `Reddish brown`, `Institutional white`, `Forest green`, `Black`, `Pine Cone`, `Fawn brown`, `Really red`, `Brown`, `Lily white`, `Parsley green`, `Dark taupe`, `Medium brown`, `Bronze`.

The working cream-and-timber house palette measured in the accepted builds: `Light brick yellow` or `Wheat` walls, `Cocoa` timber and trim, dark green or near-black roof, `Hurricane grey` or `Medium stone grey` stone base, `Rust` or `Dark red` chimney, one brass or gold accent.

## Collision and shadow budgets

All three completed builds land in a narrow band:

- **`CanCollide` on 34–38% of parts.** Roughly two thirds of a polished build is non-colliding decoration. The 65k-part toolbox corpus sits at 83% — that is the defect, not the target.
- **Anchored 100%.** No exceptions in any accepted build.

From the modern template:

- **`CastShadow` on 28% of map parts and only 2% of decor parts.** Foliage and small dressing cast no shadows at all. This is the cheapest large performance win available and it is invisible in review.
- 16 unique mesh IDs serve 186 MeshParts — roughly 12× reuse per mesh.

The template also demonstrates a real defect worth avoiding: its `Decor` folder is **100% `CanCollide`**, including 0.3 × 1.6 × 0.3 grass blades. Grass you can bump into is both a performance cost and a movement annoyance.

## Case study: accepted vs rejected

Two mansions, comparable part counts, opposite outcomes.

| | Blackpine_Hall (accepted) | Briarwood_Grand_Manor (rejected) |
| --- | --- | --- |
| Parts | 1,966 | 2,143 |
| Bounding box | 182 × 57 × 196 | **260 × 101 × 378** |
| Tilted parts (roof pitch) | many, 3–24° plus gables | **zero** |
| Stud faces | 78% | 9% |
| Dominant colour | Cocoa 36% | White 42% |
| Rotations at `0/0/0` | 80% | 87% |

What the rejected build got wrong, in order of severity:

1. **No roof pitch anywhere.** Every roof is a flat slab with a lip. It reads as a green tabletop. This alone is disqualifying.
2. **Scale for the wrong camera.** 378 studs long and 101 tall — legible only from an aerial screenshot, never from the player's position.
3. **No value contrast.** Cream walls, cream trim, pale green roof, white windows. Nothing anchors the eye.
4. **Uniform façade rhythm.** One window repeated the full length with no focal break; the entrance porch is tiny against the mass.
5. **Evenly distributed detail.** The same cornice everywhere instead of concentration at entrance, corners, and roof breaks.
6. **Committed to no surface language.** 9% studs is neither classic nor deliberately smooth.
7. **Style-incoherent grounds.** Smooth round mesh trees against a blocky part building, plus evenly spaced identical lamp posts and a symmetric fountain axis.

Its folder hierarchy was fine and every part was anchored. **A clean audit does not make a build good.** The failures above are all design failures that pass every technical check.

## Modular plot construction

The tycoon template's layout, worth copying wherever a game needs per-player plots:

- `Main → Plots → 1..6`, each plot exactly 1,518 descendants — one canonical plot cloned six times.
- Plots occupy two columns at X `34.6` and `121.6` (87 apart), rows at Z `-163`, `-106`, `-26`, `41`, `122`, `179` (137–147 apart).
- Rotation counts appear in matched pairs — `0/0/0` × 1,092 against `0/180/0` × 1,092, and `0/90/0` × 538 against `0/-90/0` × 537 — the signature of mirrored modules rather than hand-placed copies.
- Each purchasable is a Folder holding a `NumberValue` (price), a `StringValue` (dependency), and the Model. Buttons live in a sibling `Buttons` folder as numbered 0.8 × 4 × 4 pads.
- Plot span 114 × 31 × 76 studs.

Data lives beside geometry, so one script drives every purchase without hardcoding.

## Rejection checklist from measured defects

Reject a build that shows any of these, all observed in real references:

- a roof with no tilted parts
- `BottomSurface = Studs`
- studs on parts thinner than 0.3 studs
- position residues outside {0, 0.25, 0.5, 0.75}
- `CanCollide` above roughly 40% on a finished structure
- colliding foliage or grass
- `CastShadow` left on for small decorative dressing
- a dominant colour under 30% share, or more than ~8 colours reading at once on a small build
- a façade longer than about 60 studs with no focal break
- material variety substituting for colour and value contrast
- mesh trees against part architecture, or any unstated cross-pole mixing
- evenly spaced identical props along an axis
