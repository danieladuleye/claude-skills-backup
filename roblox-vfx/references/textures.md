# Pack textures

The catalogue comes from the free VFX pack place `VFX.rbxl` collected by **fe_ct**. If the user has the place, "take it
from vfx.rbxl" means: reuse that pack's emitters and textures, not draw new ones and not build Parts. Ask where their
copy lives.

## Using the pack

- The ids below are already proven in shipped effects.
  Copy the ones you need into the current game's texture table, named by what they look like.
- For a texture not listed here: ask the user to open `VFX.rbxl` in Studio (or open it yourself if a Studio instance
  has it), find the emitter by name with `search_objects`, read `Texture` and the emitter's numbers with
  `get_instance_properties`, and translate them into a preset. The pack's own emitter numbers are a good starting
  point, scaled to the game.
- Credit: the textures and the boulder mesh belong to third-party authors (the pack is collected by fe_ct and includes "The Golden Particle Pack",
  "PARTICLE PACK by ReiAkaris", and the pack's "Gravity attack", "Old Fireball" and fire samples). List what the game
  uses in its effects README (for example `Assets/Effects/README.md`) and confirm the assets load
  in the live experience before release.

## Catalogue

Kinds: **4x4** = flipbook sheet (keep particles a few studs wide, `FlipbookLayout.Grid4x4`, usually `OneShot`);
**2x2** = 2x2 sheet; **single** = one image (fine at large sizes); **black** = drawn on black with no alpha, particles
only with `LightEmission` near 1; **alpha** = has transparency, safe on decals and SurfaceGuis. A particle texture
not marked alpha may still be on black, so keep it on particles. Some "Look" entries come from the name rather than
from testing; judge the texture at its real size before relying on it.

### Fire and smoke

| Name | Id | Kind | Look |
| --- | --- | --- | --- |
| ToonFireA | 11395089850 | 4x4 | hand-drawn cartoon flame |
| ToonFireB | 11395090403 | 4x4 | hand-drawn flame sheet, bright core (meteor white-hot front) |
| ToonFireC | 11395118687 | 4x4 | hand-drawn flame variant |
| CartoonFire | 107737100947667 | 4x4 | chunky cartoon fire (meteor rim ring) |
| FlameWisp | 16504098653 | 4x4 | thin rising flame wisp |
| FlameTongues | 11208218294 | single | tongues of flame |
| ToonSmoke | 16669188960 | 4x4 | puffy cartoon smoke |
| StylizedSmoke | 16867354344 | 4x4 | stylised smoke puff |
| InkSmoke | 11822996479 | 4x4 | hard-edged inked smoke |
| Streaks | 16867530947 | single | thin wispy streaks; ripples when large |

### Sparks, stars and flares

| Name | Id | Kind | Look |
| --- | --- | --- | --- |
| DiamondSpark | 16879828729 | single | diamond spark; good with `VelocityParallel` |
| ShardSpark | 16879808635 | single | shard-shaped spark |
| Dot | 16878181512 | single | renders as a tiny spark or soft halo dot |
| ImpactShards | 16892268625 | single | burst of shards |
| StarGlare | 17062452122 | single | soft star glare |
| SharpStar | 16892282672 | single | sharp four-point star |
| Flare | 91924863141962 | single | lens-flare star (wind-up / summon flare) |
| SoftDisc | 1084982817 | single | soft round glow |

### Rings, impacts and cracks

| Name | Id | Kind | Look |
| --- | --- | --- | --- |
| ThinRing | 2515337227 | single | thin ring |
| ThickRing | 244221613 | single | thick ring |
| WispRing | 18765326355 | single | wispy ring |
| RingPulse | 126034245450101 | 4x4 | ring pulsing outward |
| ShockSheet | 16477162837 | 4x4 | ring of energy bursting outward |
| ImpactRing | 115257157082446 | 4x4 | impact ring |
| ImpactLines | 71570654111653 | 4x4 | radial speed lines |
| ImpactSpikes | 16880024457 | 4x4 | spiky impact |
| StarBurst | 116952409636124 | 4x4 | star-shaped burst |
| FlashImpact | 14379744080 | 4x4 | bright impact flash |
| CrackBurst | 118883496017040 | single, black | ground cracks; flat additive particle, never a decal |
| CrackRing | 100448991779680 | single, black | ring of cracks; flat additive particle |
| Shatter | 13312871240 | single, black | shattered pieces |

### Cuts, wind and energy

| Name | Id | Kind | Look |
| --- | --- | --- | --- |
| SlashCrescent | 16939611858 | 4x4 | crescent cut that sweeps open |
| SlashCuts | 16923007448 | 4x4 | cluster of thin vertical cuts |
| CutLine | 7886908733 | single | one razor-thin straight cut, drawn tall; rotate to aim |
| InkCrescent | 11189077263 | 2x2 | wide inked crescent |
| Crescent | 7356491644 | single | crescent |
| WindSwirl | 7216847656 | single | wind swirl |
| ChargeRays | 15041986621 | 4x4 | rays spiralling into a charge |
| ChargeSparks | 15041986460 | 4x4 | crackles spiralling into a charge |
| ElectricArcs | 16676250078 | 4x4 | small electric arcs |

### Beam bodies (on Beam instances, not particles)

| Name | Id | Kind | Look |
| --- | --- | --- | --- |
| BeamFlow | 12781828706 | white, not on black | white energy flow with hand-drawn edges |
| BeamWisps | 9541055154 | black | soft wisps, additive |
| BeamStreaks | 10365550877 | black | fine streaks, additive |

### Ground marks (decals)

| Name | Id | Kind | Look |
| --- | --- | --- | --- |
| CraterStain | 17067103637 | alpha | scorched crater stain |
| SummonSeal | 7216853898 | alpha | summoning seal; circle telegraph in the attacker's colour |
| RadialRing | 11058965417 | alpha | radial ring |

### Engine built-ins and meshes

- `rbxasset://textures/particles/fire_main.dds` - Roblox's built-in fire; only as a soft beam wake.
- Mesh `Boulder` 472718790, native size (62.079, 77.511, 35.061) - craggy pack boulder (the meteor).
- Mesh `Cone` 1033714, native size (1.9, 0.75, 1.9), tip along +Y - Roblox's classic cone; stretched thin it makes a
  needle.
