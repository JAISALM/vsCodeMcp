# EXO2EGO Control Panel (E:\exo2ego\)

**📖 COMPLETE BEGINNER GUIDE (no LLM needed): `docs/EXO2EGO_GUIDE.md` — also copied to `E:\exo2ego\EXO2EGO_GUIDE.md` next to the buttons (2026-12-13): step-by-step pipeline (body→scene→camera→render→vae→qwen→H3+ego-adapter→validate, all 7 stages from source), every bat file explained line by line, run-your-own-clip recipe, person picking, frame rules (22/39/56/73/90, max 107 = 17n+5), FOV 100 default, troubleshooting table, GPU rule.**

Third-person in → first-person out. NOT a ComfyUI workflow — a WSL tool with a 5-button Windows kit.
Committed `e3ca501`. **2026-12-13 21:5x — FIRST REAL RUN (author's sample bat): `./run.sh: line 18: exec: python: not found` → ROOT CAUSE: bats never activated the venv (CONDA_PREFIX does nothing for a plain venv; WSL PATH has no python at all) → FIXED: all 3 run-bats (sample/run_clip/demo) now `cd ... && . ./.venv/bin/activate && ...` (verified venv = uv CPython 3.12.16 + torch 2.10.0+cu128 cuda-OK + full deps + all weights incl. ego_adapter 894 MB present).** **SECOND LAYER (found via `./run.sh doctor`): `InductorError: Failed to find C compiler` — triton must build CudaUtils (needs gcc + Python.h; headers OK in uv python, NO gcc in WSL, sudo = author's password) → ONE-TIME AUTHOR ACTION: WSL terminal → `sudo apt-get update && sudo apt-get install -y gcc g++` → then doctor + sample re-run (agent verifies).**
`bash -n` passes on `run.sh` + `demo/launch.sh`.

## 🎛 The kit (double-click = run)

| Bat file | What it does |
|---|---|
| **`exo2ego_stop.bat`** | 🛑 **THE STOP BUTTON** — kills anything EXO2EGO-related in WSL; shows what ran, confirms "ALL STOPPED". (Safe: this WSL runs *only* EXO2EGO.) |
| `exo2ego_status.bat` | 👀 Shows what's running (or "nothing running") |
| `exo2ego_run_sample.bat` | 🏁 **FIRST TEST** — official horse-jump sample. If this works, everything works. |
| `exo2ego_run_clip.bat` | 🎬 Run **your own** clip — asks for a Windows path, auto-converts to /mnt/... |
| `exo2ego_demo.bat` | 🌐 **Browser mode** — web UI at `http://127.0.0.1:7860` (upload MP4 → pick person → generate) |
| `WSL_GUIDE.txt` | 📖 Plain-English cheat sheet |

## 📋 Flow (no Linux knowledge needed)

1. `exo2ego_status.bat` — confirm nothing running
2. `exo2ego_run_sample.bat` — official sample, proves the chain
3. If OK → `exo2ego_run_clip.bat` with your own video (or `exo2ego_demo.bat`)
4. Anything wrong → `exo2ego_stop.bat`, copy the last lines of the window, send them

**Three things to know:**
- A bat window **is** the job — closing it also stops it (stop.bat is the polite version).
- While an EXO2EGO job runs, **don't queue ComfyUI jobs** (same 5090 — both get slow).
- Results land at `E:\exo2ego\casual_exo2ego\outputs\<clipname>\generated.mp4`.
