# Simulator Cartoony

First gauntlet run: the Boosts frame, 2026-11-01. Not yet graded by Daniel.

## References studied

Read from files with lune: TAP INFINITY, Pet Simulator X Overhauled, MoneySimulator, ClickerKIT, V3 Feed A Mosquito, Mine A Template, +1 Drill & Mine, Smash Eggs, Farm a Brainrot, Shoot a Brainrot, Essential UI Pack, Reward Screen. MoneySimulator's Upgrades frame was rendered as the visual reference.

## What repeats

- **Font:** Fredoka One in the five most simulator-like places (`rbxasset://fonts/families/FredokaOne.json`). Inside an existing game, use that game's font: Daniel told ChatGPT "dont use fredoka one" in Split a Slime, where Montserrat Black was the standard.
- **Outlines are tinted, not black:** each color has a dark version of itself (`045814` on green, `003C58` on cyan, `6C101F` on red). The references use chunky pixel strokes; ours stay in the scaled range in SKILL.md.
- **Title breaks out:** tilted -3 degrees, hanging off the panel's top-left corner, doubled text raised 3 to 5%.
- **Same holder trick as Tackle:** MoneySimulator and TAP both use a tiny `Frames` holder.
- **Corners are rounder than Tackle's.**
- **Sliced art:** PSX buttons are 9-slice images, so painted button sheets remain the next step up.

## Build

| Part | Setup |
|---|---|
| `Backing1`, `Backing2` | Rotated -4 and -2, navy `10345C` and blue `3BB1FC`, slightly larger than the panel (from PSX) |
| `Panel` | White rim, navy outline th0.018, aspect 1.45 |
| `Inside` | Gradient `00F2FF` to `0596FF`, rotation 90, outline `025481` |
| `Title` | Fredoka white, stroke th0.08 navy (first pass at 0.12 was too thick), rotation -3, child `Text` at Y 0.47 |
| `Close` | Base `AB161B`, `Face` `FF7B7B` at Y 0.45, `Fill` at 86% with red gradient, outline `6F0F14` |
| Card | Dark base, `Face` at Y 0.47 sharing the outline, `Fill` at 93% with gradient, leaving a light ring |
| `Pattern` | Tiled `16177571489` in the outline color at 0.92 transparency. 0.82 was too loud |
| `Icon` | Centered slightly left, 62% wide |
| `Level` | Small dark pill beside the icon, never across it |
| `Buy` | Green lip `08821E`, `Button` gradient `BEFF28` to `3CD714`, price in Fredoka |

## Card color sets (base, ring, outline, fill top, fill bottom)

- Green: `08A226`, `C9FF07`, `045814`, `95FF0B`, `6FFF00`
- Red: `99121A`, `FF6363`, `6C101F`, `FF4646`, `F0181C`
- Orange: `B05E00`, `FFD646`, `663800`, `FFBE14`, `FF8200`
- Cyan: `10939B`, `02F6FA`, `003C58`, `00F2FF`, `05C5FF`
- Purple: `5C1CA0`, `D696FF`, `350E66`, `BE64FF`, `8C32EB`
- Blue: `1446B2`, `78BEFF`, `0A2668`, `5AA0FF`, `2864FF`

## Mistakes the loop caught

- Text across an icon hurts both. Move it to a badge.
- A card with no Buy button doesn't read as buyable.
- Icons must match the card's name, so don't reuse a shoe for an unrelated stat.
