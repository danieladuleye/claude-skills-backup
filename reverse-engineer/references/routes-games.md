# Routes: games (Roblox first)

Daniel's goal is games that hold 500+ CCU. Taking a game apart means answering:
- why players come (the click)
- why they stay (the loop)
- why they come back (retention)
- why they pay (monetization)

Then decide what we take. Judge with `success-formula`, and check the concept graveyard memory before pitching anything from it.

## Never

- saveinstance, place "copiers", model rippers, decompiling someone else's scripts, executors, exploits. That's stealing and against Roblox terms. Refuse even "just to look".
- Anything that touches another game's servers beyond normal play.

## 1. Public numbers (2 minutes, no login)

```bash
python ~/.claude/skills/reverse-engineer/scripts/roblox_game.py <link or place id> --out <scratch>/re
```

How to read it:
- **Playing now vs visits**: live size against lifetime size. A small visits count with a high playing count means a new hit.
- **Favourites per 1k visits** and **like %**: how much people like it. Compare against similar games run through the same script, never against made-up benchmarks.
- **Created / updated dates**: update cadence. Old and still updated means it's being run live (`roblox-liveops`).
- **Pass ladder**: the price points and what each sells. Off-sale passes are retired offers, which still show what they tried. The endpoint can under-report (Grow a Garden showed 1 pass) and dev products aren't public, so confirm in the in-game shop.
- **Badge funnel**: award counts sorted. A badge at 30% of the "joined" badge means about 30% of players reach it, which shows where players drop off.
  - A `past_day` count shows what's happening today.
  - A badge created later only counts players who came after it was created, so check `created` before comparing.
- **No badges returned**: the game has no public badges (Steal a Brainrot has none). Label the funnel unknown and move on; don't retry, and don't infer one.
- `--out` also saves the fullest-server sample to the JSON. It's a ceiling (always about 100% for a hit), so don't quote it as an average.

For a whole genre, run the script over 5–15 games in the lane and put them in one table. Sort by playing now, then favourites per 1k.

## 2. Watch it played (the loop)

Sources, best first:
1. Daniel plays and screen-records, or we watch a session over screen share.
2. YouTube gameplay of the game: put it through `reel-study` (`--fps 1` for long ones).
3. Its own thumbnails, icon and description (`look.py`).

Write a **timed session log**: `mm:ss | what the player does | what they get | what they're shown or asked to buy`. From it, pull out:
- **First 90 seconds**: time to the first action, the first reward, the first upgrade, the first shop prompt.
- **Core loop** as a cycle: action → reward → spend → stronger action. Mark which step is the "roll" (the random part).
- **Economy numbers** read off the screen: costs and incomes at each step. Work out the growth ratio (cost of step n+1 / step n), time to afford the next step, and time to the first rebirth or prestige. Check them against `idle-economy-design` and `kalb-economy-laws` (memory).
- **Retention hooks**: daily rewards, timers, offline earnings, collections, limited items, events, leaderboards, friends.
- **Monetization placement**: where each pass and product is offered in the loop, and at what moment (right after a fail? at a wall?).

Mark everything seen (on screen at a timestamp) or inferred. Tear the reference down **before** comparing our idea to it (memory: research-before-claiming-loops).

## 3. Feel (game juice)

Record a clip at full frame rate, then study it with `reel-study --fps 10` on a short trim. Measure in frames or ms:
- animation lengths, wind-up before a hit, hit-stop, camera shake length and size, knockback distance
- how long a pop or tween runs, the delay before a number pops up, and how numbers count up
- the sound hits per action (reel-study's sound-hit lane)

These become parity items with a number each, which can be matched in our build with our own assets.

## 4. UI

Screenshot every screen at the same resolution. Then:
- `look.py` for palette, brightness, saturation and outline colour
- hierarchy: what's biggest, which one colour is the hot action
- layout in Scale (per `ui-scale-only`), and button sizes for mobile

Rebuild in Daniel's styles (`roblox-ui-styles`, cartoony recipe memory). Never trace their images.

## 5. Our own place (full access)

Studio MCP (`robloxstudio`, and the official one for screenshots). Steps:
1. `get_project_structure` and `grep_scripts` for the systems.
2. Attributes and remotes for the data flow.
3. `capture_script_profiler` and `get_memory_breakdown` for cost.

Use this to measure our rebuild against the reference's numbers: the same timed session, the same economy table. No playtest unless Daniel says so.

## 6. Other engines (games Daniel owns, single-player only)

Read assets and logic to learn techniques, never to ship them:
- **Unity Mono**: `Managed/Assembly-CSharp.dll`, read with ilspycmd.
- **Unity IL2CPP**: Il2CppDumper, then Ghidra.
- **Unreal**: `.pak` files, read with FModel.
- **Godot**: `.pck` files, read with gdsdecomp.

Nothing extracted goes into our builds.
