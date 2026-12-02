# mixdrop_grab.py — drive the LIVE Brave to the video page, click Play,
# read the real stream URL (mp4 or m3u8) from the <video> element,
# then download it (requests for mp4, ffmpeg for m3u8).
# Usage: python mixdrop_grab.py <video_page_url> <out_base> [click_text]
import json
import os
import sys
import time
import subprocess
import urllib.request
import requests
import urllib3
import websocket  # websocket-client

urllib3.disable_warnings()
CDP = "http://127.0.0.1:9222"
FFMPEG = r"D:\ffmpeg\ffmpeg-2025-08-25-git-1b62f9d3ae-full_build\bin\ffmpeg.exe"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36")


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


def download_mp4(url, out, referer):
    with requests.get(url, stream=True, timeout=60, verify=False,
                      headers={"User-Agent": UA, "Referer": referer,
                               "Origin": "https://www.footballorgin.com"}) as r:
        print(f"[mp4] HTTP {r.status_code} CT={r.headers.get('Content-Type')} "
              f"LEN={r.headers.get('Content-Length')}")
        if r.status_code != 200:
            return False
        with open(out, "wb") as f:
            for chunk in r.iter_content(1024 * 512):
                f.write(chunk)
    print(f"[mp4] wrote {out} ({os.path.getsize(out)} bytes)")
    return True


def main():
    page_url = sys.argv[1]
    out_base = sys.argv[2]
    click_text = sys.argv[3] if len(sys.argv) > 3 else "Play"

    tab_info = cdp_put(f"/json/new?{page_url}")
    tab = Tab(tab_info)
    referer = page_url
    try:
        time.sleep(8)
        # find + click the play button
        clicked = tab.js("""
        (() => {
          const want = """ + json.dumps(click_text) + """;
          const els = Array.from(document.querySelectorAll('button, a, div, span'));
          const b = els.find(e => {
            const t = (e.innerText || e.textContent || '').trim();
            return t.length < 40 && t.toLowerCase().includes(want.toLowerCase());
          });
          if (!b) return 'no button found';
          b.click();
          return 'clicked: ' + (b.innerText || '').trim().slice(0, 60);
        })()
        """, 30)
        print("[click]", clicked)
        # wait for the <video> to get a real src
        src = None
        for i in range(30):
            time.sleep(3)
            st = tab.js("""
            (() => {
              const v = document.querySelector('video');
              if (!v) return {src: null, cur: null, ready: 0};
              return {src: v.src || null, cur: v.currentSrc || null, ready: v.readyState};
            })()
            """, 15)
            print(f"[wait {i}] ready={st.get('ready')} cur={(st.get('cur') or '')[:100]}")
            if st.get("cur"):
                src = st["cur"]
                break
            if st.get("src") and not st["src"].startswith("blob:"):
                src = st["src"]
                break
        if not src:
            print("NO STREAM SRC after waiting — player may need more interaction")
            return 3
        print("STREAM SRC:", src[:200])
        if "m3u8" in src:
            print("[hls] remuxing with ffmpeg ...")
            cmd = [FFMPEG, "-y", "-user_agent", UA,
                   "-headers", f"Referer: {referer}\r\n",
                   "-i", src, "-c", "copy", "-movflags", "+faststart",
                   out_base + ".mp4"]
            subprocess.run(cmd, check=True, timeout=7200)
        else:
            ok = download_mp4(src, out_base + ".mp4", referer)
            if not ok:
                return 4
        print("DONE:", out_base + ".mp4", os.path.getsize(out_base + ".mp4"))
        return 0
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
