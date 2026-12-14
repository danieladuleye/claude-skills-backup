---
name: roblox-vfx
description: Build, change or debug visual effects in any Roblox game - particle bursts and streams, impacts, explosions, hit sparks, trails, auras, power-up and pickup effects, projectiles, attack telegraphs and ground warnings, beams, ground decals, light flashes and camera shake - with proven textures from the free VFX.rbxl pack. Use this skill whenever the user asks for a new or reworked effect, more juice, impact or "personality", a look taken from vfx.rbxl, a reference image or a video, or says an effect looks wrong (plastic, smeared, too small, too big, dark squares, invisible, stretched, crossing paths), even if they never say "VFX". Also use it before checking any effect in Studio.
---

# Roblox VFX

Good Roblox effects are textured particles layered and timed with care. Most lost hours come from two places: engine
quirks that only show up in Studio, and building looks out of Parts instead of particles. This skill carries what was
learned building a horde game's attack effects into any Roblox game.

Read the reference you need before acting:

- `references/engine.md` - particle, beam, trail, decal and edit-mode quirks. Read before tuning any emitter.
- `references/textures.md` - catalogue of proven texture ids by look, which are flipbooks, which carry alpha. Read
  when choosing textures.
- `references/craft.md` - designing an effect: layers, beats, palettes, telegraphs, readability, default taste. Read
  before designing a new look.
- `references/architecture.md` - the data -> kit -> choreography pattern, two weights of kit, the timing contract
  with the server. Read when the game has no effects layer yet, or before adding a new kind of primitive.
- `references/verify.md` - project checks, slow-motion screenshots through the Studio MCP, tests and budget. Read
  before reporting done.

## Step 0: learn this game's effects layer

1. Read the project rules (`AGENTS.md`, `CLAUDE.md`, README) for language, strict mode, banned APIs, folder structure
   and commit rules; they override anything general here.
2. Look for project VFX notes (`.claude/skills/*vfx*`, `Docs/**/*vfx*`, `Assets/Effects/README.md`) and load them.
3. Find existing effects code: search for `ParticleEmitter`, `rbxassetid`, `:Emit(`, a `Texture = {` table and
   modules named `*Effects*` or `*Vfx*`. Extend what exists instead of adding a second system.
4. Find how gameplay events reach the client (remotes, a networking library, replicated state, attributes) and which
   clock the client uses; effects are cued from those, not from local guesses.

If the game has no effects layer, propose the smallest one from `references/architecture.md` first.

## Rules that cost the most when forgotten

1. **Looks come from textured particles, not Parts.** Neon shells, flat caps and plain beams read as "plastic". Parts
   are fine for solid props (a rock, a needle) that particles then dress.
2. **Data, not code.** A new look is a new preset entry plus a few lines of choreography; effect code calls the kit
   (`Emit`, `Stream`, `Burst`) and never builds ParticleEmitters by hand. Gameplay timing stays in gameplay config.
3. **Allocation matches density.** A horde game pools every Instance, caps every kind and never yields; a game with a
   few effects per second may allocate and clean up with Debris, but still caps counts.
4. **Effects are client-only and follow the server.** Cue beats from the authoritative event or replicated times so
   late joiners, pauses and cancels stay correct. The impact plays when the server resolves the hit. Nothing visual
   changes gameplay, and the server never requires effects modules.
5. **Readability before spectacle.** Volleys land on fixed, evenly spaced spots; projectiles never cross; randomness
   only for cosmetic spin and jitter, seeded from the event id so every client sees the same thing.
6. **Telegraph only what the user asked for,** in the style the game already uses.
7. **Shared geometry stays in sync.** Where damage or a result happens comes from geometry shared with the server, and
   a test checks the client helper against it.
8. **Check it in Studio.** Static checks prove the code compiles, not that the effect looks right. Look at it slowed
   down from the player's camera before calling it done, or say plainly that you could not.

## Workflow

1. Study the reference. Name the layers: flash, core, glow, body, sparks, smoke, ground mark, light, shake. Most good
   effects are 3-5 layers.
2. Copy the closest existing preset and its helpers. Reuse before inventing.
3. Wire it into the choreography for that gameplay event, tinted through the game's palette.
4. Look at it in Studio, slowed down, from the player's camera, beside the reference. Iterate on numbers (size,
   count, lifetime, speed, ZOffset), not on architecture.
5. When the user approves or rejects a look, record it in the project's VFX notes so later sessions keep the taste.
6. Run the project's checks and tests, then report what changed, what you saw in Studio and what is unverified.
