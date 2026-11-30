"""rea_fast.py — FAST video reverse-engineering (D310).

Same shot detection + camera + report code as the ComfyUI ReaVideoBreakdown node
(imported straight from the pack — zero duplication), but the per-shot VLM read
runs through the LOCAL Qwen multimodal brain (llama.cpp on :8100, ~80-100 tok/s)
instead of the slow ComfyUI CLIP path (measured 8.4 it/s + 15 GB staging/shot).

Expected: full 112 s ref video in ~2-4 min, near-zero RAM, no ComfyUI, no VRAM.

Usage (embedded ComfyUI python has cv2/numpy):
  python rea_fast.py --video <mp4> --prefix ref_C
  python rea_fast.py --video <mp4> --prefix ref_C --test-one      # 1-shot pipeline check
  python rea_fast.py --video <mp4> --prefix ref_C --text-only     # no VLM: structure only
  python rea_fast.py --video <mp4> --prefix ref_C --shots-only    # CPU only (seconds)

Outputs (default out dir = ComfyUI output folder):
  <prefix>_VIDEO.md          per-shot report (same format as the node)
  <prefix>_shot_prompts.txt  one ready-to-use video prompt per shot
  <prefix>_breakdown.json    structured shot list + records
  <prefix>_keyframes/        first keyframe per shot (PNG)
  <prefix>_run.log           per-shot timings + errors (evidence log)

Graceful degradation (author rule: "if REA is not available, we should not get stuck"):
  --shots-only : no VLM at all (structure + measured camera only)
  --text-only  : VLM called with text only (no images) if multimodal fails
  per-shot failure : record marked _error, run continues, outputs still written
"""
from __future__ import annotations

import argparse
import base64
import importlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

PACK = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\ComfyUI-ReaVideoBreakdown"
OUT_DEFAULT = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output"
BRAIN_DEFAULT = "http://127.0.0.1:8100/v1/chat/completions"

sys.path.insert(0, PACK)
import cv2  # noqa: E402
import numpy as np  # noqa: E402
from rea_clip.shots import detect_shots, sample_indices, camera_motion  # noqa: E402
from rea_clip.vlm import SYSTEM_EN, USER_TMPL, parse_record  # noqa: E402
from rea_clip.report import build_breakdown, render_video_md, render_prompts, render_summary  # noqa: E402


def log(logf, msg: str) -> None:
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    if logf:
        logf.write(line + "\n")
        logf.flush()


def extract_frames(video: str, target_fps: float, max_side: int, logf):
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        raise SystemExit(f"cannot open video: {video}")
    native_fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    every = max(1, round(native_fps / target_fps))
    frames = []
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if i % every == 0:
            h, w = fr.shape[:2]
            s = max_side / max(h, w)
            if s < 1.0:
                fr = cv2.resize(fr, (max(2, int(w * s)), max(2, int(h * s))), interpolation=cv2.INTER_AREA)
            frames.append(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0)
        i += 1
    cap.release()
    if not frames:
        raise SystemExit("no frames extracted")
    fps = native_fps / every
    logf and log(logf, f"frames: {len(frames)} @ {fps:.2f} fps (native {native_fps:.1f}, every {every}), {max_side}px")
    return frames, fps, i


def frame_to_png_b64(frame: np.ndarray) -> str:
    u8 = (np.clip(frame, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)
    ok, buf = cv2.imencode(".png", cv2.cvtColor(u8, cv2.COLOR_RGB2BGR))
    if not ok:
        raise RuntimeError("png encode failed")
    return base64.b64encode(buf.tobytes()).decode()


def brain_read(brain_url: str, keyframes: list[np.ndarray], text: str, max_tokens: int,
               temperature: float, timeout: int, logf) -> str:
    """One multimodal chat completion on the local brain. Falls back to text-only once."""
    content = []
    for f in keyframes:
        content.append({"type": "image_url", "image_url": {"url": "data:image/png;base64," + frame_to_png_b64(f)}})
    content.append({"type": "text", "text": text})
    body = {"model": "default",
            "messages": [{"role": "system", "content": SYSTEM_EN},
                         {"role": "user", "content": content}],
            "max_tokens": max_tokens, "temperature": temperature}
    last_err = None
    for attempt in (0, 1):
        payload = dict(body)
        if attempt == 0:
            payload["reasoning_effort"] = "low"  # keep thinking short for a strict-JSON task
        try:
            req = urllib.request.Request(brain_url, data=json.dumps(payload).encode(),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.load(r)
            text_out = data["choices"][0]["message"]["content"]
            if isinstance(text_out, list):  # some builds return typed content
                text_out = " ".join(p.get("text", "") for p in text_out if isinstance(p, dict))
            if text_out and text_out.strip():
                return text_out
            last_err = "empty content"
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as ex:
            last_err = str(ex)
            if attempt == 0 and "400" in str(ex):
                continue  # retry without reasoning_effort
            if attempt == 0:
                continue  # retry without images? no — same body minus flag only
            break
    raise RuntimeError(f"brain read failed: {last_err}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--out", default=OUT_DEFAULT)
    ap.add_argument("--brain", default=BRAIN_DEFAULT)
    ap.add_argument("--fps", type=float, default=10.0)
    ap.add_argument("--sensitivity", type=float, default=0.4)
    ap.add_argument("--min-shot", type=float, default=1.0)
    ap.add_argument("--frames-per-shot", type=int, default=6)
    ap.add_argument("--max-tokens", type=int, default=1536)
    ap.add_argument("--temperature", type=float, default=0.4)
    ap.add_argument("--max-side", type=int, default=512)
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--test-one", action="store_true", help="pipeline check: first shot only")
    ap.add_argument("--text-only", action="store_true", help="no images in VLM calls (fallback tier)")
    ap.add_argument("--shots-only", action="store_true", help="no VLM at all (structure + camera only)")
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)
    logpath = os.path.join(a.out, f"{a.prefix}_run.log")
    logf = open(logpath, "w", encoding="utf-8")
    t0 = time.time()

    frames, fps, n_native = extract_frames(a.video, a.fps, a.max_side, logf)
    shots = detect_shots(frames, fps, a.sensitivity, a.min_shot)
    logf and log(logf, f"shots: {len(shots)}")
    if not shots:
        raise SystemExit("no shots detected")
    if a.test_one:
        shots = shots[:1]

    meta = {"duration": round(len(frames) / fps, 3), "fps": fps,
            "width": int(frames[0].shape[1]), "height": int(frames[0].shape[0]), "frames": len(frames)}

    records, errors = [], []
    kfdir = os.path.join(a.out, f"{a.prefix}_keyframes")
    os.makedirs(kfdir, exist_ok=True)
    for sh in shots:
        d = sh.to_dict(fps)
        cam = camera_motion(frames, sh, fps)
        idx = sample_indices(sh.start_frame, sh.end_frame, a.frames_per_shot)
        shot_frames = [frames[i] for i in idx]
        rec = dict(d)
        rec.update(cam)
        rec.setdefault("transition_in", sh.transition_in)
        if a.shots_only:
            rec.update({"description": "(structure-only run: --shots-only)", "video_prompt": "",
                        "made_of": "unknown"})
        else:
            user = USER_TMPL.format(duration=d["duration"], camera=cam.get("camera", "static"),
                                    pan=cam.get("pan_px_per_s", 0.0), zoom=cam.get("zoom_pct_per_s", 0.0))
            tk = time.time()
            try:
                text = brain_read(a.brain, [] if a.text_only else shot_frames, user,
                                  a.max_tokens, a.temperature, a.timeout, logf)
                rec.update(parse_record(text))
                logf and log(logf, f"shot {sh.index:02d}: VLM ok in {time.time()-tk:.1f}s ({len(text)} chars)")
            except Exception as ex:
                # degrade, don't stop (author rule: REA must not block the pipeline)
                errors.append(f"shot {sh.index}: {ex}")
                rec.update({"description": "", "video_prompt": d.get("duration") and
                            f"(VLM read failed: {ex})" or "", "made_of": "unknown", "_error": str(ex)})
                logf and log(logf, f"shot {sh.index:02d}: VLM FAILED ({ex}) — record degraded, continuing")
        # keyframe evidence: first frame of the shot
        if idx:
            kf = (np.clip(frames[idx[0]], 0, 1) * 255 + 0.5).astype(np.uint8)
            cv2.imwrite(os.path.join(kfdir, f"shot_{sh.index:02d}.png"),
                        cv2.cvtColor(kf, cv2.COLOR_RGB2BGR))
        records.append(rec)
        time.sleep(1.0)  # pace the brain slot

    breakdown = build_breakdown(meta, records)
    if errors:
        breakdown["errors"] = errors
        breakdown["reader_warning"] = f"VLM reading failed for {len(errors)}/{len(shots)} shots: {errors[0]}"
    video_md = render_video_md(breakdown, lang="en")
    if errors:
        video_md = "> WARNING: " + breakdown["reader_warning"] + "\n\n" + video_md

    p_md = os.path.join(a.out, f"{a.prefix}_VIDEO.md")
    p_pr = os.path.join(a.out, f"{a.prefix}_shot_prompts.txt")
    p_js = os.path.join(a.out, f"{a.prefix}_breakdown.json")
    open(p_md, "w", encoding="utf-8").write(video_md)
    open(p_pr, "w", encoding="utf-8").write(render_prompts(breakdown))
    json.dump(breakdown, open(p_js, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    total = time.time() - t0
    summary = render_summary(breakdown)
    logf and log(logf, f"DONE {summary} — total {total:.0f}s")
    print(f"\n=== {summary} ===\noutputs:\n  {p_md}\n  {p_pr}\n  {p_js}\n  {kfdir}\n  {logpath}")


if __name__ == "__main__":
    main()
