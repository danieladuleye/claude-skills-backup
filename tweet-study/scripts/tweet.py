"""Pull a tweet, its replies and its media through the public fxtwitter API (no login).

usage: python -I tweet.py URL_OR_ID [URL_OR_ID ...] --out DIR [--replies 200] [--study]
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
UA = {"User-Agent": "Mozilla/5.0"}
STUDY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "reel-study", "scripts", "study.py")


def get(url):
    for attempt in range(4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception as e:
            if "429" in str(e):
                time.sleep(5 * (attempt + 1))
                continue
            raise


def clean(s):
    # fxtwitter sometimes hands back lone surrogates from emoji, which crash printing
    return (s or "").encode("utf-16", "surrogatepass").decode("utf-16", "replace").replace("\n", " ")


def media_of(t):
    return [(m.get("type"), m.get("url")) for m in ((t or {}).get("media") or {}).get("all") or []]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tweets", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--replies", type=int, default=200, help="max replies to page through")
    ap.add_argument("--study", action="store_true", help="run reel-study on attached videos")
    a = ap.parse_args()

    for raw in a.tweets:
        tid = re.findall(r"\d{10,}", raw)[-1]
        folder = os.path.join(a.out, tid)
        os.makedirs(folder, exist_ok=True)

        d = get(f"https://api.fxtwitter.com/2/conversation/{tid}")
        t = d["status"]
        replies = list(d.get("replies") or [])
        cursor = (d.get("cursor") or {}).get("bottom")
        while cursor and len(replies) < a.replies:
            time.sleep(1.2)
            nxt = get(f"https://api.fxtwitter.com/2/conversation/{tid}?cursor={cursor}")
            got = nxt.get("replies") or []
            if not got:
                break
            replies += got
            cursor = (nxt.get("cursor") or {}).get("bottom")
        d["replies"] = replies
        with open(os.path.join(folder, "conversation.json"), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False)

        au = t.get("author") or {}
        views, followers = t.get("views") or 0, au.get("followers") or 1
        likes = t.get("likes") or 0
        lines = [
            f"# @{au.get('screen_name')} ({au.get('followers')} followers)",
            f"- url: {t.get('url')}",
            f"- posted: {t.get('created_at')}  lang: {t.get('lang')}",
            f"- views {views}  likes {likes}  reposts {t.get('retweets') or t.get('reposts')}  quotes {t.get('quotes')}  bookmarks {t.get('bookmarks')}  replies {t.get('replies')}",
            f"- reach: {views / followers:.1f}x followers; bookmarks/likes {((t.get('bookmarks') or 0) / max(likes, 1)):.2f}",
            f"- bio: {clean(au.get('description'))}",
            "", "## Text", clean(t.get("text")),
        ]
        if t.get("quote"):
            q = t["quote"]
            lines += ["", f"## Quoting @{(q.get('author') or {}).get('screen_name')}", clean(q.get("text"))]

        lines += ["", "## Media"]
        for i, (kind, url) in enumerate(media_of(t) + media_of(t.get("quote"))):
            lines.append(f"- {kind}: {url}")
            if kind == "photo":
                ext = os.path.splitext(url.split("?")[0])[1] or ".jpg"
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req) as resp, open(os.path.join(folder, f"photo_{i}{ext}"), "wb") as f:
                        f.write(resp.read())
                except Exception as e:
                    print(f"  photo {i} download failed: {e}")

        lines += ["", f"## Replies ({len(replies)} pulled, top 60 by likes)"]
        for r in sorted(replies, key=lambda r: -(r.get("likes") or 0))[:60]:
            ra = r.get("author") or {}
            kinds = [k for k, _ in media_of(r)]
            tag = f" [media: {','.join(kinds)}]" if kinds else ""
            lines.append(f"- {r.get('likes')} likes | @{ra.get('screen_name')} ({ra.get('followers')}): {clean(r.get('text'))[:300]}{tag}")

        with open(os.path.join(folder, "summary.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        print(f"{tid}: {len(replies)} replies, media {[k for k, _ in media_of(t)]} -> {folder}")

        if a.study and any(k in ("video", "gif") for k, _ in media_of(t)):
            subprocess.run([sys.executable, STUDY, t["url"], "--out", folder, "--fps", "0.5"])


if __name__ == "__main__":
    main()
