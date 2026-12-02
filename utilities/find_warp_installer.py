# Find the real Cloudflare WARP Windows installer URL.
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
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

# 1) Pull the download page and hunt for installer URLs / API endpoints
for page in ("https://cloudflareclient.com/warp/download",
             "https://cloudflareclient.com/warp/download/windows",
             "https://www.cloudflare.com/products/warp/download/"):
    try:
        r = requests.get(page, verify=False, timeout=25, headers=H)
        urls = set(re.findall(r'https?://[^"\'\s<>]+\.(?:msi|exe|dmg|deb|rpm)[^"\'\s<>]*', r.text))
        apis = set(re.findall(r'https?://[^"\'\s<>]*(?:api|download|installer|warp)[^"\'\s<>]*', r.text))
        print(f"[{page}] {r.status_code} len={len(r.text)}")
        for u in list(urls)[:12]:
            print("   URL:", u[:150])
        for a in list(apis)[:15]:
            print("   API:", a[:150])
    except Exception as e:
        print(f"[{page}] ERR {type(e).__name__}")

# 2) Try known CDN patterns with HEAD
candidates = [
    "https://www.cloudflare.com/files/warp/WARP-Windows-x64.msi",
    "https://www.cloudflare.com/files/warp/WARP-Windows-x64.exe",
    "https://cloudflareclient.com/files/warp/WARP-Windows-x64.msi",
    "https://static.cloudflare.com/files/warp/WARP-Windows-x64.msi",
    "https://www.cloudflare.com/files/warp/windows/WARP-Windows-x64.msi",
    "https://www.cloudflare.com/warp/WARP-Windows-x64.msi",
    "https://cloudflareclient.com/warp/WARP-Windows-x64.msi",
]
print("\n--- HEAD probes ---")
for u in candidates:
    try:
        r = requests.head(u, verify=False, timeout=15, headers=H, allow_redirects=True)
        cl = r.headers.get("Content-Length", "?")
        print(f"{r.status_code}  {cl:>10}  {u}")
    except Exception as e:
        print(f"ERR  {type(e).__name__}  {u}")
