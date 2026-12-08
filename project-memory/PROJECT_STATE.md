# Project State

## AI Stack (The Engine)
- **Agent Brain (ACTIVE 2026-12-06 17:4x):** **Qwen3.8-27B Heretic-Abliterated-Uncensored** (`D:\models\qwen\RVN-Q4_K_M-mtp.gguf` @8108) — author switched to it this evening to investigate the model-routing failures (D388); :8112 Qwen4-basalt + :8110 qwen4-uncensored + :8100 qwen-local all DOWN at probe (one model at a time, 32 GB VRAM). **D388 (12-06): the `qwen-local` route's config model id was fixed to `D:\models\qwen\Qwen3.8-27B-NVFP4-MTP-LOW.gguf`** (was the Q4_K_M path — mismatched the id `start_qwen_8100.bat` loads, which is what :8100 serves → the `UNKNOWN_MODEL` dropdown failures; backup `cordis.patch.yml.bak-2026-12-06`). Jobs route to whatever server is UP — swap brains with `D:\models\qwen\swap_to_{qwen,heretic}.bat` (author action; kills the live session's server) BEFORE picking that route. Previous brain **Qwen4-35B-A3B-NVFP4** (`C:\models\qwen\qwen4\Qwen4-35B-A3B-NVFP4.basalt` @8112) — active 12-05 23:47 → 12-06 morning. Chat drops during swap; resume via memory files. Swap bats: `D:\models\qwen\swap_to_{heretic,qwen}.bat` (netstat-based kill + :8108 health-wait).
- **VISION ON HERETIC (2026-12-02, author ask):** the :8108 server originally launched WITHOUT mmproj → no image input. The 0bserverx repo ships NO mmproj (LLM weights only — file listing verified: RVN-*/Q4_K_M/GSQ series, no mmproj slot) and abliteration only transforms LLM TEXT weights (dimensions + vision tower + projector interface unchanged), so the SAME base-family projector works: **`--mmproj "D:\models\qwen\mmproj-BF16.gguf"`** (0.87 GB; already proven on the :8100 base brain) — added to BOTH `start_heretic_8108.bat` and `swap_to_heretic.bat` (12/2 17:0x). **TWO LAYERS WERE NEEDED (author: "its not allowing me to add image to this session"):** (1) the llama-server bat `--mmproj` flag (done), AND (2) the **DSH profile model declaration** — `C:\Users\user\.dsh\profiles\web\cordis.patch.yml` `heretic-analysis` model was `input: [ text ]` (that's what blocked image attach in the GUI; all vision models declare `[ text, image ]` like :8100) → changed to `input: [ text, image ]` (12/2 17:2x). **Both active from the next :8108 server restart + new DSH chat (the running chat captured its declaration at session start); verify post-restart with `read_image` on a still.** If a new chat still shows text-only: the dsh web process itself must be restarted (desktop `run-dsh.bat`).
- **Writer Models:** Gemma4-31B-QAT (@8106) as default; Ortenzya Q5 (@8107) as prose backup.
- **Hardware:** NVIDIA RTX 5090 (32GB VRAM) + 64GB System RAM.
- **Second machine (2026-11-03):** GTX 1660 Ti (6 GB) + 16 GB DDR4. User is running **qwen3.5-4b Q6** via llama.cpp (machine unconfirmed, assumed the 1660 Ti box — the 18 s-for-"hi" timing fits CPU-only + thinking-mode). Ideal config: `qwen35_4b_q6_server.bat` (workspace root: `-ngl 99`, 8192 ctx, flash-attn, q8 KV, `/no_think` system prompt). Verify "offloaded N/NN layers" in the log.
- **llama.cpp:** `D:\llama` = **b11960** (CUDA 13.4 self-contained, upgraded from b11583 on 2026-10-29 — D204 in-place pattern, old build at `D:\llama_bkp_b11960_*`). Above CVE-2026-116096 fix line; v0.8.0 adds LFM3 / DeepSeek-V4.1-Flash / Flint arch support. Restart 8100 via `D:\models\qwen\start_qwen_8100.bat`.
- **SLA (Sparse Linear Attention):** Used in MiniMax H3 workflows to keep 1MP generation under 4 minutes.

## H3 VIDEO ROUTES — SPEED + VERDICTS (consolidated 2026-11-30 — SINGLE SOURCE OF TRUTH)

**Rule: before proposing ANY workflow base or claiming a route is "tested/fastest", check this table first — never pick a base from whatever is in front.**
All speeds measured on the 5090 at the noted settings (ABCD = 15 s @1 MP fixed seed, 2026-10-25/30, D200; kitchen = 5 s @1 MP, 2026-10-30).

| Rank | Route | Workflow file | UNET + LoRA | Steps | Measured speed | Verdict |
|---|---|---|---|---|---|---|
| 1 (measured) | **Pika H3 Flex + Kitchen INT8** | `special\pika_h3_flex_ref2va_kitchen_LOCAL.json` (+`_480p`) | Pika H3 Flex base `minimax_h3_fl2va_pruned_int8_convrot` + 2 bf16 LoRAs @ 1.0 | 6 | **4.98 s/it** (5 s @1 MP = 66.86 s; dense = 114.4 s = 2.65× faster) | Fastest per-iteration measured; character/face-focused fine-tune; UNTESTED for 2D doodle style |
| 2 (DEFAULT) | **C — FastH3 OmniRef TEMPLATE** | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE.json` (+`_novideo`) | `fasth3_omniref_8step_pruned_int8_convrot` (22.2 GB) | 8, cfg 1 | **16.2 s/it no-video · 569.8 s with-video (fastest overall)** | **Author favourite (10-30: "really liked the output of the 3rd one (C) with and without audio") → DEFAULT fast H3 route** (omni refs `<Picture 1>`/`<Video 1>`/`<Audio 1>`; plain t2v works but not its strength) |
| 3 | **D — FastH3 i2v TEMPLATE** | `special\ABCD_test_D_FastH3_i2v_TEMPLATE.json` | `fastvideo_fasth3_8step_v2_pruned_int8_convrot` (22.1 GB) | 8 | **22.2 s/it flat** | Fast **i2v** option (ref = first frame; follows ref aspect) |
| 4 | **B — HyperFlow 8-step** | `special\ABCD_test_B_H3_HyperFlow_Fast_LOCAL.json` | standard H3 UNET + `minimax_h3_hyperflow_8step_v1.0` LoRA | 8 | 36.74 s/it (631 s total) | Identity held, clean; slower |
| 5 | **A — FastH3 Omni R2V (NVFP4)** | `special\ABCD_test_A_FastH3_Omni_R2V_LOCAL.json` | `fasth3_omniref_qad_nvfp4_comfy` (13.8 GB) | 8 | 37.05 s/it (653 s total) | **Follows the VIDEO ref hard** (scene content comes from the video, not the prompt) — use deliberately, not by accident |

**Not a speed benchmark (character BEHAVIOR test only, Oct 29–30):** `h3_behavior_test_{jaisal,zidhan}.json` (workflows ROOT, not special/) — standard H3 UNET `minimax_h3_fl2va_pruned_int8_convrot` + **turbo 4-step LoRA** `minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16` @ 0.75, 4 steps, 512×512, 124 frames @24 fps. Question it answered = "do Jaisal/Zidhan perform the action correctly?" — NOT "which route is fastest" (that = the ABCD table above).

**Derived defaults (2026-11-30):** fastest STYLE test = `doodle_style_test_C.json` (built from C's graph — author's fastest tested + favourite route; ref = `doodle_ref_c05.png`, 9:16 1 MP 768×1376, 5 s, prefix `doodle_style_test`). H3 native clip = 5–15 s; "1 minute" = 4–6 beats concatenated. Long video 30–300 s exists (ComfyReel) but refs are beat-concats.

## Current Objective (2026-10-14)
**The Movie Project: Episode 1.**
Moving from the "Ground Reality" (First Half) to the "Mind-Trip" (Second Half).

**ACTIVE (2026-12-08 07:47 IST, T940) — Channel ① first upload + 3-style BAKE-OFF:** author picked TOP-5 #3 = **Al-An'am 6:42** (comfort framing, D390). Author order (verbatim): prepare ALL THREE styles, he cross-checks, then weekly style-rotation plan (D396 doc-first). Builds (all 1080×1920 · 40.0 s · silent D041/D250 · B_indigo D244-Tue · handle @learnhadithAndQuranDaily), artifacts in `data\lesson\bakeoff\2026-12-08_6-42\` (+ shared `script.md`):
  ① Template B (our 2D line-art engine) `b_2d_templateB.mp4` — **RENDERED + ffprobe-verified** (1.42 MB)
  ② HyperFrames (2.5D/motion lane, project `session_tmp\hf_6_42`) `c_2d5d_hyperframes.mp4` — **RENDERED + verified** (4.79 MB; check 0 errors; 54 s render)
  ③ Blender 5.2 EEVEE real-3D `b_3d_blender.mp4` — v3c build SOLVED (camera + text) but **SUPERSEDED — render track stopped on author's order**.
  **AUTHOR VERDICT (12-08 08:53 IST, D397): all 3 = TEXT-ONLY → "there is no visual language here"** → real visual language REQUIRED: stickman graphics in a Muslim way, real motion, aesthetics (his examples: stickman walking · sitting under a tree · tree with flowers); reference bar = the themes animation (S1 Jaisal race). **HANDOVER: all rendering duties → a Qwen 4 session** (author switches models; "lets stop this, and handover to qwen 4").
  **HANDOVER RECORD (D396 doc-first, DONE):** `docs\ARCHITECTURE_CH1_LEARNHADITH.md` **v2** = full brief for the Qwen 4 session — locked 4-beat 6:42 script (source `data\lesson\bakeoff\2026-12-08_6-42\script.md`), hard constraints (1080×1920 · ~40 s · silent D041/D250 · comfort D390 · handle @learnhadithAndQuranDaily), existing artifacts ①②③ + keyframes, machine/tooling gotchas (Blender 5.2 headless proven list, ffmpeg paths, D192), and the 9-step D367 loop (propose 2–3 staging options → **author picks** → build → frame review → ffprobe D240 → handover → author uploads → POST /api/episodes ledger → doc+commit → rotation plan).
  **NEXT (Qwen 4 session):** read the v2 doc §7 → propose visual-language options → author picks → build. Then first upload (① 0→1, his call on 6 accounts vs wait for X) + weekly style-rotation plan.
  **Also live 12-08 (T935–T938):** Tailscale serve LIVE (DSH GUI token URL + `/comfy` + Java API `:8090` — phone-verified) · Java lesson-api RUNNING `:8090` (T930, D394; phone got TOP-5) · D395 (LeetCode after 2 channels running + 3rd in progress) · D396 (architecture-doc discipline) recorded.
**ACTIVE LANE (2026-12-05, resumed 12-05 05:55 IST):** character master-sheet workflow (Jaisal Cut) — BUILT + validated, author runs per D192: `sheet_panels_char{1,2}.json` (5-panel identity-edit sheets) → `utilities\build_char_sheet.py` (PIL compositor, JoshDaws layout) → H3 A/B (full sheet vs `--clean` sheet) answers the height/weight question. Cast = D137 adult set governs (D370). House-prompt fix (quality-floor rewrite + hero plate) and 360-pano plan await author's call. **RESUME POINT = `CURRENT_TASK.md` movie section (~line 534, incl. the SESSION HANDOFF block).**
**PARALLEL LANE (2026-12-05 13:0x, D372):** Qwen4-35B-A3B uncensored (synthetic0x Heretic-Q5_K_M) animation-skill bake-off vs Heretic-27B @8108 — downloads running (pwsh-298/299/300) into `D:\models\qwen\qwen4\` + b12977 zip in `D:\llama\` (author extracts manually).

## Current Status
- **Setting:** Kerala village, 2026.
- **First Half:** Fully scripted with high-depth dialogues, cinematic transitions (Coconut Tree Wipe), and emotional beats.
- **Second Half:** Transitioning into the 1950 World Cup (Black & White).
- **VRAM Management:** STOP Qwen 8100 when running Gemma writers to avoid OOM.
- **Git Safety Net (D131):** all `.md` files committed via `utilities\commit_md.ps1` (scheduled task `VsCodeMcp-MdDailyCommit`, daily 22:30). Nuked/corrupted files are restored from git history.
- **Local RAG (D194, 2026-10-25):** `D:\models\vsCodeMcp\rag\` — chunking → embedding → vector store → search. Replaces "load all MD at once". Daily task `VsCodeMcp-RagDaily` (08:00) fetches AI news (Reddit/HF/X) + re-indexes project MD. Stack: `all-MiniLM-L6-v2` CPU embed (sentence-transformers; **Ollama NOT installed**), **FAISS-cpu** store (ChromaDB Rust bindings broken on this machine — D194). Query: `rag\.venv\Scripts\python.exe rag\query.py "<keywords>"`. Seed 2026-10-25: 1,248 project chunks + 65 news items.
- **Batch runner (2026-11-27):** daily task `VsCodeMcp-BatchDaily` (08:00, WakeToRun + StartWhenAvailable) runs `utilities\run_batch_daily.ps1` — all batch jobs one by one, idempotent + resume + sha256-verified, logged to `batch_logs\`. Chain: IPv4 proxy prereq (8888) → RGBMocap model downloads direct-curl into `D:\RGBMoCapInstaller\toyxyz_RGBMocap\models\` (`pva` pvanet.pt 3.3GB Drive = **Drive per-file quota, auto-retries daily** · `rife49` ready · `sam31_people` ready; store = 30.1 GB verified) → **community watch** (`rag\weekly_watch.py`, daily, appends `DAILY_WATCH.md` block) → **lab watch** (`utilities\weekly_lab_diff.py`, Mondays, auto-cutoff + `rag\news\lab_watch_<date>.md`). Replaces the session reminders (deleted 11-27). No CLI (avoids app-lock collision), no GPU work (D192). RAG daily stays its own task (`VsCodeMcp-RagDaily` 08:00).

## CONTENT OPERATION — 4 CHANNELS (visible to EVERY session; full details = `docs\CHANNELS_PLAN.md`)

The author runs **4 content channels** (daily from 2026-11-25). Single source of truth = `docs\CHANNELS_PLAN.md` (formats, pipelines, data sources, per-channel open items). Compact map:

| # | Channel | Purpose (author) | Language | Cadence |
|---|---|---|---|---|
| 1 | **learnhadithAndQuranDaily** | "for becoming better muslim" — daily 40 s hadith/Quran **EXPLAINERS** tied to current affairs, always a WARNING beat, **NO recitation audio** (copyright) | EN+ML (8 accounts) | Daily |
| 2 | **pradhaana_prashnam** | revenue — punchline-first issue explainers ("the main issue"), news-scraper fed, simple-yet-effective humor | ML | weekly/daily (news-driven) |
| 3 | **Football Talkies** (malabar baller) | revenue — house football grammar (pieceboard essays + 90-sec tactical shorts): 2D team-jersey colors, one-mechanism, voice-only masters since 2026-12-06. **F2 Chelsea re-cut CLOSED ("f2 is fine"): P1 78.00s + P2 77.87s finals delivered.** Channel record = `docs\CHANNELS_PLAN.md` §Channel 3 | EN | per major match |
| 4 | **Jaisal Cut** | "where as artist i perform" — the author's own art / cinema (Krea2/ComfyUI character lane) | — | slow-burn (cinema, own timeline) |

**Shared standards:** 1080×1920 @60 · Template B v8 · **D041 HARD: no music ever** (natural sounds only) · narration = Voice Studio · SFX synthesized · distribution cuts + ffprobe verify. **Football is being rebuilt** as the 90-sec animated tactical short (D342-D347 — see `DECISIONS.md`); first production = BAR vs ATM.

## AUTHOR'S FUTURE PLAN (visible to EVERY session; full detail = `project-memory\CAREER.md` — READ IT FIRST, D251)

The author's whole future plan (single source of truth) = `project-memory\CAREER.md`. Compact map:
- **The film (soul line):** the Jaisal project (two-timeline Kerala football film — his story) + his-story short film + kids' cartoon. Bespoke AI video (Krea2 refs → MiniMax H3). **Also his interview portfolio** — "one body of work, two payoffs: the film AND the job."
- **The content operation:** the 4 channels above (① hadith/Quran = becoming a better muslim; ② pradhana + ③ football = revenue; ④ Jaisal Cut = art). "First one is for becoming better muslim, other two are for revenue."
- **The job (deadline):** remote offer > 11 LPA by **March 2027** (by Eid/Ramzan 2027). Java + Spring + **Angular** + AI-pipeline-as-differentiator → GCC/Europe/US-remote.
- **GOAL (re-confirmed 11-23):** ① content deadline FIRST — **50+ total video uploads + 5 completed Jaisal-Cut videos** → ② THEN Angular learning + interview-prep → ③ job by Eid al-Fitr/Ramadan 2027.
- **Daily floors (the "ambitious and lazy syndrome" trait → FLOOR + SPRINTS):** 1 NeetCode problem/day + check-in · Quran/Arabic 30–45 min/day · pushup ladder 20→100. "The most beloved deeds are the constant ones, even if small."
- **Current window (12-01):** TWO-WEEK channel-stabilization (→ ~12-15) before job-market prep resumes. Author verbatim: "taking things slowly putting trust in allah."
