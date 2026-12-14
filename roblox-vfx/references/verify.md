# Verifying effects

Static checks prove the code compiles; only Studio proves the effect looks right. Do both, and say which you did.

## Static checks

Use the project's own entry point first (a `verify` script, the README or `AGENTS.md`). Typical Rojo projects run
StyLua (`--check`), Selene, `rojo sourcemap` + `luau-lsp analyze`, and `rojo build` to a temp file. Find the tools on
PATH, through Rokit/Aftman/Foreman, or in the VS Code extension folders; do not install anything without asking.

## Looking at it in Studio

With the Roblox Studio MCP server connected (load its tools if they are deferred). If several Studio windows are
connected, pick the right one (`get_connected_instances`, `get_place_info`).

**If the game has a debug stage or showcase for effects,** use it.

**Otherwise, a temporary probe in edit mode** through `execute_luau`:

1. Clone the shared code folder into `ServerStorage` so the code is fresh; edit mode caches modules required by
   absolute path.
2. Require the effects module from the clone and fire the effect at a known spot. Keep handles in `_G`.
3. Slow it down (a kit speed of 0.03-0.25, or `ParticleEmitter.TimeScale`). Avoid freezing at 0; frozen particles
   sometimes vanish.
4. Frame it (`selection` view or `workspace.CurrentCamera.CFrame`), then `capture_screenshot` from the player's real
   camera height and distance.
5. Shoot a few moments (wind-up, contact, follow-through) and compare with the reference.
6. Clean up: destroy the probe's folder and the clone, clear `_G`. Leave nothing in the place.

**In a playtest**, a direct eval sometimes returns "Unknown error": start work with `task.spawn`, store results in
`_G`, read them back in a second eval. Stop the playtest when done.

Restore any temporary camera, viewport or device-simulator change after the check.

## Tests

Test the pure parts: helpers that compute where something lands or travels against the server's shared geometry, pool
caps, and cue timing (late drops, cancel).

## Budget

Check the kit's caps after adding layers. For a dense game, profile the client with the worst case on screen; if you
could not, say so.
