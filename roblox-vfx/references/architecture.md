# Effects architecture

Use what the game already has. This file is for a game with no effects layer yet, or before adding a new kind of
primitive. Folder placement and naming follow the project's own rules; effects are client-side modules.

## Three layers

1. **Presets (data)** - a typed module with the texture table, emitter specs, meshes and palettes. No Instances; only
   small builders (`curve`, `colors`, `range`, `sparks(...)`).
2. **Kit (primitives)** - turns a preset name into Instances: `Emit` / `Burst` (once), `Stream` (rate over time,
   returns a stop handle), and when needed `Decal`, `Light`, `Prop`, `Rocks`, `Shake`, `Preload`. Owns pooling, caps
   and cleanup through the project's lifetime library (a Janitor/Maid/Trove/scope equivalent).
3. **Choreography (recipes)** - one recipe per gameplay event that calls the kit at the right beats, positions and
   tints. Short, because looks live in data.

Telegraph widgets, if any, sit beside the choreography as their own pooled views.

## Emitter spec

A portable shape for presets:

```luau
export type Emitter = {
	texture: number,
	count: number, -- particles per burst; streams use rate
	rate: number?,
	lifetime: NumberRange,
	speed: NumberRange,
	size: NumberSequence,
	transparency: NumberSequence,
	color: ColorSequence?, -- nil means the caller's tint
	lightEmission: number?,
	brightness: number?,
	orientation: Enum.ParticleOrientation?,
	direction: Enum.NormalId?, -- host face particles leave from; Top is world up
	spread: Vector2?,
	acceleration: Vector3?,
	drag: number?,
	rotation: NumberRange?,
	rotSpeed: NumberRange?,
	isFlipbook: boolean?, -- 4x4 sheet played once over each particle's life
	flipbookLayout: Enum.ParticleFlipbookLayout?, -- for 2x2 sheets
	zOffset: number?,
	shape: Enum.ParticleEmitterShape?,
	shapeStyle: Enum.ParticleEmitterShapeStyle?,
	isLocked: boolean?, -- LockedToPart
}
export type Effect = { emitters: { Emitter } }
```

The builder sets `Enabled = false` and `Rate = rate or 0` for bursts, copies every field, scales `Size` keypoints by
the caller's scale, uses the caller's tint when `color` is nil, and sets `FlipbookMode = OneShot` for flipbooks.

## Two weights of kit

**Fire-and-forget** (about 150 lines). `Burst(name, position, { scale, color })` creates a point host Part (0.2
studs, anchored, no collide/query/touch, transparent), builds the emitters, emits once and hands the host to `Debris`
for its longest lifetime. `Stream(name, attachment, color)` parents enabled emitters to a moving attachment and
returns a stop function that disables them and lets live particles fade. Right for a few effects per second and
nothing to cancel.

**Pooled kit** (about 1000 lines). Hosts are created once per preset and reused; each host serves one position per
frame and the kit rotates through up to `MAX_HOSTS_PER_BURST`. Every kind has a cap (decals, lights, props, rocks,
cues, animations). Nothing yields and there is no `task.delay`: the kit keeps a timeline, `At(time, group, run,
late)` for cues and `Animate(group, duration, step, finish)` for motion, both advanced by one `Update(now)` from the
client's shared frame. `Cancel(group)` and `Reset()` stop an effect at any point; every `finish` runs exactly once to
return pooled objects. Right for hordes, many simultaneous effects, and effects that must cancel or survive late joins.

Start light. Move to the pooled kit when profiling shows allocation spikes, effects need cancelling, or density grows.

## Timing contract with the server

- The server sends compact gameplay facts (event id, kind, origin, direction, `startsAt`, `resolvesAt`), never
  cosmetic Instances. Each client derives effects from those facts and shared geometry.
- Cue beats on the game's world clock (one that pauses with the match), not `os.clock()` at receipt.
- Drop a cue that comes due more than its late limit after its time (0.3 s worked), so a client joining mid-attack
  never replays an old burst. Wind-ups may start late while the hit is still ahead.
- If the server removes an attack well before `resolvesAt` (about 0.25 s grace), cancel its cues and streams; a
  removal at or after resolve is the normal finish and the impact still plays.
- Volley spots come from a shared function seeded by the event id, so no point needs replicating.

## Camera shake

Trauma model: impacts add trauma that decays (about 1.6 per second); visible shake = trauma squared. Bind after the
default camera (`BindToRenderStep` at `Enum.RenderPriority.Camera.Value + 1`) and apply a sideways nudge (up to ~2
studs) and a roll (up to ~3 deg) driven by noise at ~22 Hz. On a camera nobody rewrites each frame (Studio's edit
camera), take back last frame's offset first.
