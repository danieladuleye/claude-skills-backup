---
name: blender-r6-animation
description: Hand-animate Roblox R6 characters in Blender (aeresei's R6 IK/FK rig) driven by Claude over a local Blender add-on socket, and ship the clips into any Roblox game - run and walk cycles, idles, attacks with windups, hit reactions, jumps, emotes, any character or enemy motion. Use this skill whenever the user asks to make, redo, tweak, smooth or review an animation, a gait, a pose, a windup, a run or walk cycle, or says an animation looks wrong (jerky, blocky like Minecraft, drunk, squatting, legs too narrow, body behind the legs, head looking up), even if Blender is not named. Also use it when exporting animations to a game or setting up an animation pipeline.
---

# Hand-made R6 animation in Blender

Clips are authored as code (key poses -> splines -> baked actions) on the R6 IK/FK rig in a running Blender, previewed
as coloured GIFs, approved by the user, then exported into the game. Everything here was learned over ~15 rejected
iterations before the first approved run; it applies to any R6 character. R15 needs a different rig.

Read the matching reference before you start:

- `references/setup.md` - Blender, the rig, the socket add-on and the `anim.*` commands it must provide. Read first on
  a new machine.
- `references/rig.md` - rig geometry, channel conventions, the bundled library, previews.
- `references/locomotion.md` - the approved run and heavy walk recipes with numbers. Read before any gait.
- `references/attacks.md` - attack anatomy, timing against gameplay, extension and jump rules.
- `references/export.md` - getting clips into a game. Read before shipping.
- `references/mistakes.md` - everything that was rejected and why. Skim before showing anything.

## Step 0: learn this game's animation setup

1. Read the project rules (`AGENTS.md`, `CLAUDE.md`, README).
2. Look for project animation notes (`.claude/skills/*anim*`, `Docs/**/*anim*`) and load them.
3. Find how the game plays animations (`Motor6D.Transform`, `Animator`, `LoadAnimation`, `KeyframeSequence`,
   animation asset ids); this decides the export route.
4. Find or propose the art source folder (`ArtSource/<Group>/Animations/`: scripts tracked, `.blend` git-ignored).
5. Blender holds one file at a time and opening another discards unsaved changes; make sure the open file is saved.
6. Ask what the characters should feel like (light and fast, heavy, a style reference).

## Default preferences (confirm with the user)

These produced 9-10/10 results for the original author; treat them as defaults:

- **Smooth above all.** No snaps, no holds that stop dead, no linear in-betweens. Evenly spaced key poses, splines,
  then a light smoothing filter. Measure jerk after every change.
- **Legs carry the quality.** Feet respect the ground (no sinking, no sliding in stance), the body sits over the feet,
  and the stride is wide. The extreme side pose of a walk is a wide inverted V with both legs nearly straight.
- **Not low, not a squat.** Get width from foot placement and leg angle, never by dropping the pelvis.
- **Arms and torso agree.** Swinging arms move with the shoulders, opposite to the legs; locked arms cancel the torso
  twist and follow only the lean.
- **Small twist, small sway.** Big twist makes legs look disconnected; big sway reads as drunk.
- **Every attack has a windup**, then strike, overshoot, settle, recovery; the impact lands when the game deals damage.
- **Head never drifts up.** The rig already stabilises the head; big characters look slightly down.
- "Raise it" usually means translate up, not reduce the lean - ask yourself rotate or translate.
- When the user rates a version and corrects one thing, change exactly that and keep everything else identical; say
  what you could not do.

## Workflow

1. **Setup**: Blender running with the game's blend open, add-on reachable (`references/setup.md`).
2. **Reference first.** Extract frames from the user's reference video, render the rig at the same camera, compare
   side by side. Copy key-pose frame numbers and proportions instead of inventing them.
3. **Block key poses** on a fixed grid (run: every 5 frames of a 40-frame cycle; walk: contact/down/passing/up of a
   60-frame cycle; attacks: one pose per stage). Mirror the second half.
4. **Splines + smoothing** with `layers.py` (`Smooth` for continuous motion, plain lists for pose-to-pose attacks;
   `smooth_passes = 2` for cycles; `sharp=(impact,)` keeps an impact crisp).
5. **Bake**: `bake_ik` (runs), `bake_walk` (walks), `bake_attack` (attacks). Legs stay in IK.
6. **Verify by numbers, then by eye**, render GIFs, send them with a new version prefix, save the blend.
7. **Iterate** on the user's rating; do not move on until they approve.
8. **Ship** through the game's export route, then the project's checks and a playtest. Commit only when asked.

## Patterns that worked

- **Foot z = lowest edge of the leg block**, not the IK target: the visible R6 leg follows the shin, so a tilted block
  drops a corner. The bakers solve the IK target per frame so the authored edge height is exact.
- **Leg extension <= ~0.97-0.98.** At 1.0 the IK knee snaps. Raise the foot, move the path or lower the pelvis slightly.
- **The R6 IK knee always bends forward**, so shift the foot path forward of the hip, keep stance legs near straight,
  and for a standing stance put the feet ~0.28 ahead of the hip.
- **Pelvis height follows the planted leg**: lowest at the wide contact, highest with the support leg under the body.
- **Overlap and drag**: arms lag 1-3 frames; the head lags and counters torso yaw; forward swing larger than back.
- **Attack staging**: held anticipation, strike in ~3 frames, 2-3 frames overshoot, long settle, recovery.
- **Showing work**: colour-coded renders (red right leg, blue left leg, coral right arm, light-blue left arm, yellow
  torso), two views per GIF, a table of what changed with measured numbers.

## Verify before showing anything

- Max leg extension per frame (< ~0.98) and joint acceleration peaks (approved: run ankle ~0.13, walk knee ~0.04,
  attacks spike only at the impact). Compute from `anim.pose_track`.
- Look at key-pose sheets from two cameras and the full GIF yourself before sending.
- After export, check the clip in Studio on the game's real character.

## Gotchas

- Never pipe a long bake or render through `| head`; it kills the script and you send stale previews. Log to a file
  and check timestamps.
- Keep add-on commands narrow and declarative; a generic "run Python" command may be blocked by safety checks.
- Studio edit mode ignores `Motor6D.Transform` and caches required modules.
- On Windows, write generated Luau with `newline='\n'` or StyLua fails.
