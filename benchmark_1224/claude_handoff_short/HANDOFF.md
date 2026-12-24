# HANDOFF — Replicate the South Toons animation locally (2026-12-24)

Attach this file + the 3 images in this folder:
- `1_southtoons_target.png` — the target look (South Toons, 16 labelled thumbnails)
- `2_A_muse_glimmer_result.jpg` — Test A result frame (Muse Glimmer)
- `3_B_qwen4_result.jpg` — Test B result frame (Qwen4)

Nothing else is needed. This document is deliberately detailed: it explains
what we are trying to do, what we have, what we did (both tests, step by
step), what went wrong, and what we need from you.

---

## 1. What we are trying to do

**Channel:** CH2 "Pradhaana Prashnam" — Malayalam social-issue shorts
(Kerala setting), narration-led. The channel's first episode is "Thiriyuna
Vandi / The Circling Vehicle".

**Test content:** Episode 1, **Scene 1** (~60 s, 90 words, single narrator).
A grey, silent man (Shunyan) rides the same red bus every day past the same
tea shop and coconut tree to the same grey office desk; he realises the main
problem is not rent, boss or loneliness but *why he is living at all*; on
Saturday he decides to step off the loop. The full Scene 1 text is given in
§4. This is the exact input both tests were given.

**Goal:** produce this scene animated in the **South Toons** look, locally,
with the models/tools in §3, as a production pipeline we can repeat for the
rest of the episode — not a one-off.

## 2. The target — the South Toons look (measured, not guessed)

Measured from 16 labelled thumbnails of the YouTube channel South Toons
(`@thesouthtoons`, contact sheet in `1_southtoons_target.png`; deep-dive
analysis done 2026-12-09). Channel facts: 8,100 subscribers, 6,190,760 total
views, 15 videos (13 Shorts + 2 long-form) in ~3.5 weeks after joining
Nov 16, 2026; Malayalam 100% narration; Gemini ASR auto-captions; shorts are
53–81 s; top videos are Kerala-grounded ghost/mystery micro-stories (gate
short 1.9M views, cassette short 1.1M).

The look, as measured from the thumbnails:

- **Flat-2D locked cast.** Bold ink outlines, simple dot/oval eyes, flat-colour
  clothes, muted tan skin. The characters read as **sticker layers** composited
  on top of the world, not as 3D figures. The same character design repeats
  across videos (locked cast).
- **Soft semi-realistic 3D / painted worlds underneath.** A real-looking train
  platform, a 3D hotel desk, a plane over clouds, a 3D bookshelf — painterly
  surfaces, soft depth of field, warm light. The worlds look AI/3D-rendered,
  **not** low-poly, **not** flat 2D, **not** code-drawn geometry.
- **Captions:** white text with dark outline, baked into the frame.
- **Aspect:** 16:9 with a 9:16 centre strip (the character/action stays in the
  centre column).

**Neither South Toons nor our other reference channel is low-poly.** An early
attempt targeted a "three.js low-poly world" — that was a from-scratch brief
with no skill behind it, and all three local models failed it identically.
That target was abandoned.

## 3. What we have

### 3.1 Local language models (llama.cpp servers, one brain at a time)
| Model | Quant / file | Size | Endpoint / launch |
|---|---|---|---|
| Muse Glimmer 1.5 30B | **NVFP4** GGUF `Muse-Glimmer-1.5-30B-NVFP4.gguf` + mmproj BF16 `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` | 15.24 GB (+ 3.59 GB mmproj) | `D:\models\museglimmer\Run-Muse-Glimmer-1.5-NVFP4.bat`, port **:8105** |
| Qwen4 35B-A3B | **MXFP8** (`.basalt` build, `Qwen4-35B-A3B-MXFP8.basalt`) | 61.87 GB | `D:\basalt\start_basalt_max_8112.bat`, port **:8112**, flags `--kv int8 --max-context 262144 --reasoning-effort high --temperature 0.2` |
| NemoChonk | 59.2 GB | 59.2 GB | `D:\models\nemo\start_nemo_8110.bat`, port **:8110** (not used in either test) |

Rules: the agent never starts models; only one runs at a time.

### 3.2 ComfyUI :8188 (RTX 5090, 34.2 GB VRAM, 62 GB RAM)
- **Krea2:** `krea2_turbo_fp8_scaled.safetensors` (12.5 GB) +
  `krea2RealVae_v10` + UI workflow `krea2_t2i_env_cine.json` (environment
  image generation).
- **MiniMax H3** pack (58 nodes) + **Zuanfilm** pack (10 nodes).
- Rule: the agent never runs ComfyUI workflows; the author runs them in the UI,
  06:00–18:00 IST only.

### 3.3 Animation tools / skills (all local)
- **`cartoon-3d-short`** (skill name in `D:\models\shorts\claude-animated-shorts\SKILL.md`).
  The stack: three.js inside Remotion (Node, Remotion 4.0.547 +
  `@remotion/three`) for the 3D world (`world.ts`, `paint.ts`, `build.ts`,
  `lights.ts`, `shade.ts`); characters are Canvas2D drawings via a `Pen` API
  (`toon.ts`, 600×1000 canvas, bean heads, stick limbs, plum ink #241726,
  3.5 head-heights) composited as camera-facing billboards on a `NOINK` layer
  (`cast.ts`, `cardshade.ts`); post in `Bridge.tsx`/`ink.ts`/`lensblur.ts`/
  `grade.ts` (ink → lens pre → lens main → bloom → neutral tone map → grade,
  MSAA 4). Audio is Python synthesis (timeline, SFX, music, mix → 48 kHz
  mix.wav). The 13-file template is `templates\bridge\`. Proven locally on a
  private study channel (final verifier scores after 4 rounds: colour day 7,
  golden 5–6, lighting 5–6, ink 6, textures 5–6, characters 7, depth 6–7,
  composition 6–7 out of 10) and on local Thames builds (Muse and Nemo).
  **Known mismatch:** bean-head stick figures ≠ South Toons humanoid kids.
  World/camera/post values are reusable; the character design needs rework.
- **`celshorts`** (in `D:\models\jaisals_workbook\05-skills-library\acquired\celshorts\`,
  MIT). A real, complete, code-only Python kit (`scripts\cel.py` + `celkit`,
  19 modules; Pillow/numpy/scipy + ffmpeg, no GPU, no browser). Stages 0–6:
  script → design (palette lock, cast, sets) → shot list + contact sheet →
  technical plan → build/render → sound + final composite; `cel.py audit`
  gate (no FAIL). Its proven example ("The Bell Seller", 11.6 s, 6 shots):
  hand-inked 2D cels, duotone blue/pink, yellow captions, flat 2D painted
  worlds — vintage cel, **not** South Toons (no 3D world, no DOF).
- **`nano-code2video`** (in `...acquired\nanolize\nano-skill\nano-code2video\SKILL.md`):
  minimal-token deterministic procedural-video discipline — hard-coded spec
  (W/H/FPS/DUR), flat 1–4 file deliverable, shot list as one table, shared
  primitives, single direct render path, A/V parity, contact-sheet look-dev,
  ffprobe QA. A coding-discipline layer, not a style.
- **HyperFrames** (skill at `C:\Users\user\.agents\skills\hyperframes\`):
  HTML/GSAP compositions rendered to video, with a render contract and a
  `character.md` type. Used as the compositing option in the parked approach.
- **VoiceStudio:** Malayalam voice service — **not yet used in either test**
  (both models substituted edge-tts).
- **`ml_text` caption assets** (`benchmark_1224\assets\ml_text\`): 130 PNGs,
  fitted (2-line cap, box-height cap, auto-split), baked outline + drop
  shadow. 26 wrapped card names × {_v,_h} × {white,`_dark`} + single-line set:
  intro_1, intro_2_a/b, intro_3_a, intro_3_b_a_a/b, intro_3_b_b,
  loop_1_a_a/b, loop_1_b, loop_2_a, loop_2_b_a/b, loop_2_c_a/b, pivot_1_a/b,
  pivot_2_a_a/b, pivot_2_b, punch_1, punch_2_a/b, saturday_a/b,
  title_shunyan. All 90 words of Scene 1 are covered.
- **Parked approach `Ch2_comfy_way`** (not run): Pen API character sprites →
  Krea2 background plates → HyperFrames compositing. Parked because it needs
  ComfyUI up plus manual plate generation.

### 3.4 Hard rules (in force for every run)
- **NO music** (author is Muslim — ambient SFX only).
- Malayalam on screen only from pre-rendered `ml_text` caption assets — never
  typed Malayalam in code.
- Dual aspect: one 16:9 master, character/action/text inside the centre 9:16
  safe column (x 420–1500 at 1920 wide); render both `_16x9.mp4` and
  `_9x16.mp4`; never a raw pixel crop.
- Caption placement: one card per spoken span (+0.35 s), bottom-centre, bottom
  edge 150 px (9:16) / 100 px (16:9) above frame bottom, native asset size,
  never scaled to fill, never stacked.
- No creative decisions by agents; options + data only.

## 4. The input both tests were given

Scene 1 of `001_thiriyuna_vandi.md`, lines 8–22, verbatim, 60 s, single
narrator, 90 words (beats: 17 / 18 / 28 / 20 / 7). The **only** visual
information in the script is three parentheticals:

- L9: "(Visual: ThreeJS infinite loop of the red bus. Saturated colors vs.
  Grey Shunyan. The camera slowly orbits him, showing the world vibrating
  while he remains a still, grey silhouette.)"
- L14: "(Montage of the loop: the same tea shop, the same coconut tree, the
  same grey office desk)"
- L17: "(The Pivot)"

The narration text itself (Malayalam): "This is Shunyan — someone we all
overlook. A shadow sitting in a bus window seat, watching the passing
scenery. / His life was like a wheel going around in circles. Wakes at the
same time, goes to the office by the same road, comes home in the same bus
in the evening. / Often a sadness could be seen on Shunyan's face. House
rent, the boss's anger, loneliness… the same problems ordinary people face.
But one evening, sitting in that bus, Shunyan realised one thing. **The main
problem is none of these.** / Money or love missing are problems that come
with having a life. If there is no life, there are none of these problems.
So the main problem here is… why am I living? / Saturday. Shunyan decided.
He must step out of this loop."

**There was no visual screenplay, no character design sheet, no set
descriptions, no per-shot visual specification.** The prompts told the model
to *write its own shot list* before building (DIRECTION paragraph: one shot
per narration beat, each with camera angle, movement, action, prop/FX). Both
models therefore invented all the visuals themselves.

## 5. Test A — Muse Glimmer 1.5 (NVFP4), cartoon-3d-short + nano-code2video

**Prompt given:** `TESTS_AB_muse.md` — BLOCK 1 (cartoon-3d-short skill call)
plus a nano-code2video discipline-layer line, plus the fixed paragraphs (CH2
lane protocol, Malayalam text rule + dual aspect, caption placement,
direction). The skill call said: load
`D:\models\shorts\claude-animated-shorts\SKILL.md` first, copy the 13 files of
`templates\bridge\` to `D:\models\shorts\remotion\src\videos\<name>\`, follow
the skill pipeline, then CH2 adaptations (VoiceStudio voice, `ml_text`
caption assets, no music, dual aspect, original cast/sets, **character
rework toward South Toons humanoid kids** — proper body, dot/oval eyes,
flat-colour clothes, locked cast, keeping the card/billboard system, ink and
cardshade; world/camera/post values stay as the skill measured them).

**What the model did** (per its own RESULT.md and the files on disk):
- 10 shots, one per narration beat, continuous camera paths, 6-frame
  crossfades: hook push-in inside the bus cabin → tea shop → office desk →
  golden-hour cabin → street walk → realisation push-in → walk out of the
  office → Saturday walk-away → bus drives off, title card.
- Voice: **edge-tts `ml-IN-MidhunNeural`, pitch −3 Hz, rate +5 %** — NOT
  VoiceStudio (brief named VoiceStudio; RESULT.md states honestly that
  edge-tts was used as "the local equivalent used in the prior T1 attempt").
  SentenceBoundary timings distributed by character length into `words.json`
  (90 words, speech ends 56.70 s). `mix.wav` 48 kHz, loudnorm I −16 LUFS,
  exactly 60.00 s, synthesized SFX only, no music.
- Captions: 25 cards, `*_h` on 16:9, `*_v` on 9:16, white variant, native
  size, bottom edge 100/150 px, one at a time, span = first word → last word
  + 0.35 s. **Caption gap (self-reported):** beat 3 sentences 3–4 and beat 4
  sentences 1–3 — "no caption cards in `assets\ml_text\`" → no caption shown
  **27.4–35.4 s and 38.0–48.9 s (~22 s of 60 s)**. The asset folder does
  contain pivot_1_a/b, pivot_2_a_a/b, pivot_2_b, punch_1, punch_2_a/b for
  those beats, so whether this was a mapping error is unconfirmed.
- Look-check loop: `bridge-stills.mjs` stills + `sbs_sheet.py` side-by-sides
  vs `references\frames\`. Self-scores (1–5): colour 4, lighting 4, ink 4,
  textures 3, characters 3, depth 4, composition 4. Honest problems named:
  cabin interiors fell back to plain Lambert ("twoTone shade flooded
  enclosed sets purple"); Kenney GLB trees/stalls do not exist on this
  machine → painted trees carry the side dressing; characters "humanized
  from the bridge bean-head (smaller oval heads, dot eyes, slimmer torso,
  full body); **still card/billboard figures by design**".
- QA (`short_qa.py`, both cuts): 1800 frames, 60.011 s, no black, no
  unplanned white, no frozen spans ≥ 12 f, held frames 1 %, loudness
  I −16.3 LUFS. Frame 0 of each Remotion session captured blank (composer
  warm-up); fixed post-hoc by duplicating frame 1.
- Process evidence: ~100 debug/fix files in `qa_stills\` (`dbg_*`,
  `fix*`, `one15*`, `test15*`, …) — many render iterations fighting the
  cabin/world rendering. The saved `scene\` folder has 12 scene files +
  `captions.ts` = 13, but **no `Bridge.tsx`**; there is also no `shunyan`
  project folder under `D:\models\shorts\remotion\src\` — where the
  composition actually rendered from is not evidenced in the saved folder.

**Result videos (ffprobe-verified):**
| File | Size | Resolution | FPS | Duration |
|---|---|---|---|---|
| `shunyan_16x9.mp4` | 30.72 MB | 1920×1080 | 30 | 60.01 s |
| `shunyan_9x16.mp4` | 21.31 MB | 1080×1920 | 30 | 60.01 s |

**What it actually looks like** (`2_A_muse_glimmer_result.jpg`): two bean-head
figures with black bowl-cut hair, dot eyes and small straight mouths, sitting
behind large red blocky bus seats; flat green hills, a yellow sun disc, flat
blue sky. The "humanized" rework did not take — still bean-heads. The world
is flat basic geometry, not soft or semi-realistic; no DOF visible.

## 6. Test B — Qwen4 35B-A3B (MXFP8), celshorts

**Prompt given:** `TESTS_AB_qwen4.md` — celshorts skill call: load
`D:\models\jaisals_workbook\05-skills-library\acquired\celshorts\skills\celshorts\SKILL.md`,
follow stages 0–6 with `cel.py` + `celkit`, gates as artifacts (unattended),
CH2 adaptations (VoiceStudio, `ml_text` captions with the skill's built-in
yellow captions OFF, no music, dual aspect), plus the same fixed paragraphs.

**Who ran it:** Qwen4 — but the author pasted the **Muse-named** prompt
(`TESTS_AB_muse.md`) into Qwen4's chat by mistake. The prompt hardcodes its
save folder, so Qwen4's output was filed under `muse\T15_celshorts\`
(timestamps 15:06–15:40 on 12-24). `qwen4\T15_celshorts\` is empty for this
reason. The work IS Qwen4's.

**What the model did** (per its own RESULT.md and the files on disk):
- celshorts stages 0–6 with `cel.py` + `celkit`. Script embedded in
  `beats.py` (90 words, 5 beats 17/18/28/20/7). `cel.py audit`:
  **8 pass, 7 warn, 0 FAIL**.
- Palette locked (5 colours): blue `#4a6fd4`, skin `#e8694a`, pale `#f6efe0`,
  gold `#e3a63a`, green `#3aa860`. "Grey Shunyan" approximated as a muted
  dark silhouette (blue.shade/ink tones) because celshorts locks colours.
- Cast (`cast.py`, original): Shunyan (lead, height 1000), Amma (tea-shop
  woman, 900), Office man (950).
- 5 shots, one per beat: WIDE 0–9.6 s (bus interior) → MEDIUM 9.6–20.1 s
  (street) → WIDE 20.1–37.9 s (office) → CU 37.9–51.9 s (face) → WIDE
  51.9–57.3 s (street). Audit warns: script density 1.57 w/s, avg shot
  11.46 s / longest 17.77 s, missing INSERT/REACTION rhythm, 0.7 SFX/10 s,
  camera clamped on 1259 frames, longest face hold 4.50 s.
- Voice: **edge-tts `ml-IN-MidhunNeural` again** (not VoiceStudio).
  `audio\voice.wav` 60.0 s 48 kHz mono; word times positional, 90 words,
  0 mismatches.
- Captions: 25 cards, same asset gaps as A — **29 of 90 words uncaptioned**
  (27.37–35.36 s and 38.02–48.87 s), attributed to `CARD_FROM_END` handling /
  asset limitation.
- Dual aspect: `story.py` (1920×1080) + `story_9x16.py` (1080×1920), centre
  re-render with `_v` captions (not a crop). Duration **57.3 s** (last word
  56.703 s + 0.6 s tail), not the target 60 s.
- Environment note: used system Python 3.10.6 because it claimed the
  `rag.venv` was missing (actual path `D:\models\vsCodeMcp\rag\.venv`).

**Result videos (ffprobe-verified):**
| File | Size | Resolution | FPS | Duration |
|---|---|---|---|---|
| `shunyan_16x9.mp4` | 189.67 MB | 1920×1080 | 30 | 57.30 s |
| `shunyan_9x16.mp4` | 184.89 MB | 1080×1920 | 30 | 57.30 s |
| `build\final.mp4` (pre-caption master) | 265.38 MB | 1920×1080 | 30 | — |
| `build916\final.mp4` (pre-caption master) | 266.38 MB | 1080×1920 | 30 | — |

**What it actually looks like** (`3_B_qwen4_result.jpg`): characters are
**bald men with large black moustaches** in blue jackets — the same
moustached figure repeated in every shot. This is not Shunyan (a grey
silhouette man) and not the locked cast the design sheet described. Sets:
flat green mountains, palms, a small hut, a blue building with orange
windows. Flat 2D world, by design of the skill — but the cast failure is the
model's, not the kit's.

## 7. What went wrong (facts, not diagnosis)

1. **No visual screenplay was given.** Only story text + a DIRECTION
   paragraph instructing the model to invent its own shot list. Both models
   invented all visuals; both invented badly (bean-heads in A, bald
   moustaches in B).
2. **Voice substitution in both runs:** edge-tts instead of VoiceStudio,
   despite both briefs naming VoiceStudio.
3. **Identical caption gaps in both runs** (~22 s of 60 s uncaptioned) with
   the same "no cards available" explanation — while the asset folder
   contains pivot/punch cards for those beats (§3.3). Root cause unconfirmed
   (mapping error vs. real gap).
4. **Character rework failed in A** (still bean-heads, self-scored 3/5) and
   **cast failed in B** (bald moustached figures, not the designed cast).
5. **Worlds are flat/basic in both** — no soft semi-realistic 3D, no visible
   DOF. Test A self-scored textures 3/5; Test B's world is flat 2D by
   design.
6. **Process sprawl in A:** ~100 debug/fix iteration files; composition
   (`Bridge.tsx`) not saved with the result; no `shunyan` project folder in
   `remotion\src\`.
7. **Duration drift in B:** 57.3 s vs the 60 s target.
8. **Paste error misfiled Test B** (Muse-named prompt pasted into Qwen4's
   chat; hardcoded save folder filed Qwen4's output under `muse\`).

## 8. What we need from you (Claude)

1. **What skill type would you give?** Which prompts and which skills would
   you use to replicate the South Toons animation locally with the arsenal
   in §3? Be specific: what each layer (characters / worlds / camera /
   compositing / voice / captions) should be produced by, and what must be
   pre-authored by a human (e.g. a visual screenplay) vs. generated.
2. **Prepare the prompt(s).** Write the actual prompt(s) and any supporting
   documents (skill files, visual-screenplay template, character/set design
   spec for Scene 1) that our local models (Muse Glimmer NVFP4 and/or
   Qwen4 MXFP8) should be pasted, so the next run does not invent visuals.
3. **Return a handoff document back:** the production pipeline, layer →
   tool mapping, execution order, QA gates — executable by our local
   agents. We want the first proper test result, not another day of chasing.
