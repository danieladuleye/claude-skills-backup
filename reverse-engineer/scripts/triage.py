"""First look at any file or folder: what it really is, and which route to take next.

    python triage.py PATH [--strings 300] [--out DIR]

Reads bytes only. Never runs, imports or extracts the target (zip/asar listings come from
their headers). Prints identity, hashes, entropy, format details, a string sample and the
suggested route. With --out, the full string dump goes to DIR/strings.txt for rg.
"""
import argparse
import hashlib
import json
import math
import os
import re
import struct
import sys
import zipfile

MAGIC = [
    (b"MZ", "pe"), (b"\x7fELF", "elf"),
    (b"\xcf\xfa\xed\xfe", "macho"), (b"\xce\xfa\xed\xfe", "macho"), (b"\xca\xfe\xba\xbe", "macho-fat/java-class"),
    (b"PK\x03\x04", "zip"), (b"\x00asm", "wasm"), (b"SQLite format 3\x00", "sqlite"),
    (b"\xc6\x1f\xbc\x03", "hermes-bytecode"), (b"dex\n", "dex"), (b"7z\xbc\xaf\x27\x1c", "7z"),
    (b"Rar!", "rar"), (b"\x1f\x8b", "gzip"), (b"%PDF", "pdf"), (b"\x89PNG", "png"), (b"\xff\xd8\xff", "jpeg"),
    (b"GIF8", "gif"), (b"RIFF", "riff (wav/webp/avi)"), (b"OggS", "ogg"), (b"ID3", "mp3"), (b"fLaC", "flac"),
    (b"\x1a\x45\xdf\xa3", "matroska/webm"), (b"glTF", "glb"), (b"Kaydara FBX Binary", "fbx"),
    (b"<roblox!", "roblox binary (rbxl/rbxm)"), (b"<roblox ", "roblox xml (rbxlx/rbxmx)"),
    (b"BLENDER", "blend"), (b"8BPS", "psd"), (b"\xd4\xc3\xb2\xa1", "pcap"), (b"\x0a\x0d\x0d\x0a", "pcapng"),
    (b"MSCF", "cab"), (b"\xd0\xcf\x11\xe0", "ole (msi/old office)"), (b"UnityFS", "unity assetbundle"),
    (b"GVAS", "unreal savegame"), (b"\xe9", "esp32 image?"),
]

ROUTES = {
    "pe": "Windows exe/dll. .NET? -> ilspycmd. Native -> imports + strings first, then Ghidra headless. See references/routes-software.md",
    "elf": "Linux/Android native. readelf/objdump if present, else strings + Ghidra.",
    "macho": "Apple native. Strings + exports; deep work needs a Mac or Ghidra.",
    "zip": "Look at the member list below: apk/ipa/jar/docx/xlsx/nupkg/vsix/crx are zips.",
    "wasm": "WebAssembly: wasm-objdump / wasm2wat (WABT) via npx or download.",
    "sqlite": "Copy it (plus -wal), open read-only: python -c sqlite3, '.schema' then LIMIT 20.",
    "hermes-bytecode": "React Native Hermes bundle: hermes-dec / hbc-decompiler.",
    "dex": "Android bytecode: jadx.",
    "asar": "Electron app: npx -y @electron/asar extract into a new folder, then rg -uu. main= in package.json.",
    "roblox binary (rbxl/rbxm)": "Open in Studio (our own files only) or read with Lune/rbx-dom.",
    "roblox xml (rbxlx/rbxmx)": "Plain XML: rg for ClassName and Name, scripts are in ProtectedString.",
    "pcap": "Network capture: tshark -r F -q -z conv,tcp (install Wireshark on request).",
    "pcapng": "Network capture: tshark.",
    "glb": "3D model: import into Blender (blender-* skills) and measure.",
    "fbx": "3D model: import into Blender and measure.",
    "blend": "Blender file: Blender MCP get_blendfile_summary_* tools.",
    "unity assetbundle": "Unity assets: AssetRipper / UnityPy, only for games we own.",
    "matroska/webm": "Video: reel-study (study.py accepts local files).",
    "png": "Image: scripts/look.py for palette and layout.",
    "jpeg": "Image: scripts/look.py.",
}


def entropy(b):
    if not b:
        return 0.0
    counts = [0] * 256
    for x in b:
        counts[x] += 1
    n = len(b)
    return -sum(c / n * math.log2(c / n) for c in counts if c)


def strings(data, minlen=6):
    ascii_ = re.findall(rb"[\x20-\x7e]{%d,}" % minlen, data)
    utf16 = re.findall((rb"(?:[\x20-\x7e]\x00){%d,}" % minlen), data)
    return [s.decode("ascii") for s in ascii_] + [s.decode("utf-16le") for s in utf16]


def pe_info(data):
    out = {}
    try:
        off = struct.unpack_from("<I", data, 0x3C)[0]
        if data[off:off + 4] != b"PE\x00\x00":
            return {"note": "MZ without PE header (DOS stub or not a PE)"}
        machine, nsec, ts = struct.unpack_from("<HHI", data, off + 4)
        opt = off + 24
        magic = struct.unpack_from("<H", data, opt)[0]
        out["machine"] = {0x14c: "x86", 0x8664: "x64", 0xaa64: "arm64"}.get(machine, hex(machine))
        out["timestamp"] = ts
        out["pe32+"] = magic == 0x20b
        dd = opt + (112 if magic == 0x20b else 96)
        clr_rva = struct.unpack_from("<I", data, dd + 14 * 8)[0]
        out["dotnet"] = clr_rva != 0
        sec = opt + struct.unpack_from("<H", data, off + 20)[0]
        out["sections"] = [data[sec + i * 40: sec + i * 40 + 8].rstrip(b"\x00").decode("latin1") for i in range(nsec)]
    except struct.error:
        out["note"] = "truncated PE header"
    return out


def zip_info(path):
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
    except zipfile.BadZipFile:
        return {"note": "zip magic but unreadable directory"}
    kind = "zip"
    if "AndroidManifest.xml" in names:
        kind = "apk"
    elif any(n.startswith("Payload/") and n.endswith(".app/") for n in names):
        kind = "ipa"
    elif "[Content_Types].xml" in names:
        kind = "office (docx/xlsx/pptx)"
    elif "META-INF/MANIFEST.MF" in names:
        kind = "jar"
    elif "manifest.json" in names:
        kind = "browser extension or app package"
    return {"kind": kind, "members": len(names), "first": names[:40]}


def asar_info(data):
    try:
        size = struct.unpack_from("<I", data, 12)[0]
        header = json.loads(data[16:16 + size].decode("utf-8", "replace").rstrip("\x00"))
    except Exception:
        return None
    files = []

    def walk(node, prefix=""):
        for k, v in (node.get("files") or {}).items():
            if "files" in v:
                walk(v, prefix + k + "/")
            else:
                files.append(prefix + k)
    walk(header)
    return {"files": len(files), "first": files[:40]}


def detect(data, path):
    for sig, kind in MAGIC:
        if data.startswith(sig):
            if kind == "esp32 image?" and not path.lower().endswith(".bin"):
                continue
            return kind
    if path.lower().endswith(".asar") or data[:4] == b"\x04\x00\x00\x00":
        if asar_info(data):
            return "asar"
    head = data[:2048].lstrip()
    if head.startswith((b"{", b"[")):
        return "json"
    if head[:5].lower() in (b"<!doc", b"<html"):
        return "html"
    if head.startswith(b"<?xml") or head.startswith(b"<"):
        return "xml/markup"
    if b"sourceMappingURL" in data[-4096:]:
        return "javascript bundle (has source map)"
    if all(32 <= c < 127 or c in (9, 10, 13) for c in data[:4096]):
        return "text"
    return "unknown binary"


def folder(path):
    exts, total = {}, 0
    for dp, _, fs in os.walk(path):
        for f in fs:
            total += 1
            e = os.path.splitext(f)[1].lower() or "(none)"
            exts[e] = exts.get(e, 0) + 1
    hints = []
    if any(f.endswith(".asar") for _, _, fs in os.walk(path) for f in fs):
        hints.append("Electron app: triage the app.asar inside resources/")
    if os.path.exists(os.path.join(path, "package.json")):
        hints.append("Node/JS project or extracted bundle: read package.json main, then rg -uu")
    if any(e in exts for e in (".pak", ".uasset")):
        hints.append("Unreal game")
    if "UnityPlayer.dll" in os.listdir(path) or any(d.endswith("_Data") for d in os.listdir(path)):
        hints.append("Unity game: Managed/Assembly-CSharp.dll (Mono) or GameAssembly.dll (IL2CPP)")
    print(json.dumps({"folder": path, "files": total,
                      "top_extensions": sorted(exts.items(), key=lambda kv: -kv[1])[:20], "hints": hints}, indent=1))


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--strings", type=int, default=150, help="how many strings to print")
    ap.add_argument("--out", help="folder for the full strings.txt")
    a = ap.parse_args()
    if os.path.isdir(a.path):
        return folder(a.path)
    size = os.path.getsize(a.path)
    with open(a.path, "rb") as f:
        data = f.read(min(size, 256 * 1024 * 1024))
    kind = detect(data, a.path)
    info = {
        "path": a.path, "size": size, "kind": kind,
        "sha256": hashlib.sha256(data).hexdigest(),
        "entropy": round(entropy(data[: 8 * 1024 * 1024]), 2),
    }
    if info["entropy"] > 7.5 and kind in ("pe", "elf", "unknown binary"):
        info["entropy_note"] = "near 8: packed, compressed or encrypted (UPX? check section names)"
    if kind == "pe":
        info["pe"] = pe_info(data)
    elif kind == "zip":
        info["zip"] = zip_info(a.path)
    elif kind == "asar":
        info["asar"] = asar_info(data)
    info["route"] = ROUTES.get(kind, "No set route: strings first, then decide. See SKILL.md router.")
    ss = strings(data)
    interesting = [s for s in ss if re.search(r"https?://|\.(dll|so|dylib|json|lua|luau)\b|api|key|token|version|error|roblox|unity|unreal|electron|godot", s, re.I)]
    info["strings_total"] = len(ss)
    print(json.dumps(info, indent=1))
    print("\n--- interesting strings (urls, libs, versions, engines; secrets are NOT shown on purpose, check the file) ---")
    for s in interesting[: a.strings]:
        if re.search(r"(secret|password|token|api[_-]?key)\s*[:=]", s, re.I):
            continue
        print(s[:200])
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        with open(os.path.join(a.out, "strings.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(ss))
        print(f"\nfull strings -> {os.path.join(a.out, 'strings.txt')}")


if __name__ == "__main__":
    sys.exit(main())
