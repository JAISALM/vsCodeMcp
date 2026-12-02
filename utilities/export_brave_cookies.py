# Export YouTube (and optional domains) cookies from the LIVE Brave via CDP :9222
# -> Netscape cookies.txt for yt-dlp. No browser restart needed.
# Usage: python export_brave_cookies.py <out.txt>
import sys
import time

OUT = sys.argv[1] if len(sys.argv) > 1 else r"D:\models\shorts\tactical\footage\yt_cookies.txt"

from playwright.sync_api import sync_playwright

URLS = [
    "https://www.youtube.com/",
    "https://youtube.com/",
    "https://m.youtube.com/",
]

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
    ctx = browser.contexts[0]
    cookies = ctx.cookies(URLS)
    print(f"[cookies] {len(cookies)} cookies for youtube domains")
    names = [c["name"] for c in cookies]
    for k in ("login", "SAPISID", "SID", "__Secure-1PSID", "VISITOR_INFO1_LIVE", "PREF", "CONSENT"):
        if k in names:
            print(f"  key present: {k}")
    lines = ["# Netscape HTTP Cookie File", "# Exported from live Brave via CDP :9222"]
    for c in cookies:
        dom = c.get("domain", "")
        flag = "TRUE" if dom.startswith(".") else "FALSE"
        path = c.get("path", "/")
        secure = "TRUE" if c.get("secure") else "FALSE"
        exp = c.get("expires", -1)
        exp = str(int(exp)) if exp and exp > 0 else "0"
        name = c.get("name", "")
        val = c.get("value", "")
        lines.append(f"{dom}\t{flag}\t{path}\t{secure}\t{exp}\t{name}\t{val}")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"[out] wrote {OUT}")
    browser.close()
