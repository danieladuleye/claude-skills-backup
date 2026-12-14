# Designing an effect

## Layers

Name the layers before touching numbers. A good effect is usually 3-5 of these, each a separate emitter in one preset:

- **flash** - one bright frame at contact (`FlashImpact`, `StarGlare`), very short lifetime;
- **core / body** - the thing itself: fire, energy, water, a cut (`ToonFire*`, `CartoonFire`, `SlashCrescent`);
- **glow** - a soft halo behind the core (`SoftDisc`, `Dot` at large size), low opacity;
- **sparks / shards** - fast small bits that sell the force (`DiamondSpark` with `VelocityParallel`, `ImpactShards`);
- **smoke / dust** - slower, longer, darker, drawn under the rest (`ToonSmoke`, `InkSmoke`), tinted by the ground;
- **ground mark** - a ring, crack or stain that stays a moment (`RingPulse`, `CrackBurst` flat, `CraterStain` decal);
- **light and shake** - a short PointLight flash and camera trauma, scaled to the hit, never on every small hit.

`ZOffset` orders them: flash and hot core in front, smoke behind.

## Beats

1. **Anticipation** - a wind-up (flare growing at the source, charge rays pulling in) so the player expects the hit.
2. **Contact** - everything sharp on one frame: flash, ring, sparks, light, shake. Played when the server resolves
   the hit.
3. **Follow-through** - smoke rises, embers drift, the ground mark fades. Longer and calmer than contact.

## Scale and colour

- Size effects against the characters and the real camera distance; check from the player's camera, not a close-up.
- Tint through a palette per source (for example `main`, `bright`, `dark`, `dust`, `rock`) instead of hard-coded
  colours, so a new enemy, team or item gets a matching look from data.
- Fire reads best as a gradient (pale yellow core -> orange -> deep red) over each particle's life.
- Let cosmetic density drop through an amount multiplier before anything gameplay-relevant is touched.

## Readability

- Volleys land on fixed, evenly spaced spots (a ring around the source, spaced from the attack direction);
  projectiles fall straight and never cross. Diagonal falls that crossed were rejected as unreadable.
- Randomness only for spin and jitter, seeded from the event id.
- An effect must not hide what the player needs to read (an enemy's wind-up, a projectile path, a pickup).

## Telegraphs (games with attacks the player can dodge)

Warn only what the user asked for. A language that tested well:

- **wind-up star**: a flare (`Flare` + glare) growing at the attacker's chest, tinted per attacker, opening every
  warned attack;
- **circle warnings**: the summoning seal (`SummonSeal` decal) in the attacker's colour, no fill, no outline, one
  window per volley spot;
- **line warnings**: a strip fading in with chevrons scrolling toward the far end (draw your own arrow texture); a
  dash strip shortens behind the runner;
- some attacks are better announced by the character's wind-up animation alone. Ask rather than adding a warning.

## Proven builds

- **Meteor entry fire**: white-hot `ToonFireB` sheets plus a `StarGlare` locked under the rock (high `ZOffset`); a
  `Disc`-rim ring of `CartoonFire` locked to the rock with upward acceleration so it streams back into a cone; a `Dot`
  halo, a `ToonFireA` trail and an `InkSmoke` streak; a soft beam wake. Rocks fall straight and tumble.
- **Breath / cone**: one stream from the mouth for the attack's duration, wide horizontal spread (`SpreadAngle.Y`),
  fire travelling at the gameplay wave speed.
- **Serpent / chain creature**: a head plus a dense chain of shrinking links following one parametric path that starts
  and ends underground. Sparse links look like beads.
- **Impact set**: core, fire, sparks, smoke, flash, shock ring, ground crack, scorch mark, flying rocks, light, shake.
- **Small-scale game** (a table game): hit sparks, a pocket burst, confetti, an aura and a launch trail use the same
  layering at a tenth of the size.

## Default taste (ask the user for theirs)

These preferences shaped the effects above; treat them as defaults and confirm with the user:

- anime look, readable silhouettes, effects with "personality" that feel alive, never flat geometry;
- Neon spheres or shells, flat neon caps, plain beams as the main look and Trails on tumbling objects read as plastic
  or smeared;
- ideas mentioned mid-task are offered as separate tasks rather than folded into the current change.

When the user gives a numbered list of fixes, fix every item and say which you could verify.
