---
name: roblox-ui-styles
description: Build Roblox UI frames and menus in Daniel's styles, with his hierarchy, naming and property rules. Use whenever making or restyling a Roblox ScreenGui, menu, shop, HUD, stat display or button. Styles covered or planned are cartoony, simulator cartoony, stud, simplistic and formal.
---

# Roblox UI Styles

Daniel grades these and corrects them, and his corrections are the rule. When he corrects a frame, update this skill.

## The gauntlet: no references, no building

Daniel's rule (2026-11-01): "before u make any ui, u need references do NOT jump into just making stuff." Every frame runs this loop:

1. **Gather lots of references** for the exact style and screen type. Sources: Daniel's places in `Assets\01 Projects\Loose Places` and open Studio references (Tackle Soccer Stars, Card Game Thing), UI packs in `Assets\04 Asset Library\UI and Icons`, `Figma`, top Roblox games, web image search, clearlydev and buildbybit.
2. **Study them.** Open real places and read the properties; don't guess from pictures. Write down what repeats: structure, colors, strokes, spacing, type, and what makes the good ones good.
3. **Build one** from those findings.
4. **Compare it to the references** by screenshot, side by side. List what's weaker.
5. **Fix and repeat** until it stands up next to them. A first build isn't the result. Show Daniel the final and name the references used.

**Daniel's warning: some references are bad.** Judge them, and don't copy blindly. Take the idea, then rebuild it to our standards. Imported or referenced UI usually needs fixing first: pixel strokes, Offset sizing, wrong scaling, sizes that fall apart on other screens, messy names.

**Reading places without opening them:** run `C:\Users\Eriol\.rokit\tool-storage\lune-org\lune\0.10.5\lune.exe` on a script using `@lune/roblox` `deserializePlace`. This saves memory on this laptop. The `lune` shim on PATH fails outside a rokit project. `CornerRadius` and `Image` may throw "missing default value", so wrap reads in `pcall`; use `ImageContent` for images. Screenshots of Studio don't show GUIs parented to CoreGui reliably, so preview in StarterGui and delete after.

**Clone first (Daniel, 2026-11-01):** for a menu, take his closest existing frame from his own places and wire it up, don't draw a new one. `export_rbxm` then `import_rbxm` carries a frame across exactly. His build menu is Tackle's `TrailShop`. New buttons and tabs are clones of a button already in that frame. Children named `Name` hide behind the `.Name` property, so read them with `FindFirstChild`.

**Daniel's frame laws (2026-11-01):** a frame opened by a button wears that button's exact colours on `CoverText` and `Fraso`, with the button's icon in the Fraso pattern. When a reference has the screen, import the real frame and wire it; don't restyle or rebuild it. Copy its features too: his Index has every card, mutation tabs, sort and inspect. Never use a centred dot to separate text.

- **Build the 3D his way first (Daniel, 2026-11-25):** "do u even think". Before inventing a construction, open his own UI (Empire `StarterGui.HUD`) and copy how it is built. That means: dark-shade parent + top-pinned `Fraso` (gradient, white Inner stroke at 0.85) for the 3D edge, `CoverText` headers built the same way, and `Shadow` + `Double` text. See references/stud.md.

- **Change only what he pointed at (Daniel, 2026-11-25):** "i didnt ask u to change color or font... i just told u how the 3d effect was achieved". When he explains one technique, swap in that technique and leave every colour, stop, font and size exactly as it was. Diff the before and after values before rebuilding.

## Before building

1. Run `get_connected_instances` and pass `instance_id`. Inspect the place first, and never overwrite an existing GUI.
2. Pick the style: the one he named, or the one the game already uses. If he doesn't care, try one that's missing a recipe below.
3. Check `C:\Users\Eriol\OneDrive\Desktop\Assets\04 Asset Library` for usable art first. Check licenses in `06 Licenses and Attribution`, and confirm images load in the place.

## Rules for every style

- **Layout:** Scale UDim2 for layout. Lock each menu with `UIAspectRatioConstraint`. Offset only deliberately, such as corner radii.
- **Text:** `TextScaled` and `TextWrapped`, no `UITextSizeConstraint`. Sentence case, semi-formal, no slang, no em dashes, no emojis.
- **Strokes:** always `StrokeSizingMode = ScaledSize`, including anything imported, since references often use pixel strokes like th5. Text strokes stay in **0.05 to 0.08**. Border strokes are thin, 0.01 to 0.04 (Tackle measured up to 0.07 on small buttons). Thicker looks wrong. **A ScaledSize stroke's look depends on its parent's size:** the same value is huge on a big frame and tiny on a small one, so never paste one number everywhere. Pick the value per object so strokes look consistent on screen, then check by eye and measure the rendered size across parents. Set `BorderStrokePosition` on purpose, and check whether a rim should be inner. Scan every frame for this before showing it.
- **ApplyStrokeMode (Daniel, 2026-11-12):** a UIStroke under a TextButton or TextLabel defaults to `Contextual`, which strokes the text, so a border stroke there is invisible. Every Outline or Rim meant as a border gets `ApplyStrokeMode = Border` explicitly, whatever the parent class. Only text strokes stay Contextual.
- **A reference is not a template (Daniel, 2026-11-12):** "i didnt say blatantly copy it". Take what the screen needs to do from a reference, then design a new layout in our style.
- **Simple, and never skinny (Daniel, 2026-11-12):** "ur new design shouldnt be complicated let it be simple", and tall narrow cards (aspect 0.62) were "too skinny". Cut tags, name plates and filler labels. Keep slots and buttons near square (aspect 0.9 or wider).
- **White strokes (Daniel, 2026-11-12):** never use a white UIStroke as an outer border. If a white stroke is used at all, it is `BorderStrokePosition = Inner` with `Transparency = 0.85`. Outer borders take the lip or a dark colour.
- **Stroke joins match the corners (Daniel, 2026-11-25):** "why u using ui corners on miter ui stroke". A frame with a UICorner takes `LineJoinMode = Round` on its border stroke; Miter only on square frames. And check whether the reference uses corners at all: the stud pack uses none.
- **Size, position and corners come from the reference's pixels (Daniel, 2026-11-25):** "u gotta learn sizing... be mindful of the descendants". Overlay a 5% grid on a full-res reference frame. Read every element's rect in reference pixels and author in those pixels, converting to Scale against the parent's pixel size (StudKit's `Ref` attribute and `Place`). Never eyeball scale numbers.
- **A child's UICorner must match its parent's curve.** UICorner scale is relative to the object's OWN smaller side, so the same 0.08 on a thin strip is a far smaller radius than on its parent, and its corners poke out. Give radii in pixels and convert per object. Overlays (lips, gloss, rims) are full size, so they share the parent's corners exactly. A child flush with the parent's top gets top-only corners of the same pixel radius. Audit after building (`StudKit.AuditCorners`).
- **Every block gets a UIAspectRatioConstraint from its authored pixel shape.** Clusters (tab rows, button grids, wallet) are locked as a group.
- **Corners:** set per-corner radii when only some corners should round. A title bar rounds its top two only.
- **Names:** simple and consistent. No nested duplicates, misspellings or names like `Text&Icon`. Base set: `Frames`, `CoverText`, `Fraso`, `Content`, `Inside`, `Title`, `Text`, `Close`, `Icon`, `Watermark`, `Description`, `Buy`, `Button`, `Price`, `Outline`, `Rim`.
- **Structure:** `GUI` ScreenGui (`IgnoreGuiInset`, `DeviceSafeInsets`, Sibling, `ResetOnSpawn=false`), then a small invisible `Frames` holder (`0.0733, 0.13`, centered) whose menus are sized in multiples of it.
- **Testing:** no playtests without asking. Take a second screenshot before deciding images are broken, because they load late. Report what a screenshot does not prove.
- **Controllers:** give it a focus path and test sizes when it's being wired for real.

## Styles

| Style | Status | Recipe |
|---|---|---|
| Cartoony | Daniel: "its cool", corrected once | [references/cartoony.md](references/cartoony.md) |
| Simplistic | First attempt, ungraded | [references/simplistic.md](references/simplistic.md) |
| Simulator cartoony | First gauntlet run, ungraded | [references/simulator-cartoony.md](references/simulator-cartoony.md) |
| Flat gradient | First attempt, ungraded | [references/flat-gradient.md](references/flat-gradient.md) |
| Soft panel (his bench UI) | Recipe measured; learn it, never clone it | [references/soft-panel.md](references/soft-panel.md) |
| Stud | First gauntlet run, ungraded | [references/stud.md](references/stud.md) |
| Formal | Not attempted | |

Source study: vault note `Markdown/07 - UI UX/Tackle Soccer Stars UI Study.md`.
