# Routes: video, UI, art style, 3D, sound

## Video (ads, shorts, reels, trailers, devlogs)

Use `reel-study`; it's the measuring tool:
- `study.py URL|file --out DIR`: contact sheets, cuts, motion split (camera / subject / still), sound hits and what each lands on, LUFS, words a minute, first sentence, pivot positions, `timeline.png`
- `compare.py original ours`: the rebuild scorecard

Things to do by eye from full-resolution frames:
- **What made each shot.** A 3D render keeps exact shapes and its shadows obey physics. AI video melts, breaking text and hands. AI stills moved in code move as one flat piece, and nothing inside ever blinks. Screen recordings show real UI. Game footage shows HUD and engine tells.
- **On-screen text**: font family (serif or sans, its weight), size as a % of frame height, colour, position, how it pops on.
- **Script shape**: Is the first line a person doing something, or a fact? Where does the explanation land? Did the idea start from something that already went viral?

## UI (screens, shops, HUDs, menus, websites)

- `scripts/look.py shot.png` for palette with shares, brightness, saturation, contrast, how busy it is, and where.
- Measure layout off a screenshot at a known resolution:
  - element sizes and gaps as a % of the screen
  - the type scale (heading size / body size)
  - corner radius
  - stroke width
  - shadow offset

  Crop and zoom with ffmpeg or PIL when needed.
- Name the system: the one hot-action colour, the spacing grid (8pt?), depth tricks (a lip rect, gradient direction, outline).
- Rebuild with `roblox-ui-styles` / `frontend-design`, then run `look.py` on ours next to theirs.

## Art style and thumbnails

- `look.py` on 5–10 samples, then average the numbers: palette, saturation, brightness, contrast, busy grid (where the eye goes).
- Note silhouette and shape language, outline yes/no and its colour, lighting direction, rim light, the depth-of-field look.
- For a style to match, write a style card: palette hexes, value range, materials, lighting, camera lens. Then make our assets to that card (custom MaterialVariants and colour-scheme law memories).

## 3D models and scenes

- Ours, or a model whose licence allows it: Blender MCP import, then measure:
  - dimensions in studs (1 stud = 0.28 m)
  - triangle count
  - material count
  - UV and texture size
  - pivot location
- Reference renders only (no file): estimate proportions from orthographic-looking frames by measuring ratios against a known part. That's an inference; say so.
- Rebuild with the `blender-*` skills, blockout first. `blender-asset-qa` before it's done.

## Sound

- Music/SFX layout: reel-study's sound-hit lane, plus loudness.
- To name what the sound is: describe it (a pitched bell, a soft thud, a riser), then source our own from a licensed library or make it. Never rip theirs.
