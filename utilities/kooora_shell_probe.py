# kooora_shell_probe.py — scan Kooora's HTML shell for API endpoints,
# match-page patterns, and video URL shapes (plain HTTP, no browser).
import requests
import urllib3
import re
import json

urllib3.disable_warnings()
H = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

BASE = "https://kooora.com"
urls = [
    BASE + "/",
    BASE + "/search?text=arsenal",
    BASE + "/search?query=arsenal",
]
for u in urls:
    try:
        r = requests.get(u, verify=False, timeout=25, headers=H)
        t = r.text
        print(f"=== {u} -> {r.status_code} len={len(t)}")
        # API endpoints
        apis = sorted(set(re.findall(r'["\']((?:/|https?:\/\/)[^"\']{3,80}api[^"\']{0,60})["\']', t)))
        for a in apis[:20]:
            print("   API:", a)
        # match page links
        matches = sorted(set(re.findall(r'href="([^"]*match[^"]*)"', t)))
        for m in matches[:15]:
            print("   MATCH-LINK:", m)
        # video refs
        vids = sorted(set(re.findall(r'["\']([^"\']*(?:m3u8|\.mp4|videoplayback|hls)[^"\']*)["\']', t)))
        for v in vids[:15]:
            print("   VIDEO:", v[:140])
        # next data blob?
        if "__NEXT_DATA__" in t:
            print("   HAS __NEXT_DATA__")
        # search action hints
        for s in sorted(set(re.findall(r'["\']([^"\']{2,60}search[^"\']{0,60})["\']', t)))[:15]:
            print("   SEARCH-HINT:", s)
    except Exception as e:
        print(f"=== {u} ERR {type(e).__name__} {str(e)[:120]}")
