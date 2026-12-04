"""Public numbers for a Roblox game: size, ratings, passes and prices, and the badge funnel.

    python roblox_game.py <place id or roblox.com/games/... URL> [--out DIR]

Logged-out public endpoints only; nothing is sent but the game's id.
Badge award rates are the best free funnel we get: "Welcome" badge vs "Reach rebirth 1"
vs "Beat the boss" shows how far players actually get.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (research script)", "Accept": "application/json"}


def get(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                time.sleep(3 * (attempt + 1))
                continue
            return {"_error": e.code}
        except Exception as e:  # network trouble shouldn't kill the whole report
            return {"_error": str(e)}
    return {"_error": "rate limited"}


def paged(url, key="data", cursor_key="nextPageCursor", cursor_param="cursor", limit=500):
    out, cursor = [], ""
    while len(out) < limit:
        sep = "&" if "?" in url else "?"
        j = get(url + (f"{sep}{cursor_param}={cursor}" if cursor else ""))
        if "_error" in j:
            return out, j["_error"]
        out += j.get(key) or []
        cursor = j.get(cursor_key)
        if not cursor:
            break
    return out, None


def main():
    # game names are full of emoji; Windows consoles default to cp1252 and crash on print
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("game")
    ap.add_argument("--out")
    a = ap.parse_args()
    m = re.search(r"(\d{5,})", a.game)
    if not m:
        sys.exit("need a place id or a roblox.com/games/<id> link")
    place = m.group(1)

    uid = get(f"https://apis.roblox.com/universes/v1/places/{place}/universe").get("universeId")
    if not uid:
        sys.exit(f"no universe for place {place}")
    g = (get(f"https://games.roblox.com/v1/games?universeIds={uid}").get("data") or [{}])[0]
    votes = (get(f"https://games.roblox.com/v1/games/votes?universeIds={uid}").get("data") or [{}])[0]

    passes, perr = paged(f"https://apis.roblox.com/game-passes/v1/universes/{uid}/game-passes?passView=Full&pageSize=100",
                         key="gamePasses", cursor_key="nextPageToken", cursor_param="pageToken")
    if perr or not passes:
        passes, perr = paged(f"https://games.roblox.com/v1/games/{uid}/game-passes?limit=100&sortOrder=Asc")
    badges, berr = paged(f"https://badges.roblox.com/v1/universes/{uid}/badges?limit=100&sortOrder=Asc")
    servers = get(f"https://games.roblox.com/v1/games/{place}/servers/Public?limit=100&sortOrder=Desc")

    up, down = votes.get("upVotes") or 0, votes.get("downVotes") or 0
    report = {
        "name": g.get("name"), "place": place, "universe": uid,
        "creator": (g.get("creator") or {}).get("name"), "creator_type": (g.get("creator") or {}).get("type"),
        "genre": g.get("genre"), "genre_l1": g.get("genre_l1"), "genre_l2": g.get("genre_l2"),
        "created": (g.get("created") or "")[:10], "updated": (g.get("updated") or "")[:10],
        "playing_now": g.get("playing"), "visits": g.get("visits"), "favorites": g.get("favoritedCount"),
        "max_players": g.get("maxPlayers"), "price": g.get("price"),
        "likes": up, "dislikes": down, "like_ratio_pct": round(100 * up / (up + down), 1) if up + down else None,
        "favorites_per_1k_visits": round(1000 * (g.get("favoritedCount") or 0) / g["visits"], 2) if g.get("visits") else None,
        "description": (g.get("description") or "")[:1500],
    }
    sv = servers.get("data") or []
    if sv:
        report["servers_sampled"] = len(sv)
        report["server_fill_pct"] = round(100 * sum(s.get("playing", 0) for s in sv) / max(sum(s.get("maxPlayers", 0) for s in sv), 1), 1)

    def pass_row(p):
        price = p.get("price") if "price" in p else (p.get("priceInformation") or {}).get("defaultPriceInRobux")
        return {"name": p.get("name") or p.get("displayName"), "price": price, "id": p.get("id") or p.get("gamePassId")}
    report["passes"] = sorted((pass_row(p) for p in passes), key=lambda r: (r["price"] is None, r["price"] or 0))
    report["passes_error"] = perr

    rows = []
    for b in badges:
        st = b.get("statistics") or {}
        rows.append({"name": b.get("name"), "awarded": st.get("awardedCount"),
                     "past_day": st.get("pastDayAwardedCount"), "win_rate_pct": st.get("winRatePercentage"),
                     "created": (b.get("created") or "")[:10], "enabled": b.get("enabled")})
    rows.sort(key=lambda r: -(r["awarded"] or 0))
    report["badges"] = rows
    report["badges_error"] = berr

    print(f"# {report['name']}  (place {place}, universe {uid})")
    genre = "/".join(x for x in (report["genre_l1"], report["genre_l2"]) if x) or report["genre"]
    print(f"by {report['creator']} ({report['creator_type']}), genre {genre}, "
          f"created {report['created']}, updated {report['updated']}")
    print(f"playing now {report['playing_now']:,} (one snapshot, not a peak or average)  visits {report['visits']:,}  "
          f"favorites {report['favorites']:,} ({report['favorites_per_1k_visits']} per 1k visits)  "
          f"likes {report['like_ratio_pct']}%  max players {report['max_players']}"
          if report["visits"] else json.dumps(report)[:500])
    print(f"\n## Passes ({len(report['passes'])})" + (f"  [error {perr}]" if perr else "")
          + "  (can under-report; dev products are never public, so confirm in the in-game shop)")
    for p in report["passes"]:
        print(f"- {p['price'] if p['price'] is not None else 'off-sale'} R$  {p['name']}")
    print(f"\n## Badges by awards ({len(rows)}), the funnel" + (f"  [error {berr}]" if berr else ""))
    if not rows and not berr:
        report["badges_error"] = "none public"
        print("- none returned: the game has no public badges. Funnel is UNKNOWN; don't infer one.")
    top = rows[0]["awarded"] if rows and rows[0]["awarded"] else None
    for r in rows[:40]:
        share = f"{100 * (r['awarded'] or 0) / top:.1f}% of top" if top else ""
        print(f"- {r['awarded'] or 0:>12,}  {share:>14}  day {r['past_day'] or 0:>7,}  {r['name']}")
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        path = os.path.join(a.out, f"roblox_{place}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=1, ensure_ascii=False)
        print(f"\nsaved {os.path.normpath(path)}")


if __name__ == "__main__":
    main()
