#!/usr/bin/env python3
"""
reddit_cdp_comments.py — fetch a Reddit post + FULL comment tree by driving
the USER'S REAL Brave over CDP :9222 (the one tier that passes Reddit's
network-policy wall — zero automation fingerprint; rides the user's live
internet path, currently Tailscale).

USAGE:
  & "C:\\Program Files\\Python310\\python.exe" reddit_cdp_comments.py "<post url>" \
      --out <html>
Stdout:
  === POST ===
  <body>
  === COMMENTS (N) ===
  <depth-indented> [score] u/author: body
"""
import os
import sys
import time
import atexit
import argparse

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

PORT = 9222


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    s = __import__("socket").socket()
    s.settimeout(2)
    try:
        s.connect(("127.0.0.1", PORT))
    except Exception:
        print("ERROR: CDP :9222 not listening — Brave must be up with the flag",
              file=sys.stderr)
        sys.exit(2)
    finally:
        s.close()

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(f"http://127.0.0.1:{PORT}")
        ctx = browser.contexts[0] if browser.contexts else browser.new_context()
        page = ctx.new_page()
        try:
            page.emulate_media(color_scheme="dark")
        except Exception:
            pass

        def _close():
            try:
                page.close()
            except Exception:
                pass
        atexit.register(_close)

        page.goto(a.url, wait_until="domcontentloaded", timeout=60000)
        html = ""
        for _ in range(25):
            try:
                html = page.content()
            except Exception:
                time.sleep(2)
                continue
            low = html.lower()
            if "shreddit-post" in html or "shreddit-comment" in html:
                break
            if "whoa there" in low or "prove your humanity" in low:
                print(f"STILL GATED (tier: real-brave CDP)", file=sys.stderr)
                if a.out:
                    with open(a.out, "w", encoding="utf-8") as f:
                        f.write(html)
                _close()
                sys.exit(4)
            time.sleep(2)
        try:
            page.wait_for_load_state("networkidle", timeout=25000)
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
            print(f"saved {len(html)} chars -> {a.out}", file=sys.stderr)

        # Expand collapsed threads (bounded).
        for _ in range(8):
            clicked = 0
            for b in page.query_selector_all("faceplate-button, [data-test-id='view-more-button']"):
                try:
                    t = (b.inner_text() or "").lower()
                except Exception:
                    continue
                if "more comment" in t or "continue this thread" in t or "view more" in t:
                    try:
                        b.scroll_into_view_if_needed(timeout=3000)
                        b.click(timeout=5000)
                        clicked += 1
                        time.sleep(2)
                    except Exception:
                        pass
            if clicked == 0:
                break
        try:
            page.wait_for_load_state("networkidle", timeout=20000)
        except Exception:
            pass

        # --- extract via one in-page JS call (faster + depth in one pass) ---
        data = None
        try:
            data = page.evaluate(r"""
            () => {
              const out = {post: null, comments: []};
              const postEl = document.querySelector('shreddit-post');
              if (postEl) {
                const a = postEl.querySelector('a[href*="/u/"]');
                out.post = {author: a ? a.textContent.trim() : '?', text: postEl.innerText};
              }
              const cs = Array.from(document.querySelectorAll('shreddit-comment'));
              for (const c of cs) {
                let depth = 0, n = c.parentElement;
                while (n) { if (n.tagName === 'shreddit-comment') depth++; n = n.parentElement; }
                const au = c.querySelector('[slot="author"], a[href*="/u/"]');
                const sc = c.querySelector('[slot="score"], [data-test-id="score-button"], .score');
                const bd = c.querySelector('[slot="comment"] .mdcontainer') || c.querySelector('[slot="comment"]');
                out.comments.push({
                  depth,
                  author: au ? au.textContent.trim() : '?',
                  score: sc ? sc.textContent.trim() : '',
                  text: bd ? bd.innerText.trim() : ''
                });
              }
              return out;
            }
            """)
        except Exception as e:
            print(f"evaluate failed: {e}", file=sys.stderr)

        if data:
            print("=== POST ===")
            if data.get("post"):
                print(f"u/{data['post']['author']}")
                print((data["post"].get("text") or "").strip()[:30000])
            else:
                print("(no shreddit-post element)")
            rows = [c for c in (data.get("comments") or []) if c.get("text")]
            print(f"=== COMMENTS ({len(rows)} bodies, {len(data.get('comments') or [])} elements) ===")
            for c in rows:
                indent = "  " * min(c["depth"], 6)
                print(f"{indent}[{c['score']}] u/{c['author']}: {c['text'][:4000]}")
        else:
            el = page.query_selector("shreddit-post")
            if el:
                print("=== POST (fallback) ===")
                print(el.inner_text()[:30000])
        _close()


if __name__ == "__main__":
    main()
