# mixdrop_page_fetch.py — from the LIVE mixdrop player page, fetch the mp4
# (page origin supplies the working Referer/Sec-Fetch combo), stream it to disk.
# Usage: python mixdrop_page_fetch.py <player_page_url> <mp4_url> <out_path>
import base64
import json
import os
import sys
import time
import urllib.request
import websocket  # websocket-client

CDP = "http://127.0.0.1:9222"
CHUNK = 4 * 1024 * 1024  # 4 MB base64 chunks through CDP


def put(path):
    req = urllib.request.Request(CDP + path, method="PUT")
    return json.loads(urllib.request.urlopen(req, timeout=15).read().decode())


class Tab:
    def __init__(self, info):
        self.id = info["id"]
        self.ws = websocket.create_connection(info["webSocketDebuggerUrl"], timeout=60)
        self._id = 0

    def call(self, method, params=None, timeout=60):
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

    def js(self, expr, timeout=120):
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
    page_url, mp4_url, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    info = put(f"/json/new?{page_url}")
    tab = Tab(info)
    try:
        time.sleep(8)
        # quick probe: fetch HEAD-ish via GET first 1 byte from page context
        probe = tab.js("""
        (async () => {
          const u = """ + json.dumps(mp4_url) + """;
          try {
            const r = await fetch(u, {method: 'GET'});
            const ct = r.headers.get('content-type');
            const cl = r.headers.get('content-length');
            const ok = r.ok;
            r.body && r.body.cancel().catch(()=>{});
            return {status: r.status, ct, cl, ok};
          } catch (e) { return {err: String(e)}; }
        })()
        """, 60)
        print("PROBE from page context:", json.dumps(probe))
        if not probe.get("ok"):
            print("FETCH BLOCKED — manual save path it is")
            return 2
        total = int(probe.get("cl") or 0)
        print(f"OK — total bytes: {total}")
        # stream the body in chunks from page context
        # open the stream once and keep it in a global so we can pull chunks
        tab.js("""
        (async () => {
          const u = """ + json.dumps(mp4_url) + """;
          const r = await fetch(u, {method: 'GET'});
          window.__dl = {reader: r.body.getReader(), done: false};
          return 'opened';
        })()
        """, 60)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        written = 0
        t0 = time.time()
        with open(out_path, "wb") as f:
            while True:
                res = tab.js(f"""
                (async () => {{
                  if (!window.__dl || window.__dl.done) return {{done: true}};
                  const c = await window.__dl.reader.read();
                  if (c.done) {{ window.__dl.done = true; return {{done: true}}; }}
                  const buf = c.value.buffer;
                  const u8 = new Uint8Array(buf, 0, {CHUNK});
                  // copy exactly CHUNK bytes (reader may give larger)
                  const n = Math.min(u8.byteLength, {CHUNK});
                  let bin = '';
                  const CH = 8192;
                  for (let i = 0; i < n; i += CH) {{
                    const sl = u8.subarray(i, Math.min(n, i + CH));
                    bin += String.fromCharCode.apply(null, sl);
                  }}
                  return {{b64: btoa(bin), n: n}};
                }})()
                """, 180)
                if res.get("done"):
                    break
                n = res.get("n", 0)
                f.write(base64.b64decode(res["b64"]))
                written += n
                el = time.time() - t0
                spd = (written / el / 1024 / 1024) if el > 1 else 0
                if total:
                    print(f"[dl] {written/1e6:.0f}/{total/1e6:.0f} MB  ({spd:.1f} MB/s)")
                else:
                    print(f"[dl] {written/1e6:.0f} MB  ({spd:.1f} MB/s)")
        print("DONE:", out_path, os.path.getsize(out_path), "bytes")
        return 0
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
