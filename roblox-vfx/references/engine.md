# Roblox engine quirks for VFX

Each finding here cost at least one wrong iteration while building the effects of a horde game. They are engine
behaviour, so they hold in every game.

## Particle emitters

- Several `Emit` calls on one host in one frame all spawn at the host's final position. Give each host one position
  per frame and rotate through a few hosts for the other points (a pooled kit caps this with
  `MAX_HOSTS_PER_BURST`). A fire-and-forget kit that makes one host per burst avoids it naturally.
- A host only re-emits at the colour and size its emitters already have. Bursts at many sizes in one moment need a
  few size steps (a few hosts), not a continuous size per point.
- A `Sphere`-shaped emitter fires along its surface normals and ignores `EmissionDirection`. For a directed burst
  from a point, use a point-sized `Box` host (about 0.2 studs) and set `EmissionDirection`.
- A `Disc` shape with `Surface` style emits from the disc's rim: the way to get a ring of flames around an object.
- For a `Front`-emitting host (`CFrame.lookAt` toward travel), `SpreadAngle.Y` is the horizontal fan. If a cone comes
  out too narrow or fans vertically, the axes are swapped.
- `LockedToPart = true` keeps particles riding with a moving host. Needed for a sheath around a falling or flying
  object; without it the particles are left behind as a smear.
- Flat ground particles use `VelocityPerpendicular` orientation; their spawn rotation turns clockwise seen from above.
- `Rotation` is read only at spawn, so particles in flight keep theirs; to aim a flat sheet (a slash crescent), set
  the rotation before the `Emit`.
- 4x4 flipbooks give each frame a quarter of the image. Keep flipbook particles a few studs wide; use sharp single
  images for large rings, cracks and flares, or they turn blurry.
- `ZOffset` decides what draws over what inside a cluster (white-hot front over flames over smoke).
- Freezing an effect by speed 0 sometimes makes particles vanish. Slow down instead (a kit speed of 0.03-0.25, or
  `ParticleEmitter.TimeScale`).

## Textures

- Many pack textures are drawn on black for additive blending and have no alpha. On a Decal or a SurfaceGui they
  render as dark squares. Use them only on particles with `LightEmission` near 1; only alpha textures (stains,
  seals, radial rings) work as decals. `references/textures.md` marks which is which.
- Textures stream on first use, so the first burst can be invisible. Preload every effect texture at start
  (`ContentProvider:PreloadAsync` with the asset ids) and add new ids to that list.
- Judge a texture at the size it will be used: the `Streaks` texture ripples on a big particle, the `Dot` texture
  renders as a tiny spark.

## Beams and trails

- Trails follow their attachments' rotation, so a tumbling object smears a Trail into arcs. Use an axis-aligned
  particle stream instead (host at `CFrame.new(object.Position)`, not the object's full CFrame).
- A `rbxasset://textures/particles/fire_main.dds` beam washes out against a bright sky. Use beams as a soft wake
  behind particles or as an energy body with a pack beam texture, never as the whole look.

## Parts and edit mode

- Welds do not carry parts with an anchored part moved in edit mode (debug stages often run there). Pose child parts
  (eyes on a head, a blade on a hilt) yourself every frame.
- Neon spheres and flat caps read as plastic; testers rejected both.
- Studio's edit mode caches required modules per ModuleScript instance. A module required through an absolute path
  such as `ReplicatedStorage.Shared...` keeps its old code until Studio restarts. Edit-mode debug stages should
  require a fresh clone of the shared folder and use relative requires (`script.Parent`) along their chain.

## UI on parts

- On a Top-face `SurfaceGui` the canvas X axis runs along the part's look vector; an arrow image drawn pointing
  right points along the part's look vector when unrotated.

## Camera

- Apply shake after the default camera (`BindToRenderStep` at `Enum.RenderPriority.Camera.Value + 1`) as a sideways
  nudge and a roll around the view axis. Neither changes the look direction the default camera reads back, so it
  never accumulates or fights player control. Use trauma (shake = trauma squared, decaying over time) so small hits
  stay subtle. On a camera nobody rewrites each frame (Studio's edit camera), take back last frame's offset first or
  the view drifts.
