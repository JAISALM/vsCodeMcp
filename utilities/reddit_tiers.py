#!/usr/bin/env python3
"""Probe Reddit archive APIs + redlib instances for thread discovery.

Usage: python reddit_tiers.py "search phrase"
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
RED_URL = re.compile(r"reddit\.com/(?:r/[A-Za-z0-9_]+/)?comments/[a-z0-9]+/[A-Za-z0-9_/-]*")


def get(url, headers=None, timeout=25):
    h = dict(UA)
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", "replace")


def pullpush(phrase):
    q = urllib.parse.quote(f'"{phrase}"')
    url = (f"https://api.pullpush.io/api/search_submissions?subreddit=LocalLLaMA"
           f"&title={urllib.parse.quote(phrase)}&size=25&sort=desc")
    st, body = get(url)
    try:
        data = json.loads(body)
    except Exception:
        return st, None, body[:200]
    rows = (data.get("data") or [])
    out = []
    for d in rows:
        out.append({
            "title": d.get("title"),
            "id": d.get("id"),
            "created": time.strftime("%Y-%m-%d", time.gmtime((d.get("created_utc") or 0) / 1000)) if d.get("created_utc") else None,
            "score": d.get("score"),
            "url": f"https://www.reddit.com{d.get('permalink','')}",
            "selftext": (d.get("selftext") or "")[:300],
        })
    return st, out, None


def arctic(phrase):
    url = (f"https://arctic-shift.photon-reddit.com/api/search/posts?q={urllib.parse.quote(phrase)}&limit=25")
    st, body = get(url)
    try:
        data = json.loads(body)
    except Exception:
        return st, None, body[:200]
    rows = data.get("data") or []
    out = []
    for d in rows:
        out.append({
            "title": d.get("title"),
            "id": d.get("id"),
            "score": d.get("score"),
            "url": d.get("permalink") or (f"https://www.reddit.com{d.get('permalink','')}" if str(d.get("permalink","")).startswith("/") else (d.get("permalink") or "")),
            "selftext": (d.get("selftext") or "")[:300],
        })
    return st, out, None


def redlib_probe(phrase):
    bases = [
        "https://redlib.catsarch.com",
        "https://redlib.privacyredirect.com",
        "https://redlib.nezumi.party",
        "https://red.ngn.tf",
        "https://redlib.tux.pizza",
        "https://redlib.r4fo.com",
        "https://libreddit.bus-hit.me",
    ]
    q = urllib.parse.quote(phrase)
    for b in bases:
        try:
            st, html = get(f"{b}/r/LocalLLaMA/search?q={q}&restrict_sr=on&sort=relevance")
            links = []
            for m in re.finditer(r'href="(/r/[A-Za-z0-9_]+/comments/[^"]+)"', html):
                u = b + m.group(1)
                if u not in links:
                    links.append(u)
            if len(links) >= 2:
                return b, st, links
        except Exception as e:
            print(f"  redlib {b}: {type(e).__name__} {str(e)[:60]}", file=sys.stderr)
    return None, None, []


def main():
    phrase = sys.argv[1] if len(sys.argv) > 1 else "writes like a human"
    print(f"=== PHRASE: {phrase}")
    for name, fn in (("pullpush", lambda: pullpush(phrase)), ("arctic-shift", lambda: arctic(phrase))):
        try:
            st, rows, err = fn()
            if rows:
                print(f"[{name}] {st} -> {len(rows)} rows")
                for r in rows[:25]:
                    print(f"  - {r.get('score')} | {r.get('title')} | {r.get('created')} | {r.get('url')}")
                    if r.get("selftext"):
                        print(f"    txt: {r['selftext'][:200]}")
            else:
                print(f"[{name}] {st} -> 0 rows err={err}")
        except Exception as e:
            print(f"[{name}] FAIL {type(e).__name__} {str(e)[:90]}")
        time.sleep(1)
    b, st, links = redlib_probe(phrase)
    print(f"[redlib] {b} {st} -> {len(links)} links")
    for l in links[:20]:
        print(f"  - {l}")


if __name__ == "__main__":
    main()
