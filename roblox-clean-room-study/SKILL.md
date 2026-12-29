---
name: roblox-clean-room-study
description: Use when studying a live trending Roblox game, competitor playthrough, or genre hit to map every UI screen, mechanic, monetization hook, and retention funnel and design an original from-scratch Roblox vertical slice that outgrows it.
---

# Roblox Clean-Room Reference Study

## Overview
Study any public Roblox reference game through **live play + 1-fps frame-by-frame capture + online playthrough analysis + public Roblox API telemetry**, without ever touching stolen files (`saveinstance()` dumps) or copying code/assets — then produce a **clean-room, differentiated vertical slice** built from scratch.

**REQUIRED SUB-SKILLS:** Apply `success-formula`, `reel-study`, and `tweet-study`. Load `roblox-sauce` and `roblox-dev-skill` before writing any Luau.

## Hard Clean-Room Boundary
- **NEVER** inspect, reconstruct server scripts from, or swap assets inside an unauthorized `.rbxl` dump.
- **ONLY** learn from observable public sources (playing the live game, 1-fps screen/video captures, public playthroughs, social threads, and zero-login Roblox APIs). Every script, UI, and 3D asset you build must be original.

## Pipeline (Exact Order)

1. **Pull Public Roblox Telemetry First**
   - Resolve the exact `PlaceId` and run `py -3 scripts/fetch_roblox_intel.py <place_id_or_url> --out <dir>` for live CCU, visits, like ratio, dates, **all Badges sorted by `winRatePercentage`** (real player drop-off funnel), **all GamePasses + Robux prices**, and downloaded icon/thumbnails.
   - Inspect every downloaded thumbnail/icon via `read_file` to dissect the CTR money shot.
2. **Play Live & Capture 1 FPS + Complete UI Walk**
   - Capture live play at 1 fps: `py -3 scripts/extract_frames.py live --seconds 180 --fps 1 --out <dir>/live_1fps` (or extract a local recording with `video --fps 1`).
   - **Mandatory UI Walk:** Open and capture **every** screen: HUD states (idle, action, reward, fail/death), Shop, Inventory/Backpack, Upgrades/Skill Tree, Daily & Playtime Rewards, Codes, Quests, Settings, Leaderboards, Trade/Social, and every GamePass/Starter Pack prompt.
   - Read every generated `sheet_NN.jpg` via `read_file`.
3. **Mine Online Playthroughs, Clips & Community Friction**
   - Search YouTube (`"first 10 minutes"`, full playthroughs, update reviews), TikTok/Shorts, and X/Twitter (`tweet-study`).
   - Run `py -3 scripts/extract_frames.py video <url_or_mp4> --fps 1 --start 0 --duration 180 --out <dir>/vid_1fps` on opening/progression segments and `reel-study` on viral clips.
   - Pull full-res crops for small UI text/prices: `py -3 scripts/extract_frames.py crop <video.mp4> --time <sec> --scale 2 --out <dir>/ui_crop.png`. Inspect **every** sheet and crop via `read_file`.
   - Log where creators laugh/clip AND where players complain or drop off (comments, replies, steep badge cliffs).
4. **Deliver the 6-Part Clean-Room Dossier**
   Back every claim with observed evidence (tag unseen items `[Unobserved — needs live check]`):
   - **A. Seconds-to-the-Fun Timeline (`0s / 3s / 10s / 30s / 60s / 5m`):** Onboarding beats, sightlines, hidden-until-needed UI.
   - **B. Complete UI & Systems Inventory:** Every screen opened, mobile tap counts, core loop, progression curve, sources/sinks, controlled RNG/pity.
   - **C. Juice, Physics & Clip Engine:** Animation timing, hitstop, SFX layers, camera kicks, ragdoll/VFX payoffs, shareable TikTok/Shorts clips.
   - **D. Monetization & Retention Psychology:** Pass/product prices, starter-pack timing, server-wide trial/shoutout events, milestone-gated flex, daily shop freebies, social comparison.
   - **E. Weak Spots & Outgrow Wedge:** Drop-off cliffs (badge rates + complaints) and **one decisive differentiator** (`success-formula` Rule 6).
   - **F. Success Formula Verdict & 1-Week Vertical Slice:** Explicit **EXPLODE / LAST / EARN** verdict, empty-server check, Studio folder architecture, DataStore schema, mobile-first controls, funnel telemetry, and kill criteria.
5. **Archive Research for Continuity**
   - Push the dossier, `intel.md`, tweet/reel teardowns, and contact sheets to the team research repo (`claude-brain-backup/research/`) so future Claude/Codex sessions start from verified evidence.

## Rationalizations to Reject

| Excuse | Reality |
|---|---|
| "Don't waste time researching—guess from the title." | Guessing invents fake mechanics. Public API + 1-fps opening pass takes minutes and replaces fiction with evidence. |
| "Grab 1 short clip without reading the menus." | Monetization, onboarding progression, and UX friction live inside modals. Always capture and read every UI screen + full-res crops. |
| "Skip the badge funnel and GamePass lookup." | Badge `winRatePercentage` exposes the real retention funnel for free. Always run `scripts/fetch_roblox_intel.py`. |
| "Copy their layout and systems closely." | Weak copies lose to the market leader. Differentiate decisively on the biggest observed gap. |

## Common Mistakes
- Summarizing videos from captions/transcripts without reading the 1-fps `sheet_NN.jpg` frames via `read_file`.
- Skipping full-res `crop` frames on small UI prices/buttons.
- Planning a 10-system roadmap instead of testing the riskiest assumption in a 1-week vertical slice.
