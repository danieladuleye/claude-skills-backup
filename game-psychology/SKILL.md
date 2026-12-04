---
name: game-psychology
description: Player psychology for Roblox game design: why players start, repeat, return and pay, mapped to concrete mechanics, with the evidence strength of each effect and the ethical and policy lines (Roblox paid-random-item rules, a young audience). Use when designing or critiquing a core loop, onboarding, rewards, rarity and RNG, progression, retention hooks, social features or monetization, or when Daniel asks why a game is addictive or why players quit. Pairs with success-formula.
---

# Game psychology for Roblox

Use it to explain *why* a mechanic works and to design it on purpose. Always name the effect, the mechanic, and how strong the evidence is. Combine it with `success-formula` (EXPLODE / LAST / EARN): psychology is the "why" under those laws.

## The core: why anyone keeps playing
**Self-Determination Theory** (Ryan, Rigby and Przybylski 2006, "The motivational pull of video games"; well replicated). Fun and retention track three needs:
- **Competence:** "I'm getting better." Clear feedback, a ramping challenge, visible mastery.
- **Autonomy:** "I chose this." Meaningful choices, builds, routes, expression.
- **Relatedness:** "Others are here with me." Co-play, trading, showing off, rivals.

A loop that feeds none of them only survives on reward timers, and those decay (the restock and power-ladder hype fade in the vault's 11-15 research). Check every pitch against all three.

**Flow** (Csikszentmihalyi): challenge matched to skill, with clear goals and instant feedback. Too easy and players get bored; too hard and they leave. That's why early progression is fast (law 22) and difficulty ramps.

## Effects and their mechanics

| Effect | Evidence | Mechanic on Roblox | Watch out |
|---|---|---|---|
| **Variable-ratio reward** (Skinner; unpredictable rewards sustain behaviour longest) | Strong | egg and pack odds, rare drops, crit hits, mutation rolls | It's the gambling engine. Use it on free actions; paid rolls must follow the policy below |
| **Goal-gradient** (Kivetz, Urminsky and Zheng 2006: effort speeds up near a goal) | Strong | progress bars, "2 more to the next zone", index completion % | Put the next goal within reach at all times |
| **Endowed progress** (Nunes and Drèze 2006: a head start raises completion) | Strong | the first 2 index slots pre-filled, a free starter pet, a bar that starts at 20% | Cheap and honest. Use it in onboarding |
| **Loss aversion** (Kahneman and Tversky 1979: losses weigh about 2x gains) | Strong | win streaks lost on leaving (Zyonic), offline earnings that cap, stealable items | Strong retention, but feels bad if overused. Never threaten hours of progress (law 37) |
| **IKEA effect** (Norton, Mochon and Ariely 2012: we value what we built) | Moderate | plots, bases, painted or built artifacts, named creatures | It's why artifact games last (law 41) |
| **Peak-end rule** (Kahneman: sessions are judged by the peak and the end) | Moderate | a big reveal moment, ending a session on a reward or cliffhanger ("your egg hatches in 2h") | Design the session's end, not just its start |
| **Near-miss** (Reid 1986; Clark 2009: near-wins drive replay like wins) | Moderate, gambling-linked | "1 slot from Legendary" reveals, roulette slowing past the jackpot | **Don't fake near-misses on paid rolls.** It's manipulative toward kids and a policy risk |
| **Zeigarnik / open loops** (unfinished tasks nag) | **Weak**, poor replication | unfinished index, "1 egg left to hatch", timers | Works as design intuition, but don't call it science |
| **Social proof and envy** | Strong | rare pets following players, server-wide rare-drop announcements, leaderboards | Show *achievable* next steps or new players feel hopeless (law 39) |
| **Reciprocity** | Moderate | free daily gift, then the offer | A free gift before any ask. Never a guilt ask |
| **Scarcity and urgency** | Moderate | limited events, a rotating shop, "ends in 2h" | **Must be true.** Fake countdowns are deceptive and break trust and Roblox rules |
| **Sunk cost** | Strong | long grinds people won't abandon | It keeps players, but resentful ones. Don't design around it |
| **Curiosity gap** | Moderate | silhouettes of locked items, "???" in the index, a sealed area | Cheap, strong pull for the first session |

## Player motivations (who you're designing for)
- **Bartle:** achievers, explorers, socialisers, killers. It's old but a useful vocabulary.
- **Quantic Foundry's motivation model** (survey data, 1M+ gamers): action, social, mastery, achievement, immersion, creativity. Kids' Roblox games skew achievement (collection, completion), social and creativity (building, expression).
- New games launch to **age-checked 16+ only** (memory `kids-and-select-launch-gate`), so early players skew older and lean more toward mastery and spending.

## The return engine, in psychology terms
A player comes back tomorrow when they have:
1. an **open loop**: something growing, hatching or earning while away (endowed progress plus loss aversion on the cap)
2. a **goal within reach** (goal-gradient)
3. **someone** waiting or competing (relatedness)
4. a **chance of something rare** (variable reward)

This matches the vault's return-engine gate. The best version of (1) is a reveal the player does on return (Neko Atsume; vault 11-15), not just a bigger number.

## Monetization psychology
- People pay to **remove friction they feel** (law 77): skip the wait, carry more, auto-collect. The friction has to be part of the fun first, not pain added to sell relief.
- **Status and expression** sell to the social motive. **Luck and hunter passes** sell to the variable-reward motive. Price by audience (Vuuk halved prices for a lower-income country mix and doubled revenue; creator claim).
- **Anchoring:** show the big pack next to the small one; the middle option sells.

## Hard lines (policy and ethics)
- **Roblox paid random items policy** (creator-docs, page dated 2026-10-15):
  - Anything random bought with Robux, or with currency bought with Robux, must show **all outcomes with numerical odds summing to 100%**, *before* purchase. That covers eggs, wheels, chests, keys, re-roll tokens and spin tickets.
  - Luck boosts must state the boosted odds and update them live.
  - Check `PolicyService:GetPolicyInfoForPlayerAsync` and its `ArePaidRandomItemsRestricted` flag. Restricted players can't use paid random generators: remove them, block them, or sell the outcome directly at expected-value price. They also can't trade the outcomes.
  - Free random rewards don't need odds.
- **The audience is largely minors:**
  - no fake scarcity
  - no guilt or pressure pop-ups before investment (law 20)
  - no fake near-misses on paid rolls
  - no paid-only win paths (law 53)
- When a mechanic's only purpose is to exploit a bias against the player's interest, call it out in reviews even if it would earn.

## How to use this in a review or pitch
For each core moment (first 10 s, first upgrade, first rare, session end, next-day return, first purchase):
1. Name the need it feeds (competence, autonomy, relatedness).
2. Name the effect it uses, with its evidence strength.
3. Say whether it's honest (passes the hard lines).
4. Point to the success-formula law it serves.

Missing needs or dishonest hooks are the findings.
