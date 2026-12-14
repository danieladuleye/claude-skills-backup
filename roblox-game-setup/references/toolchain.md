# Toolchain

Based on Leif Stout's video "How Big Studios Develop on Roblox" (youtube.com/watch?v=IJDg6tRJmHo), extended with what
the reference game uses (Luau LSP new solver, folder colours, a verify script).

## What each tool does

| Tool | Job |
| --- | --- |
| VS Code | the editor; real IntelliSense, refactoring, linting |
| Rokit | toolchain manager: installs and pins Rojo, Wally and other CLI tools per project (`rokit.toml`) |
| Rojo | syncs project files into Roblox Studio live; `default.project.json` maps files to instances |
| Wally | package manager; `wally.toml` lists packages, `wally install` fetches them into `Packages/` |
| wally-package-types | re-exports package types so Luau LSP sees them (Wally does not yet) |
| Selene | linter: catches mistakes and bad practice |
| StyLua | formatter: one consistent style, format on save |
| Luau LSP | language server: types, autocomplete, auto-imports |
| Git + GitHub | version history, backup, collaboration |

## Install (user approves each)

1. **VS Code** - code.visualstudio.com.
2. **Rokit** - latest release from github.com/rojo-rbx/rokit. Windows: download the zip, extract, run the `.exe`
   (SmartScreen may warn about an unrecognised app; that is expected). macOS/Linux: the install script from the
   README. Open a new terminal (Windows may need a reboot) and check `rokit --version`.
3. **Git** - git-scm.com (Windows: defaults are fine). Then once per machine:
   `git config --global user.name "First Last"` and `git config --global user.email "you@example.com"` (the email of
   the GitHub account).
4. **GitHub account** - github.com. Optional: GitHub CLI (`gh`) for creating repositories from the terminal.
5. **Roblox Studio** - already installed for any Roblox developer.
6. **Node.js LTS** - only needed for the Studio MCP server (`studio-mcp.md`).

## VS Code extensions

Install these (Extensions panel, or `code --install-extension <id>`):

| Extension | Id |
| --- | --- |
| Luau Language Server | `JohnnyMorganz.luau-lsp` |
| Rojo - Roblox Studio Sync | `evaera.vscode-rojo` |
| Selene | `Kampfkarren.selene-vscode` |
| StyLua | `JohnnyMorganz.stylua` |

The project's `.vscode/extensions.json` (from `templates/vscode/`) recommends them, so VS Code offers to install them
when the folder opens.

## VS Code settings

User settings (Ctrl/Cmd+Shift+P -> "Preferences: Open User Settings (JSON)") from the video:

```json
"[lua]": { "editor.defaultFormatter": "JohnnyMorganz.stylua", "editor.formatOnSave": true },
"[luau]": { "editor.defaultFormatter": "JohnnyMorganz.stylua", "editor.formatOnSave": true },
"workbench.editor.customLabels.patterns": {
  "**/init.lua": "${dirname} (${filename}.${extname})",
  "**/init.luau": "${dirname} (${filename}.${extname})"
}
```

Plus, from the reference game: `"luau-lsp.fflags.enableNewSolver": true` (strict typing with the new solver) and
`"luau-lsp.completion.imports.enabled": true` (auto-imports: typing a service, module or package name offers to write
its `require`/`GetService` line - "a game changer"). The template `.vscode/settings.json` sets the same per project,
so collaborators get them too. Merge into existing user settings; never replace the user's file.

## Project tools via Rokit

Inside the project folder:

```
rokit init
rokit add rojo-rbx/rojo
rokit add UpliftGames/wally
rokit add JohnnyMorganz/wally-package-types
```

`rokit.toml` pins the versions, so every collaborator runs the same ones (`rokit install` after cloning).

## Rojo

- Script file suffixes: `*.server.luau` = Script, `*.client.luau` = LocalScript, `*.luau` = ModuleScript;
  `init.*` turns a folder into that script; `*.meta.json` sets properties/attributes.
- Studio plugin: VS Code -> Ctrl/Cmd+Shift+P -> "Rojo: Open menu" -> install the Roblox Studio plugin. Restart
  Studio if it was open.
- Run: `rojo serve` (or the green play button in the Rojo menu), then in Studio click the Rojo plugin -> Connect and
  accept the changes. Saving a file in VS Code syncs it.
- Each game gets its own `servePort` in `default.project.json` so several games can be served at once.
- Keep Rojo out of `Workspace` unless it should own those instances; the template only sets properties there.

## Wally

- Find packages on wally.run; the copy button gives `scope/name@version`. Add under `[dependencies]` (shared,
  replicated) or `[server-dependencies]` (server only, e.g. data stores) with a PascalCase alias.
- `wally install` creates `Packages/` and `ServerPackages/`; `default.project.json` maps them to
  `ReplicatedStorage.Packages` and `ServerScriptService.ServerPackages`.
- After every install: `rojo sourcemap -o sourcemap.json` then `wally-package-types -s sourcemap.json Packages/`
  (and `ServerPackages/`) so types work.

## Selene and StyLua

- `selene.toml` with one line: `std = "roblox"`.
- StyLua formats on save via the settings above; `stylua --check Src` in the verify script.

## Folder colours (optional)

The template `.meta.json` files tint Explorer folders through `IconTint` (server orange, client blue, shared green,
assets purple, packages cyan, tests pink), so the tree is readable at a glance.
