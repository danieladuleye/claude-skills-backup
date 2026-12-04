"""The measuring half of study.py: motion, sound hits, loudness and script stats.

Only numpy, scipy and Pillow. Every number here is a heuristic meant to be checked
against the contact sheets, not trusted blind.
"""
import json
import os
import re
import subprocess

import numpy as np
from scipy import ndimage, signal
from scipy.io import wavfile


def _run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, **kw)


# ---------- picture: camera moving vs something moving inside the picture ----------

MOTION_FPS = 6
GRID = 8          # 8x8 blocks over a 96x96 thumbnail
BLOCK_DIFF = 6.0  # mean grey-level change for a block to count as "changed"


def motion(ffmpeg, video, cuts):
    """Classify each 1/6 s step as still, camera (most of the frame changes) or subject (part of it does).

    A slow zoom or pan shifts nearly every block a little; a character acting changes a few blocks a lot.
    Steps touching a cut are dropped so the cut itself doesn't count as motion.
    """
    size = GRID * 12
    raw = _run([ffmpeg, "-hide_banner", "-loglevel", "error", "-i", video,
                "-vf", f"fps={MOTION_FPS},scale={size}:{size},format=gray",
                "-f", "rawvideo", "-"]).stdout
    n = len(raw) // (size * size)
    if n < 3:
        return None
    frames = np.frombuffer(raw[: n * size * size], np.uint8).reshape(n, size, size).astype(np.float32)
    diff = np.abs(np.diff(frames, axis=0))
    blocks = diff.reshape(n - 1, GRID, 12, GRID, 12).mean(axis=(2, 4))
    frac = (blocks > BLOCK_DIFF).mean(axis=(1, 2))

    times = (np.arange(n - 1) + 1) / MOTION_FPS
    near_cut = np.zeros(n - 1, bool)
    for c in cuts:
        near_cut |= np.abs(times - c) < 1.5 / MOTION_FPS

    kind = np.where(frac >= 0.6, "camera", np.where(frac >= 0.05, "subject", "still"))
    keep = ~near_cut
    total = max(int(keep.sum()), 1)
    share = {k: round(100 * int(((kind == k) & keep).sum()) / total, 1) for k in ("camera", "subject", "still")}

    # longest run of a frozen picture, the "does it ever sit still" number
    longest, run = 0, 0
    for k, ok in zip(kind, keep):
        run = run + 1 if (ok and k == "still") else 0
        longest = max(longest, run)

    return {
        "share_pct": share,
        "moving_pct": round(share["camera"] + share["subject"], 1),
        "longest_still_s": round(longest / MOTION_FPS, 1),
        "samples": [[round(float(t), 2), k, round(float(f), 2)] for t, k, f, ok in zip(times, kind, frac, keep) if ok],
    }


# ---------- sound: hits, whooshes and booms, timed against cuts and words ----------

def _hpss_percussive(x, sr):
    f, t, Z = signal.stft(x, sr, nperseg=1024, noverlap=768)
    S = np.abs(Z)
    harm = ndimage.median_filter(S, size=(1, 17))
    perc = ndimage.median_filter(S, size=(17, 1))
    mask = perc ** 2 / (perc ** 2 + harm ** 2 + 1e-10)
    return t, S * mask


def sound_hits(wav, stems_dir=None):
    """Onset times of short, sharp sounds.

    With Demucs stems (drums + other) it reads those. Without, it splits the mix into its
    percussive part (harmonic/percussive separation) and peaks that, which still picks up some
    hard consonants in the voice, so treat a hit that lands mid-word with suspicion.
    """
    if stems_dir and os.path.isdir(stems_dir):
        parts = []
        for name in ("drums", "other"):
            p = os.path.join(stems_dir, name + ".wav")
            if os.path.exists(p):
                sr, y = wavfile.read(p)
                y = y.astype(np.float32)
                parts.append(y.mean(axis=1) if y.ndim > 1 else y)
        if not parts:
            return None
        x = np.sum([p[: min(map(len, parts))] for p in parts], axis=0)
        source = "demucs drums+other"
    else:
        sr, x = wavfile.read(wav)
        x = x.astype(np.float32)
        if x.ndim > 1:
            x = x.mean(axis=1)
        source = "percussive split of the full mix"
    if len(x) < sr:
        return None
    x /= (np.abs(x).max() + 1e-9)
    t, P = _hpss_percussive(x, sr)
    flux = np.maximum(np.diff(np.log1p(P * 100), axis=1), 0).sum(axis=0)
    flux = ndimage.uniform_filter1d(flux, 3)
    med = np.median(flux)
    mad = np.median(np.abs(flux - med)) + 1e-9
    hop_s = float(t[1] - t[0])
    peaks, props = signal.find_peaks(flux, height=med + 8 * mad, distance=max(1, int(0.15 / hop_s)))
    strength = props["peak_heights"]
    order = np.argsort(strength)[::-1]
    return {
        "source": source,
        "times": [round(float(t[1:][i]), 2) for i in sorted(peaks)],
        "loudest": [round(float(t[1:][peaks[i]]), 2) for i in order[:15]],
    }


def place_hits(hits, cuts, words, tol=0.15):
    """Say what each hit lands on: a cut, the start of a word, or nothing."""
    starts = np.array([w["start"] for w in words]) if words else np.array([])
    out = {"on_cut": 0, "on_word": 0, "free": 0}
    tagged = []
    for h in hits:
        if cuts and min(abs(h - c) for c in cuts) <= tol:
            k = "cut"
        elif len(starts) and np.abs(starts - h).min() <= tol:
            k = "word"
        else:
            k = "free"
        out["on_" + k if k != "free" else "free"] += 1
        tagged.append([h, k])
    n = max(len(hits), 1)
    return {"counts": out, "pct_on_cut": round(100 * out["on_cut"] / n, 1), "tagged": tagged}


def loudness(ffmpeg, video):
    err = _run([ffmpeg, "-hide_banner", "-i", video, "-vn", "-af", "loudnorm=print_format=json",
                "-f", "null", "-"], text=True, encoding="utf-8", errors="replace").stderr
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", err, re.S)
    if not m:
        return None
    j = json.loads(m.group(0))
    return {"lufs": float(j["input_i"]), "true_peak_db": float(j["input_tp"]), "range_lu": float(j["input_lra"])}


def stems(python, ffmpeg, video, outdir):
    """Optional voice/drums/bass/other split with Demucs, only if it's installed. Slow on CPU.

    Returns the folder holding vocals.wav, drums.wav, bass.wav and other.wav, or None.
    """
    if _run([python, "-c", "import demucs"]).returncode != 0:
        return None
    full = os.path.join(outdir, "audio_44k.wav")
    _run([ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", video, "-vn", "-ac", "2", "-ar", "44100", full])
    _run([python, "-m", "demucs", "-n", "htdemucs", "-o", outdir, full])
    hit = [dp for dp, _, fs in os.walk(outdir) if "vocals.wav" in fs]
    return hit[0] if hit else None


# ---------- script ----------

PIVOTS = ["you see", "here's why", "that's why", "the reason", "turns out", "because", "but then",
          "and that's", "the truth is", "what they didn't know", "little did"]


def script_stats(words, segments):
    if not words:
        return None
    text = " ".join(s["text"].strip() for s in segments)
    span = max(words[-1]["end"] - words[0]["start"], 1e-6)
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]
    low = [(w["start"], re.sub(r"[^a-z' ]", "", w["word"].lower()).strip()) for w in words]
    joined = " ".join(w for _, w in low)

    def first_time(phrase):
        toks = phrase.split()
        for i in range(len(low) - len(toks) + 1):
            if [w for _, w in low[i:i + len(toks)]] == toks:
                return low[i][0]
        return None

    pivots = {}
    for p in PIVOTS:
        c = len(re.findall(r"\b" + re.escape(p) + r"\b", joined))
        if c:
            ft = first_time(p)
            pivots[p] = {"count": c, "first_at_s": round(ft, 1) if ft is not None else None,
                         "first_at_pct": round(100 * (ft - words[0]["start"]) / span) if ft is not None else None}
    return {
        "words": len(words),
        "speech_seconds": round(span, 1),
        "wpm": round(len(words) / span * 60),
        "sentences": len(sentences),
        "avg_sentence_words": round(len(words) / max(len(sentences), 1), 1),
        "questions": sum(s.endswith("?") for s in sentences),
        "first_sentence": sentences[0] if sentences else "",
        "last_sentence": sentences[-1] if sentences else "",
        "pivots": pivots,
        "first_word_at_s": round(words[0]["start"], 2),
    }


# ---------- one picture of the whole video ----------

def timeline_png(path, duration, cuts, motion_res, words, hits_tagged):
    from PIL import Image, ImageDraw

    W, pad, lane = 1800, 60, 46
    lanes = ["cuts", "motion", "voice", "hits"]
    H = pad + lane * len(lanes) + 40
    img = Image.new("RGB", (W, H), (250, 248, 243))
    d = ImageDraw.Draw(img)
    x = lambda t: pad + (W - pad - 20) * (t / max(duration, 1e-6))
    for i, name in enumerate(lanes):
        y0 = 20 + i * lane
        d.text((6, y0 + 14), name, fill=(60, 60, 60))
        d.line([(pad, y0 + lane - 4), (W - 20, y0 + lane - 4)], fill=(220, 215, 205))
    y = 20
    for c in cuts:
        d.line([(x(c), y + 6), (x(c), y + lane - 6)], fill=(30, 30, 30), width=2)
    y += lane
    colours = {"camera": (70, 120, 200), "subject": (225, 120, 60), "still": (200, 200, 200)}
    if motion_res:
        step = 1 / MOTION_FPS
        for t, k, _ in motion_res["samples"]:
            d.rectangle([x(t - step), y + 8, x(t) + 1, y + lane - 8], fill=colours[k])
    y += lane
    for w in words or []:
        d.rectangle([x(w["start"]), y + 12, x(w["end"]) + 1, y + lane - 12], fill=(90, 170, 110))
    y += lane
    hc = {"cut": (200, 40, 40), "word": (150, 150, 150), "free": (40, 40, 40)}
    for t, k in hits_tagged or []:
        top = y + 4 if k == "cut" else y + 16
        d.line([(x(t), top), (x(t), y + lane - 6)], fill=hc[k], width=2)
    y += lane
    step = 5 if duration <= 90 else 30 if duration <= 600 else 120
    for s in range(0, int(duration) + 1, step):
        d.line([(x(s), y), (x(s), y + 6)], fill=(80, 80, 80))
        d.text((x(s) - 8, y + 10), f"{s // 60}:{s % 60:02d}", fill=(80, 80, 80))
    d.text((W - 640, H - 16), "motion: blue camera, orange subject, grey still.  hits: red on a cut, grey on a word",
           fill=(110, 110, 110))
    img.save(path)
