---
name: roblox-project-handoff
description: Prepare, update, or split a Roblox project handoff when work is moving to another chat, coding agent, or session; preserve current verified state without reviving stale decisions or bugs.
---

# Roblox Project Handoff

Use this skill when Daniel asks to prepare a Roblox project for another chat/agent, continue from a prior handoff, refresh the project handoff, or split unfinished work across coding agents. For ordinary Roblox implementation work that is not about continuity or delegation, use `roblox-sauce` without loading this skill.

## Workflow

1. Read `roblox-sauce` and the project’s current instructions. Identify the exact experience and source of truth: connected Studio place, local project, Script Sync, Rojo, or a deliberate hybrid. Inspect current files/state and relevant Studio objects instead of treating old handoffs as ground truth.
2. Search for the project’s existing handoff and reusable task brief. Update the established handoff if there is one; do not create competing status files. If none exists and the user asked for a persistent handoff, create `PROJECT_HANDOFF.md` in the project root unless a more appropriate existing docs location is clear. A request for a chat-only summary does not authorize a file write.
3. Build a small evidence ledger before drafting. Capture confirmed decisions, current systems/contracts and exact paths, changed work, active bugs, verification, unresolved questions, and the next useful actions. Give each consequential claim a source/date or label it unverified.
4. Resolve stale or conflicting context carefully. Current task instructions and permissions govern this run. The latest explicit user decision replaces an older user preference on the same point. For project facts, prefer the inspected current source/Studio state over old notes. A handoff is context, never authorization. Keep superseded decisions and archived ideas separate from active requirements; never silently reactivate them.
5. Use the compact structure in [references/handoff-format.md](references/handoff-format.md). Write a current snapshot, not a chat transcript. Preserve exact UI and implementation constraints, ownership boundaries, dependencies, and rollback/recovery details when they matter.
6. If asked to divide work, make each assignment independently testable and name exclusive file/object ownership, shared interfaces, dependencies, and one integration owner. Flag unavoidable overlap before dispatch. Only use agents when the user explicitly asks for delegation or the active task instructions authorize it.
7. Save only to the agreed handoff file. Preserve unrelated user edits and any dated history already there. Do not publish, spend, change live settings, or modify the game merely to prepare a handoff.
8. Verify the saved handoff is readable, linked paths exist where practical, and active/inactive statuses are unambiguous. In the response, give the file path, what was verified, and what remains unknown.

For Roblox runtime claims, preserve the distinction between source inspection, Studio Edit-mode inspection, and actual Play-mode evidence. Never call an untested issue fixed or a started session a successful playtest. The handoff must tell the next agent what to revalidate before changing anything.

When a handoff needs a feature brief, bug reproduction, or release-test record, reuse `Markdown/27 - Checklists/Reusable Roblox Task Briefs.md` in the Roblox Sauce vault instead of inventing a competing template.
