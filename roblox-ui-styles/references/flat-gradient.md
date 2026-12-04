# Flat gradient

Daniel, 2026-11-12: "a simple flat style but still with gradients tho, no shadows". First attempt is the party menu in the Save the Whale place. Ungraded.

## Rules

- One layer per element. No lip, no UIShadow, no stacked drop text, no text strokes.
- Every coloured surface gets a soft two-stop gradient of one hue, lighter at the top (rotation 90). Dark surfaces get a navy-to-deeper-navy gradient so they aren't dead flat either.
- No borders. Space and value contrast do the separating.
- Text is white; secondary text is a cool grey. Montserrat Bold or ExtraBold, TextScaled.
- Shapes are round: big corners on panels, full pills on chips, circles for avatar slots.
- One bright action colour (green) for the main button. Everything else is blue or dark.

## Layout lesson from the first build

Segmented options squeezed three groups side by side turned "Medium" and "Anyone" into tiny text, because TextScaled shrinks long words to fit narrow pills. One setting per row (caption left, wide track right) keeps every option the same size.

## Palette (Daniel, 2026-11-12)

The first palette was a dark navy panel. Daniel: "the background color looks too ai and it looks too pale for a cartoony fun game". Saturated and bright won.

| Role | Colours |
|---|---|
| Panel | `2E8BFF` to `1557D6` (bright royal blue, not navy) |
| Deep (tracks, slots, count, secondary button) | `1A5FD8` to `1248B8`, the panel's own hue but darker |
| Selected option | white pill `FFFFFF` to `DCEBFF`, text `1450CF` |
| Unselected and secondary text | `BBD7FF` |
| Your slot ring | yellow `FFE45C` to `FFB300` |
| Go | `5BEA92` to `1DBA67` |
| Close | `FF7A7A` to `F0435A` |
| Text | `FFFFFF` |

Rejected: navy `1F2B4D` to `121A31` with grey `8E9AB8` text. It read as generic AI dashboard.

A child named `Text` under a TextButton hides behind the `.Text` property; call it `Label`.
