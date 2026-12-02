# x_cdp_fetch.py — read an X/Twitter post via the author's LIVE Brave (CDP :9222).
# Top D202 tier: his real session renders what no anonymous tier can.
# Usage: python x_cdp_fetch.py <url-or-postid>
import json
import sys
import time
import urllib.request
import websocket  # websocket-client

CDP = "http://127.0.0.1:9222"


def cdp_get(path):
    with urllib.request.urlopen(CDP + path, timeout=10) as r:
        return json.loads(r.read().decode())


def cdp_put(path):
    req = urllib.request.Request(CDP + path, method="PUT")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())


class Tab:
    def __init__(self, info):
        self.id = info["id"]
        self.ws_url = info["webSocketDebuggerUrl"]
        self.ws = websocket.create_connection(self.ws_url, timeout=30)
        self._id = 0

    def call(self, method, params=None, timeout=30):
        self._id += 1
        mid = self._id
        self.ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        end = time.time() + timeout
        self.ws.settimeout(5.0)
        while time.time() < end:
            try:
                msg = json.loads(self.ws.recv())
            except (TimeoutError, websocket.WebSocketTimeoutException):
                continue
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})
        raise TimeoutError(method)

    def js(self, expr, timeout=30):
        r = self.call("Runtime.evaluate", {
            "expression": expr,
            "returnByValue": True,
            "awaitPromise": True,
        }, timeout)
        res = r.get("result", {})
        if "value" in res:
            return res["value"]
        raise RuntimeError(f"js eval: {r}")

    def close(self):
        try:
            self.ws.close()
        except Exception:
            pass
        try:
            urllib.request.urlopen(CDP + f"/json/close/{self.id}", timeout=5)
        except Exception:
            pass


def main():
    target = sys.argv[1]
    if not target.startswith("http"):
        target = f"https://x.com/i/status/{target}"
    # resolve mobile-free url
    target = target.replace("twitter.com", "x.com")
    tab_info = cdp_put(f"/json/new?{target}")
    tab = Tab(tab_info)
    try:
        # X is heavy JS — give it time
        time.sleep(9)
        for _ in range(6):
            n = tab.js("document.querySelectorAll('article').length", 10)
            if n:
                break
            time.sleep(2)
        data = tab.js("""
        (() => {
          const out = {articles: [], links: []};
          document.querySelectorAll('article').forEach(a => {
            const t = (a.innerText || '').trim();
            if (t) out.articles.push(t.slice(0, 4000));
          });
          const seen = new Set();
          document.querySelectorAll('a[href]').forEach(a => {
            const h = a.href || '';
            if (h && !h.startsWith('https://x.com/i/') &&
                !h.includes('/settings') && !h.includes('/i/') &&
                !seen.has(h)) {
              seen.add(h);
              out.links.push(h);
            }
          });
          out.title = document.title;
          return out;
        })()
        """, 30)
        print(json.dumps(data, ensure_ascii=False, indent=1)[:12000])
        return 0
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
