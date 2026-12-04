# Soft panel (Daniel's bench / Armatures UI)

Measured 2026-11-12 from `StarterGui.GUI.Panel` in his place "game" (106463684973192). He picked it for the presents game.

**Daniel's correction (2026-11-12):** "i js told u to learn that style not use the same ui over and over... u didnt change the size u js tweaked the inside elements. stuff like these aren't really meant to cover the player's whole screen." Learn the recipe, then design a NEW frame at the right size for its job. Never clone his panel and swap the insides. A party or settings menu is a compact card, not a full-screen window (his Armatures panel is 0.82 x 0.91 because it's a catalogue).

**Second correction, same day:** a small portrait card of stacked label-and-pill rows was "even worse". Too small, too pale, too many tiny rows. Keep elements big and few, and cut options that can live inside another control. And no white outer strokes (see the skill's stroke rule).

## Recipe

- **Panel:** a lip-coloured frame, UICorner `0,16`, UIShadow, two border strokes (lip colour th 0.007 to 0.012, then white th 0.01). Inside it a face frame at height 0.99 from the top, same corner, own UIShadow. The 1% of lip showing at the bottom is the depth.
- **Nested panel:** the same lip + face build, smaller, sitting on the outer face.
- **Heading:** white Fira Sans Heavy, left-aligned, stroke in the dark lip colour th 0.05, UIShadow.
- **Body text:** white with the dark stroke th 0.05 to 0.06. No stacked double labels.
- **Card:** flat tinted fill, lip-colour border th 0.012, corner `0,12`, UIShadow, name under the picture.
- **Pill badge:** fully round, tinted fill at 0.5 transparency, darker border th 0.04, gradient text with a dark hue stroke th 0.07.
- **Info box:** paler face at 0.16 transparency, corner 0.14 scale, UIShadow.
- **Progress bar:** round track, round fill, centred count.
- **Buttons:** his Tackle lip + gradient face (green `036100` under `FFFF00` to `15FF00`; close `620000` under `FF0000` to `FF6F6F`), black border th 0.04 to 0.05.

## Colours

| Role | His original | Christmas reskin |
|---|---|---|
| Lip, borders | `7a5648` | red `9c1c27` outer, pine `1d6b3a` inner |
| Face | `ffdcc7` | `fff3e0`, inner `fffaf0` |
| Card | `ffc695` | `d6efd9` |
| Info box | `ffe9d3` | `e6f5e8` |
| Bar track / fill | `b8977a` / `ffce69` | `9dbfa5` / `ffd24a` |
| Text stroke | `7a5648` | `6d0f18` on red, `0f4424` on green |
