# YallaShoot crawl: EPL league page -> recent Arsenal/Man City match pages.
# Usage: python yallashoot_crawl.py
import requests
import urllib3
import re

urllib3.disable_warnings()
H = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

r = requests.get("https://www.yallashoot.com/type/English%20Premier%20League",
                 verify=False, timeout=25, headers=H)
print("[epl-page]", r.status_code, "len", len(r.text))
links = list(set(re.findall(r'href="(/[^"]+)"', r.text)))
cand = [l for l in links if re.search(r"arsenal|manchester|man-city|mancity", l, re.I)]
print("[match-links]", len(cand))
for c in sorted(cand)[:20]:
    print("   ", c[:150])

# also grab any visible text with team names + dates to confirm recency
for m in re.finditer(r'>([^<>]{0,80}(?:Arsenal|Manchester City|Man City)[^<>]{0,80})<', r.text):
    t = m.group(1).strip()
    if t:
        print("   text:", t[:120])
