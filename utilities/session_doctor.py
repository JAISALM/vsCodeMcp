# session_doctor.py — cookie/session/brain health for RAG + DEEP-DIVE (Phase 1, T927)
#
# PURPOSE: the "separate setup for updating cookies" the author demanded — one command
# answers "will fetch/DEEP-DIVE fail today, and why". Cheap by design: LOCAL checks
# only (presence, JWT expiry, TCP ports, HTTP /health) — NO browser-head probes and
# NO Reddit JSON spam (D202 pacing rule: probes while walled extend the flag).
#
# USE:
#   & "C:\Program Files\Python310\python.exe" "D:\models\vsCodeMcp\utilities\session_doctor.py"
# Exit code: 0 = all GREEN · 1 = at least one RED (the table says exactly what to fix).
#
# Wiring: deep-dive STEP 0 (always) · 06:00/17:30 session-reminder pre-step ·
# author can run it any time. The RAG bat is NOT touched (proven, D291 — ASCII+CRLF).

import base64
import json
import os
import socket
import sys
import time
import urllib.request

RESULTS = []  # (name, ok, detail, recipe)


def check(name, ok, detail, recipe=""):
    RESULTS.append((name, ok, detail, recipe))


def tcp_up(port, host="127.0.0.1", timeout=2.0):
    try:
        s = socket.create_connection((host, port), timeout=timeout)
        s.close()
        return True
    except OSError:
        return False


def cookie_value(*names):
    """User-level env first, then HKCU\\Environment (the D256 fallback path)."""
    for n in names:
        v = (os.environ.get(n) or "").strip()
        if v:
            return v
    try:
        import winreg
        k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment")
        try:
            for n in names:
                try:
                    v = (winreg.QueryValueEx(k, n)[0] or "").strip()
                    if v:
                        return v
                except OSError:
                    pass
        finally:
            winreg.CloseKey(k)
    except OSError:
        pass
    return ""


def main():
    print("SESSION DOCTOR (RAG + deep-dive precheck) — " + time.strftime("%Y-%m-%d %H:%M:%S"))

    # 1) NETWORK — one HEAD, nothing more
    try:
        req = urllib.request.Request("https://huggingface.co", method="HEAD")
        r = urllib.request.urlopen(req, timeout=10)
        check("network (huggingface.co HEAD)", r.status < 500, "HTTP %s" % r.status,
              "check internet / IPv4 proxy prereq :8888 (batch chain assumes it)")
    except Exception as e:
        check("network (huggingface.co HEAD)", False, repr(e)[:120],
              "check internet / proxy — EVERY fetch tier depends on this")

    # 2) X COOKIES — presence + shape only (no fetch: the X wall is strict, D202)
    xa = (os.environ.get("X_AUTH_TOKEN") or "").strip() or cookie_value("X_AUTH_TOKEN")
    xc = (os.environ.get("X_CT0") or "").strip() or cookie_value("X_CT0")
    if xa and xc and len(xa) >= 20 and len(xc) >= 20:
        check("X cookies (auth_token + ct0)", True,
              "present, len %d/%d (env or HKCU)" % (len(xa), len(xc)), "")
    else:
        check("X cookies (auth_token + ct0)", False,
              "missing or too short in env+HKCU (X tiers degrade to anonymous = login-walled)",
              "Brave on x.com → F12 → Application → Cookies → https://x.com → copy auth_token + ct0 "
              "→ setx X_AUTH_TOKEN <v> + setx X_CT0 <v>  (2 min; sessions last ~30 days)")

    # 3) REDDIT COOKIE — JWT exp decode, fully local (no network at all)
    rc = (os.environ.get("REDDIT_SESSION_COOKIE") or "").strip() or cookie_value("REDDIT_SESSION_COOKIE")
    if not rc:
        check("Reddit session cookie", False, "not set (Reddit tiers run cookieless = more walls)",
              "Brave on reddit.com → F12 → Application → Cookies → copy reddit_session "
              "→ setx REDDIT_SESSION_COOKIE <v>  (2 min)")
    else:
        try:
            payload = rc.split(".")[1]
            payload += "=" * (-len(payload) % 4)
            exp = json.loads(base64.urlsafe_b64decode(payload)).get("exp")
            if exp and exp > time.time():
                check("Reddit session cookie", True,
                      "JWT valid to %s UTC (verified locally, no network)"
                      % time.strftime("%Y-%m-%d", time.gmtime(exp)), "")
            else:
                check("Reddit session cookie", False, "JWT EXPIRED",
                      "re-copy from Brave on reddit.com (2 min; last verified 2027-04-04)")
        except Exception:
            check("Reddit session cookie", True,
                  "set (non-JWT shape — expiry not verifiable locally)",
                  "if a Reddit tier fails, re-copy the session cookie (2 min)")

    # 4) BRAVE CDP :9222 — real-browser tier (D278 permanence)
    if tcp_up(9222):
        detail = "port up"
        try:
            r = urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=3)
            detail = json.loads(r.read()).get("Browser", "port up")
        except Exception:
            pass
        check("Brave CDP :9222 (real-browser tier)", True, detail, "")
    else:
        check("Brave CDP :9222 (real-browser tier)", False, "port closed",
              "close ALL Brave windows once → relaunch 'Work - Brave' (carries --remote-debugging-port=9222) "
              "or Startup BraveCDP.bat at next logon (D278)")

    # 5) STEALTH HEAD :9223 — depth tier (D279; auto-spawns on demand, so RED here is soft)
    if tcp_up(9223):
        check("Stealth head :9223 (depth tier)", True, "port up", "")
    else:
        check("Stealth head :9223 (depth tier)", True,
              "closed (SOFT: auto-spawns per run via stealth_post_fetch.py — expected when idle)", "")

    # 6) BRAIN ROUTES — llama.cpp /health per known port (agent layer; fetch is LLM-free)
    up = []
    for port in (8108, 8100, 8106, 8107, 8110, 8112):
        try:
            r = urllib.request.urlopen("http://127.0.0.1:%d/health" % port, timeout=3)
            if r.status == 200:
                up.append(port)
        except Exception:
            pass
    if up:
        check("LLM brain routes (agent layer)", True, "up: " + ", ".join(map(str, up)), "")
    else:
        check("LLM brain routes (agent layer)", False,
              "none of 8108/8100/8106/8107/8110/8112 healthy",
              "start one: D:\\models\\qwen\\start_*.bat — the agent layer (deep-dive/synthesis) is "
              "unavailable until then; the FETCH pipeline is pure Python and unaffected")

    red = [r for r in RESULTS if not r[1]]
    for name, ok, detail, recipe in RESULTS:
        print("  [%s] %-38s %s" % ("GREEN" if ok else "RED", name, detail))
        if not ok:
            print("          FIX: %s" % recipe)
    print()
    if not red:
        print("VERDICT: ALL GREEN — fetch + deep-dive ready")
    else:
        print("VERDICT: %d RED — apply the FIX lines (fetch still runs; degraded tiers named per D202)" % len(red))
    return 0 if not red else 1


if __name__ == "__main__":
    sys.exit(main())
