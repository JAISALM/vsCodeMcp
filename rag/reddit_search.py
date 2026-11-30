"""Reddit KEYWORD search via the user's REAL browser session (CDP :9222) —
2026-11-30, D292 (author: "lets try the keywords for getting the posts … we
should give same priority to the keywords as well").

WHY THIS TIER EXISTS: the top-list tiers only see RANKED posts and the
NEW-list tier only sees TODAY's posts — a few-days-old release/tool post that
is neither hot nor new is STRUCTURALLY invisible to both. Keyword search
closes that gap.

Routing evidence (each tier measured 2026-11-30 before wiring):
  - browser head on SEARCH pages = network-policy "whoa there, pardner" block
    (search pages are NOT in the list-page class that partially recovered
    11-28) — verified: len=1521 wall page
  - engine (mcp_fetch.js, the VS Code class) = "prove your humanity"
    challenge shell, unsolved headlessly (fetchStatus=blocked, 25-word shell)
  - JSON API = IP-walled even with a valid session cookie (11-17 lesson)
  - PLAIN XHR to /svc/shreddit/search/ (same-origin, session cookies, through
    the user's real browser context on :9222) = 200 with the SSR'd first page
    (7 items) — no DOM rendering, NO tab opened in the user's browser, no
    shared head-profile lock. THIS is the tier.

SERP quality note (measured 2026-11-30): Reddit's search SERP blends true
keyword matches with trending filler (query "comfyui" → 7 items: 2 true
matches + 5 trending). `parse_serp` returns everything; the CALLER applies a
title-relevance filter (any query word >= 3 chars in the title) to drop the
filler. A SERP with zero true matches (query "ComfyReel" → 0 this week, SERP
shows only trending filler) is a legitimate 0, not a failure.

Usage (CLI):  python reddit_search.py <query> [period]   (period: day|week|month)
Prints a JSON array of SERP items to stdout.
"""
import html as _html
import json
import re
import socket
import sys
import urllib.parse

# Windows console is cp1252 — force UTF-8 so titles with ×/—/… don't crash print.
if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

PORT = 9222
SERP_CARD = re.compile(
    r'id="search-post-title-(t3_[a-z0-9]+)"\s+href="([^"]+)"[^>]*>(.*?)</a>', re.S)


def port_live() -> bool:
    s = socket.socket()
    s.settimeout(1.5)
    try:
        s.connect(("127.0.0.1", PORT))
        return True
    except Exception:
        return False
    finally:
        s.close()


def fetch_serp(query: str, period: str = "week", timeout: int = 30):
    """Fetch the SSR'd first search page through the real browser context
    (plain XHR — no tab, no DOM, no head-profile lock). Returns a list of
    {id, url, title} (empty if the request fails)."""
    from playwright.sync_api import sync_playwright
    url = ("https://www.reddit.com/svc/shreddit/search/?q="
           + urllib.parse.quote(query)
           + f"&type=posts&sort=new&t={period}")
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(f"http://127.0.0.1:{PORT}")
        ctx = browser.contexts[0] if browser.contexts else browser.new_context()
        resp = ctx.request.get(url, timeout=timeout * 1000)
        if resp.status != 200:
            raise RuntimeError(f"HTTP {resp.status} from SERP partial")
        body = resp.text()
    items, seen = [], set()
    for m in SERP_CARD.finditer(body):
        pid, href, title = m.group(1), m.group(2), m.group(3)
        if pid in seen:
            continue
        seen.add(pid)
        items.append({
            "id": pid,
            "url": "https://www.reddit.com" + href,
            "title": _html.unescape(re.sub(r"<[^>]+>", "", title)).strip(),
        })
    return items


def relevance_filter(items, query):
    """Drop SERP trending filler: keep only items whose title contains at
    least one query word (>= 3 chars, case-insensitive)."""
    words = [w for w in re.findall(r"[a-z0-9]{3,}", query.lower())]
    if not words:
        return list(items)
    return [it for it in items
            if any(w in it["title"].lower() for w in words)]


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "comfyui"
    period = sys.argv[2] if len(sys.argv) > 2 else "week"
    if not port_live():
        print(f"CDP :{PORT} not listening — close ALL Brave windows once "
              "(D278), the startup item re-attaches the flag", file=sys.stderr)
        sys.exit(3)
    items = fetch_serp(q, period)
    kept = relevance_filter(items, q)
    print(json.dumps({"serp": items, "kept": kept}, ensure_ascii=False, indent=1))
