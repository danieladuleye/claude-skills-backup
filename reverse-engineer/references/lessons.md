# Lessons

One line per lesson: the procedure first, then the pitfall with a short why. Fix wrong lines in place.

- 2026-11-22: For a Roblox server sample, `servers/Public?sortOrder=Desc` returns the FULLEST servers, so read "fill %" as a ceiling, not an average.
- 2026-11-22: Some hits have zero public badges (Steal a Brainrot), so report the funnel as unknown instead of retrying or guessing.
- 2026-11-22: A numbers-only teardown can't support a "why it works" story, so label loop and economy claims inferred until someone has played or watched it (found by the fresh-eyes test).
- Benchmarks seen (one snapshot each, 2026-11-22; refresh before leaning on them):
  - Adopt Me: 310K playing, 0.66 favourites per 1k visits, 86.4% likes
  - Grow a Garden: 14.8K playing, 0.32 per 1k, 89.9%
  - Steal a Brainrot: 43.5K playing, 0.40 per 1k, 85.1%
- 2026-11-22: Badge award counts only count players who arrived after the badge existed, so check `created` before reading two badges as a funnel.
- 2026-11-22: Quantizing a screenshot straight to 8 colours blends real colours into mud; look.py quantizes to 48 and merges, so keep it that way.
- 2026-11-22: A creator's on-screen proof can contradict their narration (Jad said 157K subs while showing a 740K channel), so check the frame, not the voiceover.
- 2026-11-22: Viral GitHub repos breed same-name copies (e.g. NabilRFG12/Reverse-Engineer-anything, a non-fork copy of morluto/rea pushed once). Get tools only from the official repo or package, and scan skills with SkillSpector before installing.
