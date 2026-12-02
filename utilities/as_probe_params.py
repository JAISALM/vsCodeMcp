#!/usr/bin/env python3
"""Read Arctic Shift 4xx error bodies to discover param requirements."""
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36"}
BASE = "https://arctic-shift.photon-reddit.com"

VARIANTS = [
    "/api/posts/search?subreddit=LocalLLaMA&query=human&limit=5",
    "/api/posts/search?subreddit=LocalLLaMA&query=human&limit=5&sort=desc",
    "/api/posts/search?subreddit=LocalLLaMA&query=human&limit=5&after=2025-01-01",
    "/api/posts/search?subreddit=LocalLLaMA&query=human&limit=5&after=20250101&before=20261202",
    "/api/posts/search?subreddit=LocalLLaMA&query=human&limit=5&sort_type=score",
    "/api/posts/search?subreddit=localllama&query=human&limit=5",
]
for v in VARIANTS:
    url = BASE + v
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read().decode("utf-8", "replace")
            print(f"OK  {r.status} {v}\n    {body[:400]}\n")
            break
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(f"ERR {e.code} {v}\n    {body[:400]}\n")
    except Exception as e:
        print(f"EXC {type(e).__name__} {str(e)[:80]} {v}\n")
