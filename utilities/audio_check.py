#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audio_check — KERNEL (v4 §11-C: code = kernel, parameters = channel).
Generic loudness/spec gate for channel audio outputs. Stdlib + ffmpeg/ffprobe only.

usage:
  python audio_check.py <wav> --params <channel-params.json> [--ffmpeg <path>]

params.json (channel-owned):
  {"audio": {"sample_rate": 24000, "channels": 1, "target_lufs": -16,
              "target_lufs_tolerance": 2, "true_peak_max_dbtp": -1.0,
              "placeholder_ok": true},
   "check": {"ffmpeg": "D:\\ffmpeg\\...\\ffmpeg.exe"}}

verdict: JSON to stdout; exit 0 = all checks pass, 1 = any fail, 2 = tooling error.
No channel content lives in this file (kernel = code only, v4 §5).
"""
import json, os, re, subprocess, sys, argparse

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wav")
    ap.add_argument("--params", required=True)
    ap.add_argument("--ffmpeg", default=None)
    a = ap.parse_args()

    params = json.load(open(a.params, encoding="utf-8-sig"))
    au = params.get("audio", {})
    ffmpeg = a.ffmpeg or params.get("check", {}).get("ffmpeg")
    if not ffmpeg or not os.path.exists(ffmpeg):
        print(json.dumps({"ok": False, "error": "ffmpeg not found", "checked": ffmpeg})); sys.exit(2)
    ffprobe = os.path.join(os.path.dirname(ffmpeg), "ffprobe.exe")
    if not os.path.exists(ffprobe):
        ffprobe = os.path.join(os.path.dirname(ffmpeg), "ffprobe")

    out = {"wav": a.wav, "checks": {}, "ok": True}

    # ffprobe: duration / sample_rate / channels
    r = run([ffprobe, "-v", "error", "-select_streams", "a:0",
             "-show_entries", "stream=sample_rate,channels",
             "-show_entries", "format=duration", "-of", "json", a.wav])
    if r.returncode != 0:
        out["error"] = f"ffprobe failed: {r.stderr.strip()[:300]}"; out["ok"] = False
        print(json.dumps(out)); sys.exit(1)
    try:
        st = json.loads(r.stdout)["streams"][0]
        fmt = json.loads(r.stdout).get("format", {})
        sr = int(st["sample_rate"]); ch = int(st["channels"]); dur = float(fmt["duration"])
    except Exception as e:
        out["error"] = f"ffprobe parse failed: {e}"; out["ok"] = False
        print(json.dumps(out)); sys.exit(1)
    out["measured"] = {"duration_s": round(dur, 3), "sample_rate": sr, "channels": ch}

    def check(name, ok, detail):
        out["checks"][name] = {"pass": bool(ok), "detail": detail}
        if not ok: out["ok"] = False

    if au.get("sample_rate"):
        check("sample_rate", sr == int(au["sample_rate"]), f"{sr} vs target {au['sample_rate']}")
    if au.get("channels"):
        check("channels", ch == int(au["channels"]), f"{ch} vs target {au['channels']}")
    if au.get("duration_min_s"):
        check("duration_min", dur >= float(au["duration_min_s"]), f"{dur}s")
    if au.get("duration_max_s"):
        check("duration_max", dur <= float(au["duration_max_s"]), f"{dur}s")

    # EBU R128 integrated loudness
    # NOTE: ebur128 emits per-second block lines AND a final summary; the FIRST
    # "I:" line is a partial block (near-silent floor, e.g. -70.0). Take the LAST
    # (final summary = the real integrated loudness). Same for Peak.
    r2 = run([ffmpeg, "-hide_banner", "-nostats", "-i", a.wav, "-af", "ebur128=peak=true", "-f", "null", "-"])
    err = r2.stderr or ""
    lufs_matches = re.findall(r"I:\s*(-?[\d.]+)\s+LUFS", err)
    peak_matches = re.findall(r"Peak:\s*(-?[\d.]+)\s+dBFS", err)
    if lufs_matches:
        lufs = float(lufs_matches[-1])
        out["measured"]["integrated_lufs"] = lufs
        if au.get("target_lufs") is not None:
            tol = float(au.get("target_lufs_tolerance", 2))
            check("loudness_lufs", abs(lufs - float(au["target_lufs"])) <= tol,
                  f"integrated {lufs} LUFS vs target {au['target_lufs']} +/- {tol}")
        if peak_matches:
            tp = float(peak_matches[-1])
            out["measured"]["true_peak_dbfs"] = tp
            if au.get("true_peak_max_dbtp") is not None:
                check("true_peak", tp <= float(au["true_peak_max_dbtp"]),
                      f"peak {tp} dBFS vs max {au['true_peak_max_dbtp']}")
    else:
        check("loudness_lufs", False, "ebur128 integrated not parsed from ffmpeg stderr")

    print(json.dumps(out, indent=1))
    sys.exit(0 if out["ok"] else 1)

if __name__ == "__main__":
    main()
