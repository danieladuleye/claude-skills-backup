# Locomotion: the approved run and heavy walk

Both are IK-leg clips built from evenly spaced key poses with smooth splines, then a cyclic smoothing filter. They were
approved for a horde game's enemies. Recreate them as clip scripts (actions `Run4`, `Walk2`) from the numbers
below, and start a new gait from the closer one - not from a blank file.

## Shared structure

- 60 fps. Cycle `P`, half cycle `H = P/2`; the left side is the right side shifted by `H` (`shift`), feet x negated
  (`scaled(..., -1)`). `halves(keys)` repeats a half-cycle curve (pelvis bob, torso dip, head nod).
- Key poses per foot: **contact -> down -> passing -> up -> (other contact)**, then the swing.
- Feet: `foot_y` forward position, `foot_z` = lowest edge height (0 planted with zero slope), `foot_x` small lateral
  drift. In stance the foot slides back at constant ground speed: pin the slope (`(frame, y, -SPEED)`).
- Leg extension must stay < ~0.98 every frame (check `review.py`). Most shape fixes are about extension.

## Ninja run - `Run4` (approved after "сгладь все")

A fast, light run: torso leaned ~30 deg, arms locked straight back, arms do not swing with the torso twist.

- `P = 40`, `H = 20`, keys every ~5 frames (FoK tutorial structure: f0 contact, f5 down, f10 passing, f15 up, f20
  mirrored contact). `stable_arms = True`, `smooth_passes = 2`.
- Foot path (right foot): contact y 1.38 -> down 0.68 -> passing -0.01 -> toe-off -0.47..-0.84 -> trailing peak -1.30
  -> fold behind -0.92 (f24) -> knee drives forward -> reach peak 2.02 at f35 (high, flat shin ~54 deg) -> back to
  1.38. z: planted 0 to f10, peels to 0.22 at f15, 0.46-0.60 through the fold, 0.64-0.76 at the reach, down to 0 at f40.
- Pelvis: y (height) `halves([(0,-0.22),(5,-0.31),(10,-0.21),(15,-0.14),(20,-0.22)])` - dips after contact, rises at
  up; z = -0.40 (forward, body over the feet); x sways 0.06 over the support foot.
- Torso: pitch -30 with a -33 dip after contact; yaw +-9 (reduced from 18 - "поворачивай корпус меньше"); roll +-4.
- Head: pitch -4..-6 small nod; yaw counters torso +-3.
- Arms: X -56 (straight back) with -50/-60 lag wobble, left arm 1 frame later; out 2-8; twist +-6.
- Measured: max extension 0.967, ankle peak accel 0.125, knee 0.110. Ground speed about 8.3 studs/s at 1x.
- Width limits: the reach peak at 2.12 snapped the knee (extension 1.0); 2.02-2.04 is the ceiling with the pelvis at
  -0.22. Raising the pelvis shortens the possible stride - say so when the user asks for both.

## Heavy walk - `Walk2` (approved: "хорошо, теперь делай атаки")

A big character's normal, weighty walk: arms swing with the shoulders, shoulders counter-rotate against the hips,
head tilted down.

- `P = 60`, `H = 30`, contact f0 / down f8 / passing f15 / up f22 / other contact f30. `stable_arms = False`,
  `smooth_passes = 2`, baked with `bake_walk` (EXT 0.975).
- Foot path: stance 1.03 -> 0.55 -> 0.09 -> -0.37 -> -0.85 at constant `SPEED = 0.063`/frame, swing -0.90 -> -0.62 ->
  0.10 (passing, z peak 0.34) -> 0.79 -> 1.045 -> 1.03. **The path is shifted forward of the hip** (front 1.03, back
  -0.85): the IK knee bends forward, so a symmetric path leaves the front shin vertical and folds the back shin. With
  the shift both shins open to ~+28 / -35 deg at contact - the wide inverted V the user asked for.
- Pelvis height `halves([(0,-0.21),(4,-0.14),(8,-0.07),(15,-0.04),(23,-0.07),(27,-0.14),(30,-0.21)])`: lowest at the
  wide contact, high and flat through stance (a key at passing that follows the "corner" maths would dip and read as
  a bounce). z 0.02, x sway +-0.07 (bigger read as drunk).
- Torso: pitch -7 with -11 dip; **yaw counter to the legs** (right foot forward -> left shoulder forward -> yaw
  negative at f0), only +-3 because torso yaw also turns the pelvis and the hips (one R6 torso block); roll +-3.5.
- Arms follow the body (normal arms): X -20 back / +26 forward with 3-4 frames drag, right arm back when the right
  foot is forward; out 5-10; twist +6 -> -12 (pronation going forward).
- Head pitch -12 (looking down - big characters), yaw counters torso +-4.
- Measured: max extension 0.991 at the swing reach (kept below the snap), knee accel <= 0.044. Ground speed about
  3.8 studs/s at 1x.

## Lessons that apply to any new gait

- Get width from **foot placement + near-straight legs**, never from dropping the pelvis (squat, 3/10).
- Body over the feet: shift the pelvis forward (hip z negative) until "pelvis vs feet midpoint" in `review.py` is near
  zero or slightly forward through the stance.
- The swing knee should rise to about pelvis height, not above ("колено поднимается сильно вверх"), and the trailing
  heel kick must be eased, not snapped up ("нога назад задирается слишком резко").
- On one R6 torso block, yaw rotates the hips too. Large counter-twist makes the legs look disconnected; keep it
  small and let the arms carry the opposition.
- **Stride speed** = stance distance / stance frames x 60 (studs per second at 1x). The game must play the gait at
  `character ground speed / (stride speed x body scale)` or the feet slide; give the game the number whenever a foot
  path changes, and clamp the playback rate to a sane range (0.4-3 worked).
