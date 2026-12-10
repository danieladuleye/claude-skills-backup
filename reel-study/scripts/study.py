"""Download short videos (Instagram reels, TikToks, Shorts, X videos) and prep them for study.

For each URL you get a folder with the video, timestamped contact sheets, the cut times,
a timestamped transcript and the post's caption/stats, plus one summary.md to read first.

    python study.py URL [URL ...] --out DIR [--fps 2] [--no-transcript] [--model small]

Videos only. Nothing here runs code from the downloaded files.
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze  # noqa: E402

HOME = os.path.expanduser("~")


def find_exe(name, extra_globs=()):
    hit = shutil.which(name)
    if hit:
        return hit
    for pat in (os.path.join(HOME, ".local", "bin", name + ".exe"), *extra_globs):
        found = sorted(glob.glob(pat))
        if found:
            return found[-1]
    return None


# this laptop has no ffmpeg on PATH; the Kilo Code extension ships a full build
FFMPEG = find_exe("ffmpeg", (
    os.path.join(HOME, ".vscode", "extensions", "kilocode.kilo-code-*", "bin", "ffmpeg.exe"),
))
YTDLP = find_exe("yt-dlp")
# Prefer the module version (pip-updated) over the standalone binary
import importlib.util as _ilu
if _ilu.find_spec("yt_dlp"):
    _YTDLP_CMD = [sys.executable, "-m", "yt_dlp"]
else:
    _YTDLP_CMD = [YTDLP]
FONT = "C\\:/Windows/Fonts/arialbd.ttf" if os.name == "nt" else "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def probe_duration(path):
    err = run([FFMPEG, "-hide_banner", "-i", path]).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0.0


def cut_times(path, threshold):
    err = run([FFMPEG, "-hide_banner", "-i", path, "-vf", f"select='gt(scene,{threshold})',showinfo",
               "-f", "null", "-"]).stderr
    cuts = []
    # fast animations fire dozens of "cuts" a few frames apart; keep only the first of each burst
    for t in (float(x) for x in re.findall(r"pts_time:([\d.]+)", err)):
        if not cuts or t - cuts[-1] > 0.4:
            cuts.append(t)
    return [round(t, 1) for t in cuts]


def contact_sheets(path, outdir, fps, portrait):
    # portrait reels tile 6 across, landscape 3 across, so text stays readable
    cols, rows, width = (6, 2, 270) if portrait else (3, 3, 640)
    stamp = (f"drawtext=fontfile='{FONT}':text='%{{pts\\:hms}}':x=4:y=4:fontsize=16:"
             "fontcolor=yellow:box=1:boxcolor=black@0.7")
    vf = f"fps={fps},scale={width}:-2,{stamp},tile={cols}x{rows}"
    run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", path, "-vf", vf, "-q:v", "3",
         os.path.join(outdir, "sheet_%02d.jpg")])
    return sorted(glob.glob(os.path.join(outdir, "sheet_*.jpg")))


def transcribe(wav, out_txt, model_name):
    """Writes transcript.txt and words.json (every word with its start and end)."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return "faster-whisper not installed, skipped"
    # CPU on purpose: the GPU path needs cublas64_12.dll, which isn't on this laptop
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segs, info = model.transcribe(wav, vad_filter=True, beam_size=1, word_timestamps=True)
    segments, words = [], []
    with open(out_txt, "w", encoding="utf-8") as f:
        for s in segs:
            m, sec = divmod(s.start, 60)
            f.write(f"[{int(m):02d}:{sec:04.1f}] {s.text.strip()}\n")
            segments.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text})
            for w in s.words or []:
                words.append({"start": round(w.start, 2), "end": round(w.end, 2), "word": w.word.strip()})
    with open(os.path.join(os.path.dirname(out_txt), "words.json"), "w", encoding="utf-8") as f:
        json.dump({"segments": segments, "words": words}, f, ensure_ascii=False)
    return f"language {info.language} ({info.language_probability:.0%})"


_COOKIES_ARGS = []

def fetch(url, root):
    """Download a link, or copy a local file (so our own rebuilds can be measured the same way)."""
    if os.path.isfile(url):
        vid = re.sub(r"[^\w.-]+", "_", os.path.splitext(os.path.basename(url))[0])
        d = os.path.join(root, vid)
        os.makedirs(d, exist_ok=True)
        video = os.path.join(d, os.path.basename(url))
        if os.path.abspath(url) != os.path.abspath(video):
            shutil.copy2(url, video)
        return vid, d, video, None
    tmp = os.path.join(root, "_dl")
    os.makedirs(tmp, exist_ok=True)
    r = run([*_YTDLP_CMD, "-q", "--no-warnings", "--no-playlist", "--ffmpeg-location", os.path.dirname(FFMPEG),
             "--js-runtimes", "node", "--remote-components", "ejs:github",
             "--socket-timeout", "30", "--retries", "3", "--fragment-retries", "3",
             "--extractor-args", "youtube:player_client=web",
             "-o", os.path.join(tmp, "%(id)s.%(ext)s"), "--write-info-json", "--print", "after_move:filepath"] + _COOKIES_ARGS + [url],
            timeout=300)
    paths = [p for p in r.stdout.strip().splitlines() if p.strip()]
    if r.returncode != 0 or not paths:
        return None, None, None, (r.stderr.strip() or "no file")[-400:]
    video = paths[-1]
    vid = os.path.splitext(os.path.basename(video))[0]
    d = os.path.join(root, vid)
    os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(tmp, vid + ".*")):
        shutil.move(f, os.path.join(d, os.path.basename(f)))
    return vid, d, os.path.join(d, os.path.basename(video)), None


def video_size(path):
    err = run([FFMPEG, "-hide_banner", "-i", path]).stderr
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5})", err)
    return (int(m[1]), int(m[2])) if m else (0, 0)


def measure(video, wav, d, dur, cuts, gaps, args):
    """Run every measurement, write metrics.json and timeline.png, return (metrics, summary lines)."""
    words, segments = [], []
    wj = os.path.join(d, "words.json")
    if os.path.exists(wj):
        with open(wj, encoding="utf-8") as f:
            j = json.load(f)
        words, segments = j["words"], j["segments"]

    mo = analyze.motion(FFMPEG, video, cuts) if not args.no_measure else None
    has_audio = os.path.exists(wav) and os.path.getsize(wav) > 1000
    stem_dir = analyze.stems(sys.executable, FFMPEG, video, os.path.join(d, "stems")) if (args.stems and has_audio) else None
    hits = analyze.sound_hits(wav, stem_dir) if (has_audio and not args.no_measure) else None
    placed = analyze.place_hits(hits["times"], cuts, words) if hits else None
    loud = analyze.loudness(FFMPEG, video) if has_audio else None
    script = analyze.script_stats(words, segments)

    metrics = {
        "length_s": round(dur, 1),
        "cuts": len(cuts),
        "avg_shot_s": round(dur / (len(cuts) + 1), 2),
        "median_shot_s": round(sorted(gaps)[len(gaps) // 2], 1) if gaps else None,
        "motion": {k: v for k, v in (mo or {}).items() if k != "samples"} or None,
        "hits": None if not hits else {
            "source": hits["source"], "count": len(hits["times"]),
            "per_10s": round(10 * len(hits["times"]) / max(dur, 1), 1),
            "pct_on_cut": placed["pct_on_cut"], "landing": placed["counts"],
            "loudest_at": hits["loudest"],
        },
        "loudness": loud,
        "stems_dir": stem_dir,
        "script": script,
    }
    with open(os.path.join(d, "metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=1, ensure_ascii=False)
    if not args.no_measure:
        analyze.timeline_png(os.path.join(d, "timeline.png"), dur, cuts, mo, words,
                             placed["tagged"] if placed else None)

    out = [f"- shots: avg {metrics['avg_shot_s']}s, median {metrics['median_shot_s']}s"]
    if mo:
        s = mo["share_pct"]
        out.append(f"- picture moving {mo['moving_pct']}% of the time (camera {s['camera']}%, "
                   f"subject only {s['subject']}%, still {s['still']}%); longest still stretch {mo['longest_still_s']}s")
    if hits:
        m = metrics["hits"]
        out.append(f"- sound hits ({m['source']}): {m['count']} ({m['per_10s']} per 10s), "
                   f"{m['pct_on_cut']}% on a cut, landing {m['landing']}")
        out.append(f"- loudest hits at (s): {m['loudest_at']}")
    if loud:
        out.append(f"- loudness: {loud['lufs']} LUFS, true peak {loud['true_peak_db']} dB, range {loud['range_lu']} LU")
    if script:
        out.append(f"- script: {script['words']} words over {script['speech_seconds']}s = {script['wpm']} wpm; "
                   f"{script['sentences']} sentences (avg {script['avg_sentence_words']} words), {script['questions']} questions; "
                   f"first word at {script['first_word_at_s']}s")
        out.append(f"- first sentence: {script['first_sentence']}")
        out.append(f"- last sentence: {script['last_sentence']}")
        if script["pivots"]:
            out.append("- pivots: " + "; ".join(f"'{p}' x{v['count']} (first at {v['first_at_pct']}%)"
                                               for p, v in script["pivots"].items()))
    return metrics, out


def study(url, root, args):
    vid, d, video, err = fetch(url, root)
    if err:
        return {"url": url, "error": err}

    info = {}
    ij = os.path.join(d, vid + ".info.json")
    if os.path.exists(ij):
        with open(ij, encoding="utf-8") as f:
            info = json.load(f)

    dur = probe_duration(video)
    w, h = info.get("width") or 0, info.get("height") or 0
    if not (w and h):
        w, h = video_size(video)
    portrait = h >= w if (w and h) else True
    sheets = contact_sheets(video, d, args.fps, portrait)
    cuts = cut_times(video, args.scene)

    wav = os.path.join(d, vid + ".wav")
    run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav])
    tnote, transcript = "skipped", ""
    if not args.no_transcript and os.path.exists(wav) and os.path.getsize(wav) > 1000:
        txt = os.path.join(d, "transcript.txt")
        tnote = transcribe(wav, txt, args.model)
        if os.path.exists(txt):
            with open(txt, encoding="utf-8") as f:
                transcript = f.read()

    gaps = [round(b - a, 1) for a, b in zip([0.0] + cuts, cuts + [dur])]
    metrics, measured = measure(video, wav, d, dur, cuts, gaps, args)
    lines = [
        f"# {vid}",
        f"- url: {url}",
        f"- creator: @{info.get('channel') or info.get('uploader_id')} ({info.get('uploader')})",
        f"- posted: {info.get('upload_date')}  likes: {info.get('like_count')}  comments: {info.get('comment_count')}  views: {info.get('view_count')}",
        f"- length: {dur:.1f}s  size: {w}x{h}  cuts: {len(cuts)}  avg shot: {(dur / (len(cuts) + 1)):.1f}s",
        f"- cut times (s): {' '.join(map(str, cuts))}",
        f"- longest shots (s): {sorted(gaps, reverse=True)[:5]}",
        f"- contact sheets ({args.fps} fps, timestamped): {len(sheets)} -> {', '.join(os.path.basename(s) for s in sheets)}",
        f"- transcript: {tnote}",
        "",
        "## Measured (heuristics, check against the sheets; numbers also in metrics.json, picture in timeline.png)",
        *measured,
        "",
        "## Caption",
        (info.get("description") or "(none)").strip(),
        "",
        "## Transcript",
        transcript.strip() or "(none)",
    ]
    with open(os.path.join(d, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return {"url": url, "id": vid, "dir": d, "seconds": round(dur, 1), "cuts": len(cuts), "sheets": len(sheets)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=float, default=2, help="contact sheet frames per second (use 1/15 for long videos)")
    ap.add_argument("--scene", type=float, default=0.25, help="cut detection threshold, lower = more cuts")
    ap.add_argument("--model", default="small", help="whisper model; 'small' handles any language")
    ap.add_argument("--no-transcript", action="store_true")
    ap.add_argument("--no-measure", action="store_true", help="skip the motion and sound-hit passes")
    ap.add_argument("--stems", action="store_true", help="split voice/music/effects with Demucs if it's installed (slow)")
    ap.add_argument("--cookies-from-browser", help="pass to yt-dlp (e.g. 'chrome')")
    ap.add_argument("--cookies", help="path to Netscape cookie file for yt-dlp")
    args = ap.parse_args()

    global _COOKIES_ARGS
    if args.cookies_from_browser:
        _COOKIES_ARGS = ["--cookies-from-browser", args.cookies_from_browser]
    elif args.cookies:
        _COOKIES_ARGS = ["--cookies", args.cookies]

    missing = [n for n, p in (("ffmpeg", FFMPEG), ("yt-dlp", YTDLP)) if not p]
    if missing:
        sys.exit(f"missing: {', '.join(missing)} (yt-dlp: python -m pipx install yt-dlp)")
    os.makedirs(args.out, exist_ok=True)
    results = [study(u, args.out, args) for u in args.urls]
    shutil.rmtree(os.path.join(args.out, "_dl"), ignore_errors=True)
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
