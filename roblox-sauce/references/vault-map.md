# Vault map

Vault root: `C:\Users\Eriol\OneDrive\Desktop\Assets\Roblox Sauce`

## Entry points

| Need | Read first |
|---|---|
| Navigation | `Markdown/00 - Vault Navigation/START HERE.md` |
| Topic routing | `Markdown/00 - Vault Navigation/Topic Map.md` |
| Studio implementation | `Markdown/01 - Roblox Fundamentals/Roblox Development Golden Rules.md` |
| UI | `Markdown/Context Packs/UI Development Context.md` |
| Backend and persistence | `Markdown/Context Packs/Roblox Backend Context.md` |
| Performance | `Markdown/Context Packs/Optimization Context.md` |
| Release verification | `Markdown/22 - Testing & QA/Release Test Matrix.md` |
| Source quality | `Markdown/26 - Tutorials & References/Verified Source Index.md` |
| Tool and library selection | `Markdown/24 - Tooling & Workflow/Roblox Development Toolkit Catalog.md` |
| Current GitHub, package, and tooling discovery | `Markdown/24 - Tooling & Workflow/Roblox Development Resource Field Map - October 2026.md` |
| Free assets and OSS discovery | `Markdown/24 - Tooling & Workflow/Free Roblox Asset and Open Source Resource Atlas.md` |
| Live Engine class surface and Studio beta watch | `Markdown/24 - Tooling & Workflow/Roblox Engine API and Studio Feature Watch October 2026.md` |
| Free learning resources | `Markdown/26 - Tutorials & References/Roblox Learning Library.md` |
| Agent skill routing | `Markdown/25 - AI Development Playbooks/Agent Skills and Roblox Workflow.md` |
| Autonomous task execution and completion bars | `Markdown/25 - AI Development Playbooks/Autonomous Roblox Builder System.md` |
| UI art direction and review | `Markdown/07 - UI UX/Roblox Interface Art Direction and Quality Gate.md` |
| Front page/competitor teardown and iteration | `Markdown/18 - Game Design/Roblox Experience Teardown and Iteration Method.md` |
| Game design and LiveOps | `Markdown/20 - Analytics & LiveOps/Roblox Game Design and LiveOps Operating System.md` |
| Imported game-design, economy, analytics, and growth research | `Markdown/20 - Analytics & LiveOps/Roblox Game Design Master Library - Workflow Index.md` |
| Thumbnail production and testing | `Markdown/21 - Discovery & Marketing/Roblox Thumbnail Studio Capture and Testing Pipeline.md` |
| Community success and launch heuristics | `Markdown/20 - Analytics & LiveOps/Hud's Guide to Roblox Success - Working Extract.md` |
| Thumbnail art direction and edit continuity | `Markdown/21 - Discovery & Marketing/Roblox Thumbnail Art Direction Playbook.md` |
| Environment art pipeline | `Markdown/08 - 3D Modeling/Roblox Environment Art Production Pipeline.md` |
| Animation, VFX, and audio | `Markdown/11 - VFX/Roblox Animation VFX and Audio Production Loop.md` |
| Bug reproduction and incident response | `Markdown/23 - Debugging/Roblox Systems Debugging and Incident Playbook.md` |
| Third-party UI kits | `Markdown/07 - UI UX/Check-UI Clean Roblox Review.md` |
| Engine traps and laws from real builds | `Markdown/28 - Field-Tested Laws/Field-Tested Laws Index.md` |
| Unverified findings | `Markdown/90 - Research Inbox` |

## Write-back routing

- Add a confirmed finding to the most relevant existing note and include its evidence and verification date.
- Put a useful but unresolved finding in `Markdown/90 - Research Inbox` with an explicit uncertainty label and the source or reproduction context.
- Create a new note only when no existing note can hold the material cleanly; add a link from the closest topic map or context pack.
- Keep project-only values, asset IDs, instance IDs, and temporary workarounds out of general guidance unless the note is intentionally scoped to that project.

## Fast search

Run searches from the vault root. Prefer specific implementation terms over broad categories.

```powershell
rg -n -i "RemoteEvent|rate limit|server authority" Markdown
rg -n -i "responsive|UIScale|safe area|gamepad" "Markdown/07 - UI UX" "Markdown/Context Packs"
rg -n -i "DataStore|UpdateAsync|session lock|receipt" Markdown
rg -n -i "R15|Motor6D|weight paint|FBX" "Markdown/09 - Blender" "Markdown/10 - Animation"
```

If no focused note exists, use current primary documentation and say that the vault did not yet cover the topic. Do not infer missing facts from filenames or adjacent notes.

## Expanded workflow library

- Agent operating contract and cross-domain completion bars: `Markdown/25 - AI Development Playbooks/Autonomous Roblox Builder System.md`
- Current experience teardown and analytics-driven iteration: `Markdown/18 - Game Design/Roblox Experience Teardown and Iteration Method.md`
- UI art direction, interaction states, and device review: `Markdown/07 - UI UX/Roblox Interface Art Direction and Quality Gate.md`
- Environment art production and asset integration: `Markdown/08 - 3D Modeling/Roblox Environment Art Production Pipeline.md`
- Animation, VFX, audio, cancellation, and readability: `Markdown/11 - VFX/Roblox Animation VFX and Audio Production Loop.md`
- Debugging and incident handling: `Markdown/23 - Debugging/Roblox Systems Debugging and Incident Playbook.md`

- Free agent skills and license/activity review: `Markdown/25 - AI Development Playbooks/Free Roblox AI Skills Field Review.md`
- Skill structure and maintenance: `Markdown/25 - AI Development Playbooks/How We Build and Maintain Agent Skills.md`
- Live Studio MCP safety: `Markdown/25 - AI Development Playbooks/Roblox Studio Agent Safety and MCP Workflow.md`
- Studio, Script Sync, or Rojo: `Markdown/24 - Tooling & Workflow/Roblox Project Source of Truth and Toolchain.md`
- API freshness: `Markdown/24 - Tooling & Workflow/Roblox API and Documentation Freshness Workflow.md`
- Dependency, plugin, and asset trust: `Markdown/05 - Security/Roblox Source and Asset Trust Review.md`
- Open-source Roblox libraries: `Markdown/24 - Tooling & Workflow/Open Source Roblox Dependencies Field Notes.md`
- Current GitHub/resource scouting: `Markdown/24 - Tooling & Workflow/Roblox Development Resource Field Map - October 2026.md`
- Imported design and economy research: `Markdown/20 - Analytics & LiveOps/Roblox Game Design Master Library - Workflow Index.md`
- Feature delivery lifecycle: `Markdown/03 - Architecture/Roblox Feature Delivery Workflow.md`
- QA strategy and evidence: `Markdown/22 - Testing & QA/Roblox Engineering Test Pyramid.md`
- Reusable task briefs: `Markdown/27 - Checklists/Reusable Roblox Task Briefs.md`

- Agent-first routing context: `Markdown/Context Packs/AI Workflow Context.md`
- Asset and visual pipeline context: `Markdown/Context Packs/Asset Production Context.md`
- Release, monetization, and live-ops context: `Markdown/Context Packs/Release and LiveOps Context.md`
- Large cross-industry skill ecosystems: `Markdown/25 - AI Development Playbooks/Large Agent Skill Ecosystems and Workflows.md`

