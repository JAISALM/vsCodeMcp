#!/usr/bin/env python3
"""Find Arctic Shift API endpoint paths from its homepage HTML/JS."""
import re
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


d = get("https://arctic-shift.photon-reddit.com/")
pats = set(re.findall(r"/api/[a-zA-Z0-9_/\-{}$.]+", d))
print("API paths found:", sorted(pats)[:60])
srcs = re.findall(r"src=\"([^\"]+\.js)\"", d)
print("JS files:", srcs[:15])
# look for api docs hint
m = re.findall(r"[Aa]pi[^<>{}]{0,80}", d)
seen = []
for x in m[:30]:
    if x not in seen:
        seen.append(x)
print("Mentions:")
for x in seen:
    print("  ", x[:120])
