# Architecture

The template is a **single script architecture (SSA)**: one server Script and one client LocalScript, each of which
only starts services. All logic lives in ModuleScript services with an explicit `Init` -> `Start` lifecycle.

## Folder layout

```text
<Game>/
  AGENTS.md            rules for Claude/Codex and humans
  README.md            setup, run, layout
  default.project.json Rojo mapping
  rokit.toml wally.toml selene.toml .gitignore
  .vscode/             recommended extensions and settings
  Src/
    Server/
      Server.server.luau          -> ServerScriptService.Server
      Services/<Name>Service/<Name>ServiceServer.luau
    Client/
      init.client.luau            -> StarterPlayerScripts.Client
    Shared/                       -> ReplicatedStorage.Shared
      Services/<Name>Service/<Name>ServiceClient.luau, <Name>ServiceUtils.luau
      Modules/Configs/            typed config + ValidateConfigs
      Modules/                    reusable modules not owned by one service
      Classes/                    OOP classes
    UI/                           -> ReplicatedStorage.UI (Fusion screens), when the game has UI
  Assets/              .rbxm/.rbxmx models mapped under ReplicatedStorage.Assets
  Docs/                Obsidian knowledge base
  Scripts/             verify.ps1, check-authored-api.ps1, build scripts
  Packages/ ServerPackages/       Wally output (git-ignored)
```

Server services live under `ServerScriptService` (never replicated). Client and utils modules live in
`ReplicatedStorage.Shared.Services.<Name>Service`; utils must be safe on both sides. Use `StarterPlayerScripts` or
`ReplicatedFirst` for a client service only when its lifecycle needs it.

## Service naming

`<Name>Service<Purpose>` in PascalCase, purpose `Server`, `Client` or `Utils`: `HealthServiceServer`,
`HealthServiceClient`, `HealthServiceUtils`, inside folder `HealthService`. Not `HealthController`, `ClientHealth`,
`HealthUtil`. Most services have all three; omit a side only when it has no job there; never create empty modules.

## Entry points and load order

`templates/Src/Server/Server.server.luau` and `templates/Src/Client/init.client.luau` use crusherfire's ModuleLoader:

- validate configs first (server), then `ModuleLoader.ChangeSettings({ FOLDER_SEARCH_DEPTH = 2, VERBOSE_LOADING = true })`
  (client adds `WAIT_FOR_SERVER = true`);
- `ModuleLoader.StartCustom(filter, container)` with a filter that accepts only names ending in `ServiceServer` (or
  `ServiceClient`), so utils and tests are skipped;
- ModuleLoader requires every module, calls every `Init`, then every `Start`;
- order comes from a `LoaderPriority` attribute in `<Module>.meta.json`: `{"attributes":{"LoaderPriority":90}}`.
  **Higher loads first** (default 0). Foundations (data, admin, characters) high; features lower.

Module rules: no work at require time; `Init` wires dependencies and creates state; `Start` begins runtime behaviour.
Prefer dot syntax with an explicit typed `self` when strict typing needs it.

## Lifetime

Every long-lived module owns a Scythe scope: `janitor = Scythe.scope()` in `Init`, `Scythe.add(janitor, thing)` right
after creating a connection, instance, thread or cleanup function, `Scythe.destroy(janitor)` in an idempotent
`Destroy`. Use the lifetime library the project chose; do not mix two.

## Networking (Networker)

One network per service, tagged from utils (`ExampleServiceUtils.NETWORK_TAG = "<Game>Example"`):

- server: `local network: Networker.Server`, then in `Init` `network = Networker.server.new(tag)`, then `network:addClientAccess(ExampleServiceServer, { ExampleServiceServer.ExampleHello })`
  whitelists exactly which methods clients may call. Handlers receive `(_self, player, ...)`. Send with
  `network:fire(player, "Method", ...)` or `network:fireAll("Method", ...)`.
- client: `local network: Networker.Client`; `network = Networker.client.new(tag, ExampleServiceClient)`; server calls land on
  `ExampleServiceClient.Method(_self, ...)`; call the server with `network:fire("ExampleHello", ...)`.
- Every client-callable method validates type, bounds, ownership, phase, rate and duplicates on the server
  (AGENTS.md section 7). Shared parsing/validation helpers go in utils so the client can grey out invalid input.

## Configs

Gameplay numbers live in typed config modules under `Shared/Modules/Configs` and are validated at server start
(`ValidateConfigs.Validate()` reads the config modules directly), failing with actionable errors (duplicate ids, impossible ranges, missing references).

## Tests

Pure logic gets spec modules next to it (`Tests/` folders, skipped by the loader filter). They run in Studio
(`require(path.To.Spec)()`), through the Studio MCP in a playtest, or in edit mode.

## Migrating a Studio game

Do not convert everything at once. Export the place, set up the project, map existing assets as `.rbxm` under
`Assets/` (or leave them in the place with `$ignoreUnknownInstances`), and move scripts into services one system at a
time, playtesting after each.
