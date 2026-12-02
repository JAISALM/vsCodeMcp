# yt_cdp_download.py v2 — YouTube downloader via the LIVE Brave browser (CDP :9222).
# Strategy v2 (Fetch interception):
#   1. open watch page in a new tab (browser session = full formats, no bot wall)
#   2. enable Fetch interception on *videoplayback* requests
#   3. call video.play() — the browser's OWN networking makes the stream request
#      (server accepts it: fingerprint + tokens are all correct)
#   4. intercept the paused request, continue it with Range: bytes=0- (FULL file)
#   5. on loadingFinished, Network.getResponseBody returns the whole stream
#   6. if DASH (separate audio), capture both and ffmpeg-merge
# Usage: python yt_cdp_download.py <video_id> <out_base_no_ext> [max_height]
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

import requests
import urllib3
import websocket  # websocket-client

urllib3.disable_warnings()

CDP = "http://127.0.0.1:9222"
FFMPEG = r"D:\ffmpeg\ffmpeg-2025-08-25-git-1b62f9d3ae-full_build\bin\ffmpeg.exe"
COOKIE_FILE = r"D:\models\shorts\tactical\footage\yt_cookies.txt"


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


def wait_ready(tab, timeout=45):
    end = time.time() + timeout
    while time.time() < end:
        try:
            if tab.js("document.readyState", 5) == "complete":
                time.sleep(2.5)
                return True
        except Exception:
            pass
        time.sleep(1)
    return False


def probe_player(tab, tries=20):
    """Wait for the <video> element + its live stream src."""
    for i in range(tries):
        try:
            st = tab.js("""
            (() => {
              const v = document.querySelector('video');
              if (!v) return {has_video: false};
              return {has_video: true, src: (v.currentSrc || '').slice(0, 200),
                       ready: v.readyState, paused: v.paused};
            })()
            """, 10)
            if st and st.get("has_video"):
                return st
        except Exception:
            pass
        time.sleep(1.5)
    return None


def capture_stream(tab, out_files, max_files=3, timeout=1200):
    """Play the video; intercept videoplayback requests; capture full bodies."""
    tab.call("Fetch.enable", {"patterns": [
        {"urlPattern": "*videoplayback*", "requestStage": "Request"}
    ]})
    tab.call("Network.enable")

    # start playback (muted-first satisfies the autoplay policy; then unmute)
    try:
        tab.js("""
        (async () => {
          const v = document.querySelector('video');
          if (!v) return 'no video';
          try { v.muted = true; } catch (e) {}
          let p = v.play();
          if (p) { try { await p; } catch (e) {} }
          try { v.muted = false; } catch (e) {}
          return 'playing readyState=' + v.readyState;
        })()
        """, 30)
    except Exception as e:
        print("play() note:", e)

    pending = {}   # fetch requestId -> info
    captured = set()
    done = []
    end = time.time() + timeout
    tab.ws.settimeout(5.0)
    while time.time() < end and len(done) < max_files:
        try:
            msg = json.loads(tab.ws.recv())
        except (TimeoutError, websocket.WebSocketTimeoutException):
            if len(done) >= 1:
                break
            continue
        method = msg.get("method")
        params = msg.get("params", {})
        if method == "Fetch.requestPaused":
            req = params.get("request", {})
            u = req.get("url", "")
            if "videoplayback" in u:
                rid = params.get("requestId")
                netid = params.get("networkId")
                pending[rid] = {"url": u, "netid": netid, "done": False}
                print(f"[intercept] stream url paused (fetchId={rid[:8]} netid={netid})")
                # continue with FULL range — keep ALL original headers
                # (a partial headers list REPLACES the whole set!)
                orig = [{"name": k, "value": v}
                        for k, v in (req.get("headers") or {}).items()]
                hdrs = [h for h in orig if h["name"].lower() != "range"]
                hdrs.append({"name": "Range", "value": "bytes=0-"})
                try:
                    tab.call("Fetch.continueRequest",
                             {"requestId": rid, "headers": hdrs})
                    print("[intercept] continued with Range: bytes=0-")
                except Exception as e:
                    print("[intercept] continue failed:", e)
        elif method == "Network.loadingFinished":
            nid = params.get("requestId")
            # loadingFinished's requestId == the NETWORK request id
            for rid, info in list(pending.items()):
                if not info["done"] and info.get("netid") == nid:
                    info["done"] = True
                    key = info["url"][:120]
                    if key in captured:
                        pending.pop(rid, None)
                        break
                    captured.add(key)
                    time.sleep(2.0)  # let the body fully buffer
                    try:
                        res = tab.call("Network.getResponseBody",
                                       {"requestId": nid}, timeout=180)
                        body = res.get("body", "")
                        data = base64.b64decode(body) if res.get("base64Encoded") \
                            else body.encode("utf-8")
                        out = out_files[len(done)]
                        with open(out, "wb") as f:
                            f.write(data)
                        done.append({"path": out, "size": len(data),
                                     "url": info["url"][:160]})
                        print(f"[captured] {out} = {len(data)} bytes")
                    except Exception as e:
                        print("[captured] FAIL:", e)
                    pending.pop(rid, None)
                    break
        elif method == "Network.loadingFailed":
            print("[network] failed:", params.get("errorText"), params.get("requestId"))
        elif method == "Fetch.authRequired":
            rid = params.get("requestId")
            try:
                tab.call("Fetch.continueRequest", {"requestId": rid})
            except Exception:
                pass
    return done


def pick_best(files):
    """Return (video_file, audio_file) heuristic: larger = video."""
    if not files:
        return None, None
    if len(files) == 1:
        f = files[0]["path"]
        return f, None
    files = sorted(files, key=lambda x: x["size"], reverse=True)
    return files[0]["path"], files[1]["path"]


def merge(video, audio, out):
    cmd = [FFMPEG, "-y", "-i", video, "-i", audio,
           "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
           "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(video)
    os.remove(audio)
    print("merged ->", out)


def main():
    video_id = sys.argv[1]
    out_base = sys.argv[2]
    url = f"https://www.youtube.com/watch?v={video_id}"
    tab_info = cdp_put(f"/json/new?{url}")
    tab = Tab(tab_info)
    try:
        if not wait_ready(tab):
            print("page not ready")
            return 1
        st = probe_player(tab)
        print("player state:", st)
        if not st or not st.get("has_video"):
            print("no <video> element found — player may be gated")
            return 2
        print("live src:", (st.get("src") or "")[:150])
        time.sleep(2)  # let the player settle on its chosen format
        files = capture_stream(tab, [out_base + f".part{i}" for i in range(3)])
        if not files:
            print("NO STREAM CAPTURED")
            return 3
        video, audio = pick_best(files)
        if not video:
            return 4
        if audio and os.path.getsize(video) > 0:
            try:
                merge(video, audio, out_base + ".mp4")
            except Exception as e:
                print("merge failed:", e, "— keeping raw parts")
                os.replace(video, out_base + ".mp4")
        else:
            os.replace(video, out_base + ".mp4")
        final = out_base + ".mp4"
        print("DONE:", final, os.path.getsize(final), "bytes")
        return 0
    finally:
        tab.close()


if __name__ == "__main__":
    sys.exit(main())
