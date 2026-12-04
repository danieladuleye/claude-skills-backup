# Parity checklist, gap report, ledger

"80% there" happens when nobody wrote down what 100% means. Write it before building.

## Parity checklist (write it, show Daniel the must list, then build)

```markdown
# Parity: <our thing> vs <their thing>   v1  <date>
Taking: <the look / the pacing / the loop / the numbers>   Not taking: their assets, names, code, characters

| id | area | behaviour or feel (one line) | how it's measured | target (theirs) | tier |
|----|------|------------------------------|-------------------|-----------------|------|
| P1 | pacing | new picture every 2-3 s | reel-study avg shot | 2.4 s | must |
| P2 | motion | picture never sits still | moving % / longest still | 97% / 0.8 s | must |
| L1 | loop | first reward inside 10 s | timed session log | 7 s | must |
| E1 | economy | upgrade cost grows ~1.15x a step | cost table, ratio | 1.15 | must |
| U1 | ui | one hot-action colour | look.py on shop screen | #2fd34a | should |
| X1 | - | their pet art, their game name | - | - | out |
```

Score = musts passing / musts total. Changing a must is Daniel's call; bump the version with a one-line reason.

## Review round

1. Run every must (and the cheap shoulds) exactly as written, on theirs and ours, with the same tool.
2. Mark each item pass, fail or not testable, with proof: the file, the command, or a side-by-side image. Not testable never counts as a pass.
3. A fresh-eyes subagent re-checks a sample and lists anything theirs does that no item covers. Those become candidates for Daniel.
4. Gap report:

```markdown
## Round N  score 7/10 (was 5/10)
Failing: P2 moving 81% (needs 97%) [breaks it], E1 ratio 1.30 [wrong], U1 [cosmetic]
Regressions: none
Not testable: L3 (needs their live server data)
Candidates: their shop opens on the tab you can afford
Next batch: P2, E1 -> expect 9/10
```

Fix in order: regressions, then "breaks it", then "wrong", then cosmetic. Done when every must passes in two rounds in a row.

Stop and ask when:
- the score is flat for two rounds
- a fix needs their assets, code or names
- the budget is spent

## Finding ledger (for teardowns without a rebuild too)

```markdown
| # | question | answer | label | evidence | gap |
|---|----------|--------|-------|----------|-----|
| 1 | how do they get players to buy the 2x pass? | prompt after the 3rd failed roll | seen | session log 04:12 | does it repeat? |
```
