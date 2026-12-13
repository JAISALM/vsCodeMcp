# EXO2EGO Control Panel (E:\exo2ego\)

**📖 COMPLETE BEGINNER GUIDE (no LLM needed): `docs/EXO2EGO_GUIDE.md` — also copied to `E:\exo2ego\EXO2EGO_GUIDE.md` next to the buttons (2026-12-13): step-by-step pipeline (body→scene→camera→render→vae→qwen→H3+ego-adapter→validate, all 7 stages from source), every bat file explained line by line, run-your-own-clip recipe, person picking, frame rules (22/39/56/73/90, max 107 = 17n+5), FOV 100 default, troubleshooting table, GPU rule.**

Third-person in → first-person out. NOT a ComfyUI workflow — a WSL tool with a 5-button Windows kit.
Committed `e3ca501`. **Fixed this session:** all bats/sh converted CRLF→LF and `run_clip`/`demo` bats now set
`CONDA_PREFIX=E:\exo2ego\casual_exo2ego\.venv` (WSL has no conda; the Linux venv python 3.12.16 is used).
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
