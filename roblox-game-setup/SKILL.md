---
name: roblox-game-setup
description: Set up a new Roblox game project from scratch with a professional workflow - VS Code, Rokit, Rojo, Wally (with package types), Selene, StyLua, Luau LSP, Git and GitHub, the Roblox Studio MCP server for Claude, a single-script service architecture (server/client/utils services loaded by ModuleLoader), situational package choice (Promise, Signal, Scythe, Sift, Networker, DataServiceTyped, Fusion, Charm and more), an AGENTS.md with strict Luau, server-authority and UI rules, an Obsidian knowledge base in Docs, and a verify script. Use this skill whenever the user wants to start, scaffold, bootstrap or initialise a Roblox game or Rojo project, move a Studio-only game to Rojo, set up Wally/Rokit/VS Code/GitHub for Roblox, connect Claude to Roblox Studio, or make a new game "like" an existing well-structured one, even if they only say "new game" or "set up my project".
---

# Roblox game setup

Builds a new Roblox game the way a professional studio would: code lives in files under Git, Rojo syncs it into
Studio, Wally installs packages, linters and type checking catch mistakes, and Claude can see and drive Studio
through MCP. The toolchain part follows Leif Stout's "How Big Studios Develop on Roblox" guide; the architecture and
rules come from a shipped co-op game built this way.

Read the reference you need before each phase:

- `references/toolchain.md` - installing and configuring VS Code, extensions, Rokit, Rojo, Wally, Selene, StyLua,
  Luau LSP, Git. Read first; follow it for anything not yet installed.
- `references/architecture.md` - folder layout, `default.project.json`, single-script architecture, service naming,
  load order, networking and lifetime patterns. Read before scaffolding code.
- `references/packages.md` - which Wally packages to add for which needs, and which never to mix.
- `references/studio-mcp.md` - connecting Claude Code to Roblox Studio.
- `references/knowledge-base.md` - the `Docs/` Obsidian vault.
- `references/github.md` - repository, `.gitignore`, first commit, branches.

Ready-to-copy files live in `templates/` with placeholders: `{{GAME_NAME}}`, `{{GAME_SLUG}}` (kebab-case),
`{{ROJO_PORT}}`, `{{WALLY_SCOPE}}` (the user's Wally/GitHub name in lowercase), `{{REPORT_LANGUAGE}}`,
`{{DOMAIN_RULES}}`, `{{PITCH}}` - also in the file name `Docs/Design/{{GAME_NAME}} GDD.md`. Replace every
placeholder; grep for `{{` before finishing.

## Ground rules

- **Ask before installing anything, signing in, creating a GitHub repository or pushing.** Installers, `rokit
  add`, `wally install`, `npm`/`npx`, `gh repo create` and `git push` change the user's machine or publish code. Check
  what is already installed first (`git --version`, `rokit --version`, `rojo --version`, `code --version`,
  `node --version`, `gh --version`) and only propose what is missing. Some steps (installing Studio plugins,
  restarting Studio or the computer, signing in to GitHub) are the user's to do; give them the exact steps.
- **Never overwrite an existing project.** If the target folder has files, stop and ask. For a game that already
  lives only in Studio, plan a migration instead (see `architecture.md`, "Migrating a Studio game").
- **Works on Windows and macOS.** Commands in the references are given for both where they differ. Use the user's
  shell; do not assume paths from this file.
- Pin package versions to what you actually installed, and check wally.run for current versions instead of trusting
  the numbers in `packages.md`.

## Interview (one short round, before touching files)

Ask only what changes the scaffold; offer defaults:

1. Game name and where projects live (default `Documents/RobloxProjects/<Game Name>`).
2. One-paragraph pitch: genre, solo/co-op/PvP, max players. Feeds `AGENTS.md` section 8 (`{{DOMAIN_RULES}}`).
3. Needs: saved player data? custom UI? admin/debug console? This picks packages.
4. GitHub: create a repository now? private or public? (default private, user confirms before it is created).
5. Language for Claude's explanations (`{{REPORT_LANGUAGE}}`, default the language the user writes in). In-game UI
   text stays English unless the user says otherwise.
6. Rojo port: default 34872; if the user already serves other games, pick a free one (each game its own port).

## Phases

1. **Toolchain check** - verify or install per `toolchain.md`. Restart notes: Rokit may need a new terminal or a
   reboot on Windows before `rokit` is on PATH.
2. **Project init** - create the folder, `rokit init`, `rokit add rojo-rbx/rojo`, `rokit add UpliftGames/wally`,
   `rokit add JohnnyMorganz/wally-package-types` (skip `rojo init`: the templates replace its starter files).
3. **Scaffold** - copy `templates/` into the project (`gitignore` -> `.gitignore`, `vscode/` -> `.vscode/`), fill the
   placeholders, rename `ExampleService` to the first real service or keep it as the sample.
4. **Packages** - edit `wally.toml` per `packages.md`, then `wally install`, `rojo sourcemap -o sourcemap.json`,
   `wally-package-types -s sourcemap.json Packages/` (and `ServerPackages/` when present).
5. **Docs** - fill `Docs/Home.md` and a first GDD note in `Docs/Design/` from the interview. Then Obsidian per
   `knowledge-base.md` ("Installing Obsidian"): check, install with the user's approval, and walk them through
   opening `Docs/` as a vault once.
6. **Studio** - user installs the Rojo plugin (VS Code: Ctrl/Cmd+Shift+P -> "Rojo: Open menu" -> install plugin),
   opens Studio on a baseplate, saves the place, runs `rojo serve`, connects. Then `studio-mcp.md` if wanted.
7. **Git and GitHub** - per `github.md`; first commit only after the checks pass and the user agrees.
8. **Verify** - `Scripts/verify.ps1` (Windows PowerShell or `pwsh` on macOS) must pass; in Studio, Play and confirm
   the output shows the loader starting `ExampleServiceServer` and `ExampleServiceClient`.

## Report

Finish with: what was installed or skipped, the project path, how to run it (`rojo serve`, port), what the user still
has to do by hand (plugin installs, sign-ins, restarts), and anything unverified.
