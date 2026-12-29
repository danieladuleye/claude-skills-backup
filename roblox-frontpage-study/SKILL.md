---
name: roblox-frontpage-study
description: Use when studying Roblox front-page charts, Up-and-Coming breakouts, Top Earning games, Today's Picks, genre momentum, or RoTerminal trends across categories, devices, and countries.
---

# Roblox Front-Page Study

## Overview
Sweep **all ~27 live Roblox front-page chart categories** across devices and Tier-1 countries, combine official zero-login Roblox APIs with **RoTerminal** velocity/revenue intelligence and **Today's Picks / Standout Games**, visually inspect Thumbnail Walls, diff day-over-day movers vs. 5-day burnouts, and validate white-space lanes with real data — never guessing what is trending from memory.

**REQUIRED SUB-SKILLS:** Apply `success-formula` (Explode / Last / Earn) for any recommendation, and hand off shortlisted games to `roblox-clean-room-study` before claiming how they play.

## Step 0: Check Mode & Prior Baselines
- Respect study-only requests: if the user asks to study charts only, deliver verified market intelligence with **zero unsolicited pitches**.
- Before pitching any concept, check `roblox-concept-graveyard.md` (if present) so previously rejected ideas are never recycled.
- Check for prior `snapshot.json` files (or local `TrendWatch/today.md` if present) to enable velocity diffs.

## Pipeline (Exact Order)

1. **Sweep All ~27 Official Roblox Front-Page Charts (Zero Login)**
   - **API Fact:** Paginating `apis.roblox.com/explore-api/v1/get-sorts` via `nextSortsPageToken` returns **all ~27 live sorts** — including `top-earning`, `top-paid-access`, `top-rated`, `most-popular`, and all 16 genre Trending charts — not just 5. Never pass `device=mobile` (pass `high_end_phone`, `low_end_phone`, `computer`, or `console`).
   - Run the primary sweep + Tier-1 country Top Earning comparison (`us`, `gb`, `ca`, `de`) + visual Thumbnail Walls:
     `py -3 scripts/sweep_frontpage.py --device computer --country all --compare-tier1 --thumbs --out <dir>/pc`
   - Run a second mobile slice when comparing Mobile vs. PC winners:
     `py -3 scripts/sweep_frontpage.py --device high_end_phone --country us --out <dir>/mobile_us`
   - Inspect `frontpage_report.md` AND call `read_file` on `thumbs_breakouts.jpg` and `thumbs_printers.jpg` to analyze live CTR patterns across 24 games in 2 images.
2. **Layer RoTerminal Velocity, Revenue Estimates & Weekly Awards**
   - Use RoTerminal's agent CLI (`npx -y roterminal <cmd>`) or MCP (`https://roterminal.co/mcp`, see `roterminal.co/agents.md`):
     - `roterminal access` (check quota; 0 calls) -> `roterminal roblox` (platform-wide % baseline so holiday/weekend lifts aren't mistaken for organic breakouts).
     - `roterminal market_scan --screen fast --range 24h`, `roterminal rising --week`, `roterminal hundred` (weekly play-hours chart + No. 1, Top Debut, Biggest Gainer, Biggest Climber), `roterminal genres`, `roterminal trends`, and `roterminal screen --max-age 30 --min-like-pct 85 --sort change_7d`.
     - `roterminal niche <word> --held --floor 100` to check if steady smaller games survive outside the Top 3.
   - If browsing `roterminal.co` in Chrome instead: pace requests slowly (avoid 429 limits) and **never click credit-spending buttons**. Always label RoTerminal revenue and session numbers as **third-party estimates**.
3. **Check Curated "Today's Picks / Standout Games" & Snapshot Diffs**
   - Check Roblox's editorial **Standout Games / Today's Picks** on `roblox.com/discover` (browser snapshot — no open public API exists).
   - If a prior `snapshot.json` exists, run `py -3 scripts/diff_snapshots.py <prev.json> <curr.json> --out <dir>/diff.md` to expose brand-new entrants, biggest `%` CCU surges ("Game of the Day" movers), Top-Earning climbers, and `>=30%` 5-day meme collapses.
4. **Validate White-Space Lanes & Hand Off Shortlist**
   - Before calling any lane "open" or pitching an idea, run `py -3 scripts/check_lane.py "<phrase1>" "<phrase2>" "<phrase3>" "<phrase4>" --out <dir>/lane.md` across 4–6 title phrasings to measure Active Kings (`>=5K`), Mid-Tier Survivors (`500–4,999`), Burned-Out Graveyards (`>=100K visits` & `<100 CCU`), and Unseen Noise (`<5K visits`).
   - Hand off the top 3–5 shortlisted breakouts or silent printers to `roblox-clean-room-study` (badge funnels, GamePasses, 1-fps playthroughs, full UI walk) — never invent loop details from titles.
5. **Deliver Report & Archive Snapshot**
   - Include: (1) UTC timestamp, filters, and platform baseline; (2) 27-chart freshness & `<21d` breakouts table; (3) Tier-1 Silent Printers (`<=10K CCU` on Top Earning); (4) Visual Thumbnail Wall & title keyword takeaways; (5) Genre momentum & velocity/burnout diffs; (6) Shortlist for deep study (plus lane audit + explicit `success-formula` **EXPLODE / LAST / EARN** verdict when pitches are requested).
   - Archive `snapshot.json` and `frontpage_report.md` in the research repo so future sweeps can diff velocity cleanly.

## Rationalizations to Reject

| Excuse | Reality |
|---|---|
| "Skip live numbers, summarize what's probably trending." | Front-page waves turn over in 2–4 weeks. `sweep_frontpage.py` pulls all 27 live charts in ~20 seconds with zero login. |
| "`get-sorts` only returns 5 charts, skip Top Earning/genres." | Paginating `nextSortsPageToken` returns all ~27 live sorts including `top-earning`, `top-paid-access`, and all 16 genres. |
| "Just look at global Top Playing Now." | Mega-CCU global charts hide 500–5K CCU Tier-1 Silent Printers making real money in US/UK/CA/DE `top-earning`. |
| "One search query proves the lane is open." | Always run `check_lane.py` across 4–6 phrasings; `<5K visits` is unseen noise, `>=100K visits` & `<100 CCU` is a proven graveyard. |

## Common Mistakes
- Passing `device=mobile` to `get-sorts` (silently falls back to `computer`); always use `high_end_phone` or `low_end_phone`.
- Treating RoTerminal dollar/session estimates as exact payouts or mistaking a platform-wide weekend/holiday lift for breakout growth.
- Recommending a game's core loop from its title/thumbnail instead of handing it to `roblox-clean-room-study`.
