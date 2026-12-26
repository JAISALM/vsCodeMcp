# SESSION HANDOFF — CH2 Scene 1 (2026-12-26 ~11:2x)

New session: run session-start protocol (PROJECT_STATE + CURRENT_TASK tail +
DECISIONS tail + docs/CHANNELS_PLAN.md) first, then read this file. All paths
are FULL paths. Author is stressed and wants: full paths only, proper detail,
no half-baked items, no creative calls (D367), empathy + concrete action.

## State in one breath
- CH2 Ep1 = 7 scenes, Scene 1 ("The Infinite Loop") is the chain test.
  Target look (VERIFIED vs HD frames): 2D flat characters (bean heads, stick
  limbs, bold outlines, flat colours, dot eyes) composited over soft
  3D-rendered worlds. Reference: `D:\models\vsCodeMcp\benchmark_1224\scene01\references\southtoons_frames_hd\lookcheck_sheet_hd.jpg`
  (720p, 23 frames in the two subfolders).
- DECISION RULE (author 10:2x, one last time): Gate 1 sheet = Krea2 (1
  attempt) -> Qwen Image 2.1 + PoseStudio (1 attempt) -> both fail = sticker
  route DEAD, pivot Shunyan to H3 short film (Jaisal Cut lane), no 3rd attempt.
- Audio (locked D581): author records ALL 7 scenes this afternoon, 2 takes
  each, 10-15 cm mic. Then clean chain: `/clean-audio` (Demucs, HF cache warm
  at `C:\Users\user\.cache\huggingface\hub\models--adefossez--HTDemucs`) ->
  highpass 70 -> peak -5 dBFS -> trim -> measure -> `mix_bed.py` (all G5 PASS
  recipe). Bed = natural sounds only, NO music (D041).

## Gate 1 — BUILT + VALIDATED, AUTHOR RUNS (D192)
- File: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\CH2_GATE1_shunyan_sheet.json`
  (repo master byte-identical at `D:\models\vsCodeMcp\workflows\movies\sheets\CH2_GATE1_shunyan_sheet.json`;
  original `krea2_t2i_char1.json` untouched, backup `...bak-gate1-20261226`).
- Stack: Krea2 turbo fp8 + qwen3vl 4b clip + qwen_image_vae; BOTH realism LoRAs
  at 0.0; FameGridColorFinish BYPASSED; 2048x1024; seed 261662374822964 fixed;
  euler/simple 10 steps cfg 1; D480 doc box included.
- validate_workflow: **valid, 0 errors / 0 warnings, converted 12** (14 nodes -
  note - bypassed finish; 0/0 is the pass).
- AUTHOR STEPS: open in a FRESH tab (checklist 7) -> if node 200 (Pixaroma)
  shows empty, hand-paste the prompt from
  `D:\models\vsCodeMcp\utilities\CH2_GATE1_shunyan_sheet_prompts_paste.txt`
  -> Queue -> output lands in `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output\krea2_char1_face_*.png`
  -> author copies/tells agent -> agent cuts 5 poses (rembg) to
  `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\` -> judge vs
  `D:\models\vsCodeMcp\benchmark_1224\scene01\references\southtoons_frames_hd\lookcheck_sheet_hd.jpg`
  (5 checks: one person / grey vs saturated / bold outline dot eyes / white bg
  no text / 5 poses readable).
- FAIL -> fallback `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\LEEBLAAB-QwenImage21-Character-SHEET.json`
  (PoseStudio variant `...\VNCCS_PoseStudio_QI2.1_REFERENCE.json`), same prompt/seed.
- P1 plate (after sheet passes): `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\krea2_t2i_env_cine.json`,
  prompt in `D:\models\vsCodeMcp\benchmark_1224\scene01\GATES_1_2_3_DETAIL.md` section 1C,
  1080x1920, -> `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\plates\P1.png`.

## Gate 2 — BUILT, Steps 1-2 PASS
- `D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py` +
  `D:\models\vsCodeMcp\benchmark_1224\scene01\shots.yaml` (9 shots from
  `D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\01_SCENE1_VISUAL_SCREENPLAY.md`).
- Step 1: 90f/3.000s PASS. Step 2: 120f/4.000s + `D:\models\vsCodeMcp\benchmark_1224\scene01\out\sheet.jpg` + G6 no black spans.
- Steps 3-4 (captions + audio) wait on Gate 1 assets + recorded
  `D:\models\vsCodeMcp\benchmark_1224\scene01\audio\S01_L01.wav`..`S01_L05.wav`.
  Caption cards exist: `D:\models\vsCodeMcp\benchmark_1224\assets\ml_text\`
  (manifest = `D:\models\vsCodeMcp\benchmark_1224\scene01\claude_pack\04_PROMPTS.md` Prompt A).
- Sprite sizing (0.45 factor) is stand-in only — recalibrate on real sheet cut.

## Gate 3 — SPEC ONLY (after Gate 1 passes)
`D:\models\vsCodeMcp\benchmark_1224\scene01\GATES_1_2_3_DETAIL.md` section "GATE 3":
approved `shunyan__stand_front.png` -> `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\h3_r2v_pose_test.json`
(camera locked, idle, NO music, seed 261662374822964) -> frames -> rembg ->
cycle sheet. Scene 1 ships camera-only if this drifts.

## Hard rules for the new session
- D192 agent never queues ComfyUI · D367 no creative calls · D041 no music ·
  D493 ComfyUI 06:00-18:00 IST · D291 evidence for every done · D554 one brain
  at a time · D496 session-start protocol · FULL PATHS in every reply (author
  scolded relative paths twice) · NO subagents/subagent_fork (DSH crash 12-25) ·
  downloads only via `D:\models\vsCodeMcp\utilities\smart_download.ps1`.
- Registry (D478): `D:\models\vsCodeMcp\docs\WORKFLOW_QUEUE.md` row for
  CH2_GATE1_shunyan_sheet (QUEUED for author run) — verify it exists, add if
  the handoff turn missed it.
- RagDaily 12-26 08:00 full pass: verify END in
  `D:\models\vsCodeMcp\rag\news\logs\audit.log` (was RUNNING at 09:51, pid 4284);
  report digest `D:\models\vsCodeMcp\rag\news\digest_2026-12-26.md` candidates.
