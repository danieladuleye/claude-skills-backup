# Docs knowledge base (Obsidian)

`Docs/` is an Obsidian vault committed with the code. It indexes design and technical decisions; it never duplicates
mutable numbers (those stay in typed Luau configs) and never replaces the code.

## Structure

```text
Docs/
  Home.md           entry point: sources of truth, navigation, working rule
  README.md         how to use the vault
  Design/           GDD and stable gameplay boundaries
  Technical/        system contracts (one note per system, with code links)
  Decisions/        ADRs: ADR-0001 <Title>.md
  Templates/        Decision.md (+ more as content types appear: Enemy, Weapon, Upgrade...)
  .obsidian/app.json  shared settings (wikilinks, update links); personal state is git-ignored
```

The template provides `Home.md`, `README.md`, `Templates/Decision.md` and `.obsidian/app.json`. Create
`Design/<Game> GDD.md` from the interview.

## Note properties

Every note starts with YAML front matter:

```yaml
type: technical-system | decision | design | index | content
id: kebab-case-id
status: draft | proposed | active | implemented | archived
canonical: true | false     # only canonical notes are normative
code: [Src/...]             # files the note describes
related: ["[[Other note]]"]
```

## Rules (mirrored in AGENTS.md section 14)

- Read `Docs/Home.md` and the linked canonical notes before changing a system.
- Only `canonical: true` notes are normative; drafts and verification reports are evidence.
- If a note and the code disagree, report the mismatch and ask which wins.
- Update a note only when a public contract, durable decision, setup step or architectural boundary changes.

## Installing Obsidian

Obsidian is optional (any Markdown editor reads the vault), but it is the intended way to browse `Docs/`. Ask before
installing.

1. **Check** whether it is installed:
   - Windows: `winget list --id Obsidian.Obsidian`, or look for `%LOCALAPPDATA%\Programs\Obsidian\Obsidian.exe`;
   - macOS: `/Applications/Obsidian.app` exists.
   If it is there, skip to step 3.
2. **Install** (user approves):
   - Windows: `winget install --id Obsidian.Obsidian -e`
   - macOS: `brew install --cask obsidian`
   - Linux or no package manager: give the download link obsidian.md/download and let the user install it.
3. **Open `Docs/` as a vault** - the user does this once, because Obsidian keeps its own list of vaults and editing
   that config from outside is fragile. Tell them: open Obsidian -> "Open folder as vault" -> choose
   `<project>/Docs` -> "Trust author and enable plugins" if asked. The template's `.obsidian/app.json` already sets
   wikilinks and link updating, so nothing else needs configuring.
4. **After that,** open notes for the user with an `obsidian://` link, for example
   `obsidian://open?path=<absolute path to Docs/Home.md, URL-encoded>` (Windows: `start "" "<link>"`, macOS:
   `open "<link>"`). This works only once the vault is registered in step 3.

Personal Obsidian state (`workspace*.json`, cache, plugins, trash) is git-ignored by the template; shared settings in
`.obsidian/app.json` are committed.
