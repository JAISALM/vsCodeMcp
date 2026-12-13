# EXO2EGO Control Panel (E:\exo2ego\)

**📖 COMPLETE BEGINNER GUIDE (no LLM needed): `docs/EXO2EGO_GUIDE.md` — also copied to `E:\exo2ego\EXO2EGO_GUIDE.md` next to the buttons (2026-12-13): step-by-step pipeline (body→scene→camera→render→vae→qwen→H3+ego-adapter→validate, all 7 stages from source), every bat file explained line by line, run-your-own-clip recipe, person picking, frame rules (22/39/56/73/90, max 107 = 17n+5), FOV 100 default, troubleshooting table, GPU rule.**

Third-person in → first-person out. NOT a ComfyUI workflow — a WSL tool with a 5-button Windows kit.
Committed `e3ca501`. **2026-12-13 22:5x — FIRST FULL RUN: PASSED (exit 0).** Author installed gcc/g++ in WSL (one-time `sudo apt-get ... gcc g++`). `./run.sh doctor` = GPU setup PASSED (RTX 5090, 4/4 checks). Third bug found + fixed same round: `third_party/engine/sam_body4d/body_models` + `cache_ckpts` were git symlinks MATERIALIZED AS 28/21-BYTE TEXT FILES (Windows checkout artifact, `core.symlinks=false`-style) → render stage `NotADirectoryError` on `SMPLX_NEUTRAL.npz` → repaired to real symlinks (`../../../weights/body-models`, `../../../weights/body`), model + body assets verified visible, repo-wide scan = 0 other link-like files. **Official sample (horsejump-high, 39 f) completed: `E:\exo2ego\casual_exo2ego\outputs\horsejump-high\generated.mp4` (672 KB) + stage artifacts (body4d.mp4, camera_frustum.mp4, lattice.mp4, prior.mp4, overlay.jpg/mp4 = person-detection reference).** MEASURED TIMING: ~25 min wall total; generation = **50 denoising steps @ ~10 s/step ≈ 15 min** (schedule on this box — not 8; expect MORE for 56/73/90-frame clips); body/scene/camera stages cache per-clip (re-runs reuse). Kit is GO for the author's third-person → rear-view test.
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
