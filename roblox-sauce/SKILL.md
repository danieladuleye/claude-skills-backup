---
name: roblox-sauce
description: Ground any Roblox-development-related request in Daniel's local Roblox Sauce vault and relevant skills, including Roblox Studio, Luau, UI, networking, persistence, security, performance, Blender, animation, VFX, game design, monetization, testing, debugging, thumbnails, promotion, and resource research. Automatically use for every Roblox development request, including small questions and reviews; skip unrelated Roblox topics and casual conversation.
---

# Roblox Sauce

Use the vault at `C:\Users\Eriol\OneDrive\Desktop\Assets\Roblox Sauce` as local project guidance. Its rules bind all Roblox development unless the user explicitly gives a different set. Treat its facts as a curated starting point, not as proof that an API or live game state is current.

## Start focused

1. Use this skill for every request about making, changing, testing, designing, animating, modeling, promoting, or researching a Roblox experience—even when the user phrases it as a small question or critique.
2. For implementation, a consequential design decision, or a substantial workflow, read `references/autonomous-development.md`; it carries Daniel's default operating contract and completion bars. For a simple factual question, review the relevant vault note without loading unrelated project instructions.
3. Read `Markdown/00 - Vault Navigation/START HERE.md` when project context matters, then use `rg` to find the closest context pack or topic note. Load only material that can change the answer or implementation; do not ingest the whole vault.
4. Check note sources, status, and verification date. Verify drift-prone APIs, product behavior, charts, pricing, and platform policy against current primary sources.
5. Keep the requested scope. A broad request can justify broad research; a named small fix stays small.

See [references/vault-map.md](references/vault-map.md) for the main routing paths and search examples.

For focused workflows, also use the installed skills `roblox-liveops` (game design, update operations, analytics, experiments), `roblox-thumbnail` (Studio capture and thumbnail evaluation), and `roblox-resource-scout` (resource discovery, licensing, provenance, and adoption review). Their detailed project-specific references are in the Roblox Sauce vault.

When work needs to move between chats or coding agents, use `roblox-project-handoff` to prepare or refresh a concise, evidence-labeled project snapshot; treat old handoffs as context, not current truth or authorization.

When the user asks for a code review, use `ponytail-review` as a focused reporting lens when available. Keep Roblox-specific checks in force: trace the live Studio contracts and callers, distinguish source review from playtest evidence, and do not weaken server validation or persistence safety to make a change smaller.

## Work against reality

For work on an existing Roblox place, inspect the correct connected Studio instance, hierarchy, scripts, shared templates, and every consumer of a contract before editing. Prefer the Roblox Studio integration over generic desktop automation when it is available.

Do not claim gameplay, UI polish, release readiness, reliability, or performance from source inspection alone. Run a proportionate playtest and capture runtime evidence. For multiplayer, persistence, purchases, or replication, test the failure modes relevant to the change.

Keep economy, ownership, rewards, persistence, and purchase outcomes server-authoritative. Validate remote payloads, permissions, world state, rate, and duplicate requests on the server. Preserve cleanup, respawn behavior, and existing user changes.

## Choose the right lens

- UI work: inspect the live UI tree and read `Markdown/Context Packs/UI Development Context.md`.
- UI art direction or UX review: also read `Markdown/07 - UI UX/Roblox Interface Art Direction and Quality Gate.md`.
- Backend, networking, security, persistence, or monetization: read `Markdown/Context Packs/Roblox Backend Context.md`.
- Performance or leak investigation: read `Markdown/Context Packs/Optimization Context.md` and measure before optimizing.
- Studio implementation or review: read the Golden Rules, Client Server Responsibilities, and Release Test Matrix notes, then inspect the live place.
- Game concepts, retention, monetization, acquisition, or launch positioning: also use the `success-formula` skill. Judge EXPLODE, LAST, EARN, empty-server viability, and current chart comparables explicitly. For analytics, ad, benchmark, or recommendation-system claims, use the dated Hud guide only as community evidence and recheck current official surfaces.
- For game-design, economy, experimentation, retention, discovery, or growth research, retrieve `Markdown/20 - Analytics & LiveOps/Roblox Game Design Master Library - Workflow Index.md` and open only the relevant imported chapter. Treat its trend pages as dated snapshots, creator statements as claims, and simulator inputs as hypothetical; verify current platform behavior against Creator Hub and the live game.
- For team/genre fit, creator-sourced growth, or developer-business decisions, retrieve `Markdown/18 - Game Design/Roblox Creator Talk Notes - Idea Validation and Business Growth.md`; its supplied creator summaries are unverified and are not policy or legal guidance.
- For GitHub, plugin, library, toolchain, or asset discovery, retrieve `Markdown/24 - Tooling & Workflow/Roblox Development Resource Field Map - October 2026.md` along with the existing resource atlas and dependency notes. Recommend candidates without implying they are installed; inspect exact licenses, versions, dependencies, security, and project fit before adoption.
- Concept research or competitor teardown: use `Markdown/18 - Game Design/Roblox Experience Teardown and Iteration Method.md`; distinguish direct observation, analytics, and hypotheses.
- Blender, modeling, animation, or VFX: read the asset context and relevant pipeline note; use the `roblox-build-and-model` skill for environment/assets and `roblox-build-polished-structures` for Part-based architecture when available. Verify version-specific export/import behavior.
- Bug and incident work: use `Markdown/23 - Debugging/Roblox Systems Debugging and Incident Playbook.md` to reduce the repro and trace the first bad state transition.

## Maintain the vault deliberately

The user has authorized ongoing local updates to this vault during Roblox development work. Anything new found during development research always goes back in: verified findings to the best existing note, and everything else to `Markdown/90 - Research Inbox` with its uncertainty label. At the end of a substantive task, also check whether the work produced a durable finding that would improve a future implementation. Write it back without asking again when it meets at least one of these conditions:

- a behavior, constraint, or failure mode was confirmed in Studio or a playtest;
- a current primary source corrected or sharpened existing guidance;
- a reusable implementation pattern or debugging procedure succeeded;
- an earlier vault claim was disproved, became outdated, or needs an important qualification;
- a project lesson generalizes beyond one place, asset, or temporary workaround.

Do not record routine progress, guesses, chat recap, credentials, private identifiers, copied proprietary code, or project-specific paths and IDs unless they are essential to a deliberately project-scoped note. Failed attempts may be useful when they reveal a repeatable failure mode; label the evidence and do not promote speculation into guidance.

Before writing, search for overlap. Update the best existing note instead of creating a duplicate. If the finding is useful but not yet verified, put a short, source-linked item in `Markdown/90 - Research Inbox` and label it `Unverified` or `Community observation`. Create a focused note in the relevant numbered folder only when the topic deserves its own retrieval target.

Keep edits small and Obsidian-compatible. Preserve existing prose and links, add the verification date and source or test evidence, cross-link related notes, and update navigation only when a new note would otherwise be hard to find. Do not rewrite the vault wholesale as a side effect of an ordinary development request.

After updating the vault, mention the changed note in the task handoff. If there was no durable new insight, leave the vault unchanged.

When work finishes, report what changed, what was tested, and anything still unverified or blocked. Never turn a clean log or a successful edit into stronger evidence than it is.

When delivering code to Daniel, provide complete working files rather than truncated fragments, then give a concise plain-English walkthrough and identify required configuration or dependencies.
