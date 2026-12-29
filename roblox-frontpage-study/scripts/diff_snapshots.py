#!/usr/bin/env python3
"""Compare two sweep_frontpage.py snapshot.json files to surface real movers, new entrants, and 5-day collapses.

Usage:
  py -3 scripts/diff_snapshots.py ./day1/snapshot.json ./day2/snapshot.json --out ./diff_report.md
"""
import argparse
import json
import pathlib


def best_rank(charts, prefix):
    ranks = [rk for sid, rk in charts if sid == prefix or sid.startswith(prefix + ":")]
    return min(ranks) if ranks else None


def main():
    ap = argparse.ArgumentParser(description="Diff two Roblox front-page snapshots to find climbers, new entrants, and collapses.")
    ap.add_argument("prev", help="Earlier snapshot.json")
    ap.add_argument("curr", help="Newer snapshot.json")
    ap.add_argument("--out", required=True, help="Output markdown report path")
    args = ap.parse_args()

    prev = json.loads(pathlib.Path(args.prev).read_text(encoding="utf-8"))
    curr = json.loads(pathlib.Path(args.curr).read_text(encoding="utf-8"))

    p_games = prev.get("games", {})
    c_games = curr.get("games", {})

    new_entrants = []
    surges = []
    collapses = []
    earning_climbers = []

    for uid, cg in c_games.items():
        if uid not in p_games:
            new_entrants.append(cg)
            continue
        pg = p_games[uid]
        p_ccu = int(pg.get("playing") or 0)
        c_ccu = int(cg.get("playing") or 0)
        delta = c_ccu - p_ccu
        pct = (delta / p_ccu * 100.0) if p_ccu >= 100 else 0.0
        if p_ccu >= 200 and delta > 0:
            surges.append((pct, delta, p_ccu, c_ccu, cg))
        if p_ccu >= 500 and pct <= -30.0:
            collapses.append((pct, delta, p_ccu, c_ccu, cg))

        pr = best_rank(pg.get("charts", []), "top-earning")
        cr = best_rank(cg.get("charts", []), "top-earning")
        if cr is not None and (pr is None or cr < pr):
            move = (pr - cr) if pr is not None else 100
            earning_climbers.append((move, pr, cr, cg))

    new_entrants.sort(key=lambda g: g.get("playing", 0), reverse=True)
    surges.sort(key=lambda x: (x[0], x[1]), reverse=True)
    collapses.sort(key=lambda x: x[0])
    earning_climbers.sort(key=lambda x: x[0], reverse=True)

    lines = [
        "# Front-Page Velocity & Collapse Diff",
        f"- **Previous:** `{prev.get('capturedAtUtc')}` ({prev.get('uniqueGames', 0)} games)",
        f"- **Current:** `{curr.get('capturedAtUtc')}` ({curr.get('uniqueGames', 0)} games)",
        "",
        f"## 1. Brand-New Chart Entrants ({len(new_entrants)} total, Top 25 by CCU)",
        "| Game | PlaceId | Age (d) | CCU | Like % | Charts |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for g in new_entrants[:25]:
        chs = ", ".join(f"{sid}#{rk}" for sid, rk in g.get("charts", [])[:3])
        age = f"{g['ageDays']:.0f}" if g.get("ageDays") is not None else "?"
        lines.append(f"| {g['name'].replace('|', '/')} | `{g['rootPlaceId']}` | {age} | {g['playing']:,} | {g['likePct']:.1f}% | {chs} |")

    lines += [
        "",
        "## 2. Biggest % CCU Surges ('Game of the Day' Movers)",
        "| Game | Prev CCU | Now CCU | Delta | % Change | Age (d) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for pct, delta, p_ccu, c_ccu, g in surges[:20]:
        age = f"{g['ageDays']:.0f}" if g.get("ageDays") is not None else "?"
        lines.append(f"| {g['name'].replace('|', '/')} | {p_ccu:,} | {c_ccu:,} | +{delta:,} | +{pct:.1f}% | {age} |")

    lines += [
        "",
        "## 3. Biggest Collapses (Drop >= 30% — Spotting 5-Day Meme Burnouts)",
        "| Game | Prev CCU | Now CCU | Delta | % Change | Age (d) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for pct, delta, p_ccu, c_ccu, g in collapses[:20]:
        age = f"{g['ageDays']:.0f}" if g.get("ageDays") is not None else "?"
        lines.append(f"| {g['name'].replace('|', '/')} | {p_ccu:,} | {c_ccu:,} | {delta:,} | {pct:.1f}% | {age} |")

    lines += [
        "",
        "## 4. Top-Earning Climbers & New Grossing Entrants",
        "| Game | Prev Earn Rank | New Earn Rank | CCU | Age (d) |",
        "|---|---:|---:|---:|---:|",
    ]
    for move, pr, cr, g in earning_climbers[:20]:
        age = f"{g['ageDays']:.0f}" if g.get("ageDays") is not None else "?"
        pr_s = f"#{pr}" if pr is not None else "NEW"
        lines.append(f"| {g['name'].replace('|', '/')} | {pr_s} | #{cr} | {g['playing']:,} | {age} |")

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"DIFF_OK newEntrants={len(new_entrants)} surges={len(surges)} collapses={len(collapses)} earnClimbers={len(earning_climbers)} out={out_path}")


if __name__ == "__main__":
    main()
