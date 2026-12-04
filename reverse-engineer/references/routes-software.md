# Routes: software, files and the web (Windows-first)

On this laptop: `rg`, `node/npx`, `python`, `dotnet`, `java`, `git`, `curl`, ffmpeg (Kilo Code's copy), Blender 4.5.

Missing: `strings`, `objdump`, 7-Zip, Ghidra, jadx. Install only on Daniel's OK. Until then, `triage.py` covers strings and headers.

## Rules (from leanrea, which benchmarked them)

- Work on a copy. Each extraction goes in a new folder under `<scratch>/re/<name>/`. Reuse an extraction that already exists.
- Route by magic bytes (`triage.py`), then run the cheapest inventory, and only then decompile.
- `rg -uu` in extracted trees. Never `cat` a minified or huge file; slice it: `rg -o ".{0,200}NEEDLE.{0,200}" F | head`.
- Dump a disassembly or decompile once to a file, then grep that file.
- Batch probes into one call with `echo --- name` markers, and cap outputs.
- Static reading is not observed execution. Label claims seen, inferred or unknown.
- Never print a secret you find. Note "credential-like string at F:offset" and move on.

## Router

| Target | Fastest path |
|---|---|
| **Electron app** (`resources/app.asar`) | `npx -y @electron/asar extract app.asar X`. `package.json` `main` is the entry. Surface: `rg -uu -o ".{0,120}(ipcMain\.(handle\|on)\|ipcRenderer\.(invoke\|send)\|contextBridge\.exposeInMainWorld\|preload:).{0,160}" X --glob "!node_modules"`. Native addons are in `app.asar.unpacked`. |
| **Web bundle / minified JS** | Look for `sourceMappingURL`. If the map has `sourcesContent`, the original sources are inside. Else `npx -y prettier --parser babel F > F.pretty.js` and read line ranges. |
| **Website, live** | Built-in browser: `read_page`, then `read_network_requests` for the API calls; `get_page_text` for copy. `curl -sL URL` for the HTML and script srcs. |
| **.NET** (`triage` says `dotnet: true`) | `dotnet tool install -g ilspycmd` (ask first), then `ilspycmd -p -o X file.dll` and `rg`. Unity Mono games: `Assembly-CSharp.dll`. |
| **Native PE (exe/dll)** | `triage.py` gives sections and the strings sample. Imports and strings usually answer "what does it do". Deep work: Ghidra headless `analyzeHeadless <proj> p -import F -postScript DecompileAll.java -deleteProject` (needs the Ghidra install; ask). Entropy above 7.5 with odd section names means it's packed. |
| **Go binary** | `go version -m F` if Go is installed; else `rg -a -m1 -A50 "Go buildinf"` over the binary. |
| **Rust binary** | `rg -a -o "[a-z0-9_-]+-[0-9]+\.[0-9]+\.[0-9]+/src" F \| sort -u` lists the crates. |
| **Android APK** | It's a zip (`triage` lists it). `jadx -d X a.apk` (ask to install). `libflutter.so` means Flutter; `libhermes.so` / `index.android.bundle` means React Native (Hermes). |
| **Java jar** | It's a zip. Decompile with CFR or jadx (ask). |
| **WASM** | `npx -y wabt` gives wasm-objdump and wasm2wat. |
| **SQLite / app data** | Copy the db (and its `-wal`), then `python -c "import sqlite3;c=sqlite3.connect('file:X?mode=ro',uri=True);print(c.execute('select sql from sqlite_master').fetchall())"`. |
| **JSON / XML / config / save files** | Read the structure: keys, types, ranges. Diff two saves made a single action apart to find a field. |
| **Unknown binary format** | Hex dump the head (`python -c "print(open(F,'rb').read(256).hex(' '))"`). Then the magic, header fields, lengths and offsets. Change one thing in the app, save again, and diff. |
| **Network traffic (our own app)** | Browser DevTools network, or Wireshark/tshark on Daniel's OK. HAR files: `python -c` with json, method and url. |
| **Firmware / archives** | binwalk or unblob on Linux/WSL (ask). Route each piece that comes out through this table. |

## Rebuilding a feature

Write the smallest reimplementation, then feed the same inputs to the original and to ours and compare the outputs (parity.md). Record what was observed apart from what we chose to do differently (`DESIGN.md` in our project).
