# Simplistic

First attempt: the Settings frame, 2026-11-01. Built without studying references, which broke the gauntlet rule, so this recipe is unproven. Redo it through the gauntlet before relying on it.

## Idea

Flat and quiet. One accent color, no gradients or text strokes, and space does the separating.

## Tokens

| Role | Color |
|---|---|
| Panel, knobs | `FFFFFF` |
| Text | `1C2028` |
| Secondary text, close | `707885` |
| Divider, knob outline | `E2E6EC` |
| Off state, slider track | `D6DBE2` |
| Accent, on state | `2E7DF6` |

## Parts

- **Menu:** white, corner `0,8`, UIShadow black at 0.75 with blur 28, aspect 1.15. No border.
- **Header:** top 16%, `Title` in Fira Sans Bold, plain `Close` X in the secondary color, thin `Divider`.
- **Rows:** `UIListLayout`; `Label` SemiBold over `Description` Regular, control on the right.
- **Toggle:** pill with a white `Knob`; accent when on, grey when off.
- **Slider:** thin track, accent `Fill`, white `Knob` with a light outline.

Visual only so far: no drag, toggle or controller logic is wired.
