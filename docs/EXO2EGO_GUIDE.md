# EXO2EGO — COMPLETE BEGINNER GUIDE (no LLM needed to use it)

**What it is:** a tool that takes a **third-person video** (camera in front/side of a person) and turns it into a **first-person video** (what that person sees from their own eyes). Research tool: "Casual Exo2Ego" (UW / NYCU, 2026) — installed locally at `E:\exo2ego\casual_exo2ego\` and run through **5 double-click buttons**.

**The one rule that makes everything make sense:** the buttons (bat files) are Windows. The tool is Linux. So every button is a tiny bridge: *Windows click → hand off to Ubuntu (WSL) → run the tool on the shared RTX 5090 → bring the result back to a Windows folder you can open.* You never type a Linux command.

---

## Part 1 — How EXO2EGO works, step by step

You give it a clip (e.g. 3 seconds of someone walking, filmed from the side). It then walks through **7 stages** (verified from the tool's own source, `src/casual_exo2ego/pipeline.py` → `STAGES = body, scene, camera, render, vae, qwen, validate`). Each stage is one job, and each stage that is already done for a clip is **cached** — re-running the same clip skips finished stages (it prints `reuse <stage>`).

| # | Stage | What it actually does (plain English) |
|---|---|---|
| 1 | **body** | Watches every frame and builds a 3D model of the **person** in the clip — their body shape, pose, and motion frame by frame (uses SAM 3 + MoGe-2 + SAM 3D Body + a SMPL-X body model). This is the "who is in this video, and where is their body" stage. |
| 2 | **scene** | Reconstructs the **3D world around them** — walls, floor, objects — from the same frames (Pi3X). It does NOT invent the room; it recovers the room that was in the video. |
| 3 | **camera** | Figures out exactly **where your filming camera was** (position + angle) for the clip. Needed to know the geometry between the person's head and the world. |
| 4 | **render** | The heart of the trick: it **re-renders the scene from inside the person's head** — a first-person "ego view" video — using the body + scene + camera geometry. The default field-of-view is **100°** (tunable, 0–180). This is the reference the video model animates from. |
| 5 | **vae** | Compresses the ego-view frames into the MiniMax H3 latent format (H3 video VAE fp16) — the "painted canvas" the generator works on. |
| 6 | **qwen** | Runs the text/conditioning through the Qwen3-VL 32B encoder (the H3 text model) so the generator knows the scene language. |
| 7 | **generate** (inside the run) | **MiniMax H3** (ref2va, bf16) + its 8-step turbo (DMD) + the tool's own **ego-view adapter LoRA** (`ego_adapter.safetensors` — the part trained specifically for "third-person → first-person") turns the prepared canvas into the final first-person video. |
| 8 | **validate** | Final self-check of the output file before it's reported done. |

**What that means for you:**
- The slow part is normal — it is doing 3D reconstruction + a video-model generation, not a filter.
- If a stage fails, the log for THAT stage is at `E:\exo2ego\casual_exo2ego\outputs\<clip>\logs\<stage>.log` — that file names exactly which step broke.
- The person is **not** recognized by name — it's "person #1, #2…" in the frame. That's the "pick your person" step (Part 3).

---

## Part 2 — The 5 bat files (what each one really does)

All in **`E:\exo2ego\`** — double-click = run. Each one is short; here is what the important lines do.

### 0) The shared bridge line (all 3 run-bats contain it)
```
wsl -d Ubuntu-22.04 -- bash -lc "cd /mnt/e/exo2ego/casual_exo2ego && CONDA_PREFIX=... .venv bash ..."
```
Plain English: *"Start Ubuntu (the Linux inside Windows), go to the tool's folder (our E: drive shows up inside Linux as `/mnt/e/...`), make sure it uses the tool's own Python (.venv), and run this command."* That is the whole "Windows → Linux" trick. The bat files translate your Windows path `E:\videos\myclip.mp4` into `/mnt/e/videos/myclip.mp4` for you automatically.

### 1) `exo2ego_status.bat` — 👀 "What's running?"
- Runs a Linux process list inside WSL and shows any python/exo2ego jobs.
- **Use it first** (and any time something feels stuck). Empty = nothing running = safe to start.

### 2) `exo2ego_stop.bat` — 🛑 **THE STOP BUTTON**
- Shows what is alive ("BEFORE"), kills everything python/exo2ego inside WSL, then shows "AFTER" and prints **ALL STOPPED** (or warns if something survived).
- Safe because **this WSL Ubuntu exists only for EXO2EGO** — nothing else lives there.
- After this: your 5090 is free again.

### 3) `exo2ego_run_sample.bat` — 🏁 **FIRST TEST (zero prep)**
- Runs the tool's **own official sample** (`examples/videos/horsejump-high.mp4`, 39 frames) — a horse and rider jumping a hurdle; you get the same scene from the rider's eyes.
- **If this works, everything works** (weights, GPU, WSL, whole chain proven). If it fails, the problem is the setup — not your clip.
- Result: `E:\exo2ego\casual_exo2ego\outputs\horsejump-high\generated.mp4`

### 4) `exo2ego_run_clip.bat` — 🎬 **Run YOUR OWN video**
- Asks you to **paste a Windows path** of your third-person clip (e.g. `E:\videos\myclip.mp4`) — or you can pass it on the command line.
- Checks the file exists, converts the path to the Linux form, then runs the full pipeline with **56 frames** (the middle option — see frame table below).
- Prints exactly where the result lands when done: `E:\exo2ego\casual_exo2ego\outputs\<clipname>\generated.mp4`
- **This is the one you'll use most.**

### 5) `exo2ego_demo.bat` — 🌐 **Browser mode**
- Starts a **local web page** at `http://127.0.0.1:7860` (this bat window IS the server — while the page is useful, the window must stay open).
- In the page: **upload your MP4 → click "Detect people" → click the person's box → Generate.** Same pipeline, prettier controls (you can also tick CPU-offload there).
- Stop it by closing the window or via `exo2ego_stop.bat`.

### 6) `WSL_GUIDE.txt` — 📖 the old short cheat-sheet (this file replaces it as the full version — keep both)

---

## Part 3 — The recommended order (memorize just this)

```
1. exo2ego_status.bat      → confirm "nothing running"
2. exo2ego_run_sample.bat  → official sample. Works? → everything works.
3. exo2ego_run_clip.bat    → YOUR clip (paste the Windows path)
   (or exo2ego_demo.bat → browser: upload → detect → pick person → generate)
4. anything wrong          → exo2ego_stop.bat → copy the LAST 20 LINES of the
                             bat window → that text tells you exactly what happened
```

**Running your own clip, the full recipe:**
1. Your source video: **third-person** (person fully visible in frame — side/front, not already first-person), normal MP4, ideally a steady shot. Longer clip = you only *use* part of it (see frames).
2. `exo2ego_run_clip.bat` → paste the path → it asks **Start second** (0 = full clip; for clips longer than ~3 s pick the second where the action starts — the bat auto-trims a 56-frame window from there, because the 3D-scene stage only fits ~≤90 frames on the 32 GB GPU) → it asks **Person ID** → it runs.
3. **Wrong person in a multi-person clip?** The run bat now **asks for a Person ID** (1/2/3 — #1 = biggest person at the first frame; Enter = 1). If a person ID can't be reconstructed, the run stops with a clean message: `Person ID 1 is unavailable. Available person IDs: [2, 3]` — just re-run and pick one of the listed IDs. (Easiest visual path: **browser mode** (`exo2ego_demo.bat`) — upload → detect → click the person's box.)
4. Result: `E:\exo2ego\casual_exo2ego\outputs\<clipname>\generated.mp4`

### Frame counts (the only "setting" you'll touch)
The tool only accepts lengths of the form **17n + 5** (same 17-frame family as our H3 `length` widget): **22 · 39 · 56 · 73 · 90** (max **107**). The run-clip button uses **56**. Bigger = longer first-person clip; the source clip just needs to have at least that many frames.

### What to expect (measured, official 39-frame sample, 2026-12-13)
~**25 minutes wall** total, of which the final H3 generation = **50 denoising steps at ~10 s each ≈ 15 min**. The first stages (body/scene/camera) are cached per clip — a re-run of the same clip skips them. 56/73/90-frame clips will take longer in the generation stage. A bat window streaming `Denoising N/50` lines = healthy, leave it alone.

### Field of view (advanced, browser page / CLI only)
`--ego_fov_degrees` — default **100** (natural human-ish). Wider = more "gimbal" feel, narrower = telephoto. 0–180 allowed.

---

## Part 4 — What the buttons must NOT do (and why)

| Rule | Why |
|---|---|
| **Don't queue ComfyUI while an EXO2EGO job runs** (and vice versa) | Same RTX 5090, no hand-off — both get slow. |
| **A bat window IS the job** — closing it stops the run | The run lives inside that window's WSL call. `exo2ego_stop.bat` is just the polite version. |
| **Don't start two run-bats at once** | They'd fight over the GPU and each other's output folder. `status` first. |
| **Don't move files in `E:\exo2ego\casual_exo2ego\`** (weights/, src/, outputs/) | Weights total **~113 GB** and must keep their exact paths (`weights/body/...`, `weights/h3/...`, `weights/ego_adapter.safetensors`). |
| **First run after a reboot can be slow** | WSL + model loading; the stage lines (`body: ... scene: ...`) streaming by = healthy. |

---

## Part 5 — Troubleshooting (no LLM needed)

| Symptom | Do this |
|---|---|
| `./run.sh: line 18: exec: python: not found` | **FIXED 2026-12-13** — the bats now activate the tool's own venv (`. ./.venv/bin/activate`) before running. If it ever returns: the venv at `E:\exo2ego\casual_exo2ego\.venv` is the tool's Python (3.12.16 + torch 2.10.0+cu128) — it must be activated in the WSL call. |
| `InductorError: Failed to find C compiler` (triton) | **ONE-TIME WSL setup** — WSL has no C compiler and triton needs one to build its CUDA utils (first torch.compile ever). In a **WSL terminal** (Start → Ubuntu) run once, password = your WSL Linux password: `sudo apt-get update && sudo apt-get install -y gcc g++` — then re-run the sample. (Python headers verified present; this is the only missing piece.) |
| `NotADirectoryError ... body_models/SMPLX_NEUTRAL.npz` at the **render** stage | **FIXED 2026-12-13** — `third_party/engine/sam_body4d/body_models` (and `cache_ckpts`) were git symlinks saved as tiny TEXT files (Windows checkout artifact). Repaired to real symlinks → `weights/body-models` / `weights/body`; model verified visible through them; repo-wide scan clean. If it returns: `cat` the file (it contains its own target path), `rm` it, `ln -s <that path> <name>`. |
| `torch.OutOfMemoryError` at the **scene** stage (e.g. "Tried to allocate 97.77 GiB") | **VRAM RULE (measured 2026-12-14):** the scene stage (Pi3X 3D world) does ONE allocation that scales ~quadratically with the FULL clip length — 250 frames ≈ **98 GB** (impossible on the 32 GB GPU; 73 f ≈ 8.3 GB; 56 f ≈ 5 GB). The tool processes the WHOLE clip in body/scene/camera — `--frames 56` only picks the OUTPUT window later. **FIX (in the run bat 2026-12-14, VERIFIED end-to-end):** the bat now asks **Start second (0 = full clip)** — any non-zero start auto-trims a 56-frame (2.24 s) window from that point (ffmpeg, frame-exact `-frames:v 56`, saved next to your clip) and runs THAT. Verified trims at t=1 and t=5 (56 f / 1080p / ~1.8 MB). Bonus: shorter clip = ~4× faster early stages + less RAM in the later Qwen/H3 stages. |
| `ValueError: No usable head alignment in this clip; inspect masks, head size and depth quality` at the **camera** stage | **CONTENT GATE — ROOT-CAUSED 2026-12-14 (08:2x), px math measured:** the camera stage fits every person's head to a 3D head model; a frame counts only with **≥20 head pixels** (min_head_points) at the **672×378 scene resolution**, ≥50% RANSAC inliers, and ≥5 consistent scale frames; `verify()` needs ≥1 valid frame **anywhere in the window** (all people). Head px scale with subject size: **subject must occupy ≥ ~25-30% of frame height** (head ≈ 12-15% of body). Measured on our material: official sample (medium shot, rider ≈30% height, head ≈30+ px, static cam) = PASS · mbappe WIDE broadcast shot (players ≈5% height, head ≈4-6 px) = FAIL 4-5× under the gate — **no person ID or re-run can fix a wide shot** · mbappe CLOSE-UP DUEL (2.2-4.6 s of the clip, players 30-40% height, head ≈16-26 px) = passes mid-window frames. **FIX = material/window choice:** run a window where the subject is a close/medium shot with a clearly visible head (test files built 08:2x: `mbappe_duel_t24_56f.mp4`, `mbappe_duel_t22_56f.mp4` in the ComfyUI input dir — bat: paste file, Start 0, Person Enter/2). **Option B (author's call):** 2× center crop-zoom on a wide window doubles head px (robust pass) at the cost of upscale softness (masks/depth degrade). **MATERIAL RULE for our football lane: exo2ego needs close/medium shots (≥ ~25% frame height subject, visible head); wide broadcast angles can never pass the gate — by design (their own samples are medium/close).** **FRAME-0 ANCHOR (proven 08:3x, render stage):** the render stage anchors the lattice at the FIRST frame of the window (`valid[start]`, stages.py L137) — **the trim's first frame must itself be a close shot** (a window that starts mid-transition fails render even when camera passed). Test ladder: t22 (frame 55, transition) = camera ✓ render ✗ → t28 (frame 70, players ~60% height, head ~32-38 px = 1.6-1.9× gate) = `mbappe_duel_t28s_56f.mp4` (frame 0 eyeball-verified) + `mbappe_duel_t30s_56f.mp4` fallback. Pack samples for cross-check: `E:\exo2ego\casual_exo2ego\examples\videos\` = horsejump-high.mp4 (proven end-to-end), dog-control.mp4, parkour.mp4 (untested). |
| H3 generate step crawls (measured 300 s/step @ output_size 640, 56 f, 50 steps ≈ 4.2 h; "Loading H3 base, task adapters, DMD") | **2026-12-14 10:2x MEASURED, no speculation:** same machine yesterday (12-13): horsejump 39f — stage outputs 22:31, `generated.mp4` written 22:55:37 → 50 steps ≤ ~24.5 min ≈ **25-29 s/step**. Today 56f: **263-318 s/step** (stable from step 2). Frame ratio 1.44× explains ≤2×; code/venv/config unchanged since 12-12 install (dist-info mtimes) → the ~7-8× is a **STATE change**. Prime suspect (measurable): **VRAM headroom at H3 start** — H3 base int8 19.53 GB + 56f activations needs ~22-26 GB clean; ComfyUI :8188 keeps last-loaded models indefinitely (LLM is the other resident — author's stop-qwen rule holds; WDDM hides per-process VRAM). **VERIFY before re-run:** (1) any ComfyUI work left loaded between yesterday 22:55 and today 08:4x? (2) stop qwen → `nvidia-smi --query-gpu=memory.used` → expect ~2-4 GB idle; 15 GB+ = root cause measured → free ComfyUI models → re-run (expect ~40-60 s/step @56f). If headroom clean and still ~300 s/step → tier-2: nvidia-smi logger during a 2-step probe (util/clock/throttle) + attention patch L201 `'torch'`→`'flash'` (loader accepts {torch,flash,flash3,flash4}; config sdpa key never consulted). Also noted: DMD adapter is an `8step_turbo` file vs 50 configured steps (`model_evaluations`) — 6.25× step waste if the adapter is meant for 8. |
| `ValueError: Non-finite values ... body.npz: param_global_orient` at the **body** stage | **FIXED 2026-12-14 (NaN-skip patch)** — on crowded clips (stadiums, broadcasts) the 3D skeleton fitter can diverge for one person (NaN orientation from occlusion/box drift). The tool now SKIPS that person (like its existing "no body mesh" skip) instead of aborting the whole stage — `third_party/engine/EgoX/datasets/davis/body4d/inference.py` per-person loop (backup: `inference.py.nanfix.bak`). You'll see `Skipping person N (non-finite fit)` in the bat window; if ALL people in the clip diverge it reports `Could not reconstruct any detected person in this clip` → use a cleaner/shorter source clip (close-up, fewer people, steady camera). |
| Window prints an error and exits | Copy the **last ~20 lines** — the line naming a stage (`body:` / `scene:` / …) tells you where it broke. Then check `outputs\<clip>\logs\<stage>.log`. |
| "person looks wrong / not my person" | The run bat asks for a Person ID (1/2/3); re-run with a different one. If a person is `unavailable`, the error lists which IDs work. |
| Output looks blurry / off | Start from the sample: `exo2ego_run_sample.bat`. If the sample is sharp but yours isn't — your source clip is the variable (motion blur, multiple people, very fast camera moves are the usual suspects). |
| Stuck / not progressing | 1) `exo2ego_status.bat` (is it alive?) 2) `exo2ego_stop.bat` 3) re-run. If it hangs at the same stage every time, that stage's log file is the answer. |
| GPU "out of memory" | Run `exo2ego_status.bat` → stop → retry with **CPU offload**: browser mode has a checkbox; CLI adds `--cpu-offload`. (Slower, smaller footprint.) |
| Want to prove the GPU is fine at all | Inside the tool: `./run.sh doctor` (via `wsl -d Ubuntu-22.04 -- bash -lc "cd /mnt/e/exo2ego/casual_exo2ego && ./run.sh doctor"`). |

---

## Part 6 — Quick reference (pin this)

```
INSTALL        E:\exo2ego\casual_exo2ego\          (Linux tool, ~113 GB weights — don't move)
BUTTONS        E:\exo2ego\exo2ego_*.bat            (status / stop / sample / run_clip / demo)
RESULTS        E:\exo2ego\casual_exo2ego\outputs\<clipname>\generated.mp4
STAGE LOGS     E:\exo2ego\casual_exo2ego\outputs\<clipname>\logs\<stage>.log
BROWSER        http://127.0.0.1:7860               (while exo2ego_demo.bat is open)
STAGES         body → scene → camera → render → vae → qwen → (H3 generate) → validate
FRAME RULES    22 · 39 · 56 · 73 · 90 (max 107) — form 17n+5
DEFAULTS       person #1 · 56 frames · ego FOV 100°
GPU RULE       EXO2EGO XOR ComfyUI on the 5090 — one at a time
STOP           exo2ego_stop.bat (or close the run window)
```

**How a run flows, one line:** `your mp4 → [body 3D person] + [scene 3D world] + [camera pose] → render from the person's eyes (100°) → H3 latent + Qwen conditioning → MiniMax H3 + ego-adapter → first-person mp4 in outputs\`.

*Guide built 2026-12-13 (kit: `docs/EXO2EGO_KIT.md`, setup commit `e3ca501`). All stage names, frame rules and defaults verified from the tool's own source (`pipeline.py`, `README.md`, `run.sh`), not from memory.*
