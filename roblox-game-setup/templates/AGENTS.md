# {{GAME_NAME}} — Agent Instructions

## 1. Purpose and priority

This repository contains **{{GAME_NAME}}**, a Roblox game.

Follow these rules for every coding task in this repository. A more deeply nested `AGENTS.md` may add rules for its own subtree. Direct user instructions take priority over this file.

Before changing code:

- Read the relevant files, nearby modules, project configuration, and existing tests.
- Understand the current architecture before proposing a new abstraction.
- Preserve unrelated user changes and the existing project style.
- Clarify only decisions that materially change product behavior or architecture. Otherwise, make the smallest reasonable assumption and state it.

## 2. Core engineering principles

- Prefer the most efficient and readable correct design, not merely the quickest implementation.
- Keep systems modular, typed, data-driven, and independently testable.
- Separate game rules from presentation, Roblox Instances, networking, and persistence.
- Avoid speculative abstractions. Extract a shared abstraction only when there is a demonstrated shared responsibility.
- Follow YAGNI: do not introduce architectural layers, frameworks, or abstractions when a focused module or script solves the current requirement clearly.
- Prefer built-in Roblox APIs and Luau types over custom replacements, unless an existing project dependency already owns that responsibility.
- Optimize for readability, transparent control flow, and straightforward debugging. Avoid dense or clever one-liners.
- Do not introduce a second library or pattern that duplicates an existing dependency.
- Use current Roblox and Luau APIs. Avoid deprecated APIs and legacy patterns unless compatibility requires them; explain any exception.
- `GetDescendants` is forbidden in project-authored code by project policy. Use `QueryDescendants` with a narrow, exact selector for filtered traversal, or the narrowest suitable API (`GetChildren`, `FindFirstDescendant`, CollectionService). `Scripts/check-authored-api.ps1` enforces this in authored source, tests and scripts, excluding packages and generated files.
- Measure performance-sensitive behavior before and after meaningful optimization.

## 3. Required stack

Use the project's installed versions and existing wrappers. Do not silently replace or duplicate them.

| Concern | Required tool or pattern |
| --- | --- |
| Filesystem-to-Studio sync | Rojo |
| Architecture | Single Script Architecture (SSA) with ModuleLoader |
| Internal events | Signal |
| Lifetime and cleanup | Scythe (`synttx/scythe`, integer scope handles: `Scythe.scope`, `add`, `clean`, `destroy`) |
| Immutable table utilities | Sift |
| Async composition | Promise by evaera |
| Client/server RPC and replication | Networker by leifstout |

Add rows only for packages actually installed (for example persistent player data with dataServiceTyped, game UI with Fusion, shared UI state with Charm). Do not add Knit, React, ZonePlus, ByteNet, Blink, Zap, or another overlapping framework without explicit approval.

Before using an unfamiliar package API, inspect the installed package source or its pinned documentation. Do not invent methods from memory.

## 4. Rojo and repository boundaries

- Treat files in the repository as the source of truth for code.
- Respect `default.project.json` and the current Rojo mappings.
- Do not edit generated artifacts, package caches, lockfiles, or Studio-managed binary places unless the task requires it.
- Do not create scripts directly in arbitrary Workspace or UI descendants when a mapped module belongs in `Src`.

### Service naming

- Name every service ModuleScript strictly as `<ServiceName>Service<Purpose>` in PascalCase; purposes are `Client`, `Server`, and `Utils` (`HealthServiceClient`, `SwordServiceServer`, `EnemyServiceUtils`).
- Do not use names such as `ClientHealthService`, `HealthController`, `HealthUtil`, or `HealthService_Client`.
- Name each service folder `<ServiceName>Service`.

### Service placement

- Server service modules live under `ServerScriptService.Services` (`Src/Server/Services/<Name>Service`).
- Client and utils modules live in `ReplicatedStorage.Shared.Services.<Name>Service` (`Src/Shared/Services/<Name>Service`). Utils must be safe to require from both server and client.
- Put a client service in `ReplicatedFirst`, `StarterPlayerScripts` or `StarterCharacterScripts` only when its lifecycle requires it.
- `ReplicatedStorage.Packages` holds third-party packages, `ReplicatedStorage.Shared.Classes` OOP classes, `ReplicatedStorage.Shared.Modules` reusable modules not owned by one service, `ReplicatedStorage.Assets` game assets.

## 5. Single Script Architecture

- Maintain one server entry point and one client entry point. Entry points only compose dependencies and run lifecycle phases; no feature logic.
- Server game rules go in `<Name>ServiceServer`, client behavior in `<Name>ServiceClient`, side-neutral functionality in `<Name>ServiceUtils`.
- Most services have server, client and utils modules. Omit a side only when the service has no responsibility there; never create empty modules.
- Keep server and client service folders mirrored except for inherently side-specific systems.
- A module must not execute meaningful work at require time. `Init` wires dependencies and creates state; `Start` begins runtime behavior after every module has initialized.
- Load order is explicit through `LoaderPriority` in `<Module>.meta.json` (higher loads first). Do not rely on Roblox script startup order.
- Detect dependency cycles instead of hiding them with delayed requires.
- Modules in server-only containers must never be required by the client. Shared modules must not access server-only services.

When strict typing requires an explicit `self` type, prefer dot syntax:

```luau
function CombatService.Start(self: CombatService)
    -- Runtime behavior
end
```

## 6. Luau style and naming

- Begin every maintained Luau source file with `--!strict`.
- Resolve type errors; do not silence them with `any` unless an external boundary makes it unavoidable.
- Export shared domain types from dedicated type modules when multiple systems consume them.
- `PascalCase` for modules, classes, exported types and services; `camelCase` for locals, parameters, private functions and table fields; `SCREAMING_SNAKE_CASE` only for genuine immutable constants.
- Booleans read affirmatively: `isAlive`, `hasShield`, `canUpgrade`.
- Avoid ambiguous abbreviations and one-letter names outside tiny mathematical scopes.
- Prefer guard clauses over deep nesting. Keep functions focused; separate validation, state mutation and presentation.

## 7. Server authority and security

Treat every client request as hostile input. The client may express intent; it never reports authoritative results.

The server owns and validates damage, healing, deaths, enemy state, XP, levels, upgrades, drops, rewards, currency, inventory, unlocks, rolls, purchases, match results, progression and persistent data.

For every client-accessible method, validate on the server: payload type and shape; numeric bounds, finite values and string length; ownership and permissions; current phase and character state; distance or spatial plausibility; cooldowns, sequence rules and costs; per-player rate limits; replays and duplicates when an action must be idempotent.

Use Networker's explicit `addClientAccess` whitelist. Expose only narrowly scoped methods, namespaced by system. Do not create raw `RemoteEvent` or `RemoteFunction` instances for gameplay. Clients may predict cosmetic feedback, but the server must be able to reject and reconcile it. Never send secrets or unnecessary private state to clients.

## 8. {{GAME_NAME}} domain architecture

{{DOMAIN_RULES}}

Define game content (items, enemies, levels, rewards, effects) as typed configuration data with stable internal IDs; display names may change without migrating saved data. Validate configuration at startup and fail with actionable errors. Do not hardcode third-party franchise names, logos, copied assets or copyrighted audio into foundational code.

## 9. Runtime performance rules

- Avoid one `Heartbeat`, `RenderStepped`, or connection per entity when a batched update can handle many.
- Avoid `Humanoid` for mass entities unless its features are needed and its cost is acceptable.
- Use lightweight state, spatial queries, update buckets and object pooling where profiling justifies them.
- Reuse VFX and transient objects instead of allocating Instances in hot paths.
- Keep cosmetic VFX client-side. Replicate compact gameplay state and events, not cosmetic Instances.
- Cap particles, sounds, floating numbers and pooled objects. Degrade cosmetic density before gameplay correctness.
- Avoid yielding inside hot loops. Disconnect events, cancel promises and return pooled objects during cleanup.

## 10. Balance

- Keep tuning numbers, curves, spawn budgets and timings in typed configuration, not in control flow.
- Make random behavior injectable or seedable so tests can reproduce failures.
- Model upgrades and modifiers through one validated pipeline with explicit stacking rules (additive, multiplicative, capped, refreshed, replaced, independent).
- Balance changes should normally modify data, not system logic.

## 11. Persistence and data migrations

- Use one persistent player-data abstraction (dataServiceTyped when installed).
- Keep the authoritative profile on the server and expose only the fields the client UI needs.
- Never accept client-supplied balances, inventory, roll results or progression as truth.
- Version saved-data schemas and provide explicit, idempotent migrations. Add optional fields with safe defaults.
- Do not rename or repurpose persistent IDs casually.
- Handle load failures, session locks, shutdown and save retries explicitly. Never award duplicated purchases or rewards after a retry.

## 12. Signals, promises, and cleanup

- Use Signal for internal domain events, not BindableEvents.
- Use Promise for genuinely asynchronous workflows, not as a wrapper around synchronous code.
- Every long-lived object or controller owns a Scythe scope. Register connections, instances, callbacks, threads and cancellable promises with it immediately after creation.
- Make cleanup idempotent and safe after partial initialization. Do not leave loops running after a match, player, entity, screen or controller is destroyed.
- Avoid global mutable event buses; prefer explicit dependency injection and ownership.

## 13. UI architecture

### UI protection — explicit user request required

- Never change, add, remove, restyle, resize, reposition or otherwise alter any interface unless the user explicitly requests that specific UI change. Gameplay, balance, networking, optimization and bug-fix requests are not permission to change UI.
- This covers HUDs, menus, labels, fonts, colors, animations, visibility, input, layout, anchors, constraints and scaling, including indirect changes to parents, UIScale or shared layout helpers.
- If a mechanic needs an unspecified UI change, finish the non-UI work, describe the exact proposed UI change, and get explicit approval first.
- Restore temporary viewport/device settings after verification.

### Structure

- Use Fusion for new game UI when installed; Charm owns shared UI state where useful. Do not keep two writable copies of one state.
- One client UI initializer. Group UI modules by responsibility (`HUD`, `Menus`, `Results`, ...). Each screen is an isolated module with an explicit lifecycle owned by a Scythe scope; make `Destroy` idempotent.
- UI subscribes to typed state changes; do not poll every frame when an event can express the change. One UI module never reaches into another's Instance tree.
- Keep presentation formatting separate from domain data. Support keyboard/mouse, touch and gamepad for player-facing flows.
- In-game UI text is English unless the user decides otherwise.

## 14. Comments and documentation

- Comments explain intent, invariants, tradeoffs, engine limitations or non-obvious decisions; do not narrate obvious code.
- Update documentation when public module contracts, setup steps or architectural decisions change.
- When explaining work to the user, explain concepts above an intermediate level in plain language, including why the design was chosen and its tradeoff.

### Project knowledge base

- Before changing a system, read `Docs/Home.md`, then the linked canonical notes.
- Only notes with `canonical: true` are normative. Drafts, archived notes and verification reports are supporting evidence.
- Authoritative numbers live in typed Luau configuration; documentation explains intent, constraints, ownership and code links and must not duplicate mutable values.
- If documentation conflicts with code, or two canonical sources conflict, report the exact mismatch and ask which wins.
- Keep `id`, `status`, `canonical`, `code` and `related` properties accurate. Use the templates in `Docs/Templates`.

## 15. Editing discipline

- Make surgical edits; do not rewrite a file when a focused patch is enough.
- Preserve formatting, naming and nearby structure unless the task includes a refactor.
- Do not mix unrelated cleanup into a feature or fix.
- Inspect the diff before and after editing. Never discard or overwrite unrelated dirty-worktree changes; if requested work conflicts with them, stop and explain the overlap.

## 16. Verification

- Run `Scripts/verify.ps1` (formatter check, linter, type checker, API policy, Rojo build) and relevant tests.
- Add or update tests for pure domain logic, validation, migrations, cooldowns, stacking, targeting and reward calculations.
- Test server validation with malformed, out-of-range, unauthorized, duplicated and rate-limited requests.
- For gameplay changes, test with the supported player counts, player death/leave and cleanup between matches.
- For performance-sensitive changes, profile a representative worst case.
- If Studio or multiplayer verification cannot be run, say exactly what was verified and what was not.

## 17. Git and external actions

- Do not create or switch branches, commit, amend, rebase, merge, push, open a pull request or publish a Roblox place without explicit permission.
- Do not install or upgrade dependencies without explicit permission.
- Do not change CI, repository permissions, secrets, monetization settings or production data unless directly requested.
- Never expose tokens, cookies, API keys, private identifiers or player data in code, logs, diffs or responses.

## 18. Delivery format

At the end of an implementation task, report the behavior that changed, the important files changed, the verification performed and its result, and remaining runtime checks, risks or decisions. Explain substantial file changes in {{REPORT_LANGUAGE}}. Never hide a failed check or an unverified assumption.
