# Attacks and action clips

Every attack built this way was approved on the first try. Helpers are described in `rig.md`.

## Anatomy of an attack (from the bzS9B3-iVH0 and AH30avEEC9A references)

1. **Stance** - shared neutral pose (`stance(boss)`): torso -5, pelvis -0.09, feet 0.28 ahead of the hip (vertical
   shins with the forward-bending IK knee), arms 6 forward / 8 out, big-character head -10. Start and end every attack
   here so the game's crossfade from walk/run is clean.
2. **Anticipation of anticipation** - a small dip the opposite way (f10-14).
3. **Windup** - the extreme cocked pose, held a few frames (slow in). The torso turns/arches away; heavy attacks step
   into a wide stance first (`widen()`: two sidesteps with a foot lift).
4. **Strike** - ~3 frames from the held pose to the impact pose; the torso leads, the arms trail.
5. **Overshoot** - 3 frames past the impact pose.
6. **Settle/hold** - ~10-15 frames close to the impact pose (lets the VFX read).
7. **Recovery** - back to stance, feet step back (`narrow()`).

Keys are dictionaries per frame; a key may hold only some channels (`body(...)` for body-only, `{"lf": ...}` for one
foot). Later keys at the same frame override earlier ones. Monotone splines per channel, one non-cyclic smoothing
pass faded out around the impact (`sharp=(impact,)`).

## Timing contract with gameplay

The impact frame must line up with the moment the server deals damage, so the hit reads as the cause.

- Read the server's true schedule before designing: when the attack starts, how long its warning or telegraph lasts,
  when damage resolves, any repeated hits. Do not guess from the animation side.
- At 60 fps, **impact frame = seconds from attack start to damage x 60**. With a fixed-length windup, a change on the
  server breaks the sync, so prefer a player that stretches the windup (start frame -> impact frame) over the
  replicated warning time and plays the rest in real time; then a timing change still lands on the hit. The original
  game's player does exactly this.
- Attacks with no warning (contact hits) need a short but readable windup (~0.25 s) and may start a few frames in.
- Repeated hits (a volley of throws) key one throw per interval: interval seconds x 60 frames.
- Each attack should read differently in silhouette. Proven set: overhead hammer (slam), arms spread then palms into
  the ground (ground lines), jump with raised fist (jump slam), crossed arms then alternating flicks (needle throws),
  arch-back inhale then lunge-and-sweep (breath), arms to the sky then flung down-and-out (meteor call), hand up +
  stomp (summon).

## Extension and jump rules

- Arching back with arms overhead pushes the hips up and forward -> extension 1.0. Lower the pelvis ~0.08 in those
  peaks.
- Jumps: feet leave with the pelvis; keep the feet tucked high (z 0.75-1.3 with pelvis +0.5..+0.95) or the legs hang
  straight and snap. Take off from a crouch at pelvis about -0.14, land at feet z 0.12 / pelvis -0.12, then the impact
  crouch.

## Checklist for a new action clip

Author + bake -> numbers and GIFs -> user approval -> export through the game's route (`export.md`) -> config entry
with start/impact frames -> project tests and checks -> look at it in Studio on the real character -> report.
