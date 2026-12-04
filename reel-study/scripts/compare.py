"""Score a rebuild against the original: the two study folders' metrics side by side.

    python compare.py <original study dir> <rebuild study dir> [more rebuilds ...]

Run study.py on both first (a local file path works for the rebuild).
Anything more than 15% off the original gets a "<<" mark.
"""
import json
import os
import sys

ROWS = [
    ("length (s)", ("length_s",)),
    ("cuts", ("cuts",)),
    ("avg shot (s)", ("avg_shot_s",)),
    ("median shot (s)", ("median_shot_s",)),
    ("picture moving %", ("motion", "moving_pct")),
    ("camera move %", ("motion", "share_pct", "camera")),
    ("subject only %", ("motion", "share_pct", "subject")),
    ("longest still (s)", ("motion", "longest_still_s")),
    ("sound hits", ("hits", "count")),
    ("hits per 10 s", ("hits", "per_10s")),
    ("hits on a cut %", ("hits", "pct_on_cut")),
    ("loudness (LUFS)", ("loudness", "lufs")),
    ("true peak (dB)", ("loudness", "true_peak_db")),
    ("words", ("script", "words")),
    ("words a minute", ("script", "wpm")),
    ("sentences", ("script", "sentences")),
    ("words per sentence", ("script", "avg_sentence_words")),
    ("questions", ("script", "questions")),
    ("first word at (s)", ("script", "first_word_at_s")),
]


def get(m, path):
    for k in path:
        if not isinstance(m, dict) or m.get(k) is None:
            return None
        m = m[k]
    return m


def load(d):
    with open(os.path.join(d, "metrics.json"), encoding="utf-8") as f:
        return json.load(f)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    dirs = sys.argv[1:]
    ms = [load(d) for d in dirs]
    names = ["original"] + [f"rebuild {i}" if len(dirs) > 2 else "rebuild" for i in range(1, len(dirs))]
    print(f"| measure | {' | '.join(names)} |")
    print("|---|" + "---|" * len(names))
    off = 0
    for label, path in ROWS:
        vals = [get(m, path) for m in ms]
        if all(v is None for v in vals):
            continue
        cells = []
        for i, v in enumerate(vals):
            cell = "-" if v is None else str(v)
            o = vals[0]
            if i and v is not None and isinstance(o, (int, float)) and o:
                # loudness is in dB, so compare by difference not ratio
                bad = abs(v - o) > 2 if "dB" in label or "LUFS" in label else abs(v - o) / abs(o) > 0.15
                if bad:
                    cell += " <<"
                    off += 1
            cells.append(cell)
        print(f"| {label} | {' | '.join(cells)} |")
    for i, m in enumerate(ms):
        s = m.get("script") or {}
        if s.get("first_sentence"):
            print(f"\n{names[i]} first sentence: {s['first_sentence']}")
        if s.get("pivots"):
            print(f"{names[i]} pivots: " + ", ".join(f"{p} x{v['count']}@{v['first_at_pct']}%" for p, v in s["pivots"].items()))
    print(f"\n{off} measure(s) more than 15% (or 2 dB) off the original.")


if __name__ == "__main__":
    main()
