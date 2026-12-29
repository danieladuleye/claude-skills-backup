#!/usr/bin/env python3
"""Live 27-Category Roblox Front-Page Intelligence Sweeper (Zero Login).

Paginates apis.roblox.com/explore-api/v1/get-sorts to pull ALL live front-page
flagship charts (Top Trending, Up-and-Coming, Top Playing Now, Fun with Friends,
Top Revisited, Top Earning, Top Paid Access, Top Rated, Most Popular) AND all 16
genre Trending charts, enriches every unique game with created/updated dates,
CCU, visits, favorites, and like ratio (using 100-ID batching, automatic 429
backoff, and Roblox's HTTP Date header so age calculations stay exact even if
the local PC clock is shifted), optionally compares Tier-1 countries (US/UK/CA/DE),
and generates labeled 4x3 visual Thumbnail Wall contact sheets.

Usage:
  py -3 scripts/sweep_frontpage.py --out ./fp_today --thumbs
  py -3 scripts/sweep_frontpage.py --device high_end_phone --country us --compare-tier1 --thumbs --out ./fp_us_mobile
"""
import argparse
import collections
import datetime as dt
import email.utils
from io import BytesIO
import json
import pathlib
import re
import statistics
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

from PIL import Image, ImageDraw, ImageFont

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) RobloxFrontpageStudy/1.1"

STOP_WORDS = {
    "the", "a", "an", "of", "to", "in", "on", "at", "for", "and", "or", "with",
    "your", "you", "my", "is", "it", "by", "from", "new", "update", "upd", "free",
    "beta", "alpha", "v2", "v3", "part", "pt", "event", "christmas", "xmas", "winter",
    "halloween", "easter", "summer", "code", "codes", "game", "roblox", "universe",
}


def get_json_with_date(url: str, timeout: int = 20, retries: int = 5):
    """Fetches JSON with polite 429 exponential backoff and returns (data, server_utc_datetime)."""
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


def download_bytes(url: str, timeout: int = 20) -> bytes | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except Exception:
        return None


def fetch_all_sorts(device: str = "computer", country: str = "all", max_pages: int = 8):
    """Paginates get-sorts via nextSortsPageToken so ALL ~27 sorts (including Top Earning & genres) are returned."""
    sid = str(uuid.uuid4())
    token = ""
    sorts = []
    seen_ids = set()
    server_now = None
    for _ in range(max_pages):
        params = {"device": device, "country": country, "sessionId": sid}
        if token:
            params["sortsPageToken"] = token
        url = "https://apis.roblox.com/explore-api/v1/get-sorts?" + urllib.parse.urlencode(params)
        data, srv_now = get_json_with_date(url)
        if srv_now:
            server_now = srv_now
        for s in data.get("sorts", []):
            sort_id = s.get("sortId")
            if not sort_id or s.get("contentType") == "Filters" or sort_id in seen_ids:
                continue
            games = s.get("games") or []
            seen_ids.add(sort_id)
            sorts.append({
                "sortId": sort_id,
                "name": s.get("sortDisplayName") or sort_id,
                "games": games,
            })
        token = data.get("nextSortsPageToken") or ""
        if not token:
            break
    return sorts, server_now


def fetch_single_sort(sort_id: str, device: str, country: str):
    sorts, _ = fetch_all_sorts(device=device, country=country, max_pages=6)
    for s in sorts:
        if s["sortId"] == sort_id:
            return s["games"]
    return []


def enrich_universes(universe_ids: list[int]):
    """Batch-fetches details (50 IDs/call max on games.roblox.com/v1/games, newest first) with 429-safe pacing."""
    details = {}
    unique_ids = sorted(set(int(u) for u in universe_ids if u), reverse=True)
    for i in range(0, len(unique_ids), 50):
        chunk = unique_ids[i : i + 50]
        id_str = ",".join(str(x) for x in chunk)
        try:
            g_resp, _ = get_json_with_date(f"https://games.roblox.com/v1/games?universeIds={id_str}")
            for g in g_resp.get("data", []):
                details[int(g["id"])] = g
        except Exception as err:
            print(f"[sweep_frontpage] enrich chunk {i} failed: {err}", flush=True)
        if i + 50 < len(unique_ids):
            time.sleep(0.65)
    return details


def parse_iso_days_ago(iso_str: str | None, now: dt.datetime) -> float | None:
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


def ascii_clean(text: str) -> str:
    """Strips non-ASCII emojis and empty brackets so PIL bitmap fonts render crisp titles."""
    s = "".join(ch if 32 <= ord(ch) < 127 else " " for ch in text)
    s = re.sub(r"\[\s*\]|\(\s*\)", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def clean_title_words(title: str) -> list[str]:
    t = re.sub(r"\[[^\]]*\]|\([^\)]*\)", " ", title)
    words = re.findall(r"[A-Za-z][A-Za-z']{1,}", t.lower())
    return [w for w in words if w not in STOP_WORDS and len(w) >= 3]


def fetch_thumb_urls(universe_ids: list[int]) -> dict[int, str]:
    out = {}
    for i in range(0, len(universe_ids), 25):
        chunk = universe_ids[i : i + 25]
        id_str = ",".join(str(x) for x in chunk)
        try:
            resp, _ = get_json_with_date(
                f"https://thumbnails.roblox.com/v1/games/multiget/thumbnails?universeIds={id_str}&countPerUniverse=1&defaults=true&size=768x432&format=Png&isCircular=false"
            )
            for item in resp.get("data", []):
                uid = int(item.get("universeId") or 0)
                thumbs = item.get("thumbnails") or []
                if uid and thumbs and thumbs[0].get("imageUrl"):
                    out[uid] = thumbs[0]["imageUrl"]
        except Exception:
            pass
    return out


def build_thumbnail_wall(items: list[dict], out_path: pathlib.Path, title_banner: str, cols: int = 4, rows: int = 3):
    picks = items[: cols * rows]
    if not picks:
        return None
    thumb_urls = fetch_thumb_urls([p["universeId"] for p in picks])
    tw, th = 480, 270
    header_h = 46
    canvas = Image.new("RGB", (cols * tw, header_h + rows * th), (12, 14, 18))
    draw = ImageDraw.Draw(canvas)
    try:
        font_hdr = ImageFont.truetype("arialbd.ttf", 22)
        font_lbl = ImageFont.truetype("arialbd.ttf", 16)
    except Exception:
        font_hdr = ImageFont.load_default()
        font_lbl = ImageFont.load_default()

    draw.text((16, 11), ascii_clean(title_banner), fill=(255, 224, 92), font=font_hdr)

    placed = 0
    for idx, g in enumerate(picks):
        r = idx // cols
        c = idx % cols
        ox, oy = c * tw, header_h + r * th
        url = thumb_urls.get(g["universeId"])
        raw = download_bytes(url) if url else None
        if raw:
            try:
                with Image.open(BytesIO(raw)) as im:
                    tile = im.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
                canvas.paste(tile, (ox, oy))
                placed += 1
            except Exception:
                pass
        age_s = f"{int(round(g['ageDays']))}d" if g["ageDays"] is not None else "?d"
        top_txt = f"#{idx+1} | {age_s} | {g['playing']:,} CCU | {g['likePct']:.0f}%"
        draw.rectangle([ox, oy, ox + tw, oy + 26], fill=(10, 12, 16))
        draw.text((ox + 8, oy + 4), top_txt, fill=(134, 245, 166), font=font_lbl)

        short_name = ascii_clean(g["name"])[:36] or f"Place {g['rootPlaceId']}"
        draw.rectangle([ox, oy + th - 28, ox + tw, oy + th], fill=(10, 12, 16))
        draw.text((ox + 8, oy + th - 24), short_name, fill=(248, 248, 252), font=font_lbl)

    if placed == 0:
        return None
    canvas.save(out_path, quality=88)
    return out_path


def main():
    ap = argparse.ArgumentParser(description="Sweep all ~27 live Roblox front-page chart sorts (zero login).")
    ap.add_argument("--device", default="computer", help="all, computer, high_end_phone, low_end_phone, console, vr")
    ap.add_argument("--country", default="all", help="all, us, gb, ca, de, br, jp, etc.")
    ap.add_argument("--max-age", type=float, default=21.0, help="Breakout age threshold in days (default: 21)")
    ap.add_argument("--compare-tier1", action="store_true", help="Also pull Top Earning in US/GB/CA/DE to spot Tier-1 small printers")
    ap.add_argument("--thumbs", action="store_true", help="Generate labeled 4x3 Thumbnail Wall contact sheets")
    ap.add_argument("--out", required=True, help="Output directory")
    args = ap.parse_args()

    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    sorts, server_now = fetch_all_sorts(device=args.device, country=args.country)
    now = server_now or dt.datetime.now(dt.timezone.utc)

    tier1_earning = {}
    if args.compare_tier1:
        for cc in ("us", "gb", "ca", "de"):
            tier1_earning[cc] = fetch_single_sort("top-earning", device=args.device, country=cc)
            time.sleep(0.2)

    # Preserve base metadata straight from get-sorts (name, rootPlaceId, playerCount, votes) so zero rows ever go blank!
    sort_meta = {}
    chart_memberships = collections.defaultdict(list)
    for s in sorts:
        for rank, g in enumerate(s["games"], 1):
            uid = int(g.get("universeId") or 0)
            if uid:
                if uid not in sort_meta:
                    sort_meta[uid] = g
                chart_memberships[uid].append((s["sortId"], rank))
    for cc, glist in tier1_earning.items():
        for rank, g in enumerate(glist, 1):
            uid = int(g.get("universeId") or 0)
            if uid:
                if uid not in sort_meta:
                    sort_meta[uid] = g
                chart_memberships[uid].append((f"top-earning:{cc}", rank))

    details = enrich_universes(list(sort_meta.keys()))

    games_map = {}
    for uid, base in sort_meta.items():
        d = details.get(uid, {})
        up = int(base.get("totalUpVotes") or 0)
        down = int(base.get("totalDownVotes") or 0)
        like_pct = (up / (up + down) * 100.0) if (up + down) > 0 else 0.0
        playing = int(d.get("playing") if d.get("playing") is not None else (base.get("playerCount") or 0))
        visits = int(d.get("visits") or 0)
        favs = int(d.get("favoritedCount") or 0)
        age_days = parse_iso_days_ago(d.get("created"), now)
        upd_days = parse_iso_days_ago(d.get("updated"), now)
        creator = d.get("creator") or {}
        games_map[uid] = {
            "universeId": uid,
            "rootPlaceId": int(d.get("rootPlaceId") or base.get("rootPlaceId") or 0),
            "name": d.get("name") or base.get("name") or f"Universe_{uid}",
            "creator": creator.get("name") or "?",
            "playing": playing,
            "visits": visits,
            "favorites": favs,
            "upVotes": up,
            "downVotes": down,
            "likePct": round(like_pct, 1),
            "ageDays": round(age_days, 1) if age_days is not None else None,
            "updatedDays": round(upd_days, 1) if upd_days is not None else None,
            "created": d.get("created"),
            "updated": d.get("updated"),
            "maxPlayers": int(d.get("maxPlayers") or 0),
            "genreL1": d.get("genre_l1") or d.get("genre") or "?",
            "genreL2": d.get("genre_l2") or "-",
            "charts": chart_memberships[uid],
        }

    snapshot = {
        "capturedAtUtc": now.isoformat(),
        "clockSource": "roblox_http_date" if server_now else "local_utc",
        "device": args.device,
        "country": args.country,
        "sortsCount": len(sorts),
        "uniqueGames": len(games_map),
        "enrichedDetailsCount": len(details),
        "sorts": [
            {
                "sortId": s["sortId"],
                "name": s["name"],
                "universeIds": [int(g.get("universeId") or 0) for g in s["games"] if g.get("universeId")],
            }
            for s in sorts
        ],
        "tier1TopEarning": {
            cc: [int(g.get("universeId") or 0) for g in glist if g.get("universeId")]
            for cc, glist in tier1_earning.items()
        },
        "games": {str(k): v for k, v in games_map.items()},
    }
    (out_dir / "snapshot.json").write_text(json.dumps(snapshot, indent=2), encoding="utf-8")

    breakouts = [
        g for g in games_map.values()
        if g["ageDays"] is not None and g["ageDays"] <= args.max_age and g["playing"] > 0
    ]
    breakouts.sort(key=lambda g: g["playing"], reverse=True)

    earning_uids = set()
    for s in sorts:
        if s["sortId"] in ("top-earning", "top-paid-access"):
            for g in s["games"]:
                if g.get("universeId"):
                    earning_uids.add(int(g["universeId"]))
    for glist in tier1_earning.values():
        for g in glist:
            if g.get("universeId"):
                earning_uids.add(int(g["universeId"]))

    silent_printers = [
        games_map[uid] for uid in earning_uids
        if uid in games_map and 100 <= games_map[uid]["playing"] <= 10000
    ]
    def best_earn_rank(g):
        ranks = [rk for sid, rk in g["charts"] if sid.startswith("top-earning")]
        return min(ranks) if ranks else 999
    silent_printers.sort(key=lambda g: (best_earn_rank(g), -g["playing"]))

    revisited_sort = next((s for s in sorts if s["sortId"] == "top-revisited"), None)
    young_revisited = []
    if revisited_sort:
        for rk, raw in enumerate(revisited_sort["games"], 1):
            uid = int(raw.get("universeId") or 0)
            g = games_map.get(uid)
            if g and g["ageDays"] is not None and g["ageDays"] <= 90:
                young_revisited.append((rk, g))

    kw_counter = collections.Counter()
    kw_samples = collections.defaultdict(list)
    key_sorts = {"top-trending", "up-and-coming", "top-earning"}
    seen_kw_uid = set()
    for s in sorts:
        if s["sortId"] in key_sorts:
            for raw in s["games"]:
                uid = int(raw.get("universeId") or 0)
                if uid and uid not in seen_kw_uid and uid in games_map:
                    seen_kw_uid.add(uid)
                    g = games_map[uid]
                    for w in set(clean_title_words(g["name"])):
                        kw_counter[w] += 1
                        if len(kw_samples[w]) < 3:
                            kw_samples[w].append(g["name"])

    thumb_files = []
    if args.thumbs:
        b_wall = build_thumbnail_wall(
            breakouts,
            out_dir / "thumbs_breakouts.jpg",
            f"BREAKOUTS <= {int(args.max_age)}d ({args.device}/{args.country}) - {now.strftime('%Y-%m-%d %H:%M UTC')}",
        )
        if b_wall:
            thumb_files.append(str(b_wall))
        p_wall = build_thumbnail_wall(
            silent_printers,
            out_dir / "thumbs_printers.jpg",
            f"SILENT EARNERS <= 10K CCU ON TOP EARNING ({args.device}/{args.country})",
        )
        if p_wall:
            thumb_files.append(str(p_wall))

    lines = [
        f"# Roblox Front-Page Intelligence Sweep ({now.strftime('%Y-%m-%d %H:%M UTC')})",
        f"- **Filters:** `device={args.device}` | `country={args.country}` | `compare_tier1={args.compare_tier1}` | `clock={snapshot['clockSource']}`",
        f"- **Coverage:** `{len(sorts)}` official Roblox chart categories | `{len(games_map):,}` unique games (`{len(details):,}` full API enriched)",
        f"- **Breakouts (`<= {int(args.max_age)}d`):** `{len(breakouts)}` games | **Silent Printers (`<= 10K CCU` on Top Earning):** `{len(silent_printers)}` games",
        "",
        "## 1. All Front-Page Chart Categories (Health & Freshness)",
        "| Sort ID | Chart Name | Games | <=21d Newcomers | Median Age (d) | Median CCU | Median Like % | #1 Game |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for s in sorts:
        glist = [games_map[int(g["universeId"])] for g in s["games"] if g.get("universeId") and int(g["universeId"]) in games_map]
        if not glist:
            continue
        ages = [g["ageDays"] for g in glist if g["ageDays"] is not None]
        new_cnt = sum(1 for a in ages if a <= args.max_age)
        med_age = f"{statistics.median(ages):.0f}" if ages else "?"
        med_ccu = f"{int(statistics.median([g['playing'] for g in glist])):,}"
        med_like = f"{statistics.median([g['likePct'] for g in glist]):.1f}%"
        top1 = glist[0]["name"].replace("|", "/")[:36]
        lines.append(f"| `{s['sortId']}` | {s['name']} | {len(glist)} | {new_cnt} ({new_cnt/len(glist)*100:.0f}%) | {med_age} | {med_ccu} | {med_like} | {top1} |")

    lines += [
        "",
        f"## 2. Breakouts Under {int(args.max_age)} Days Old (Top 30 by CCU)",
        "| Rank | Game | PlaceId | Age (d) | CCU | Visits | Like % | Genre | Charts (Top 3) |",
        "|---:|---|---:|---:|---:|---:|---:|---|---|",
    ]
    for idx, g in enumerate(breakouts[:30], 1):
        ch_str = ", ".join(f"{sid}#{rk}" for sid, rk in g["charts"][:3])
        lines.append(
            f"| {idx} | {g['name'].replace('|', '/')} | `{g['rootPlaceId']}` | {g['ageDays']:.0f} | {g['playing']:,} | {g['visits']:,} | {g['likePct']:.1f}% | {g['genreL1']}/{g['genreL2']} | {ch_str} |"
        )

    lines += [
        "",
        "## 3. Tier-1 Silent Printers (On Top Earning with <= 10,000 CCU)",
        "| # | Game | PlaceId | Age (d) | CCU | Like % | Genre | Earning Chart Ranks |",
        "|---:|---|---:|---:|---:|---:|---|---|",
    ]
    for idx, g in enumerate(silent_printers[:25], 1):
        earn_ranks = ", ".join(f"{sid}#{rk}" for sid, rk in g["charts"] if sid.startswith("top-earning"))[:50]
        age_s = f"{g['ageDays']:.0f}" if g["ageDays"] is not None else "?"
        lines.append(
            f"| {idx} | {g['name'].replace('|', '/')} | `{g['rootPlaceId']}` | {age_s} | {g['playing']:,} | {g['likePct']:.1f}% | {g['genreL1']}/{g['genreL2']} | {earn_ranks} |"
        )

    lines += [
        "",
        "## 4. Young Retention Winners (<= 90d Old on Top Revisited)",
        "| Revisited Rank | Game | PlaceId | Age (d) | CCU | Visits | Like % | Genre |",
        "|---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for rk, g in young_revisited[:20]:
        lines.append(
            f"| #{rk} | {g['name'].replace('|', '/')} | `{g['rootPlaceId']}` | {g['ageDays']:.0f} | {g['playing']:,} | {g['visits']:,} | {g['likePct']:.1f}% | {g['genreL1']}/{g['genreL2']} |"
        )
    if not young_revisited:
        lines.append("| - | *(None under 90d on Top Revisited in this pull — note Top Revisited heavily favors older sticky games)* | - | - | - | - | - | - |")

    lines += [
        "",
        "## 5. Recurring Title Words Across Trending + Up-and-Coming + Top Earning",
        "| Word | Games | Sample Titles |",
        "|---|---:|---|",
    ]
    for word, cnt in kw_counter.most_common(20):
        if cnt >= 2:
            samples = "; ".join(s.replace("|", "/")[:28] for s in kw_samples[word])
            lines.append(f"| `{word}` | {cnt} | {samples} |")

    if thumb_files:
        lines += ["", "## 6. Generated Visual Thumbnail Walls (Inspect via `read_file`)"]
        for tf in thumb_files:
            lines.append(f"- `{tf}`")

    rep_path = out_dir / "frontpage_report.md"
    rep_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"SWEEP_OK sorts={len(sorts)} uniqueGames={len(games_map)} enriched={len(details)} breakouts={len(breakouts)} printers={len(silent_printers)} thumbs={len(thumb_files)} report={rep_path}")


if __name__ == "__main__":
    main()
