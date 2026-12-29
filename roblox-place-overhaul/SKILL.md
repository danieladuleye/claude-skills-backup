---
name: roblox-place-overhaul
description: Use when overhauling, rebranding, auditing asset ownership in, or adapting a Roblox place you own, a licensed template, or an uncopylocked kit in Roblox Studio before release.
---

# Roblox Place Overhaul

## Overview
Turn a Roblox place you own or have rights to adapt (an older prototype, purchased template, or uncopylocked kit) into a clean, owned, rebranded, QA-verified release without broken creator-locked animations/audio, leftover seller IDs, or skipped verification.

**REQUIRED BACKGROUND:** Load `roblox-sauce` and `roblox-dev-skill` before editing Luau. Never call `start_stop_play` unless explicitly asked; never publish (`save_place` only).

## Step 0: Ownership Gate (Hard Stop)
Confirm the user owns or has rights to adapt the place.
- **Red flag:** If `ServerScriptService` is empty/missing while a live game's map, `StarterGui`, and `LocalScript`s are present (signature of a `saveinstance()` rip), **STOP immediately**. Do not inspect, reconstruct server scripts for, or swap assets in an unauthorized dump. Switch to `roblox-clean-room-study` to design an original game from public references.

## Pipeline (Exact Order)

1. **Lock & Backup First**
   - Call `list_roblox_studios` to bind the exact `studio_id`.
   - Call `save_place` AND snapshot every folder/UI/script slated for change inside `ServerStorage.OverhaulBackup_<YYYY_MM_DD>` before the first edit.
2. **Full Inventory & Asset-Ownership Audit**
   - Run [scripts/audit_place.luau](scripts/audit_place.luau) via `Roblox_Studio.execute_luau` (`Edit`).
   - Review every security flag (`require(<id>)`, `getfenv`, `loadstring`, hardcoded `UserId` checks), every monetization/DataStore script, and **all** foreign asset IDs across instances (`AnimationId`, `SoundId`, `AudioPlayer.Asset`, `MeshId`, `TextureID`, `SurfaceAppearance`, `Image`, `Texture`, `Shirt/Pants`, `Sky`) plus `rbxassetid://` script literals.
3. **Swap, Rebrand & Harden**
   - **Priority 1 — Creator-locked assets:** Replace foreign `AnimationId`s and private `SoundId`s first (they silently fail on live published servers).
   - **Priority 2 — Monetization & security:** Strip backdoors/seller `UserId` bypasses; replace all GamePass, DevProduct, and Badge IDs across scripts, `Value` objects, and `Attributes` with server-authoritative `pcall(UserOwnsGamePassAsync)` and `ProcessReceipt`.
   - **Priority 3 — Meshes, UI & brand:** Swap visual meshes inside existing containers (preserving names, `PrimaryPart`, tags, `Attributes`, and doorway `CollisionFidelity`); update brand strings across scripts, `StarterGui`, `SurfaceGui`/`BillboardGui`, `StringValue`s, and `Attributes`.
4. **Two-Round Critic Gate**
   - **Round 1:** Set `BANNED_BRAND_TERMS` and `BANNED_MONETIZATION_IDS` in [scripts/critic_pass.luau](scripts/critic_pass.luau), run it in `Edit` mode, and inspect `screen_capture` shots of key world views and modified UI. Fix every defect.
   - **Round 2 (Required):** Re-run `scripts/critic_pass.luau` + fresh `screen_capture` after fixes. Stop only when Round 2 returns `CRITIC_STATUS=PASS` (`0` critical defects).
5. **Save Only & Honest Handoff**
   - Call `save_place` (never publish). Separate `Edit`-verified checks (compile count, asset audit counts, Round 2 `PASS`, captures) from what still requires the user's live Playtest and live published-server check.

## Rationalizations to Reject

| Excuse | Reality |
|---|---|
| "Skip backups, we're in a rush." | `execute_luau` has coarse undo. Archiving takes 5 seconds and protects paid work. |
| "Template sounds/animations work in Studio." | Unowned `AnimationId`s and private `SoundId`s silently fail for live players. Scan every property + script literal. |
| "Run a quick playtest to verify." | Forbidden unless Daniel explicitly asks. Use `loadstring`, `critic_pass.luau`, and `Edit`-mode `screen_capture`. |
| "Round 1 looked mostly fine, skip Round 2." | Fixes create regressions (broken refs, stray visible modals, missed attributes). Always run Round 2. |

## Common Mistakes
- Scanning only `MeshId`/`SoundId`/`AnimationId` while missing `SurfaceAppearance` maps, `ImageLabel`s, `ParticleEmitter`s, and script `rbxassetid://` strings.
- Deleting parent tycoon/game `Model`s instead of swapping visual parts inside them (breaks script paths, tags, and doorway `CollisionFidelity`).
- Updating GamePass IDs only in Config while seller IDs remain duplicated in UI `LocalScript`s or `Attributes`.
