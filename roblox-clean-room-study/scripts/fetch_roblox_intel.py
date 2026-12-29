#!/usr/bin/env python3
"""Pull zero-login public Roblox telemetry for clean-room reference studies.

Fetches:
  - Universe metadata (CCU, visits, favorites, like/dislike ratio, dates, genre)
  - All Badges sorted by winRatePercentage (free onboarding & retention funnel!)
  - All GamePasses with Robux prices & descriptions (monetization architecture)
  - Game icon & thumbnails downloaded locally for visual inspection

Usage:
  py -3 scripts/fetch_roblox_intel.py 13621938427 --out ./study_out
  py -3 scripts/fetch_roblox_intel.py "https://www.roblox.com/games/13621938427/Game-Name" --out ./study_out
"""
import argparse
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) RobloxCleanRoomStudy/1.0"


def get_json(url: str, timeout: int = 20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download_file(url: str, dest: pathlib.Path, timeout: int = 25) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            dest.write_bytes(resp.read())
        return True
    except Exception:
        return False


def parse_place_id(raw: str) -> int:
    raw = raw.strip()
    if raw.isdigit():
        return int(raw)
    m = re.search(r"/games/(\d+)", raw) or re.search(r"(\d{5,})", raw)
    if not m:
        raise ValueError(f"Could not extract numeric Roblox PlaceId from: {raw!r}")
    return int(m.group(1))


def fetch_universe_id(place_id: int) -> int:
    data = get_json(f"https://apis.roblox.com/universes/v1/places/{place_id}/universe")
    uid = data.get("universeId")
    if not uid:
        raise RuntimeError(f"No universeId returned for placeId={place_id}: {data}")
    return int(uid)


def fetch_all_badges(universe_id: int, max_badges: int = 200):
    badges = []
    cursor = ""
    while len(badges) < max_badges:
        url = f"https://badges.roblox.com/v1/universes/{universe_id}/badges?limit=100&sortOrder=Asc"
        if cursor:
            url += f"&cursor={cursor}"
        data = get_json(url)
        batch = data.get("data", [])
        if not batch:
            break
        badges.extend(batch)
        cursor = data.get("nextPageCursor") or ""
        if not cursor:
            break
    return badges[:max_badges]


def fetch_all_gamepasses(universe_id: int, max_passes: int = 100):
    passes = []
    page_token = ""
    while len(passes) < max_passes:
        url = f"https://apis.roblox.com/game-passes/v1/universes/{universe_id}/game-passes?passView=Full&pageSize=100"
        if page_token:
            url += f"&pageToken={page_token}"
        try:
            data = get_json(url)
        except urllib.error.HTTPError:
            break
        batch = data.get("gamePasses") or data.get("data") or []
        if not batch:
            break
        passes.extend(batch)
        page_token = data.get("nextPageToken") or data.get("nextPageCursor") or ""
        if not page_token:
            break
    return passes[:max_passes]


def main():
    ap = argparse.ArgumentParser(description="Fetch public zero-login Roblox game telemetry (CCU, badges funnel, gamepasses, thumbnails).")
    ap.add_argument("target", help="Roblox PlaceId or game URL")
    ap.add_argument("--out", default="./roblox_intel", help="Output directory")
    ap.add_argument("--no-media", action="store_true", help="Skip downloading icon & thumbnail PNGs")
    args = ap.parse_args()

    place_id = parse_place_id(args.target)
    universe_id = fetch_universe_id(place_id)

    out_dir = pathlib.Path(args.out) / f"{place_id}_{universe_id}"
    out_dir.mkdir(parents=True, exist_ok=True)

    game_info = get_json(f"https://games.roblox.com/v1/games?universeIds={universe_id}").get("data", [{}])[0]
    votes_data = get_json(f"https://games.roblox.com/v1/games/votes?universeIds={universe_id}").get("data", [{}])[0]
    badges = fetch_all_badges(universe_id)
    passes = fetch_all_gamepasses(universe_id)

    # Sort badges descending by winRatePercentage to expose player drop-off funnel
    badges_sorted = sorted(
        badges,
        key=lambda b: float((b.get("statistics") or {}).get("winRatePercentage") or 0.0),
        reverse=True,
    )
    passes_sorted = sorted(passes, key=lambda p: (p.get("price") is None, p.get("price") or 0))

    media_files = []
    if not args.no_media:
        media_dir = out_dir / "media"
        media_dir.mkdir(exist_ok=True)
        try:
            icon_resp = get_json(f"https://thumbnails.roblox.com/v1/games/icons?universeIds={universe_id}&size=512x512&format=Png&isCircular=false")
            for idx, item in enumerate(icon_resp.get("data", []), 1):
                img_url = item.get("imageUrl")
                if img_url:
                    dest = media_dir / f"icon_{idx}.png"
                    if download_file(img_url, dest):
                        media_files.append(str(dest))
        except Exception:
            pass
        try:
            thumb_resp = get_json(f"https://thumbnails.roblox.com/v1/games/multiget/thumbnails?universeIds={universe_id}&countPerUniverse=6&defaults=true&size=768x432&format=Png&isCircular=false")
            for entry in thumb_resp.get("data", []):
                for idx, t in enumerate(entry.get("thumbnails", []), 1):
                    img_url = t.get("imageUrl")
                    if img_url:
                        dest = media_dir / f"thumb_{idx:02d}.png"
                        if download_file(img_url, dest):
                            media_files.append(str(dest))
        except Exception:
            pass

    up = int(votes_data.get("upVotes") or 0)
    down = int(votes_data.get("downVotes") or 0)
    like_ratio = (up / (up + down) * 100.0) if (up + down) > 0 else 0.0

    bundle = {
        "placeId": place_id,
        "universeId": universe_id,
        "game": game_info,
        "votes": {"upVotes": up, "downVotes": down, "likeRatioPct": round(like_ratio, 2)},
        "badges": badges_sorted,
        "gamePasses": passes_sorted,
        "mediaFiles": media_files,
    }
    (out_dir / "intel.json").write_text(json.dumps(bundle, indent=2), encoding="utf-8")

    creator = game_info.get("creator") or {}
    lines = [
        f"# Roblox Public Intel: {game_info.get('name', 'Unknown')}",
        f"- **PlaceId:** `{place_id}` | **UniverseId:** `{universe_id}`",
        f"- **Creator:** {creator.get('name', 'Unknown')} ({creator.get('type', '?')}, id `{creator.get('id', '?')}`)",
        f"- **Live CCU:** `{game_info.get('playing', 0):,}` | **Visits:** `{game_info.get('visits', 0):,}` | **Favorites:** `{game_info.get('favoritedCount', 0):,}`",
        f"- **Votes:** `{up:,}` up / `{down:,}` down (**{like_ratio:.1f}%** like ratio)",
        f"- **Created:** `{game_info.get('created', '?')}` | **Updated:** `{game_info.get('updated', '?')}` | **MaxPlayers:** `{game_info.get('maxPlayers', '?')}`",
        f"- **Genre:** `{game_info.get('genre_l1') or game_info.get('genre') or '?'}` / `{game_info.get('genre_l2') or '-'}`",
        "",
        "## Description",
        "```text",
        (game_info.get("description") or "").strip(),
        "```",
        "",
        f"## GamePasses ({len(passes_sorted)} found)",
        "| Price (R$) | Name | PassId |",
        "|---:|---|---:|",
    ]
    for p in passes_sorted:
        price = p.get("price")
        price_str = f"{price:,}" if isinstance(price, int) else "Off-sale"
        lines.append(f"| {price_str} | {p.get('name', '').replace('|', '/')} | {p.get('id', '')} |")

    lines += [
        "",
        f"## Badge Funnel ({len(badges_sorted)} badges, sorted by Win Rate %)",
        "| Win Rate % | Total Awarded | Yesterday | Badge Name | Description |",
        "|---:|---:|---:|---|---|",
    ]
    for b in badges_sorted:
        st = b.get("statistics") or {}
        wr = float(st.get("winRatePercentage") or 0.0) * 100.0
        aw = int(st.get("awardedCount") or 0)
        pd = int(st.get("pastDayAwardedCount") or 0)
        desc = (b.get("description") or "").replace("\n", " ").replace("|", "/")[:90]
        name = (b.get("name") or "").replace("|", "/")
        lines.append(f"| {wr:.2f}% | {aw:,} | {pd:,} | {name} | {desc} |")

    if media_files:
        lines += ["", "## Downloaded Media"]
        for mf in media_files:
            lines.append(f"- `{mf}`")

    md_path = out_dir / "intel.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"OK -> {md_path} | CCU={game_info.get('playing', 0)} | Like={like_ratio:.1f}% | Passes={len(passes_sorted)} | Badges={len(badges_sorted)} | Media={len(media_files)}")


if __name__ == "__main__":
    main()
