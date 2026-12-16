#!/usr/bin/env python3
"""
reddit_cdp_tab.py — drive an ALREADY-OPEN Reddit tab in the user's real Brave
(over CDP :9222) with raw DevTools Protocol + websocket-client. No Playwright
(its connect_over_cdp setup hangs on this machine), no new tab, no cookie
management. The user already has the post open (2026-12-16), so this reads
straight from their live, unblocked session.

USAGE:
  & "C:\Program Files\Python310\python.exe" reddit_cdp_tab.py <url-substring> \
      --out session_tmp\reddit_qwen4_data.json
Stdout: human-readable post + comment dump.
"""
import json
import sys
import time
import argparse
import urllib.request

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

EXTRACT_JS = r"""
(() => {
  const out = {title: document.title, url: location.href, post: null,
               comments: [], moreButtons: 0};
  const postEl = document.querySelector('shreddit-post');
  if (postEl) {
    const a = postEl.querySelector('a[href*="/u/"]');
    out.post = {author: a ? a.textContent.trim() : '?',
                text: (postEl.innerText || '').slice(0, 40000)};
  }
  for (const c of document.querySelectorAll('shreddit-comment')) {
    let depth = 0, n = c.parentElement;
    while (n) { if (n.tagName === 'shreddit-comment') depth++; n = n.parentElement; }
    const au = c.querySelector('[slot="author"], a[href*="/u/"]');
    const sc = c.querySelector('[slot="score"], [data-test-id="score-button"]');
    const bd = c.querySelector('[slot="comment"] .mdcontainer') || c.querySelector('[slot="comment"]');
    out.comments.push({depth, author: au ? au.textContent.trim() : '?',
                       score: sc ? sc.textContent.trim() : '',
                       text: bd ? bd.innerText.trim() : ''});
  }
  for (const b of document.querySelectorAll('faceplate-button, [data-test-id="view-more-button"]')) {
    const t = (b.textContent || '').toLowerCase();
    if (t.includes('more comment') || t.includes('continue this thread') || t.includes('view more'))
      out.moreButtons++;
  }
  return out;
})()
"""

CLICK_MORE_JS = r"""
(() => {
  let n = 0;
  for (const b of document.querySelectorAll('faceplate-button, [data-test-id="view-more-button"]')) {
    const t = (b.textContent || '').toLowerCase();
    if (t.includes('more comment') || t.includes('continue this thread') || t.includes('view more')) {
      b.scrollIntoView({block: 'center'}); b.click(); n++;
    }
  }
  return n;
})()
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url_sub", help="substring to match against the tab URL")
    ap.add_argument("--out", default=None)
    ap.add_argument("--max-expand", type=int, default=5)
    a = ap.parse_args()

    targets = json.load(urllib.request.urlopen(
        "http://127.0.0.1:9222/json/list", timeout=5))
    match = None
    for t in targets:
        if a.url_sub in (t.get("url") or "") and t.get("type") == "page":
            match = t
            break
    if not match:
        print("ERROR: no open tab matches; open tabs:", file=sys.stderr)
        for t in targets:
            print("  -", t.get("title"), "|", t.get("url"), file=sys.stderr)
        sys.exit(2)
    ws_url = match["webSocketDebuggerUrl"]
    print(f"attached: {match.get('title')}", file=sys.stderr)

    import websocket
    ws = websocket.create_connection(ws_url, timeout=60)

    _id = [0]
    def call(method, params=None):
        _id[0] += 1
        mid = _id[0]
        ws.send(json.dumps({"id": mid, "method": method,
                            "params": params or {}}))
        deadline = time.time() + 60
        while time.time() < deadline:
            try:
                ws.settimeout(max(0.5, deadline - time.time()))
                raw = ws.recv()
            except websocket.WebSocketTimeoutException:
                continue
            msg = json.loads(raw)
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})
        raise RuntimeError(f"{method}: timeout")

    data = None
    for round_no in range(a.max_expand + 1):
        res = call("Runtime.evaluate", {
            "expression": EXTRACT_JS, "returnByValue": True, "awaitPromise": False})
        data = (res.get("result") or {}).get("value")
        if not data:
            raise RuntimeError("extract returned nothing")
        print(f"round {round_no}: comments={len(data['comments'])} "
              f"moreButtons={data['moreButtons']}", file=sys.stderr)
        if data["moreButtons"] == 0 or round_no == a.max_expand:
            break
        try:
            call("Runtime.evaluate", {"expression": CLICK_MORE_JS,
                                      "returnByValue": True})
        except Exception as e:
            print(f"click-more failed: {e}", file=sys.stderr)
            break
        time.sleep(2.5)

    ws.close()

    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print(f"saved -> {a.out}", file=sys.stderr)

    print("=== POST ===")
    print(f"TITLE: {data.get('title')}")
    if data.get("post"):
        print(f"AUTHOR: u/{data['post']['author']}")
        print(data["post"]["text"].strip())
    else:
        print("(no shreddit-post element found)")
    rows = [c for c in data.get("comments", []) if c.get("text")]
    print(f"\n=== COMMENTS ({len(rows)} bodies / {len(data.get('comments', []))} elements) ===")
    for c in rows:
        indent = "  " * min(c["depth"], 6)
        print(f"{indent}[{c['score']}] u/{c['author']}: {c['text'][:5000]}")


if __name__ == "__main__":
    main()
