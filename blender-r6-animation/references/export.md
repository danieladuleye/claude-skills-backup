# Export to a game

Read the world matrices of the six visible part meshes per frame (`anim.object_track`) and turn them into the six R6
`Motor6D.Transform` values (RootJoint, Neck, Right/Left Shoulder, Right/Left Hip). Reading the visible parts, not the
control bones, keeps the lowest-edge feet exactly as approved.

## The maths

- `B(f)` = Blender object matrix of a part at frame f; `B_rest` = the same with every control at rest and legs in IK.
- `K` maps Roblox axes to Blender axes: Roblox +X, +Y, -Z(forward) -> Blender +X, +Z, +Y, i.e.
  `K = [[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]]`.
- Roblox rest poses `P_rest`: HumanoidRootPart at (0, 3, 0) facing -Z, every other part built through the standard R6
  joints: `P1 = P0 * C0 * C1^-1`.
- Part pose: `P(f) = K^-1 * (B(f) * B_rest^-1) * K * P_rest`.
- Joint transform: `T(f) = C0^-1 * P0(f)^-1 * P1(f) * C1`. HumanoidRootPart stays at rest; sway lives in RootJoint.
- Standard R6 C0/C1 (check one character in Studio first):
  - RootJoint: C0 = C1 = CFrame(0,0,0, -1,0,0, 0,0,1, 0,1,0)
  - Neck: C0 = (0,1,0, -1,0,0, 0,0,1, 0,1,0), C1 = (0,-0.5,0, same rotation)
  - Right Shoulder: C0 = (1,0.5,0, 0,0,1, 0,1,0, -1,0,0), C1 = (-0.5,0.5,0, same)
  - Left Shoulder: C0 = (-1,0.5,0, 0,0,-1, 0,1,0, 1,0,0), C1 = (0.5,0.5,0, same)
  - Right Hip: C0 = (1,-1,0, 0,0,1, 0,1,0, -1,0,0), C1 = (0.5,1,0, same)
  - Left Hip: C0 = (-1,-1,0, 0,0,-1, 0,1,0, 1,0,0), C1 = (-0.5,1,0, same)
- Exporting every second frame (30 fps) is enough when the player lerps; drop the duplicate last frame of loops.

## Route A - baked transforms played by the game

Write a generated Luau module (one comma-separated string per clip: x, y, z, qx, qy, qz, qw per joint per frame, LF
line endings, never edited by hand) and a small client player that parses a clip on first use, samples with lerp,
crossfades from the last written pose and writes `Motor6D.Transform` (or C0 over the rest offset in Studio edit mode).
For attacks, stretch the windup (start frame -> impact frame) over the replicated warning time and play the rest in
real time. Cheap for many pooled characters, no uploads; changing a clip means rerunning the generator.

## Route B - Roblox Animator assets

Build a `KeyframeSequence` in Studio from the same transforms: one `Keyframe` per frame (`Time = frame / fps`), a
`Pose` tree `HumanoidRootPart` -> `Torso` -> `Head`, `Right Arm`, `Left Arm`, `Right Leg`, `Left Leg`, each Pose's
`CFrame` = the Transform of the joint whose Part1 it names. Preview with
`KeyframeSequenceProvider:RegisterKeyframeSequence` (Studio only); publishing the animation is the user's action.
Check the first clip carefully: this route was not used in a shipped game yet.

## Checking in Studio

Edit mode ignores `Motor6D.Transform`: place parts with `Part1.CFrame = Part0.CFrame * C0 * T * C1:Inverse()` to
compare with Blender. In a playtest, check gaits do not slide (stride speed, `locomotion.md`) and attack impacts land
on the damage moment.
