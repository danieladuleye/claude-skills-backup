---
name: study-first
description: Study Daniel's earlier repos and references before building anything, and finish one task before the next. Use before writing or pushing any piece of a game (faces, hair, clothes, models, UI, icons, health bars, roulettes, animation, cutscenes, effects, destruction, tutorials), when a repo has a STUDY_FIRST or REPOS page, when Daniel says study the repos, stop the slop, one task at a time, or asks why something looks worse than in an earlier game.
---

# Study first

Daniel, 2026-12-31: always study the previous repos before you push anything, one task at a time, and when it's done move on to the next.

He has built good faces, clothes, walks, roulettes, windows and tutorials already. When a new game gets worse ones, it's nearly always because nobody opened the old ones.

## Before you build

1. **Pick one task.** Not a list. No helpers on other pieces while it runs
2. **Find what he already has for it.** The game's own repo first (`docs/STUDY_FIRST.md` or `docs/brief/REPOS.md` if there is one), then the older games, then the skills in this repo. Search by the thing: `git grep -il roulette`, `git ls-files | grep -i face`. Other branches count too: `git branch -a`
3. **Open the files.** Read the code, look at the pictures at full size, step through the videos frame by frame. A file name isn't studying
4. **Find the best one he has** and say why it's the best. That's the bar
5. **Look for two or three references outside** when his own aren't enough. Write down the exact second or the exact picture
6. **Write the entry** in the game's `docs/STUDY_LOG.md`, before the first line of code:

```
## date, what I'm about to make
- Opened: repo and file, one line each. Videos with the seconds
- Best one he already has:
- I take:
- I leave, and why:
- Done means:
- After: what I compared it with, what's still worse
```

No entry, no push.

## While you build

- Copy the good one and change it. New from nothing needs a reason in the entry
- Copy out of his other repos, never push into them
- Something won't open? Say which file. Never act as if you had read it

## Before you say done

1. Put yours next to the best one he has: same size, same light, same speed
2. Name the three biggest differences and fix them, then look again
3. Say what you saw running and what you didn't
4. Fill in "After" in the entry
5. Show him. Then the next task

## Signs you skipped it

- You can't name the file you took it from
- The faces are default ones, the texts have one label, the walk is a sine wave
- There are five things started and none he can look at
- You're explaining why it's fine that it looks worse
