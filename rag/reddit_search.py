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
SERP_CURSOR = re.compile(r'cursor=([A-Za-z0-9_,:\-]+)')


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


def fetch_serp(query: str, period: str = "week", timeout: int = 30, pages: int = 3):
    """Fetch the SSR'd search page(s) through the real browser context
    (plain XHR — no tab, no DOM, no head-profile lock). Returns a list of
    {id, url, sub, title} (empty if the request fails).

    NOTE: the SERP is GLOBAL (Reddit's search) — the `subreddit=` query param
    is silently ignored (measured 2026-11-30: identical results with/without
    scope; sub-search pages hydrate results client-side via non-capturable
    partials). Sub-scoping is therefore done CLIENT-SIDE via `scope_filter`
    (each card's href carries its subreddit).

    PAGES (2026-11-30 D294): each page carries ~6-7 cards; a `cursor=...`
    continuation is embedded in the SSR. The global ranking is dominated by
    high-activity subs, so page 1 alone often contains ZERO items from the
    author's usual subs (measured: 5 of 6 terms had 0 in-scope on page 1) —
    follow the cursor for `pages` total (4 s between pages, no bursts)."""
    from playwright.sync_api import sync_playwright
    base = ("https://www.reddit.com/svc/shreddit/search/?q="
            + urllib.parse.quote(query)
            + f"&type=posts&sort=new&t={period}")
    import time
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(f"http://127.0.0.1:{PORT}")
        ctx = browser.contexts[0] if browser.contexts else browser.new_context()
        items, seen = [], set()
        url = base
        for _page in range(max(1, pages)):
            resp = ctx.request.get(url, timeout=timeout * 1000)
            if resp.status != 200:
                break
            body = resp.text()
            for m in SERP_CARD.finditer(body):
                pid, href, title = m.group(1), m.group(2), m.group(3)
                if pid in seen:
                    continue
                seen.add(pid)
                sm = re.match(r"/r/([^/]+)/", href)
                items.append({
                    "id": pid,
                    "url": "https://www.reddit.com" + href,
                    "sub": sm.group(1) if sm else "",
                    "title": _html.unescape(re.sub(r"<[^>]+>", "", title)).strip(),
                })
            cm = SERP_CURSOR.search(body)
            if not cm:
                break
            url = base + f"&cursor={cm.group(1)}"
            if _page < max(1, pages) - 1:
                time.sleep(4)  # pacing between pages (depth-tier rule)
    return items


def scope_filter(items, scope):
    """Keep only items whose subreddit is in `scope` (case-insensitive).
    2026-11-30 D294 (author: "for reddit, we dont need to go further beyond
    the usual subreddits"): the SERP is global, so this is how the tier stays
    within the author's usual subs (config `reddit_search_scope`)."""
    if not scope:
        return list(items)
    allowed = {s.lower() for s in scope}
    return [it for it in items if it.get("sub", "").lower() in allowed]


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
