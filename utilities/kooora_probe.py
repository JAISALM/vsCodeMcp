# Kooora probe: find Arsenal vs Manchester City (2026-11-29) match page + VOD link.
# Usage: python kooora_probe.py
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
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

def get(u, **kw):
    return requests.get(u, verify=False, timeout=25, headers=H, **kw)

# 1) Try the EPL league page (kooora league id for EPL is commonly 42)
for league_id in ("42", "5653", "eng-premier-league-42"):
    u = f"https://www.kooora.com/leagues/{league_id}"
    try:
        r = get(u)
        print(f"[league {league_id}] {r.status_code} len {len(r.text)}")
        if r.status_code == 200 and len(r.text) > 50000:
            break
    except Exception as e:
        print(f"[league {league_id}] ERR {type(e).__name__}")

# 2) site search for the fixture
try:
    r = get("https://www.kooora.com/search?text=Arsenal%20Manchester%20City")
    print("[search]", r.status_code, "len", len(r.text))
    hits = re.findall(r'href="(/matches/[^"]+)"', r.text)
    print("   match hits:", list(set(hits))[:15])
except Exception as e:
    print("[search] ERR", type(e).__name__)

# 3) match page pattern: /matches/<slug> — look on league page
try:
    hits = re.findall(r'href="(/matches/[^"]+)"', r.text if r.status_code == 200 else "")
    print("[league-match-links]", len(set(hits)))
    for h in list(set(hits))[:20]:
        print("   ", h[:140])
except Exception as e:
    print("[league-match-links] ERR", type(e).__name__)
