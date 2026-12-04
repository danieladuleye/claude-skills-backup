# Roblox Project Handoff Format

Keep the handoff short enough to load quickly, but specific enough that another agent can resume without guessing. Include only sections that matter to the current project.

## Current snapshot

- Prepared/updated date:
- Experience/project and exact place or repository:
- Source of truth: Studio, Script Sync, Rojo, local files, or hybrid:
- Current branch/worktree or connected Studio session, if relevant:
- Current objective and player-visible outcome:

## Confirmed decisions and constraints

Record decisions that are still active. For important decisions, include who confirmed them and when, or link the relevant source. Preserve exact UI, gameplay, technical, platform, and scope constraints. Put superseded choices in the archive section rather than leaving contradictory instructions in this list.

## Current systems and contracts

List only the relevant components with exact paths/names, state ownership, important consumers, remotes/data contracts, and dependencies. Distinguish what was inspected from what is inferred. Do not claim a complete architecture map unless it was actually traced.

## Work completed since the prior handoff

For each meaningful change, state what changed, where, why, and its current status. Distinguish implemented from verified.

## Bugs and unfinished work

For every active issue, include expected vs actual behavior, reproduction/evidence, suspected cause (clearly labeled), current status, and the cheapest next diagnostic or fix. Use explicit statuses such as `active`, `fixed — not playtested`, `verified fixed`, `accepted`, or `blocked`. A formerly fixed bug is not active without current evidence or a reproduced regression.

## Verification and unknowns

| Claim/scenario | Evidence | Environment/role/device | Result | Still unverified |
|---|---|---|---|---|

Use actual evidence: source path/diff, Studio hierarchy/output, test result, or playtest observation. Record when only static inspection was done. Never upgrade confidence just because the log is clean.

## Prioritized next actions

Order actions by dependency and player value. Each action should have a bounded scope, owner (if split), relevant files/objects, acceptance check, and dependency or risk. Avoid open-ended tasks like “polish everything.”

## Archive / explicitly out of scope

Keep rejected, deferred, completed, and superseded ideas here with a short reason and date/source when known. State what evidence or explicit user decision would reopen them. Do not present archived items as current TODOs.

## Resume prompt

End with a short prompt another chat/agent can use. Tell it to inspect current project instructions and live source state first, treat this handoff as dated context, preserve current constraints, and verify any claims that may have changed. Include the first next action and its acceptance check. Do not ask it to blindly execute every item in the handoff.

## Splitting work across agents

Use one integration owner and disjoint ownership wherever possible:

| Agent | Outcome | Exclusive files/objects | Shared interface/dependency | Acceptance check |
|---|---|---|---|---|

Avoid assigning two agents the same script, UI tree, shared module, Studio instance, or live configuration. If one shared artifact cannot be split safely, assign that artifact to one owner and have the other agent work on tests, research, or a separate consumer. Require each agent to report edits, evidence, and unresolved risks before integration.
