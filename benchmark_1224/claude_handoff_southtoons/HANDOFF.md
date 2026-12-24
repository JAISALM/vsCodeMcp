# HANDOFF — Replicate the South Toons animation locally (2026-12-24)

## What this package is
We tried twice, locally, to animate one Malayalam short in the South Toons
style. Both attempts produced videos we judge **trash**. This package gives
you everything needed to diagnose why and to design a working local
pipeline: the target references, what we have, the exact prompts given, the
result videos' screenshots, and both models' own RESULT.md reports.
**Please return a handoff document back** (see §4).

---

## 1. What we are trying to do
- **Channel:** CH2 "Pradhaana Prashnam" — Malayalam social-issue shorts
  (Kerala setting), narration-led, ~60 s scenes.
- **Test content:** Episode 1 "Thiriyuna Vandi / The Circling Vehicle",
  **Scene 1 (lines 8–22 of the draft, see `02_what_we_have\story_ep1_full_draft.md`)**:
  a grey, silent man (Shunyan) rides the same red bus every day past the same
  tea shop and coconut tree to the same grey office desk; he realises the main
  problem is not rent/boss/loneliness but *why he is living at all*; Saturday,
  he decides to step off the loop. 90 words, single narrator, ~60 s.
- **Target look: South Toons** (see `01_reference_southtoons\`):
  - flat-2D locked cast (bold ink outlines, simple dot/oval eyes, flat-colour
    clothes, muted tan skin) composited as **sticker layers** over
  - soft semi-realistic 3D / painted worlds (real train platform, 3D hotel
    desk, plane over clouds; soft DOF, warm light, painterly surfaces).
  - white captions with dark outline; 16:9 with a 9:16 centre strip.
  - It is **not** low-poly and **not** flat 2D alone. The worlds look
    AI/3D-rendered, not code-drawn geometry.
- **Hard constraints:** NO music (author is Muslim — ambient SFX only);
  Malayalam on screen only from pre-rendered fitted caption assets
  (`ml_text`, 130 PNGs); dual aspect — one 16:9 master (character/action/text
  inside centre 9:16 column x 420–1500) rendered as both `_16x9` and `_9x16`
  cuts; captions bottom-centre (bottom edge 150 px in 9:16 / 100 px in 16:9),
  native size, one card at a time during its spoken span; everything local —
  no paid APIs.

## 2. What we have now
### Local language models (llama.cpp servers, one at a time)
| Model | Quant / file | Size | Endpoint | Used for |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B | **NVFP4** GGUF (`Muse-Glimmer-1.5-30B-NVFP4.gguf`) + mmproj BF16 (3.59 GB) | 15.24 GB | `D:\models\museglimmer\Run-Muse-Glimmer-1.5-NVFP4.bat`, :8105 | **Test A** |
| Qwen4 35B-A3B | **MXFP8** (`.basalt` build, `Qwen4-35B-A3B-MXFP8.basalt`) | 61.87 GB | `D:\basalt\start_basalt_max_8112.bat`, :8112 (`--kv int8`, `--max-context 262144`, `--reasoning-effort high`, temperature 0.2) | **Test B** |
| NemoChonk | 59.2 GB | 59.2 GB | `D:\models\nemo\start_nemo_8110.bat`, :8110 | not used |

### ComfyUI :8188 (RTX 5090, 34.2 GB VRAM, 62 GB RAM)
- Krea2: `krea2_turbo_fp8_scaled` (12.5 GB) + `krea2RealVae_v10` +
  `krea2_t2i_env_cine.json` (environment image workflow).
- MiniMax H3 pack (58 nodes) + Zuanfilm (10 nodes).
- Rules: the agent never runs ComfyUI (author runs it, 06:00–18:00 IST only).

### Animation tools / skills (all local)
- **cartoon-3d-short** (`05_skills_used\cartoon-3d-short_SKILL.md`): Remotion
  4.0.547 + `@remotion/three`; 13-file template (`templates\bridge\`) with
  measured look values; 2D character cards (Canvas2D `Pen` API, `toon.ts`)
  billboarded into a painted 3D world; post ink → lens blur → bloom → grade.
  Proven on a private study channel (verifier 5–7/10) and locally on Thames
  builds. Cast is bean-head stick figures — **not** South Toons humanoids.
- **celshorts** (`05_skills_used\celshorts_SKILL.md`): complete Python kit
  (`cel.py` + `celkit`, Pillow/numpy/scipy + ffmpeg), stages 0–6, `cel.py
  audit` gate. Proven example: hand-inked 2D cels, duotone, flat 2D worlds.
- **nano-code2video** (`05_skills_used\nano-code2video_SKILL.md`): deterministic
  procedural-video discipline (shot tables, seeds, A/V parity, contact-sheet
  look-dev).
- **HyperFrames**: HTML/GSAP compositions rendered to video; `character.md`
  type; skill at `C:\Users\user\.agents\skills\hyperframes\`.
- **VoiceStudio**: Malayalam voice service — **not yet used** in either test
  (both models substituted edge-tts).
- **Caption assets**: `ml_text` — 130 PNGs, fitted, outlined, `_v`/`_h` ×
  {white,`_dark`}.
- **Parked approach `Ch2_comfy_way`**: Pen API sprites + Krea2 background
  plates + HyperFrames compositing (not run — author: too much manual work).

## 3. What we tried (both trash — see `00_ACCUMULATION.md` for full detail)
- **Test A — Muse Glimmer, cartoon-3d-short + nano-code2video** (prompt:
  `04_prompts_given\TESTS_AB_muse.md`). Completed both cuts (60.01 s,
  1920×1080 / 1080×1920). Failures: characters still bean-heads (rework
  didn't take); flat basic 3D world, no softness/DOF; edge-tts instead of
  VoiceStudio; ~22 s of captions missing. Screenshots:
  `03_test_results\A_muse_glimmer\screenshots\`, report:
  `03_test_results\A_muse_glimmer\RESULT.md`.
- **Test B — Qwen4, celshorts** (prompt: `04_prompts_given\TESTS_AB_qwen4.md`).
  Completed both cuts (57.3 s). Failures: cast came out as **bald men with
  large black moustaches** — not Shunyan, not the designed cast; flat 2D
  world; edge-tts again; same ~22 s caption gaps; 57.3 s not 60 s.
  (Note: the author pasted the Muse-named prompt into Qwen4's chat by
  mistake, so Qwen4's output was filed under `muse\` — the work IS Qwen4's.)
  Screenshots: `03_test_results\B_qwen4\screenshots\`, report:
  `03_test_results\B_qwen4\RESULT.md`.
- **Central gap (author's diagnosis):** the models were given only the story
  text plus a DIRECTION paragraph telling them to *invent* their own shot
  list. There was **no visual screenplay / style-setup document** — no
  character design, no set descriptions, no per-shot visual specification.
  Small local models invented all visuals, and invented badly.

## 4. What we need from you (Claude)
1. **What skill type would you give?** Which prompts and which skills would
   you use to replicate the South Toons animation locally with the arsenal
   in §2? Be specific: what each layer (characters / worlds / camera /
   compositing / voice / captions) should be produced by, and what must be
   pre-authored by a human (e.g. a visual screenplay) vs. generated.
2. **Prepare the prompt(s).** Write the actual prompt(s) and any supporting
   documents (skill files, visual-screenplay template, character/set design
   spec for Scene 1) that our local models (Muse Glimmer NVFP4 and/or
   Qwen4 MXFP8) should be pasted, so the next run does not invent visuals.
3. **Return a handoff document back**: the production pipeline, layer →
   tool mapping, step-by-step execution order, QA gates, and what to do
   first (we want the first proper test result, not another day of chasing).

## File map
- `HANDOFF.md` — this file.
- `00_ACCUMULATION.md` — full evidence accumulation of both tests.
- `01_reference_southtoons\` — contact sheets (South Toons + BoXMan
  contrast), deepdive analysis, 16 thumbnails, video list, transcripts.
- `02_what_we_have\` — channel DNA, style chain, production workflow, story draft.
- `03_test_results\` — both RESULT.md reports + 10 screenshots extracted
  from the result videos (A: 3/15/35/55 s 16:9 + 15 s 9:16; B: 3/15/35/53 s
  16:9 + 15 s 9:16).
- `04_prompts_given\` — the exact prompts pasted into each model.
- `05_skills_used\` — the three SKILL.md files the tests were built on.
