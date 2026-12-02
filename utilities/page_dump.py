# page_dump.py — open ANY url in the author's LIVE Brave (CDP :9222), wait,
# dump visible text + links. The D202 top tier: his real session/fingerprint.
# Usage: python page_dump.py <url> [wait_seconds] [max_chars]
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
    url = sys.argv[1]
    wait_s = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
    max_chars = int(sys.argv[3]) if len(sys.argv) > 3 else 8000
    tab_info = cdp_put(f"/json/new?{url}")
    tab = Tab(tab_info)
    try:
        time.sleep(wait_s)
        data = tab.js("""
        (() => {
          const text = (document.body && document.body.innerText || '').trim();
          const links = [];
          const seen = new Set();
          document.querySelectorAll('a[href]').forEach(a => {
            const h = a.href || '';
            if (h && !seen.has(h)) { seen.add(h); links.push(h); }
          });
          return {title: document.title, url: location.href,
                  text: text, links: links.slice(0, 120)};
        })()
        """, 40)
        data["text"] = (data.get("text") or "")[:max_chars]
        print(json.dumps(data, ensure_ascii=False)[: max_chars + 6000])
        return 0
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
