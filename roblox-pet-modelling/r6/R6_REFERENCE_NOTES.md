# R6 movement: what the reference frames show (2026-12-10)

Clips are in `clips\`; the frame sheets are `walk_dense.jpg`, `p1_walk.jpg`, `p1_run.jpg`, `p1_idle.jpg`, `jump_mid.jpg` and `jump_end.jpg`.
The references are:
- an R6 walk made in Blender (HCImV_M6G4s);
- a Blender-to-Studio R6 movement pack (0K69Og1ePCg);
- a Moon Animator jump tutorial (F_W_gx9Pax8).

## Walk (30-frame cycle at 30 fps; one step every 15 frames)
- **Arms:** a big swing, about 45–70° forward and 25–30° back. The forward arm swings *inward across the belly*, not straight ahead.
- **Torso:** twists about 8–15° toward the forward arm. The head counter-turns and stays facing forward.
- **Passing pose:** the back leg comes forward **lifted up** (translated up off the hip) and angled forward. That is the fake knee bend; R6 has no knee, so the lift is everything.
- **Contact:** the legs are wide, and the body is at its lowest just after contact (the "down" pose).
- The body rises on the passing/up pose. The torso is slightly forward and the head is level.

## Run (about 22 frames)
- **Lean:** a heavy forward lean of about 25–30°.
- **Arms:** pump up to chest or face height and across the body; the back arm goes well behind.
- **Front leg:** drives up, about 60° forward and lifted.
- **Back leg:** kicks back and up, about 60–70°, also lifted.
- **Flight:** a real airborne phase.
- **Torso:** twists hard, rolls side to side each step, and the head counter-tilts to look forward.

## Idle
- Legs slightly apart.
- Arms hang **slightly away** from the body, a few degrees out, never into it.
- Barely moving: a slow breath, a tiny head drift and a small weight shift.

## Jump (Moon tutorial)
- **Start → anticipation crouch:** the torso drops and the **legs are "detached"**, translated up into the hips to fake bent knees. Keep the anticipation short in games.
- **Takeoff:** the body stretches, the arms go up and the legs point down.
- **Air:** the legs tuck, lifted and angled forward, and the arms go out for balance.
- **Before landing:** the legs reach down.
- **Landing:** a deep crouch, again with the legs translated up, then a recovery to idle.

## Rules from the tutorials (Moon walk tutorials)
- Keyframe poses: contact, down, passing, up.
- Keep legs and torso **linear**, and ease the **arms and head**.
- Treat the torso's vertical motion like a ball bounce.
- The head and chest drag a frame or two behind.
- Lean toward the leading foot.

## What my first attempt was missing
- No leg lift on the passing pose.
- No leg translation for crouches.
- Tiny arm swing, and arms angled into the body.
- No real torso twist.
- Sine-driven motion with no poses.
- Body grounded every frame, which killed the bob.
