# {{GAME_NAME}}

{{PITCH}}

## Setup

```
rokit install
wally install
rojo sourcemap -o sourcemap.json
wally-package-types -s sourcemap.json Packages/
rojo serve
```

Open the game's place in Roblox Studio, click the Rojo plugin, connect to port **{{ROJO_PORT}}** and accept the
changes, then Play.

## Layout

| Path | Roblox location | Purpose |
| --- | --- | --- |
| `Src/Server/Server.server.luau` | `ServerScriptService.Server` | Single server entry; validates configs, starts `*ServiceServer` |
| `Src/Server/Services` | `ServerScriptService.Services` | Server services |
| `Src/Client/init.client.luau` | `StarterPlayerScripts.Client` | Single client entry; starts `*ServiceClient` |
| `Src/Shared/Services` | `ReplicatedStorage.Shared.Services` | Client and utils service modules |
| `Src/Shared/Modules/Configs` | `ReplicatedStorage.Shared.Modules.Configs` | Typed tuning data and its validation |
| `Packages`, `ServerPackages` | `ReplicatedStorage.Packages`, `ServerScriptService.ServerPackages` | Wally packages (generated) |

Service load order: a `LoaderPriority` attribute in `<Module>.meta.json`, higher loads first.

## Verification

```
powershell -NoProfile -ExecutionPolicy Bypass -File Scripts/verify.ps1
```

Rules for agents and contributors: `AGENTS.md`. Knowledge base: `Docs/Home.md`.
