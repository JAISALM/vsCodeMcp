# mixdrop_probe.py — open a footballorgin/mixdrop video page in the LIVE Brave,
# extract the real video URL(s) (mp4/m3u8) from player JS, <source> tags, scripts.
# Usage: python mixdrop_probe.py <url> [wait_s]
import json
import sys
import time
import re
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
    wait_s = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
    tab_info = cdp_put(f"/json/new?{url}")
    tab = Tab(tab_info)
    try:
        time.sleep(wait_s)
        raw = tab.js("""
        (() => {
          const out = {
            title: document.title,
            url: location.href,
            body_text: (document.body ? document.body.innerText : '').slice(0, 2500),
            sources: [],
            scripts_inline: [],
            scripts_src: [],
            iframes: [],
          };
          document.querySelectorAll('video, video source, embed, object').forEach(e => {
            out.sources.push((e.tagName + ' ' + (e.src || e.currentSrc || e.data || '')).slice(0, 400));
          });
          document.querySelectorAll('iframe').forEach(e => out.iframes.push((e.src || '').slice(0, 300)));
          document.querySelectorAll('script').forEach(s => {
            if (s.src) { out.scripts_src.push(s.src.slice(0, 300)); return; }
            const t = s.textContent || '';
            if (t && t.length < 200000) out.scripts_inline.push(t);
          });
          return out;
        })()
        """, 40)
        blob = "\n@@@\n".join(raw.get("scripts_inline", []))
        pats = set(re.findall(r'https?://[^\s"\'<>\\]+?\.(?:mp4|m3u8|mp3|webm|ts)(?:\?[^"\']*?)?', blob))
        pats |= set(re.findall(r'https?://[^\s"\'<>\\]*?(?:hls|stream|video|player)[^\s"\'<>\\]*', blob))
        raw["video_candidates"] = sorted(pats)[:40]
        # also scan the whole HTML
        html = tab.js("document.documentElement.outerHTML", 40) or ""
        hpats = set(re.findall(r'https?://[^\s"\'<>\\]+?\.(?:mp4|m3u8)(?:\?[^"\']*?)?', html))
        raw["html_video_candidates"] = sorted(hpats)[:40]
        raw["html_len"] = len(html)
        del raw["scripts_inline"]
        print(json.dumps(raw, ensure_ascii=False, indent=1)[:14000])
        return 0
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
