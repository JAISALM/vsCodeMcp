#!/usr/bin/env python3
"""Arctic Shift post search param discovery + fetch writing-model threads."""
import json
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36"}
BASE = "https://arctic-shift.photon-reddit.com"


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", "replace")


def try_search(phrase):
    q = urllib.parse.quote(phrase)
    variants = [
        f"/api/posts/search?subreddit=LocalLLaMA&query={q}&limit=25",
        f"/api/posts/search?subreddit=LocalLLaMA&title={q}&limit=25",
        f"/api/posts/search?query={q}&limit=25",
        f"/api/posts/search?subreddit=LocalLLaMA&selftext={q}&limit=25",
    ]
    for v in variants:
        url = BASE + v
        try:
            st, body = get(url)
            data = json.loads(body)
            rows = data.get("data") or []
            print(f"[{st}] {v[:90]} -> {len(rows)} rows", file=sys.stderr)
            if rows:
                return data
        except Exception as e:
            print(f"FAIL {type(e).__name__} {str(e)[:70]} for {v[:80]}", file=sys.stderr)
            time.sleep(1)
    return None


def fmt(rows):
    out = []
    for d in rows:
        created = d.get("created_utc") or d.get("created")
        if isinstance(created, (int, float)) and created > 1e9:
            created = time.strftime("%Y-%m-%d", time.gmtime(created / 1000 if created > 1e12 else created))
        perm = d.get("permalink") or ""
        if perm.startswith("/"):
            perm = "https://www.reddit.com" + perm
        out.append({
            "title": d.get("title"),
            "id": d.get("id"),
            "score": d.get("score"),
            "num_comments": d.get("num_comments"),
            "created": created,
            "url": perm,
            "author": d.get("author"),
            "selftext": (d.get("selftext") or "")[:500],
        })
    return out


def main():
    phrase = sys.argv[1] if len(sys.argv) > 1 else "writes like a human"
    data = try_search(phrase)
    if not data:
        print(json.dumps({"error": "no results from any variant"}))
        return
    rows = fmt(data.get("data") or [])
    print(json.dumps({"count": len(rows), "rows": rows}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
