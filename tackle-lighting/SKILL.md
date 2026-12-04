---
name: tackle-lighting
description: Replicate Tackle Soccer Stars' exact Lighting (properties and children) into a new Roblox place. Use when Daniel opens or connects a new Roblox place or game in Studio, starts a new game, or asks for "the lighting" or "my lighting". Not for places that already have their own established lighting unless Daniel asks.
---

# Tackle Lighting

Daniel's standing rule (2026-11-01): any entirely new or empty place gets Tackle Soccer Stars' lighting, with the exact children and properties.

**ON HOLD:** Daniel said "dont push the lighting just yet" on 2026-11-01. Don't apply it automatically until he releases the hold. Run it only if he asks directly.

## Steps

1. Run `get_connected_instances` and pick the new place. Never target place `109940126300826` (the source), and always pass `instance_id` when several are open.
2. Decide whether it's in scope:
   - **Entirely new or empty:** apply without asking.
   - **Anything with content:** leave it alone unless Daniel asks.
3. Run [references/apply-lighting.luau](references/apply-lighting.luau) through `execute_luau`, unchanged. It moves existing Lighting children and old values to `ServerStorage.Lighting_Backup_<time>`.
4. Read Lighting back and check the property values and child list. Tell Daniel it was applied and where the backup is.

## Limits

- **Not saved or published:** remind Daniel the place still needs saving.
- **Not copied:** `Technology` (not readable here; `LightingStyle` is what's set) and the source's `RBX_` migration attributes, which the engine manages.
- **Sky images:** the asset IDs may not load in another owner's experience. Look at a screenshot, and tell Daniel if the sky is blank.
- **Weather:** the source game changes lighting at runtime through `WeatherClient` and `WeatherWorldEffects`. Those scripts are not part of this copy, so this is only the base look.
- **`OldShi` folder:** copied because Daniel asked for exact children. It holds old effects and doesn't drive the live look.
- **Playtests:** don't start one to check this without asking.

Details: vault note `Markdown/08 - 3D Modeling/Tackle Soccer Stars Lighting.md`.
