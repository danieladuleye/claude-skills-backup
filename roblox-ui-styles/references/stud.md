# Stud style (simulator frames for stud-look games)

First gauntlet run, 2026-11-25, ungraded. Reference: the CfxZidan Stud UI Pack (33 frames), measured from video frames with `reel-study/scripts/ui_colors.py`. The vault has the full teardown, `90 - Research Inbox/2026-11-25 - Stud UI Pack Teardown (CfxZidan).md`.

Built as a kit in Place1:
- `ServerStorage.StudKit`: the pieces (Block, Panel, Tile, Bar, Text, Icon) and the measured colours.
- `ServerStorage.StudScreens`: lays down `StarterGui.StudUI`: the HUD, plus DailyShop, Rebirth, Purchase, Confirm and Codes in `Frames`.
- Edit mode only: `require(StudScreens).Build(showName)`. Require a clone, or the cache serves stale code.

## Recipe: build it the Empire way (Daniel, 2026-11-25)

"remember how we did shadow and double... fraso and cover text in empire? thats how they achieved the 3d effect". Read off `StarterGui.HUD` in My Soccer Card Empire (`Building.Actions.Place`, `Frames.Build.CoverText`, `Stats.Cash.Number`):

**Button, CoverText or tile:**
- The object itself is the **dark shade** of its colour (Place = `0,126,0`), with a black outer Border stroke (ScaledSize 0.05 to 0.055 on buttons, 0.005 on a wide header).
- **`Fraso`** is its child:
  - Full width, about **90 to 92% height**, AnchorPoint (0.5, 0), pinned to the top.
  - Carries the bright **UIGradient**.
  - Has a **white UIStroke, Inner, Transparency 0.85**.
- The dark parent showing below Fraso **is the 3D edge**. The white inner stroke is the pale highlight round the top and sides.
- No lip frames, no bevel keypoints, no extra rims.
- Content (icons, labels) goes inside Fraso.
- His CoverText Fraso is a CanvasGroup that also holds the icon pattern in a `Folder`.

**Text:**
- `Shadow` is a TextLabel: black text, Contextual stroke 0.06 in a dark shade of the hue (Cash = `25,75,0`).
- Its child **`Double`** (or `Name` in his older frames) is white, Position (0.5, 0.45) Size (1,1), with the same stroke and a UIGradient on the face only.

**Panel body:** a dark gradient, black outline, plus the same white Inner stroke at 0.85 (that's the lighter rim the reference shows).

**Shade maths trap:** darken keeping the colour's own saturation. Forcing S=1 turned silver and dark tiles navy.

**Stud reference specifics:**
- Square corners, no UICorner. The only exception is the round notification dot.
- Montserrat ExtraBold (Empire uses Fira; this kit follows the reference).
- Colours: Lime is buy/yes, Red is no/close, Magenta is premium, Gold is the header.

**Sizes (1280x720 reference pixels, measured on a 5% grid):**
| Element | Size (px) | Notes |
| --- | --- | --- |
| Tabs | 211x50 | 10 gap |
| Left menu | 90x90 squares | 10 gap |
| Right buttons | 72x72 squares | |
| Daily Shop | 701x529 | header 65, tiles 158x182, 12 gap |
| Rebirth | 670x465 | header 72 |
| Popups | 528x278 | header 60, buttons 228x47 |

Text boxes are about 70% of their button's height.

**Kit:**
- `ServerStorage.StudKit`: Place, Lock, Stroke, Block (returns block and Fraso), Panel (CoverText), Tile, Bar, Text (Shadow/Double).
- `ServerStorage.StudScreens`: builds `StarterGui.StudUI`.

## Laws from the 33 frame build (2026-11-25)
- **Icons come from his games, never drawn by me** (Daniel: "dont use ur own icons... ur image making skills for more complex images isnt just there yet"). `StudKit.Icons` holds the set from Experience's GUI and Empire's HUD. Content art (pets, items, eggs) stays the placeholder, like the reference pack. The spin wheel is really an image, so it needs Figma or an image generator.
- **Button icon layout (Experience Left / Empire Dock):** the icon fills the face (Size 1,1, centred at y 0.4 to 0.45). The label is anchored to the bottom, about 25 to 35% tall, overlapping the icon's lower part. The buttons sit in a UIGridLayout or UIListLayout, inside an aspect-locked holder.
- **Use layouts:** UIGridLayout for tiles and slots (never put an aspect ratio constraint on a grid child), UIListLayout for rows, tabs and wallets.
- **CanvasSize scale is relative to the ScrollingFrame's PARENT, not itself** (measured in Studio). Divide by the parent's size, or every scroller's content overflows sideways. Kit.Scroll does this.
- **Minimum text box: 19 reference pixels** (`Kit.MinText`), and labels fill about 80% of their button. TextScaled shrinks with the screen.
- **Don't wash white text on grey blocks.** The light-hue gradient on Dark or Silver read as a lavender fade, so the wash only goes on saturated blocks.
- **Sibling ZIndex:** an alert dot on a button can be painted over by the next sibling button. Raise the button carrying the dot above its neighbours, and put free-standing dots on a high ZIndex.
- **GUI rotates around its own centre:** rotated spokes or rays ride a full-size holder that turns around the centre.

## Tinted-glass HUD buttons (Daniel's reference, built 2026-11-25 as StarterGui.TintHUD in "roblox shi")
The six left buttons whose colour fades to a see-through grey:
- The button is a white TextButton with a UIGradient at Rotation about 105. Colour: grey `#40424e` at 0, the hue at 60% S and V at 0.5, the hue at 80% S and 85% V at 1. Transparency: 0.42 at the top, 0.3 at mid, 0.16 at the bottom. The world shows through the top.
- A black 2.5 px outer stroke, plus a `Rim` frame with a 2.5 px INNER stroke in a pale tint of the hue, gradient-faded (0.5 at the top to 0.15).
- **Mute the hues** (S 0.8, V 0.85 at most). Full saturation looked toy-like next to the reference.
- The colour matches the icon (blue gift = blue button). The icon fills about 86%, and the label overlaps its bottom.
- Optional: a faint sunburst (Experience `rbxassetid://80145061338382`, ImageTransparency 0.72) behind one featured button, which needs ClipsDescendants.
- The "!" badge is a square inside the top-right corner. The progress % is lime text overhanging the top-right edge. Both sit on a raised sibling ZIndex.

## Figma version of the stud block (Kekuzav tutorial)
See the vault note `2026-11-25 - Kekuzav Stud UI in Figma and Vector Icon Teardown`. The new parts compared with our Roblox build are the **stud texture tiled on Overlay blend** and **two diagonal shine stripes inside the face mask**. In Roblox that's an ImageLabel (Tile ScaleType, low ImageTransparency) plus two rotated thin white frames under a CanvasGroup or ClipsDescendants.
