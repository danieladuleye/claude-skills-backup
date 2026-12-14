# Packages

Versions below are what the reference games pinned; check wally.run for the current version of each before adding,
and pin exactly (`@=x.y.z`) for pre-1.0 UI libraries whose minor versions break APIs. Alias names are PascalCase.

## Always

| Need | Package | Wally line |
| --- | --- | --- |
| Lifecycle loader (Init/Start, priorities) | ModuleLoader | `ModuleLoader = "crusherfire/module-loader@3.0.4"` |
| Internal events | Signal | `Signal = "sleitnick/signal@2.0.3"` |
| Cleanup and lifetimes | Scythe | `Scythe = "synttx/scythe@1.2.2"` |
| Async workflows | Promise | `Promise = "evaera/promise@4.0.0"` |
| Immutable table helpers | Sift | `Sift = "csqrl/sift@0.0.11"` |
| Client/server RPC | Networker | `Networker = "leifstout/networker@0.3.1"` |

## When the game needs it

| Need | Package | Wally line | Section |
| --- | --- | --- | --- |
| Saved player data | DataServiceTyped | `Dataservicetyped = "leifstout/dataservicetyped@1.0.5"` | `[server-dependencies]` |
| Game UI | Fusion | `Fusion = "elttob/fusion@=0.3.0"` | shared |
| Shared reactive UI state | Charm | `Charm = "littensy/charm@=0.11.0"` | shared |
| In-game admin/debug console | Conch + ConchUI | `Conch = "alicesaidhi/conch@=0.4.0"`, `ConchUI = "alicesaidhi/conch-ui@=0.4.0"` | shared |
| Rich/custom-font text | TextPlus | `TextPlus = "levnth/textplus@1.28.1"` | shared |

DataServiceTyped needs the Luau new type solver (already on in the template settings and verify script). Fusion owns
rendering and local animation; Charm owns state shared between screens; never keep two writable copies of one state.
ConchUI brings Vide as a dependency: keep it inside the console, do not build game UI with it.

## Do not add alongside these

Overlapping frameworks split the codebase: Knit (replaced by ModuleLoader services), React/Roact (Fusion), ByteNet,
Blink, Zap or raw RemoteEvents for gameplay (Networker), ProfileService/ProfileStore directly (DataServiceTyped),
Maid/Janitor/Trove (Scythe), ZonePlus. Adding one needs the user's explicit approval and a reason.

## Before using a package API

Read the installed source under `Packages/_Index/<scope>_<name>@<version>/` or its pinned docs. Do not write calls
from memory.
