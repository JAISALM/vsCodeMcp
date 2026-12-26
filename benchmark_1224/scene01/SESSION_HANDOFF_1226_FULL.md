# COMPLETE HANDOFF — 2026-12-26 (replaces SESSION_HANDOFF_1226.md)

Author said the earlier handoff missed compacted items. This file carries
EVERYTHING from the compacted session + 12-26 work. All paths are FULL paths.
Author is distressed and decision-fatigued: be kind, output-first, full paths
only, proper detail, no half-baked items, no creative calls (D367).

## 0. Start protocol (D496 — first substantive turn of ANY session)
Read in order, then emit the MEMORY LOADED line before answering:
1. `D:\models\vsCodeMcp\project-memory\PROJECT_STATE.md` (97 lines)
2. `D:\models\vsCodeMcp\project-memory\CURRENT_TASK.md` — NEWEST FIRST (head ~60 lines)
3. `D:\models\vsCodeMcp\project-memory\DECISIONS.md` — latest D-numbers (at D581)
4. Lane add-ons: CH1/CH2/CH3/Jaisal-Cut -> `D:\models\vsCodeMcp\docs\CHANNELS_PLAN.md` +
   board in `D:\models\jaisals_workbook\<lane>\board\` · workflow work ->
   `D:\models\vsCodeMcp\docs\WORKFLOW_QUEUE.md` (backlog: QUEUED count + top 3)
Line: `MEMORY LOADED: PROJECT_STATE (<n>L) · DECISIONS -> D<latest> · CURRENT_TASK (<date>) · QUEUE: <n> queued`
Morning check (AGENTS): `Get-ScheduledTaskInfo VsCodeMcp-RagDaily` + audit.log
START/END + skips.log + store freshness BEFORE anything else.

## 1. HARD RULES (all sessions, all agents)
- D192 agent NEVER queues/runs ComfyUI (no run_workflow / generate_image / run_template).
  Agent builds/edits JSON + validate_workflow (read-only) only. AUTHOR runs.
- D367 NO creative decisions (style, model, prompt wording, A/B defaults, naming).
  Options + data only; recommendation labelled as recommendation; wait for author.
- D041 NO MUSIC ever (all channels, all prompts): non_diegetic_music = "NO music,
  NO instrumental music, NO musical instruments, NO melody, NO beat, NO rhythm,
  NO soundtrack, NO song. Natural ambient sounds only."
- D493 ComfyUI runs ONLY 06:00-18:00 IST (company electricity). Nights = prep only.
- D554 ONE BRAIN at a time (VRAM 32 GB). Agent NEVER starts models. Swap = author bat.
- D518 downloads: state destination+size+URL first; curl -L -> ASK on failure ->
  real browser only with explicit approval. Use `D:\models\vsCodeMcp\utilities\smart_download.ps1`.
- D291 evidence for every done (ffprobe / validate / hash), never "probably fine".
- D386 author ear = final voice gate. D131 md files committed daily 22:30 (VsCodeMcp-MdDailyCommit).
- NO subagents / subagent_fork THIS SESSION (DSH crash 12-25 triple-fork). Inline only.
- FULL PATHS in every reply (author scolded twice). Relative paths = banned.
- Seed EVERYWHERE: 261662374822964.
- Two ComfyUI trees: LIVE = `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI` (:8188);
  `E:\ComfyUI_windows_portable\...` is NOT loaded (models only). Workflows tab lists
  ONLY `user\default\workflows` — every delivered file must be copied there SAME TURN,
  Test-Path verified (repo = git master, UI dir = where author finds it).
- Memory editing: `CURRENT_TASK.md` (807 KB, "binary" to edit tool) -> pwsh
  ReadAllText/.Replace()/WriteAllText, NEWEST FIRST. DECISIONS.md -> pwsh append.
  DSH checkout `D:\dsh\` (not the workdir). GUI http://127.0.0.1:3080, tz Asia/Calcutta.

## 2. THE 8 LAYERS (docs\STRICT_ENFORCEMENT.md, 142 lines — READ before any workflow edit)
S1 Prompt-chain: trace conditioning link -> source node; widgets_values AND every
widgets_values_named text key must equal canonical prompt (converter prefers named).
S2 Refinement chain: H3 VIDEO only (face pass + overall pass) — N/A for image lanes.
S3 Seeds: 261662374822964 fixed in every KSampler/RandomNoise. randomize = forbidden.
S4 No gray: pika-class UNET needs pika turbo @1.0 — N/A for Krea2 native turbo.
S5 A32-class 3-min lane = H3 default workhorse — N/A for image lanes.
S6 Same-turn hygiene: registry row + LoRA card + doc box IN FILE + backlog report.
S7 Standing rules: D192/D367/D041/D462/D291 + T949 repo+UI byte-identical.
S8 RAG cadence: ONE call/day 08:00 (D494). RagEvening removed. Pause D497 ended 12-24.
Build checklist (AGENTS.md): version 0.4 NUMERIC float · last_node_id/last_link_id = max
· node shapes copied from known-working files · inputs in definition order · native
widgets_values shapes · validate 0/0 + converted count + no pruning · FRESH TAB ·
Pixaroma state blob in widgets_values AND named prompteach + HAND-PASTE (agent supplies
prompt code block + `utilities\<wf>_prompts_paste.txt` same reply).
Enforcement order: build -> audit -> validate_workflow 0/0 -> registry + doc box ->
memory -> reply names evidence. Gate fail = stop, root-cause, fix, re-run.
CHECKER STATE 12-26 17:0x: `session_tmp\strict_audit.py` is GONE (cleaned up).
Rebuilt checker: `D:\models\vsCodeMcp\utilities\strict_audit_gate1.py` (21 checks,
ALL PASS). Switch to the workbook folder does NOT trigger checkers — they run here.

## 3. CHANNEL MAP (docs\CHANNELS_PLAN.md)
1. learnhadithAndQuranDaily — daily 40 s hadith/Quran EN+ML, WARNING beat, NO recitation.
   First video READY 12-08 (d_visual_6_42.mp4 / d_doodle_6_42.mp4). Visual language
   handed to Qwen4 (D397). Profile pic CLOSED 12-10 (Kiarostami, author-accepted).
2. pradhaana_prashnam — Malayalam, punchline-first, news-fed. THIS SESSION's job.
3. Football Talkies / malabar baller — F2 Chelsea re-cut CLOSED ("f2 is fine").
   Frozen until Jan 2027.
4. Jaisal Cut — author's art/cinema (Krea2/ComfyUI). Shunyan H3 fallback lane.
Movie project (Jaisal film, two-timeline Kerala football): Episode 1, visuals per
`D:\models\vsCodeMcp\docs\MOVIE_PRODUCTION_GUIDE.md`, only after CH2 Ep1 ships.
Writer models: Gemma-4-31B-it-Q5_K_M @8105 = canonical screenwriter (D412); Gemma4 QAT @8106 runner-up.
Qwen4 = ALL CH1+CH2 animation (D413, hard rule). Qwen3.8 does none.

## 4. CURRENT JOB — CH2 Ep1 Scene 1 "The Infinite Loop" (decision rule agreed)
Target look (verified vs 23 HD frames): 2D flat characters (bean-head adults,
stick limbs, bold dark-plum outlines, flat colours, dot eyes) as BILLBOARDS over
soft 3D-rendered painterly worlds. 9:16 master 1080x1920 @30. Captions = pre-rendered
ml_text cards (never typed). No music. Halal ambience only. Grey Shunyan (#9B9B9B
skin, #7A7A7A shirt, #5E5E5E trousers, #3A3A3A hair, ink #241726) vs saturated world.
DECISION RULE (author 12-26, one last time): Gate 1 sheet Krea2 (1 attempt) ->
Qwen Image 2.1 + PoseStudio (1 attempt) -> both fail = sticker route DEAD, pivot
Shunyan to H3 short film (Jaisal Cut lane), script adaptation required. CH1 unaffected.
He did NOT fail: compositor renders clean, audio G5 PASS, captions solved, Thames
produced 67 s end-to-end. Test A/B failed on missing inputs, not impossibility.
The ONE unproven gate = flat-2D sprite sheet. Author per-episode work = record +
generate + approve; rest scripted. Scenes 2-7 are mechanical repeats once Scene 1 passes.

### GATE 1 — sprite sheet + plate P1 (author runs, ComfyUI 06:00-18:00)
DELIVERED + VALIDATED 12-26 17:0x:
`E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\CH2_GATE1_shunyan_sheet.json`
(repo master byte-identical: `D:\models\vsCodeMcp\workflows\movies\sheets\CH2_GATE1_shunyan_sheet.json`;
original `krea2_t2i_char1.json` untouched, backup `...bak-gate1-20261226`).
Stack: krea2_turbo_fp8_scaled + qwen3vl_4b_fp8_scaled + qwen_image_vae; BOTH realism
LoRAs (Krea2-realism-V2, famegrid_spicy_3167060) at 0.0; FameGridColorFinish BYPASSED;
2048x1024; euler/simple 10 steps cfg 1; seed 261662374822964 fixed; SaveImage prefix
`shunyan_sheet`; D480 doc box. Prompt = design spec section 2 locked cast + section 1
SPRITE_STYLE verbatim pose structure (see paste file). Negative = design spec section 1.
Gates: strict_audit_gate1.py 21/21 PASS + validate_workflow valid 0/0 (converted 12).
AUTHOR: open FRESH tab -> if node 200 empty, hand-paste from
`D:\models\vsCodeMcp\utilities\CH2_GATE1_shunyan_sheet_prompts_paste.txt` -> Queue ->
output `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output\shunyan_sheet_*.png`
-> copy to `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\shunyan_sheet_raw.png`
-> agent cuts 5 poses (rembg) -> judge vs
`D:\models\vsCodeMcp\benchmark_1224\scene01\references\southtoons_frames_hd\lookcheck_sheet_hd.jpg`
(5 checks: one person / grey-vs-saturated / bold outline dot eyes / white bg no text /
5 poses readable).
FALLBACK: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\LEEBLAAB-QwenImage21-Character-SHEET.json`
(qwen_image_2.1_bf16/int8_convrot + qwen3vl_8b) + PoseStudio
`...\VNCCS_PoseStudio_QI2.1_REFERENCE.json` (+VNCCS_QI2_PoseStudioV1.safetensors).
Same prompt/negative/seed/2048x1024.
PLATE P1 (only after sheet passes): `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\krea2_t2i_env_cine.json`
(krea2_turbo + Krea2_Cinematic_Artstyle + Krea2-realism-V2 — realism CORRECT for plates)
1080x1920, prompt in `D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\02_SCENE1_DESIGN_SPEC.md`
section 3 (P1 text + PLATE_STYLE). -> `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\plates\P1.png`.
Bus sprite: same Gate 1 workflow, prompt in GATES_1_2_3_DETAIL.md section 1A ->
`...\assets\sprites\bus_side.png` (slot bus_side, spare walk_side unused in Scene 1).
Full detail: `D:\models\vsCodeMcp\benchmark_1224\scene01\GATES_1_2_3_DETAIL.md`.

### GATE 2 — compositor (agent, Prompt B) — Steps 1-2 PASS
`D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py` (build/sheet/verify) +
`D:\models\vsCodeMcp\benchmark_1224\scene01\shots.yaml` (9 shots SH01-SH09 from
screenplay section C; placeholder durations 9.6/10.5/17.8/14.0/5.4 s until real audio).
Engine: Pillow/numpy/ffmpeg pipe, camera push_in/pull_out/pan/drift/hold ease-in-out,
fx vibrate/desat/blur/vignette/grain, seed 261662374822964. Step 1: 90f/3.000 s PASS.
Step 2: 120f/4.000 s + `D:\models\vsCodeMcp\benchmark_1224\scene01\out\sheet.jpg` +
G6 no black spans (G0 correctly reports real assets missing = stand-in mode).
Steps 3-4 pending: captions from ml_text manifest (exact placement, native size, no
stacking) + audio back-to-back + SFX + loudness -15.5 LUFS + 9x16/16x9 outputs + G0-G6.
Durations from real `D:\models\vsCodeMcp\benchmark_1224\scene01\audio\S01_L01.wav`..`S01_L05.wav`.
Verify gates: G0 paths exist · G1 plate+camera+line range, no unknown IDs · G2 caption
coverage 100%, no overlap, never two cards · G3 video = audio + tail +-0.1 s · G4
1080x1920/30fps, sprites in safe area · G5 loudness within 2 LU of -16, no music-like
track · G6 no black frames, no frozen span >12 frames outside holds.
Claude pack: `D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\` (01 screenplay,
02 design spec, 03 skill ch2-plate-sprite, 04 prompts A-D). Audio spec:
`D:\models\vsCodeMcp\benchmark_1224\scene01\claude_audio\05_NARRATION_SPEC_S01.yaml` +
`06_BED_PLAN_S01.md`. mix_bed.py WORKING (all G5 PASS). Caption cards:
`D:\models\vsCodeMcp\benchmark_1224\assets\ml_text\` (130 cards).

### GATE 3 — H3 motion cycle (after Gate 1, Scene 1 does not wait)
Approved `shunyan__stand_front.png` -> `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\h3_r2v_pose_test.json`
(camera locked, idle, NO music, seed 261662374822964) -> frames -> rembg ->
`D:\models\vsCodeMcp\benchmark_1224\scene01\motion\shunyan_idle\`. Spec in
GATES_1_2_3_DETAIL.md Gate 3. If drift -> Scene 1 ships camera-only.

### Benchmark / Thames / Remotion (all closed)
Benchmark FROZEN (D572/D573). Tests A+B judged trash. Remotion/Thames RETIRED as
CH2 engine (output BAD; Thames skill = bean-head grammar but no South Toons ground
truth). GitHub-by-style search (5 API queries) = nothing production-ready.
Plan: `D:\models\vsCodeMcp\docs\CH2_PLAN_1226.md` + `D:\models\vsCodeMcp\docs\CH2_OWN_SKILL_RESEARCH_1226.md`.
DECISIONS D582 (compositor proof) + D583 (GitHub-by-style/Thames retired/gated plan)
still UNWRITTEN — write when next session has a clean turn.

## 5. AUDIO — LOCKED (D581, 2026-12-25)
VoiceStudio cloning per character; AUTHOR records ALL characters with emotional
performance; no RVC, no design voices, no more experiments. Design archetypes
collapse byte-identically (unrendered ref_audio_path -> instruct-only) — use ONE
design profile or clones. Emotion lever = performance IN the reference clip only;
tags `[slow]`x0.85/`[fast]`x1.15/`[emphasis]`x0.92 change speed only; `[pause Nms]`
app-parsed (350 ms default, 10 s max). VoiceStudio 0.6.3 (installer SHA256
`6CD58B69...F2DAB`), MCP `127.0.0.1:3900`. `/generate` form (text, language, speed,
num_step, instruct, profile_id) -> WAV 24 kHz mono. `/clean-audio` = Demucs htdemucs
HF-first (cache warm `C:\Users\user\.cache\huggingface\hub\models--adefossez--HTDemucs`);
--repo safetensors bag unusable (LocalRepo needs .th). Demucs measured ~1.2 dB only —
echo is recording-side (mic 10-15 cm, quiet room). Stories = POST /audiobook (SSE),
G5 PASS mix, overlap reported (hard-concat between spans). Sound packs 14/14 byte-exact
in `D:\models\vsCodeMcp\benchmark_1224\scene01\audio\ambience\` (CC0/CC-BY).
RECORDING (author, afternoon): all 7 scenes, 2 takes each, quiet room ->
`D:\models\vsCodeMcp\benchmark_1224\scene01\audio\author_recordings\`
(`CH2_EP1_S<scene>_<take>.m4a`). Agent clean chain: Demucs -> highpass 70 -> peak -5
-> trim -> measure. Docs: `D:\models\vsCodeMcp\docs\VOICESTUDIO_DEEP_DIVE_1225.md` +
`D:\models\vsCodeMcp\TAG_REFERENCE.md`. Movie: one locked clone per character,
author records every character in right age/tone; English = same clones + H3
ref_audio_0 pin (untested gate). Qwen4 Ear (Streaming Ear) 4,758,446,288 B byte-exact,
fork on 8113 author-side.

## 6. COMFYUI STACKS ON DISK
Plates: krea2_turbo_fp8_scaled (12.24 GB) + Krea2_Cinematic_Artstyle + Krea2-realism-V2
+ qwen_image_vae + qwen3vl_4b_fp8_scaled. Sprites: same + Krea2-realism-V2 + famegrid_spicy
(both 0.0 for flat 2D). Qwen fallback: qwen_image_2.1_bf16 (13.25 GB) + qwen3vl_8b.
H3 routes (PROJECT_STATE table): 1 Pika Flex+Kitchen INT8 (4.98 s/it) · 2 C FastH3
OmniRef DEFAULT (author favourite, 16.2 s/it) · 3 D FastH3 i2v · 4 B HyperFlow ·
5 A NVFP4. H3 upsampler stack mostly on disk; R1 GO pending (Regen2K 3.8 GB +
IC 0.2 GB LoRAs + node repo). H3 58 + Zuanfilm 10 nodes loaded on :8188.
Models: Qwen4 `Qwen4-35B-A3B-MXFP8.basalt` 61,871,688,510 B @8112 (when running).

## 7. RAG / BATCH / DOCTOR (12-26 17:0x)
RagDaily 12-26 full pass: START 08:00:02 pid 4284 -> **END 10:03:05** (clean).
Digest `D:\models\vsCodeMcp\rag\news\digest_2026-12-26.md` (387 lines). Relevant new
store items: qwen_image_2_1_pe_heretic_w4a8, Krea-2-depth-controlnet, MiniMax-H3
Motion-LoRAs (kentskooking), Krea-2-Dynamic-Quant (NekoPatsu). Present deep-dive
candidates only if author asks (he is focused on CH2). BatchDaily: Disabled since
12/23 (0x800710E0 unrooted) — author GO or keep stopped. Doctor: 1 RED (no brain,
author-side `D:\models\qwen\start_*.bat`). RagEvening deleted (D494). Pause D497 ended.

## 8. OPEN AUTHOR QUESTIONS (unanswered, do not assume)
(a) CH2 sticker vs H3 short-film for Shunyan (decision rule above answers the process,
author still owns the final call if both attempts fail) · (b) sprite sheet one cut
vs per-pose with same seed · (c) Jan 10 date confirm · (d) "humming beats" meaning ·
(e) pad/drone = music per D041? · (f) BatchDaily GO? · (g) movie `episode1/`
writer-track script state · (h) R1 upsampler GO? · (i) sherpa-onnx-whisper-tiny
licence accept (unblocks /transcribe) · (j) bind dsh-agent + restart DSH web
(loads mcp-voicestudio) · (k) Qwen4 Ear fork on 8113.

## 9. NEXT ACTIONS IN ORDER (new chat under vsCodeMcp)
1. Session-start protocol (section 0). 2. Author runs Gate 1 sheet (fresh tab,
paste if needed) -> tell agent output filename. 3. Agent: copy raw sheet, cut 5
poses (rembg), judge vs lookcheck_sheet_hd.jpg, report PASS/FAIL with evidence.
PASS -> author runs P1 plate (3-4 candidates) -> agent wires real assets into
compose.py, SH01 10 s smoke, sheet.jpg to author. FAIL -> author runs Qwen 2.1
fallback once. 4. Author records 7 scenes; agent clean chain + mix_bed.py.
5. Gate 2 Steps 3-4 (captions + audio, G0-G6). 6. Gate 3 H3 motion (parallel).
7. Only then: switch to channel chats to trigger Qwen4 agents.
