# mixdrop_play.py — click the mixdrop "Play Video" button in the LIVE Brave,
# monitor the network for the real media file, and report the URL.
# Usage: python mixdrop_play.py <embed_url> [out_base]
import json
import os
import sys
import time
import urllib.request
import websocket  # websocket-client

CDP = "http://127.0.0.1:9222"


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
    out_base = sys.argv[2] if len(sys.argv) > 2 else "out"
    tab_info = cdp_put(f"/json/new?{url}")
    tab = Tab(tab_info)
    seen = set()
    try:
        tab.call("Network.enable")
        time.sleep(6)
        # click the play button (try a few selectors/texts)
        clicked = tab.js("""
        (() => {
          const cands = Array.from(document.querySelectorAll('button, a, div, span, p'));
          let b = cands.find(e => /play\\s*video|\\bplay\\b/i.test((e.innerText||'').trim()) && (e.innerText||'').trim().length < 30);
          if (!b) b = document.querySelector('button');
          if (!b) return 'NO_BUTTON';
          b.click();
          return 'CLICKED: ' + (b.innerText||b.textContent||'').trim().slice(0,50);
        })()
        """, 30)
        print("[click]", clicked)
        # watch for the media url for up to ~60s
        end = time.time() + 60
        found = None
        tab.ws.settimeout(5.0)
        while time.time() < end:
            try:
                msg = json.loads(tab.ws.recv())
            except (TimeoutError, websocket.WebSocketTimeoutException):
                # also probe the video element
                st = tab.js("""
                (() => { const v = document.querySelector('video');
                return v ? (v.currentSrc || v.src || '') : ''; })()
                """, 10)
                if st and ("mp4" in st or "m3u8" in st or "http" in st):
                    found = st
                    break
                continue
            method = msg.get("method")
            params = msg.get("params", {})
            if method in ("Network.requestWillBeSent", "Network.responseReceived"):
                u = (params.get("request") or {}).get("url", "")
                if u and u not in seen:
                    seen.add(u)
                    low = u.lower()
                    if any(k in low for k in (".mp4", ".m3u8", "video", "stream", "hls", ".ts?")) \
                            and "recaptcha" not in low and "gstatic" not in low:
                        print("[net]", u[:160])
                        if any(k in low for k in (".mp4", ".m3u8")):
                            found = u
                            break
        if not found:
            st = tab.js("""
            (() => { const v = document.querySelector('video');
            return v ? (v.currentSrc || v.src || '') : ''; })()
            """, 15)
            found = st or None
        print("FOUND_URL:", found)
        with open(out_base + "_url.txt", "w", encoding="utf-8") as f:
            f.write(found or "")
        return 0 if found else 1
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
