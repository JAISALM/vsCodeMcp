# Extract the real WARP Windows installer URL from official pages.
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

for page in (
    "https://www.cloudflare.com/products/warp/",
    "https://www.cloudflare.com/products/warp/download/",
    "https://cloudflareclient.com/warp/download",
):
    try:
        r = requests.get(page, verify=False, timeout=25, headers=H)
        print(f"[{page}] {r.status_code} len={len(r.text)}")
        msis = set(re.findall(r'https?://[^"\'\\s<>]+\.msi[^"\'\\s<>]*', r.text))
        exes = set(re.findall(r'https?://[^"\'\\s<>]+\.exe[^"\'\\s<>]*', r.text))
        rel = set(re.findall(r'["\'](/[^"\'\\s<>]*warp[^"\'\\s<>]*\.(?:msi|exe))["\']', r.text, re.I))
        for u in list(msis)[:10]:
            print("   MSI:", u[:160])
        for u in list(exes)[:10]:
            print("   EXE:", u[:160])
        for u in list(rel)[:10]:
            print("   REL:", u[:160])
        # any 'download' href
        for u in set(re.findall(r'href="([^"]*download[^"]*)"', r.text))[:10]:
            print("   DL-HREF:", u[:160])
    except Exception as e:
        print(f"[{page}] ERR {type(e).__name__} {str(e)[:100]}")
