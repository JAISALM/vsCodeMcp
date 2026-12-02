# Footballia match hunter: team page -> match page -> video/stream URLs.
# Usage: python footballia_match_hunter.py <team-page-slug> <opponent-substr>
import requests
import urllib3
import re
import sys

urllib3.disable_warnings()
H = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

team_slug = sys.argv[1] if len(sys.argv) > 1 else "arsenal-fc"
opponent = sys.argv[2] if len(sys.argv) > 2 else "manchester"

r = requests.get(
    f"https://www.footballia.net/teams/{team_slug}", verify=False, timeout=25, headers=H
)
print("[home-team]", r.status_code, "len", len(r.text))
links = re.findall(r'href="(/matches/[^"]+)"', r.text)
cand = []
for l in set(links):
    if re.search(opponent, l, re.I):
        cand.append(l)
cand.sort(key=len)
print("[candidates]", len(cand))
for c in cand[:12]:
    print("   ", c[:150])

if not cand:
    sys.exit(0)

# Pick the most likely (shortest slug usually = no year suffix; show all, try first 3)
seen = set()
for c in cand[:3]:
    if c in seen:
        continue
    seen.add(c)
    url = "https://www.footballia.net" + c
    try:
        rm = requests.get(url, verify=False, timeout=25, headers=H)
        print("[match-page]", rm.status_code, "len", len(rm.text), url[:120])
        title = re.search(r"<title>([^<]+)</title>", rm.text)
        if title:
            print("   title:", title.group(1).strip()[:120])
        # video / stream urls
        for pat in (r'https?://[^"\s]+\.mp4[^"\s]*',
                    r'https?://[^"\s]+\.m3u8[^"\s]*',
                    r'["\']([^"\']*media[^"\']*\.mp4[^"\']*)',
                    r'["\']([^"\']*stream[^"\']*\.mp4[^"\']*)',
                    r'["\']([^"\']*hls[^"\']*)'):
            hits = list(set(re.findall(pat, rm.text)))
            if hits:
                print(f"   [{pat[:30]}] {len(hits)} hits")
                for h in hits[:6]:
                    print("      ", h[:160])
        # watch / player links
        for l2 in list(set(re.findall(r'href="([^"]*(?:watch|player|video)[^"]*)"', rm.text)))[:10]:
            print("   page-link:", l2[:140])
        # any embedded json with src
        for j in re.findall(r'(?:src|source|url|file)["\']?\s*[:=]\s*["\']([^"\']{10,160})["\']', rm.text)[:10]:
            print("   key-val:", j[:160])
    except Exception as e:
        print("[match-page] ERR", type(e).__name__, str(e)[:150])
