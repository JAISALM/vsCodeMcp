# EXO2EGO Control Panel (E:\exo2ego\)

**📖 COMPLETE BEGINNER GUIDE (no LLM needed): `docs/EXO2EGO_GUIDE.md` — also copied to `E:\exo2ego\EXO2EGO_GUIDE.md` next to the buttons (2026-12-13): step-by-step pipeline (body→scene→camera→render→vae→qwen→H3+ego-adapter→validate, all 7 stages from source), every bat file explained line by line, run-your-own-clip recipe, person picking, frame rules (22/39/56/73/90, max 107 = 17n+5), FOV 100 default, troubleshooting table, GPU rule.**

Third-person in → first-person out. NOT a ComfyUI workflow — a WSL tool with a 5-button Windows kit.
Committed `e3ca501`. **2026-12-13 22:5x — FIRST FULL RUN: PASSED (exit 0).** Author installed gcc/g++ in WSL (one-time `sudo apt-get ... gcc g++`). `./run.sh doctor` = GPU setup PASSED (RTX 5090, 4/4 checks). Third bug found + fixed same round: `third_party/engine/sam_body4d/body_models` + `cache_ckpts` were git symlinks MATERIALIZED AS 28/21-BYTE TEXT FILES (Windows checkout artifact, `core.symlinks=false`-style) → render stage `NotADirectoryError` on `SMPLX_NEUTRAL.npz` → repaired to real symlinks (`../../../weights/body-models`, `../../../weights/body`), model + body assets verified visible, repo-wide scan = 0 other link-like files. **Official sample (horsejump-high, 39 f) completed: `E:\exo2ego\casual_exo2ego\outputs\horsejump-high\generated.mp4` (672 KB) + stage artifacts (body4d.mp4, camera_frustum.mp4, lattice.mp4, prior.mp4, overlay.jpg/mp4 = person-detection reference).** MEASURED TIMING: ~25 min wall total; generation = **50 denoising steps @ ~10 s/step ≈ 15 min** (schedule on this box — not 8; expect MORE for 56/73/90-frame clips); body/scene/camera stages cache per-clip (re-runs reuse). Kit is GO for the author's third-person → rear-view test.

**2026-12-14 06:5x — MBAPPÉ GOAL POV ATTEMPTS (author's clip, 250 f @ 25 fps 1080p) — two-layer root cause + FIX APPLIED.** (1) Author's run (person 1, 06:24): body stage ABORT — `ValueError: Non-finite values ... tracks_work/001/body.npz: param_global_orient` (SAM-3D-Body optimizer diverged on track 001 = biggest box at frame 0; crowded stadium + broadcast pan → box drift/occlusion over the full clip). (2) CODE ROOT CAUSE (proven from `third_party/engine/EgoX/datasets/davis/body4d/inference.py` per-person loop): the body stage fits **ALL** detected people in order (RANSAC-order-dependent) and only `NoBodyMeshError` was in the skip path — the NaN `ValueError` escaped it and killed the whole stage BEFORE person selection could matter → `--person-id 2/3` could never have rescued it. (3) **FIX (applied 06:5x, backup `inference.py.nanfix.bak`):** the per-person loop now catches the non-finite `ValueError` ("on-finite" in message) and skips that person exactly like `NoBodyMeshError` (`missing_ids` + continue). Downstream already handles the rest: camera stage raises a CLEAN `Person ID N is unavailable. Available person IDs: [2, 3]` when the requested track was skipped; all-NaN clip → `Could not reconstruct any detected person in this clip`. Syntax verified (ast.parse OK in the tool's venv). (4) **`exo2ego_run_clip.bat` UPGRADED:** now prompts `Person ID (1/2/3, Enter=1)` and passes `--person-id`. (5) Author STOPPED my background person-2 run at 06:5x (stop button; leftover parent PID 306 verified dead, GPU back to LLM baseline 29.3/32.6 GB). He runs it manually next — RAM discipline (his call): qwen-32B + H3 stages share the 5090 with the LLM, keep chat light during heavy stages.

**2026-12-14 07:1x — AUTHOR RE-RUN #2: BODY PASSED ✓ (NaN-skip patch confirmed working) → NEW FAILURE at `scene`: `torch.OutOfMemoryError: Tried to allocate 97.77 GiB`** (Pi3X joint mask over ALL 250 frames @672×378; card 31.82 GiB, 19.72 free with LLM up). **ROOT CAUSE (code, `pipeline.py` L110-114):** the pipeline copies the FULL clip as source — `--frames 56` only picks the OUTPUT window downstream; body/scene/camera all process all 250 frames. Pi3X mask ∝ (total tokens)²: **250 f ≈ 98 GB (impossible on 32 GB) · 73 f ≈ 8.3 GB · 56 f ≈ 5 GB (fits)**. Sample passed because it was 39 frames. **FIX (plug-and-play, VERIFIED):** `exo2ego_run_clip.bat` now prompts `Start second (0 = full clip)` — non-zero → ffmpeg (D:\ffmpeg full build, frame-exact `-frames:v 56 -crf 18 -an`) trims a 56-frame (2.24 s) window from that second into `<stem>_t<S>s_56f.mp4` next to the source (duration guard: start + 2.3 s ≤ clip length) and runs THAT. Test trim at t=5 verified: 56 f / 2.24 s / 1080p / 1.77 MB. BONUS: ~4× faster early stages + less RAM in qwen/H3 (author's RAM concern). **AUTHOR MANUAL RE-RUN #3 = NEXT:** bat → original clip path → Start second = where the goal happens (his pick; the t=5 test file already exists in input\) → Person 2 (or follow the clean "available IDs" message).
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
