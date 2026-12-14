# Connecting Claude to Roblox Studio

Uses chrrxs' Roblox Studio MCP server (github.com/chrrxs/robloxstudio-mcp, npm `@chrrxs/robloxstudio-mcp`, MIT,
based on boshyxd/robloxstudio-mcp). Claude can then read the place, run Luau in edit mode or in live server/client
playtests, read logs, take screenshots, profile and search Roblox docs.

## Setup (user approves; needs Node.js LTS)

1. Add the server to Claude Code (once per machine, user scope):

   ```
   claude mcp add robloxstudio -- npx -y @chrrxs/robloxstudio-mcp@latest --auto-install-plugin
   ```

   `--auto-install-plugin` also installs the matching Studio plugin. Codex users: same with `codex mcp add`. Other
   clients: `{"command": "npx", "args": ["-y", "@chrrxs/robloxstudio-mcp@latest", "--auto-install-plugin"]}`.
   Manual plugin install: `npx -y @chrrxs/robloxstudio-mcp@latest --install-plugin`.
2. Fully close and reopen Studio. The plugin shows **Connected** when ready. Restart the Claude session so the tools
   load.
3. A read-only "inspector" edition exists (`@chrrxs/robloxstudio-mcp-inspector`) for people who want Claude to look
   but never edit. Install only one edition.

## Working with it

- Rojo files stay the source of truth: change code in the repository, not in Studio scripts through MCP.
- Several Studio windows (several games) -> `get_connected_instances` and pass the right `instance_id`.
- Edit mode caches required modules; clone the shared folder for fresh code, or playtest.
- Live evals sometimes return "Unknown error": run work in `task.spawn`, store results in `_G`, read them back.
- Restore any camera, viewport or device-simulator change after a check.
