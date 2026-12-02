# kooora_next_data.py — dig __NEXT_DATA__ + raw HTML for the real API base,
# match ids, league ids, and any VOD/stream URL shapes.
import requests
import urllib3
import re
import json
import sys

urllib3.disable_warnings()
H = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
    ),
}

r = requests.get("https://kooora.com/", verify=False, timeout=25, headers=H)
t = r.text
print("status", r.status_code, "len", len(t))

# 1) any domain containing 'api'
doms = sorted(set(re.findall(r'https?://[a-z0-9.-]*api[a-z0-9.-]*', t)))
print("API DOMAINS:", doms[:20])

# 2) any host names at all (to find backends)
hosts = sorted(set(re.findall(r'https?://([a-z0-9.-]+\.[a-z]{2,})', t)))
print("HOSTS:", hosts[:40])

# 3) extract __NEXT_DATA__
m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', t, re.S)
if m:
    raw = m.group(1)
    print("NEXT_DATA len:", len(raw))
    try:
        data = json.loads(raw)
    except Exception as e:
        print("NEXT_DATA parse fail:", e)
        data = None
    if data is not None:
        with open(r"D:\models\vsCodeMcp\session_tmp\kooora_next_data.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print("saved session_tmp/kooora_next_data.json")
        # walk keys
        def walk(o, path="", depth=0, hits=None):
            if hits is None:
                hits = []
            if depth > 6:
                return hits
            if isinstance(o, dict):
                for k, v in o.items():
                    if any(s in k.lower() for s in ("api", "baseurl", "endpoint", "host", "vod", "stream", "video", "match", "league", "highlight")):
                        sv = str(v)
                        hits.append((path + "/" + k, sv[:120]))
                    walk(v, path + "/" + k, depth + 1, hits)
            elif isinstance(o, list):
                for i, v in enumerate(o[:5]):
                    walk(v, f"{path}[{i}]", depth + 1, hits)
            return hits
        hits = walk(data)
        for p, v in hits[:60]:
            print("KEY:", p, "=", v)
else:
    print("no __NEXT_DATA__ found")

# 4) raw HTML: look for route patterns like /match/12345 or /league/...
pat_match = sorted(set(re.findall(r'/(?:match|league|team|country|competition)/[A-Za-z0-9-]+', t)))
print("ROUTES:", pat_match[:40])

# 5) any .mp4 / m3u8 anywhere in raw
vids = sorted(set(re.findall(r'[A-Za-z0-9:/._-]*(?:m3u8|mp4)[A-Za-z0-9:/._-]*', t)))
print("VIDS:", vids[:20])
