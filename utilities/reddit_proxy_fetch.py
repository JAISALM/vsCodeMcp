#!/usr/bin/env python3
"""
reddit_proxy_fetch.py — Reddit page fetch through the local egress proxy.

WHY THIS EXISTS
  2026-12-16: direct WAN from this host is DOWN (system DNS times out on
  every resolver, TCP 443 to 1.1.1.1 times out) but the IPv4 egress proxy
  127.0.0.1:8888 is UP and reaches reddit (HTTP 200, JS-challenge shell —
  the browser still has to execute it). So the standing browser-head tier
  (reddit_browser_fetch.py) must launch Chromium WITH --proxy-server to
  get any network at all.

USAGE
  "C:\\Program Files\\Python310\\python.exe" reddit_proxy_fetch.py "<post url>" \
      --out <html> [--text] [--proxy 127.0.0.1:8888]

Outputs (stdout):
  POST: <body text>
  COMMENTS (N):
  [score] u/author (depth D): body
  ...
Saves the rendered HTML to --out.
"""
import os
import re
import sys
import time
import argparse

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

CHROME = r"C:\Users\user\AppData\Local\ms-playwright\chromium-1234\chrome-win64\chrome.exe"
PROFILE = os.path.expanduser(r"~\.dsh\fetch_creds\browser_profile")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")


def is_gated(html: str) -> bool:
    head = html[:30000].lower()
    if "reddit - prove your humanity" in head:
        return True
    if "prove your humanity" in head:
        return "shreddit-post" not in html
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out", default=None)
    ap.add_argument("--text", action="store_true")
    ap.add_argument("--proxy", default="127.0.0.1:8888")
    a = ap.parse_args()

    if not os.path.exists(CHROME):
        print(f"ERROR: Chromium not found at {CHROME}", file=sys.stderr)
        sys.exit(2)

    from playwright.sync_api import sync_playwright
    os.makedirs(PROFILE, exist_ok=True)

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE,
            executable_path=CHROME,
            headless=True,
            proxy={"server": a.proxy},
            args=["--disable-blink-features=AutomationControlled"],
            user_agent=UA,
            viewport={"width": 1366, "height": 900},
        )
        # session cookie (same pattern as reddit_browser_fetch.py)
        cookie = os.environ.get("REDDIT_SESSION_COOKIE", "")
        if not cookie:
            try:
                import winreg
                k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment")
                cookie = winreg.QueryValueEx(k, "REDDIT_SESSION_COOKIE")[0]
                winreg.CloseKey(k)
            except Exception:
                cookie = ""
        if cookie:
            for dom in (".reddit.com", ".old.reddit.com", ".redditmedia.com"):
                try:
                    ctx.add_cookies([{"name": "reddit_session", "value": cookie,
                                      "domain": dom, "path": "/"}])
                except Exception as e:
                    print(f"cookie add failed {dom}: {e}", file=sys.stderr)
            print(f"session cookie injected ({len(cookie)} chars)", file=sys.stderr)
        else:
            print("WARNING: REDDIT_SESSION_COOKIE not found — anonymous", file=sys.stderr)

        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(a.url, wait_until="domcontentloaded", timeout=60000)

        html = ""
        for _ in range(30):
            try:
                html = page.content()
            except Exception:
                time.sleep(2)
                continue
            if not is_gated(html):
                break
            time.sleep(2)
        try:
            page.wait_for_load_state("networkidle", timeout=30000)
        except Exception:
            pass
        try:
            html = page.content()
        except Exception:
            pass

        if a.out:
            d = os.path.dirname(a.out)
            if d:
                os.makedirs(d, exist_ok=True)
            with open(a.out, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"saved {len(html)} bytes -> {a.out}", file=sys.stderr)

        if is_gated(html):
            print("STILL GATED", file=sys.stderr)
            ctx.close()
            sys.exit(3)

        # Expand collapsed threads: click every "view more comments" /
        # "continue this thread" button until none are left (bounded).
        for _ in range(6):
            buttons = page.query_selector_all("faceplate-button, [data-test-id='view-more-button']")
            clicked = 0
            for b in buttons:
                try:
                    t = (b.inner_text() or "").lower()
                except Exception:
                    continue
                if "more comment" in t or "continue this thread" in t or "view more" in t:
                    try:
                        b.scroll_into_view_if_needed(timeout=3000)
                        b.click(timeout=5000)
                        clicked += 1
                        time.sleep(1.5)
                    except Exception:
                        pass
            if clicked == 0:
                break
        try:
            page.wait_for_load_state("networkidle", timeout=20000)
        except Exception:
            pass

        if a.text:
            # --- post body ---
            post_el = page.query_selector("shreddit-post")
            if post_el:
                try:
                    body = post_el.inner_text()
                except Exception:
                    body = ""
            else:
                main_el = page.query_selector("main")
                body = main_el.inner_text() if main_el else html[:4000]
            print("=== POST ===")
            print(body.strip()[:20000])

            # --- comments: walk shreddit-comment tree in DOM order ---
            rows = []
            comments = page.query_selector_all("shreddit-comment")
            print(f"=== COMMENTS ({len(comments)} elements) ===", file=sys.stderr)
            for c in comments:
                try:
                    author_el = c.query_selector('[slot="author"], .author, a[href*="/u/"]')
                    author = author_el.inner_text().strip() if author_el else "?"
                    body_el = c.query_selector('[slot="comment"] .mdcontainer, [slot="comment"]')
                    body = body_el.inner_text().strip() if body_el else ""
                    score_el = c.query_selector('[slot="score"], .score, button[data-test-id="score-button"]')
                    score = score_el.inner_text().strip() if score_el else ""
                    # depth: count shreddit-comment ancestors
                    depth = 0
                    node = c.evaluate_handle("el => el.parentElement")
                    while node:
                        tag = node.evaluate("el => el ? el.tagName : ''").lower()
                        if tag == "shreddit-comment":
                            depth += 1
                        if tag in ("", "body", "html"):
                            break
                        node = node.evaluate_handle("el => el ? el.parentElement : null")
                    if body:
                        rows.append((depth, score, author, body))
                except Exception:
                    continue
            for depth, score, author, body in rows:
                indent = "  " * min(depth, 6)
                print(f"{indent}[{score}] u/{author}: {body[:3000]}")
            print(f"=== EXTRACTED {len(rows)} comment bodies ===", file=sys.stderr)
        ctx.close()


if __name__ == "__main__":
    main()
