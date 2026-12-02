# cdp_mp4_tab_test.py — open the CDN mp4 URL in the LIVE Brave tab, check load,
# then test same-origin fetch (with Range) from inside that tab.
import json
import sys
import time
import urllib.request
import websocket  # websocket-client

CDP = "http://127.0.0.1:9222"
URL = ("https://q2dgt5pce.mxcontent.net/v2/owwrz3j9u9glrm.mp4"
       "?s=GuPLOQVgTS5OGGYR4am8xQ&e=1796228312&_t=1796209322")


def put(path):
    req = urllib.request.Request(CDP + path, method="PUT")
    return json.loads(urllib.request.urlopen(req, timeout=15).read().decode())


class Tab:
    def __init__(self, info):
        self.id = info["id"]
        self.ws = websocket.create_connection(info["webSocketDebuggerUrl"], timeout=30)
        self._id = 0

    def call(self, method, params=None, timeout=40):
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

    def js(self, expr, timeout=60):
        r = self.call("Runtime.evaluate", {
            "expression": expr, "returnByValue": True, "awaitPromise": True}, timeout)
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
    info = put(f"/json/new?{URL}")
    tab = Tab(info)
    try:
        time.sleep(10)
        st = tab.js("""
        (() => ({title: document.title, url: location.href,
                 body: (document.body ? document.body.innerText : 'NO_BODY').slice(0,300)}))()
        """, 20)
        print("TAB STATE:", json.dumps(st))
        # same-origin fetch test (full + ranged)
        t1 = tab.js("""
        (async () => {
          try {
            const r = await fetch(location.href, {method: 'HEAD'});
            return {head: r.status, len: r.headers.get('content-length'),
                    acc: r.headers.get('access-control-allow-origin'),
                    range_hdr: r.headers.get('accept-ranges')};
          } catch (e) { return {head_err: String(e)}; }
        })()
        """, 40)
        print("HEAD FETCH:", json.dumps(t1))
        t2 = tab.js("""
        (async () => {
          try {
            const r = await fetch(location.href, {headers: {Range: 'bytes=0-1048575'}});
            const ct = r.headers.get('content-type');
            const cl = r.headers.get('content-length');
            let bytes = 0;
            if (r.ok || r.status === 206) {
              const rd = r.getReader();
              for (let i = 0; i < 2; i++) {
                const c = await rd.read();
                if (c.done) break;
                bytes += c.value.byteLength;
              }
              rd.cancel().catch(()=>{});
            }
            return {status: r.status, ct, cl, bytes};
          } catch (e) { return {err: String(e)}; }
        })()
        """, 60)
        print("RANGE FETCH:", json.dumps(t2))
        return 0
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
