#!/usr/bin/env python3
"""Arctic Shift: search r/LocalLLaMA posts for writing-voice model threads.

Usage: python as_search2.py "phrase1" "phrase2" ...
Paced, time-windowed, retrying on 422 throttle.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36"}
BASE = "https://arctic-shift.photon-reddit.com"
WINDOWS = [
    ("2026-06-01", "2026-12-02"),
    ("2025-06-01", "2026-06-01"),
    ("2025-01-01", "2025-06-01"),
    ("2024-06-01", "2025-01-01"),
]


def http(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.status, r.read().decode("utf-8", "replace")


def search_phrase(phrase, window, tries=3):
    a, b = window
    q = urllib.parse.quote(phrase)
    for t in range(tries):
        url = (f"{BASE}/api/posts/search?subreddit=LocalLLaMA"
               f"&query={q}&after={a}&before={b}&limit=25&sort_type=created_utc")
        try:
            st, body = http(url)
            data = json.loads(body)
            rows = data.get("data") or []
            return rows, None
        except urllib.error.HTTPError as e:
            msg = ""
            try:
                msg = e.read().decode("utf-8", "replace")[:200]
            except Exception:
                pass
            if e.code == 422 and t < tries - 1:
                time.sleep(8 + 6 * t)
                continue
            return [], f"HTTP {e.code}: {msg}"
        except Exception as e:
            if t < tries - 1:
                time.sleep(6)
                continue
            return [], f"{type(e).__name__}: {e}"
    return [], "exhausted retries"


def main():
    phrases = sys.argv[1:] or ["writes like a human"]
    all_rows = {}
    for ph in phrases:
        rows, err = [], None
        for w in WINDOWS:
            r, e = search_phrase(ph, w)
            rows.extend(r)
            if e and not r:
                err = e
            if len(rows) >= 5:
                break
            time.sleep(4)
        seen = set()
        uniq = []
        for d in rows:
            perm = d.get("permalink") or ""
            if perm.startswith("/"):
                perm = "https://www.reddit.com" + perm
            if perm in seen:
                continue
            seen.add(perm)
            created = d.get("created_utc")
            if isinstance(created, (int, float)) and created > 1e9:
                created = time.strftime("%Y-%m-%d", time.gmtime(created / 1000 if created > 1e12 else created))
            uniq.append({
                "title": d.get("title"),
                "id": d.get("id"),
                "score": d.get("score"),
                "comments": d.get("num_comments"),
                "created": created,
                "author": d.get("author"),
                "url": perm,
                "selftext": (d.get("selftext") or "")[:400],
            })
        all_rows[ph] = {"count": len(uniq), "error": err if not uniq else None, "rows": uniq}
        print(f"=== {ph}: {len(uniq)} rows ({err or 'ok'})", file=sys.stderr)
        for r in uniq[:15]:
            print(f"  - [{r.get('score')} pts, {r.get('comments')} cmts, {r.get('created')}] {r.get('title')}\n    {r.get('url')}", file=sys.stderr)
    print(json.dumps(all_rows, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
