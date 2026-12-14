# Git and GitHub

## Local repository

1. `git init` in the project (or VS Code Source Control -> Initialize Repository).
2. The template `.gitignore` ignores Wally output (`Packages/`, `ServerPackages/`, `wally.lock`), `sourcemap.json`,
   Studio place files and lock files, Obsidian personal state, and art-source binaries. Check `git status` shows no
   package or place files before the first commit.
3. First commit only after `Scripts/verify.ps1` passes and the user agrees: `git add -A`, `git commit -m "Set up
   <Game> project"`.

## GitHub (user confirms; it publishes code)

- VS Code: Source Control -> "Publish Branch" -> choose private or public.
- Or GitHub CLI: `gh repo create <game-slug> --private --source . --push` (needs `gh auth login` first, done by the
  user).
- Default to **private**.

## Everyday flow

- Commit after meaningful progress with a short message of what changed.
- One branch per feature (`git switch -c feature/<name>`); merge through a pull request on GitHub, then pull the
  merged result locally.
- Collaborators: clone, `rokit install`, `wally install`, `rojo sourcemap -o sourcemap.json`,
  `wally-package-types -s sourcemap.json Packages/`, `rojo serve`.

Claude never commits, pushes, creates branches or repositories without the user's explicit request (AGENTS.md
section 17).
