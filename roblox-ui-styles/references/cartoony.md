# Cartoony

From Tackle Soccer Stars, plus Daniel's corrections on the Upgrades frame (2026-11-01).

## Menu

| Part | Setup |
|---|---|
| Menu | Black at 0.5 transparency, corner `0,4`, UIShadow black 0.5 blur 20, `Outline` black th0.01, `Rim` white th0.01 at 0.78 |
| `CoverText` | Lip color (about half brightness), top 18%, clipped, black th0.04, **top two corners only** |
| `Fraso` | CanvasGroup, top 90% of `CoverText`, white background with mirrored gradient rotation 90, white rim th0.04 at 0.75, **top two corners only** |
| `Watermarks` | Seven icons, rotation 19, 0.68 transparency |
| `Inside` | Transparent, holds content |

## Parts

- **Button:** dark lip with black `Outline` th0.07, plus a child `Button` at 90% height and Y 0.45 with a white background and gradient. Its white `Rim` is th0.07, `BorderStrokePosition = Inner`, transparency 0.875.
- **Buy colors:** lip `036100`, gradient `FFFF00` to `15FF00`, rotation 80.
- **Close colors:** lip `620000`, gradient `FF0000` to `FF6F6F`, rotation -80.
- **Text stack:** black label with black stroke, child white label at Y 0.45, same stroke th0.08 (0.05 on smaller text). Font: Fira Sans `rbxassetid://12187374954`, Heavy.
- **Card:** white background with gradient, black th0.02 and white th0.02 at 0.6, ghost icon at rotation 32 and 0.72 transparency, kept clear of text.
- **Stat plate:** black with transparency gradient `1, 0.64, 0.47, 0.60, 1`, UIShadow blur 65, icon 1.2x height, number stack with stroke tinted to its hue.

## Party / lobby menus (references studied 2026-11-12)

- **99 Nights in the Forest's "Create Party":** almost nothing on it. A big "Party Size" heading, one row of chunky number tiles (grey, the picked one yellow), and one huge green Create button. Pick by tapping a tile, never arrows.
- **Polished cartoony shop commissions (DevForum "For hire" posts):** saturated colour, every surface on a dark lip, thick dark outline, and one clear title.
- **Daniel's verdicts on our attempts:** arrow cyclers copied from Stop the Tsunami were "too buns". A two-column landscape layout with tags and name plates was "complicated", with "skinny" cards. A flat navy and then flat royal-blue version were "ass". He wants this Tackle cartoony style, kept simple: one column of rows (label left, chunky tiles right), square crew slots, and one big green go button.

- **Sharp variant (Daniel, 2026-11-12):** "lets not use ui corners this time" on the party menu. Corners are a per-game call, so ask or follow the game's existing frames.

## Color

- Gradients shift hue: `FFFF00` to `15FF00`, `00EEFF` to `0077FF`, `FFEA00` to `FF6A00`.
- Title band: edge, lighter middle, edge, such as `0077FF, 78EBFF, 0077FF`.
- Lips sit near half brightness: `7E0000`, `007E00`, `49007E`, `003A7E`.
- Rainbow only for special moments.
