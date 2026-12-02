# YallaShoot livepage crawler: teams + date + stream URLs per page.
# Usage: python yallashoot_pages.py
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

pages = [
    "/livepage/202/5721607",
    "/livepage/202/5721608",
    "/livepage/202/5721609",
    "/livepage/202/5721610",
    "/livepage/202/5721612",
    "/livepage/202/5721613",
    "/livepage/202/5721614",
    "/livepage/202/5721615",
]

for p in pages:
    url = "https://www.yallashoot.com" + p
    try:
        r = requests.get(url, verify=False, timeout=25, headers=H)
        # team names from JSON-LD or visible text
        teams = []
        m = re.search(r'<title>([^<]+)</title>', r.text)
        title = m.group(1).strip() if m else ""
        for pat in (r'"homeTeam"\s*:\s*\{[^}]*"name"\s*:\s*"([^"]+)"',
                    r'"awayTeam"\s*:\s*\{[^}]*"name"\s*:\s*"([^"]+)"'):
            t = re.search(pat, r.text)
            if t:
                teams.append(t.group(1))
        # fallback: visible team divs
        vis = re.findall(r'class="team-name">([^<]+)<', r.text)
        # date
        d = re.findall(r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})', r.text)[:3]
        # streams
        streams = set()
        for pat in (r'https?://[^"\'\s]+\.m3u8[^"\'\s]*',
                    r'https?://[^"\'\s]+\.mp4[^"\'\s]*',
                    r'https?://[^"\'\s]*stream[^"\'\s]*'):
            for s in re.findall(pat, r.text):
                streams.add(s)
        apis = set(re.findall(r'["\'](/api/[^"\']+)', r.text))
        status = re.search(r'(?:matchStatus|status)["\']?\s*[:=]\s*["\']([^"\']+)', r.text)
        print(f"[{p}] {r.status_code} title={title[:70]!r}")
        print(f"    teams(json)={teams} teams(visible)={vis[:4]} date={d}")
        print(f"    status={status.group(1) if status else '?'}")
        if streams:
            for s in list(streams)[:6]:
                print("    STREAM:", s[:160])
        if apis:
            for a in list(apis)[:8]:
                print("    API:", a[:120])
    except Exception as e:
        print(f"[{p}] ERR {type(e).__name__} {str(e)[:120]}")
