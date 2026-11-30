#!/usr/bin/env python3
"""closeness_meter.py — D311 "confidence level meter": rate how close OUR video is to the REF video.

The agentic-iteration verdict tool for the doodle-shorts pipeline (author 11-30: "we can rate the
closeness with our vision and with the confidence level meter we can decide whether this is correct"):
every render iteration, extract matched frames from OUR video and the REF video, build ONE side-by-
side sheet (ref left / ours right, timestamp-labelled), ask the LOCAL Qwen multimodal brain (:8100)
for a strict-JSON per-area closeness score + a CONFIDENCE level + a PASS/ITERATE/FAIL verdict + a
numbered fix list. The loop then: score below bar or confidence < 0.6 -> iterate on the fix list;
verdict PASS with confidence >= 0.7 -> author gate.

D192-safe: no ComfyUI, no GPU — plain cv2/PIL + one :8100 call (the brain is already running for REA).
D131-style: deterministic, JSON out, sheet + result saved for the author to inspect.

Usage:
  python closeness_meter.py --ours proof_doodle_02.mp4 --ref refC_source.mp4 --frames 8
  python closeness_meter.py --ours <mp4> --ref <mp4> --note "v3: added line wobble + soft trees" --out v3_meter.json
"""
import argparse, base64, io, json, sys, urllib.request
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw

BRAIN_DEFAULT = "http://127.0.0.1:8100/v1/chat/completions"
CELL_W, CELL_H = 320, 568  # 9:16 cells

RUBRIC = """You are the verify judge for a 2D-doodle explainer short (9:16, 720x1280@30). You are shown ONE sheet: {n} columns, each column is a matched pair — TOP cell = REFERENCE video frame, BOTTOM cell = OUR video frame, at the same story timestamp (labelled).

Rate how close OUR frame is to the REFERENCE for these areas, each 0-10 (10 = indistinguishable):
- character (design, proportions, outfit, face)
- motion (action happening at this moment: pose, tool, timing)
- scene (environment: layers, props, layout)
- palette (colour values, saturation, lighting mood)
- camera (framing, zoom, angle at this moment)
- captions (text style/position/content, if any)
- overall

Then output STRICT JSON ONLY (no prose, no markdown), exactly this shape:
{
  "areas": {"character": <0-10>, "motion": <0-10>, "scene": <0-10>, "palette": <0-10>, "camera": <0-10>, "captions": <0-10>, "overall": <0-10>},
  "confidence": <0.0-1.0 how sure you are in these scores, from image clarity alone>,
  "verdict": "PASS" or "ITERATE" or "FAIL",
  "fixes": ["<numbered, max 5, concrete visual fixes — what to change in our render>"]
}
Rules: verdict PASS only if overall >= 8 AND every area >= 6. ITERATE if overall 5-7.9. FAIL below 5 or a broken render (blank/wrong scene). confidence: 1.0 = frames crisp and unambiguous; lower it for blurry/dark/ambiguous frames. Be strict on character and motion — they are the author's gate."""


def pick_frames(source: str, n: int) -> list[np.ndarray]:
    """n evenly-spaced frames from a video OR n images from a dir (sorted). RGB uint8."""
    p = Path(source)
    if p.is_dir():
        imgs = sorted(f for f in p.iterdir() if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
        if len(imgs) < n:
            raise SystemExit(f"dir {p} has {len(imgs)} images, need {n}")
        idx = np.linspace(0, len(imgs) - 1, n).round().astype(int)
        return [cv2.cvtColor(cv2.imread(str(imgs[i])), cv2.COLOR_BGR2RGB) for i in idx]
    cap = cv2.VideoCapture(str(p))
    if not cap.isOpened():
        raise SystemExit(f"cannot open {p}")
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if total < n:
        raise SystemExit(f"{p} has {total} frames, need {n}")
    idx = np.linspace(0, total - 1, n).round().astype(int)
    out, ts = [], []
    for i in idx:
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(i))
        ok, fr = cap.read()
        if ok:
            out.append(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
            ts.append(i / cap.get(cv2.CAP_PROP_FPS))
    cap.release()
    if len(out) < n:
        raise SystemExit(f"only extracted {len(out)}/{n} frames")
    return out


def make_sheet(ref: list[np.ndarray], ours: list[np.ndarray], out: Path) -> tuple[Image.Image, list[float]]:
    """grid: one column per pair, ref TOP / ours BOTTOM, labelled."""
    n = len(ref)
    cols = 4
    rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * CELL_W, rows * 2 * CELL_H), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    fps_guess = 30.0
    for i in range(n):
        c, r = i % cols, i // cols
        t = i / (n - 1) if n > 1 else 0.0
        for j, (img, tag) in enumerate(((ref[i], "REF"), (ours[i], "OURS"))):
            h, w = img.shape[:2]
            im = Image.fromarray(img).resize((CELL_W, CELL_H), Image.LANCZOS)
            x0, y0 = c * CELL_W, (r * 2 + j) * CELL_H
            sheet.paste(im, (x0, y0))
            d.rectangle([x0, y0, x0 + 60, y0 + 20], fill=(0, 0, 0))
            d.text((x0 + 4, y0 + 5), f"{tag} t={t * 100:.0f}%", fill=(255, 255, 0))
    sheet.save(out)
    return sheet


def png_b64(img: Image.Image) -> str:
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()


def brain_judge(url: str, b64: str, n: int, note: str, timeout: int) -> str:
    text = RUBRIC.replace("{n}", str(n))
    if note:
        text += f"\n\nCONTEXT: this iteration changed: {note}"
    body = {"model": "default",
            "messages": [{"role": "system", "content": "You output strict JSON only. You are a strict video-QA judge."},
                          {"role": "user", "content": [
                              {"type": "image_url", "image_url": {"url": "data:image/png;base64," + b64}},
                              {"type": "text", "text": text}]}],
            "max_tokens": 1536, "temperature": 0.0}
    last_err = None
    for attempt in (0, 1):
        payload = dict(body)
        if attempt == 0:
            payload["reasoning_effort"] = "low"
        try:
            req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.load(r)
            out = data["choices"][0]["message"]["content"]
            if isinstance(out, list):
                out = " ".join(p.get("text", "") for p in out if isinstance(p, dict))
            if out and out.strip():
                return out
            last_err = "empty content"
        except Exception as ex:  # noqa: BLE001
            last_err = str(ex)
            if attempt == 0:
                continue
    raise RuntimeError(f"brain judge failed: {last_err}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ours", required=True, help="our video or dir of frames")
    ap.add_argument("--ref", required=True, help="reference video or dir of frames")
    ap.add_argument("--frames", type=int, default=8)
    ap.add_argument("--brain", default=BRAIN_DEFAULT)
    ap.add_argument("--note", default="", help="what changed this iteration (helps the judge focus)")
    ap.add_argument("--gate", default="", help="STAGE GATE: comma list area=threshold, e.g. 'scene=8,palette=8' — exit 0 only if every area >= threshold AND confidence >= --min-conf. The agentic-loop rule: a stage is not 'built' until its gate passes.")
    ap.add_argument("--min-conf", type=float, default=0.7, help="confidence floor for a gate pass (default 0.7)")
    ap.add_argument("--stage", default="", help="stage label stored in the result JSON (e.g. 'world', 'character')")
    ap.add_argument("--out", default="session_tmp/meter/latest.json")
    ap.add_argument("--timeout", type=int, default=240)
    a = ap.parse_args()

    ref = pick_frames(a.ref, a.frames)
    ours = pick_frames(a.ours, a.frames)
    outp = Path(a.out)
    outp.parent.mkdir(parents=True, exist_ok=True)
    sheet_p = outp.parent / (outp.stem + "_sheet.png")
    make_sheet(ref, ours, sheet_p)
    raw = brain_judge(a.brain, png_b64(Image.open(sheet_p)), a.frames, a.note, a.timeout)
    # strict-JSON extraction (tolerate a stray code fence)
    s = raw.strip()
    if s.startswith("```"):
        s = s.split("```", 2)[1]
        if s.startswith("json"):
            s = s[4:]
        s = s.rsplit("```", 1)[0]
    try:
        result = json.loads(s)
    except json.JSONDecodeError:
        result = {"parse_error": True, "raw": raw}
    result["sheet"] = str(sheet_p)
    result["ours"] = a.ours
    result["ref"] = a.ref
    if a.stage:
        result["stage"] = a.stage
    # STAGE GATE (the agentic-loop rule): a stage only counts as BUILT when its
    # areas meet thresholds AND the judge's own confidence is above the floor.
    # Low confidence is a NOT-A-DECISION, never a pass.
    if a.gate:
        fails = []
        for spec in a.gate.split(","):
            area, thr = spec.split("=")
            val = float(result.get("areas", {}).get(area.strip(), 0))
            if val < float(thr):
                fails.append(f"{area.strip()} {val} < {thr}")
        conf = float(result.get("confidence", 0.0))
        if conf < a.min_conf:
            fails.append(f"confidence {conf:.2f} < {a.min_conf} (NOT a decision)")
        result["gate"] = {"spec": a.gate, "min_conf": a.min_conf, "passed": not fails, "fails": fails}
    outp.write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))
    if "parse_error" in result:
        print("WARN: judge output was not strict JSON — raw saved", file=sys.stderr)
        sys.exit(3)
    conf = float(result.get("confidence", 0.0))
    verdict = result.get("verdict", "?")
    overall = result.get("areas", {}).get("overall", 0)
    if a.gate:
        g = result["gate"]
        if g["passed"]:
            print(f"GATE PASS [{a.stage or 'stage'}]: all areas >= thresholds, conf={conf:.2f}", file=sys.stderr)
            sys.exit(0)
        print(f"GATE FAIL [{a.stage or 'stage'}]: {'; '.join(g['fails'])} — iterate on the fix list, then re-run the gate", file=sys.stderr)
        sys.exit(2)
    # legacy (no gate): confidence floor is still a NOT-A-DECISION
    if conf < 0.6:
        print(f"METER: verdict={verdict} overall={overall} but confidence={conf:.2f} < 0.6 — NOT a decision; re-run or fix frames", file=sys.stderr)
        sys.exit(4)
    print(f"METER: verdict={verdict} overall={overall} confidence={conf:.2f}", file=sys.stderr)
    sys.exit(0 if verdict == "PASS" else 2)


if __name__ == "__main__":
    main()
