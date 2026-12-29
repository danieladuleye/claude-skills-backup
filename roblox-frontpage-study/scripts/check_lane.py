#!/usr/bin/env python3
"""White-Space Lane & Copy-Graveyard Validator (Zero Login).

Searches Roblox Omni-Search across 4-6 title phrasings for a candidate game lane,
enriches every discovered universe with live CCU, visits, created date, and like %
(using 100-ID batching, automatic 429 backoff, and Roblox's HTTP Date header),
and separates Active Kings, Healthy Mid-Tier Survivors, Burned-Out Graveyards,
and Unseen Noise.

Usage:
  py -3 scripts/check_lane.py "boxing" "wrestling" "mma" "ragdoll fight" --out ./lane_combat.md
"""
import argparse
import datetime as dt
import email.utils
import json
import pathlib
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) RobloxLaneValidator/1.1"


def get_json_with_date(url: str, timeout: int = 20, retries: int = 4):
    delay = 1.2
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                hdr_date = resp.headers.get("Date")
                srv_now = None
                if hdr_date:
                    try:
                        srv_now = email.utils.parsedate_to_datetime(hdr_date).astimezone(dt.timezone.utc)
                    except Exception:
                        srv_now = None
                return json.loads(resp.read().decode("utf-8")), srv_now
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < retries - 1:
                time.sleep(delay)
                delay *= 2.0
                continue
            raise
        except Exception:
            if attempt < retries - 1:
                time.sleep(0.8)
                continue
            raise
    return {}, None


def parse_days_ago(iso_str: str | None, now: dt.datetime) -> float | None:
    if not iso_str:
        return None
    try:
        cleaned = re.sub(r"(\.\d{6})\d+", r"\1", iso_str.replace("Z", "+00:00"))
        parsed = dt.datetime.fromisoformat(cleaned)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return max(0.0, (now - parsed).total_seconds() / 86400.0)
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser(description="Validate Roblox lane demand, mid-tier survival, and burnout graveyards.")
    ap.add_argument("queries", nargs="+", help="4-6 search phrasings for the target lane")
    ap.add_argument("--out", required=True, help="Output markdown report path")
    args = ap.parse_args()

    sid = str(uuid.uuid4())
    base_meta = {}
    query_counts = {}
    server_now = None

    for q in args.queries:
        url = "https://apis.roblox.com/search-api/omni-search?" + urllib.parse.urlencode({
            "verticalType": "Game",
            "searchQuery": q,
            "pageType": "all",
            "sessionId": sid,
        })
        try:
            data, srv_now = get_json_with_date(url)
            if srv_now:
                server_now = srv_now
            items = [c for grp in data.get("searchResults", []) for c in grp.get("contents", [])]
            query_counts[q] = len(items)
            for it in items:
                uid = int(it.get("universeId") or 0)
                if uid and uid not in base_meta:
                    base_meta[uid] = it
        except Exception:
            query_counts[q] = 0
        time.sleep(0.25)

    now = server_now or dt.datetime.now(dt.timezone.utc)

    details = {}
    uid_list = sorted(base_meta.keys(), reverse=True)
    for i in range(0, len(uid_list), 50):
        chunk = ",".join(str(x) for x in uid_list[i : i + 50])
        try:
            d_resp, _ = get_json_with_date(f"https://games.roblox.com/v1/games?universeIds={chunk}")
            for g in d_resp.get("data", []):
                details[int(g["id"])] = g
        except Exception as err:
            print(f"[check_lane] enrich chunk {i} failed: {err}", flush=True)
        if i + 50 < len(uid_list):
            time.sleep(0.35)

    games = []
    for uid, base in base_meta.items():
        d = details.get(uid, {})
        up = int(base.get("totalUpVotes") or 0)
        down = int(base.get("totalDownVotes") or 0)
        like_pct = (up / (up + down) * 100.0) if (up + down) > 0 else 0.0
        games.append({
            "universeId": uid,
            "placeId": int(d.get("rootPlaceId") or base.get("rootPlaceId") or 0),
            "name": d.get("name") or base.get("name") or f"Universe_{uid}",
            "playing": int(d.get("playing") if d.get("playing") is not None else (base.get("playerCount") or 0)),
            "visits": int(d.get("visits") or 0),
            "likePct": round(like_pct, 1),
            "ageDays": parse_days_ago(d.get("created"), now),
            "genre": f"{d.get('genre_l1') or d.get('genre') or '?'}/{d.get('genre_l2') or '-'}",
        })

    games.sort(key=lambda g: g["playing"], reverse=True)
    total_ccu = sum(g["playing"] for g in games)
    top3_ccu = sum(g["playing"] for g in games[:3])
    top3_share = (top3_ccu / total_ccu * 100.0) if total_ccu > 0 else 0.0

    kings = [g for g in games if g["playing"] >= 5000]
    mid_survivors = [g for g in games if 500 <= g["playing"] < 5000]
    burnouts = [g for g in games if g["visits"] >= 100000 and g["playing"] < 100]
    unseen = [g for g in games if g["visits"] < 5000]
    recent_90d = [g for g in games if g["ageDays"] is not None and g["ageDays"] <= 90]
    recent_90d_survivors = [g for g in recent_90d if g["playing"] >= 500]

    lines = [
        f"# Lane Saturation & Graveyard Audit ({now.strftime('%Y-%m-%d %H:%M UTC')})",
        f"- **Queries:** {', '.join(f'`{q}` ({query_counts.get(q, 0)})' for q in args.queries)}",
        f"- **Unique Games Analyzed:** `{len(games)}` (`{len(details)}` full API enriched) | **Combined Live CCU:** `{total_ccu:,}` | **Top-3 Share:** `{top3_share:.1f}%`",
        f"- **Active Kings (`>=5K CCU`):** `{len(kings)}` | **Mid-Tier Survivors (`500–4,999 CCU`):** `{len(mid_survivors)}`",
        f"- **90-Day Launches:** `{len(recent_90d)}` | **90-Day `>=500 CCU` Survivors:** `{len(recent_90d_survivors)}`",
        f"- **Burned-Out Graveyard (`>=100K visits` & `<100 CCU`):** `{len(burnouts)}` | **Unseen (`<5K visits`):** `{len(unseen)}`",
        "",
        "## Top Active Games (Kings & Mid-Tier Survivors)",
        "| # | Game | PlaceId | CCU | Visits | Like % | Age (d) | Genre |",
        "|---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for idx, g in enumerate(games[:20], 1):
        age_s = f"{g['ageDays']:.0f}" if g["ageDays"] is not None else "?"
        lines.append(f"| {idx} | {g['name'].replace('|', '/')} | `{g['placeId']}` | {g['playing']:,} | {g['visits']:,} | {g['likePct']:.1f}% | {age_s} | {g['genre']} |")

    lines += [
        "",
        "## Burned-Out Graveyard (Well-Visited Games That Died — Study WHY They Fell)",
        "| Game | PlaceId | Visits | Now CCU | Like % | Age (d) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    burnouts.sort(key=lambda g: g["visits"], reverse=True)
    for g in burnouts[:15]:
        age_s = f"{g['ageDays']:.0f}" if g["ageDays"] is not None else "?"
        lines.append(f"| {g['name'].replace('|', '/')} | `{g['placeId']}` | {g['visits']:,} | {g['playing']:,} | {g['likePct']:.1f}% | {age_s} |")

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"LANE_OK unique={len(games)} enriched={len(details)} totalCCU={total_ccu} top3Share={top3_share:.1f}% midSurvivors={len(mid_survivors)} burnouts={len(burnouts)} out={out_path}")


if __name__ == "__main__":
    main()
