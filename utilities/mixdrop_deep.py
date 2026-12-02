# mixdrop_deep.py — deep-dive the mixdrop player after clicking Play:
# log ALL network requests, inspect video element, iframes, and player JS state.
import json
import os
import sys
import time
import urllib.request
import websocket  # websocket-client

CDP = "http://127.0.0.1:9222"
OUTDIR = r"D:\models\shorts\tactical\session_tmp"
os.makedirs(OUTDIR, exist_ok=True)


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
    tab_info = cdp_put(f"/json/new?{url}")
    tab = Tab(tab_info)
    net_log = []
    try:
        tab.call("Network.enable")
        time.sleep(7)
        clicked = tab.js("""
        (() => {
          const cands = Array.from(document.querySelectorAll('button, a, div, span'));
          let b = cands.find(e => /play/i.test((e.innerText||'').trim()) && (e.innerText||'').trim().length < 30);
          if (!b) b = document.querySelector('button');
          if (!b) return 'NO_BUTTON';
          b.click();
          return 'CLICKED: ' + (b.innerText||'').trim().slice(0,60);
        })()
        """, 30)
        print("[click]", clicked)
        # collect network + probe video for 75s
        end = time.time() + 75
        tab.ws.settimeout(4.0)
        while time.time() < end:
            try:
                msg = json.loads(tab.ws.recv())
            except (TimeoutError, websocket.WebSocketTimeoutException):
                continue
            except json.JSONDecodeError:
                continue
            method = msg.get("method")
            params = msg.get("params", {})
            if method == "Network.requestWillBeSent":
                u = (params.get("request") or {}).get("url", "")
                if u:
                    net_log.append(u)
            elif method == "Network.responseReceived":
                u = (params.get("request") or {}).get("url", "")
                ct = (params.get("response") or {}).get("contentType", "")
                if u:
                    net_log.append(f"RESP {ct} :: {u}")
        # final probes
        final = tab.js("""
        (() => {
          const v = document.querySelector('video');
          const out = {
            video_src: v ? v.src : null,
            video_cur: v ? v.currentSrc : null,
            video_ready: v ? v.readyState : null,
            iframes: Array.from(document.querySelectorAll('iframe')).map(f => f.src).slice(0,20),
            sources: Array.from(document.querySelectorAll('source')).map(s => s.src).slice(0,20),
          };
          // common player globals
          const g = ['file','video','source','src','player','videoUrl','video_url','fileUrl','stream','data'];
          const gvars = {};
          g.forEach(n => { try { if (window[n] !== undefined) gvars[n] = String(window[n]).slice(0,300); } catch(e){} });
          out.globals = gvars;
          return out;
        })()
        """, 20)
        print(json.dumps(final, ensure_ascii=False, indent=1))
        with open(os.path.join(OUTDIR, "mixdrop_netlog.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(net_log))
        print("NET LOG:", len(net_log), "entries ->", os.path.join(OUTDIR, "mixdrop_netlog.txt"))
        for u in net_log[:40]:
            print("   ", u[:170])
        return 0
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
