#!/usr/bin/env python3
"""Probe multiple SERPs for a query; report reddit-thread link counts.

Usage: python serp_probe.py "query" ["query2" ...]
"""
import re
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
      "Accept": "text/html,application/xhtml+xml", "Accept-Language": "en-US,en;q=0.9"}

ENGINES = [
    ("mojeek", "https://www.mojeek.com/search?q={q}"),
    ("ddg-lite", "https://lite.duckduckgo.com/lite/?q={q}"),
    ("brave", "https://search.brave.com/search?q={q}"),
    ("startpage", "https://www.startpage.com/sp/search?query={q}"),
    ("ecosia", "https://www.ecosia.org/search?q={q}"),
    ("yandex", "https://yandex.com/search/?text={q}"),
]
RED = re.compile(r"reddit\.com/(?:r/[A-Za-z0-9_]+/comments/[a-z0-9]+/[A-Za-z0-9_/-]*|comments/[a-z0-9]+/[A-Za-z0-9_/-]*|r/[A-Za-z0-9_]+/comments/[a-z0-9]+)")
TITLE = re.compile(r"<title>(.*?)</title>", re.S)


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.status, r.geturl(), r.read().decode("utf-8", "replace")


def main():
    queries = sys.argv[1:] or ["test"]
    for q in queries:
        print(f"=== QUERY: {q}")
        qq = urllib.parse.quote(q)
        for name, tpl in ENGINES:
            url = tpl.format(q=qq)
            try:
                status, final, html = get(url)
                links = RED.findall(html)
                uniq = []
                for l in links:
                    u = "https://www.reddit.com/" + l
                    if u not in uniq:
                        uniq.append(u)
                capped = "captcha" if ("captcha" in html.lower() or "unusual traffic" in html.lower() or "whoa there" in html.lower() or "are you a robot" in html.lower()) else ""
                title_m = TITLE.search(html)
                print(f"  [{name}] {status} len={len(html)} reddit={len(uniq)} {capped} title={title_m.group(1)[:70] if title_m else '?'}")
                for u in uniq[:12]:
                    print(f"      {u}")
                if len(uniq) >= 3:
                    break
            except Exception as e:
                print(f"  [{name}] FAIL {type(e).__name__} {str(e)[:90]}")
        time.sleep(1.5)


if __name__ == "__main__":
    main()
