---
type: index
id: knowledge-home
status: active
canonical: false
code: []
related:
  - "[[README]]"
---

# {{GAME_NAME}} knowledge base

Start here before changing a system. This vault indexes the project; it does not replace code.

## Sources of truth

| Area | Authority |
| --- | --- |
| Product behavior and scope | [[Design/{{GAME_NAME}} GDD]] |
| Current repository constraints | Root `AGENTS.md` |
| Runtime structure and setup | Root `README.md`, `default.project.json`, and current source |
| Numeric balance and defaults | Typed Luau configs under `Src/Shared/Modules/Configs` |

## Navigate

- [[Design/{{GAME_NAME}} GDD|Game design]] — pitch, players, core loop, scope.
- [[Templates/Decision|Templates]] — start new structured notes here.

## Working rule

Open the relevant note, follow its `code` links, then inspect the current source before editing. If a note and the source disagree, record the mismatch instead of guessing.
