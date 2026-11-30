#!/usr/bin/env python3
"""shorts_loop.py — D312 loop runner: ONE mechanical iteration of a stage.

The staged agent loop (docs/DOODLE_SHORTS_LOOP.md) split in two:
- THIS script = the mechanical part: run the render command, then run the closeness
  meter with a STAGE GATE, and emit a single verdict JSON (gate + fix list + costs).
- The CONTROLLER (agent) = the judgment part: reads the verdict; on GATE FAIL it spawns
  that stage's domain agent (ONE per file, sequential) with the fix list + sheet paths;
  the agent edits its ONE file; controller re-runs this script. Max 3 iterations/stage.

Gate-before-build rule (author 11-30): a stage is only BUILT when its gate passes —
areas >= thresholds AND judge confidence >= floor. Low confidence = NOT a decision
(the meter exits 4 / this script reports decision=false) — re-run, never build on it.

Usage:
  python shorts_loop.py --stage world --render "npx remotion render Doodle out/doodle.mp4" \
      --ours out/doodle.mp4 --ref session_tmp/proof/refC_source.mp4 \
      --gate "scene=8,palette=8" --min-conf 0.7 --note "v1: built from v2 scene"
  -> session_tmp/loop/<stage>_iter<N>.json  (N auto-increments per stage)
Exit codes: 0 = GATE PASS (stage built) · 2 = GATE FAIL (iterate) · 3 = parse error · 4 = low confidence (NOT a decision) · 5 = render failed
"""
import argparse, json, re, shutil, subprocess, sys, time
from pathlib import Path

PY = sys.executable
LOOP_DIR = Path("session_tmp/loop")
METER = Path("utilities/closeness_meter.py")


def sh(cmd: str, cwd: str, env_extra: dict | None = None, timeout: int = 3600) -> tuple[int, str]:
    import os
    env = dict(os.environ)
    if env_extra:
        env.update(env_extra)
    p = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True, env=env, timeout=timeout)
    return p.returncode, (p.stdout or "") + ("\n[stderr]\n" + p.stderr if p.stderr else "")


def next_iter(stage: str) -> int:
    LOOP_DIR.mkdir(parents=True, exist_ok=True)
    existing = [int(m) for p in LOOP_DIR.glob(f"{stage}_iter*.json") if (m := re.search(r"iter(\d+)", p.name).group(1))]
    return max(existing, default=0) + 1


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, help="stage label (world/character/camera/captions/audio)")
    ap.add_argument("--render", required=True, help="render command (run in --cwd)")
    ap.add_argument("--ours", required=True, help="output video of the render (meter --ours)")
    ap.add_argument("--ref", required=True, help="reference video (meter --ref)")
    ap.add_argument("--gate", default="", help="meter --gate spec, e.g. 'scene=8,palette=8'")
    ap.add_argument("--min-conf", type=float, default=0.7)
    ap.add_argument("--note", default="")
    ap.add_argument("--frames", type=int, default=6)
    ap.add_argument("--cwd", default="D:/models/shorts/remotion")
    ap.add_argument("--brain", default="http://127.0.0.1:8100/v1/chat/completions")
    ap.add_argument("--skip-render", action="store_true", help="reuse --ours as-is (already rendered)")
    a = ap.parse_args()

    root = Path("D:/models/vsCodeMcp")
    ours = (root / a.ours) if not Path(a.ours).is_absolute() else Path(a.ours)
    ref = (root / a.ref) if not Path(a.ref).is_absolute() else Path(a.ref)
    env_extra = {"TEMP": "D:/models/shorts/remotion-tmp", "TMP": "D:/models/shorts/remotion-tmp"}
    n = next_iter(a.stage)
    out_json = LOOP_DIR / f"{a.stage}_iter{n}.json"

    t0 = time.time()
    render_rc = 0
    render_log = "skipped"
    if not a.skip_render:
        render_rc, render_log = sh(a.render, a.cwd, env_extra, timeout=7200)
        if render_rc != 0:
            print(json.dumps({"stage": a.stage, "iter": n, "error": "render_failed", "log_tail": render_log[-3000:]}))
            sys.exit(5)
    if not ours.exists():
        print(json.dumps({"stage": a.stage, "iter": n, "error": f"output missing: {ours}"}))
        sys.exit(5)
    render_s = time.time() - t0

    meter_cmd = (f'"{PY}" "{METER}" --ours "{ours}" --ref "{ref}" --frames {a.frames} '
                 f'--brain "{a.brain}" --gate "{a.gate}" --min-conf {a.min_conf} '
                 f'--note "{a.note}" --out "{out_json}"')
    meter_rc, meter_log = sh(meter_cmd, str(root))
    verdict = json.loads(out_json.read_text()) if out_json.exists() else {"parse_error": True, "raw": meter_log[-2000:]}
    result = {
        "stage": a.stage, "iter": n, "render_s": round(render_s, 1), "render_rc": render_rc,
        "ours": str(ours), "ref": str(ref), "gate": a.gate, "min_conf": a.min_conf,
        "verdict": verdict,
        "fixes": verdict.get("fixes", []),
        "sheet": verdict.get("sheet"),
        "decision": bool(verdict.get("gate", {}).get("passed", False)) if a.gate else verdict.get("confidence", 0) >= a.min_conf,
        "next": ("GATE PASS — stage BUILT, spawn next stage's agent" if (a.gate and verdict.get("gate", {}).get("passed"))
                 else "NOT a decision (low confidence) — re-run the iteration" if verdict.get("confidence", 0) < a.min_conf
                 else f"GATE FAIL — spawn {a.stage} domain agent with fixes[] + sheet, edit its ONE file, re-run"),
    }
    out_json.write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))
    sys.exit(meter_rc if meter_rc in (0, 2, 3, 4) else 5)


if __name__ == "__main__":
    main()
