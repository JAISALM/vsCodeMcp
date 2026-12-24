# AB TEST RESULTS — 2026-12-24 (accumulation for Claude diagnosis)

**Purpose:** The author ran Test A and Test B on Ep1 Scene 1 ("Shunyan") on 12-24.
Both results were judged **trash** by the author. This file accumulates, without
omission: the target, the exact inputs given to the models, the process each model
actually followed, every deviation, and the result videos — so Claude can answer:
*what went wrong, and how can the South Toons animation be replicated locally with
the models/tools available?*

**Author's core suspicion (12-24):** "with only the story no one will be able to do
the perfect animation we want — we should have the style and visual setup ready in
screenplay format, how else are we going to animate something?" — i.e. the models
were given a story, not a visual screenplay.

---

## 1. THE TARGET — what we were trying to achieve

### 1.1 South Toons look (measured, not guessed)
Measured from 16 labelled thumbnails of the channel South Toons
(`benchmark_1224\style_pick\southtoons_styles.png`, source
`docs\channel2_references\southtoons\thumbs\`):
- **Flat-2D locked cast** — bold ink outlines, simple dot/oval eyes, flat-colour
  clothes, muted tan skin; characters read as **sticker layers** composited on top.
- **Soft semi-realistic 3D / painted worlds** underneath — a real train platform,
  a 3D hotel desk, a plane over clouds, a 3D bookshelf; soft depth of field,
  warm light, painterly surfaces. The worlds do NOT look code-drawn or low-poly.
- In-thumb captions: white text + dark outline. 16:9 with a 9:16 centre strip.
- **Neither channel is low-poly.** (The earlier "three.js low-poly world" BLOCK 1
  was a from-scratch brief with no SKILL.md anywhere — all 3 models failed it
  identically. That target was abandoned.)

### 1.2 The two skills we bet on
- **Test A — `cartoon-3d-short`** (`D:\models\shorts\claude-animated-shorts\`,
  SKILL.md, 166 lines). Its *proven* look, measured from a **private study
  channel** (not South Toons): flat 2D bean-head stick-figure character cards
  (Canvas2D `Pen` API, `toon.ts`) with ink outlines, composited as billboards
  into a painted 3D world (three.js inside Remotion, `world.ts`/`paint.ts`/
  `build.ts`/`lights.ts`/`shade.ts`), post chain ink → lens blur → bloom →
  grade. Final verifier scores after 4 rounds: colour day 7, golden 5–6,
  lighting 5–6, ink 6, textures 5–6, characters 7, depth 6–7, composition 6–7
  (out of 10). Pipeline proven locally on 12-22 (`src\thames_muse`,
  `src\thames_nemochonk`, both QA-clean). **Known mismatch:** bean-head stick
  figures ≠ South Toons humanoid kids. Test A therefore carried a
  CHARACTER REWORK instruction (humanoid kids, dot/oval eyes, flat-colour
  clothes, locked cast; keep card/billboard system, ink, cardshade).
- **Test B — `celshorts`** (`D:\models\jaisals_workbook\05-skills-library\acquired\celshorts\`,
  MIT). Real, complete, code-only Python kit (`scripts\cel.py` + `celkit`,
  19 modules; Pillow/numpy/scipy + ffmpeg, no GPU, no browser). Stages 0–6:
  script → design → shot list/contact sheet → technical plan → build/render →
  sound/composite; `cel.py audit` gate (no FAIL). Its proven example
  ("The Bell Seller", 11.6 s, 6 shots): **hand-inked 2D cels, duotone
  blue/pink, yellow captions, flat 2D painted worlds** — vintage cel, NOT
  South Toons (no 3D world, no DOF). Test B was a try-it test, not a
  South-Toons guarantee.

### 1.3 The parked third approach (context only)
`Ch2_comfy_way` (PARKED 12-24, author: too much manual effort): Pen API
character sprites → Krea2 background plates → HyperFrames compositing.
Files: `benchmark_1224\PARKED_Ch2_comfy_way.md`,
`prompts\PARKED_Ch2_comfy_way_plates.txt`. Not run.

---

## 2. THE INPUTS — exactly what the models were given

### 2.1 The story (the ONLY narrative input)
`D:\models\gemma_writing\channels\ch2_pradhaana\drafts\001_thiriyuna_vandi.md`,
**Scene 1, lines 8–22**, verbatim, 60 s, single narrator, 90 words (beats
17/18/28/20/7). Visual information in the script is limited to three
parentheticals:
- L9: "(Visual: ThreeJS infinite loop of the red bus. Saturated colors vs. Grey
  Shunyan. The camera slowly orbits him, showing the world vibrating while he
  remains a still, grey silhouette.)"
- L14: "(Montage of the loop: the same tea shop, the same coconut tree, the same
  grey office desk)"
- L17: "(The Pivot)"
**No character design, no set descriptions, no per-shot visual specification,
no lighting plan, no screenplay-format visual setup existed.** The prompts
told the model to *write its own shot list* (DIRECTION paragraph: "Before
building, write a shot list: one shot per narration beat, each with camera
angle, movement, action, prop/FX"). Both models therefore invented all visuals
themselves.

### 2.2 The prompts (paste-ready files)
- `benchmark_1224\TESTS_AB_muse.md` (Test A) and `TESTS_AB_qwen4.md` (Test B).
- **Test A** = BLOCK 1 (cartoon-3d-short skill call: load
  `D:\models\shorts\claude-animated-shorts\SKILL.md` first, copy the 13 files
  of `templates\bridge\` to `D:\models\shorts\remotion\src\videos\<name>\`,
  follow the skill pipeline, CH2 adaptations — VoiceStudio voice, `ml_text`
  caption assets, no music, dual aspect, character rework) + a
  **DISCIPLINE LAYER** line: load
  `D:\models\jaisals_workbook\05-skills-library\acquired\nanolize\nano-skill\nano-code2video\SKILL.md`
  second (shot tables, deterministic seeds, A/V parity, contact-sheet look-dev).
  Plus the fixed paragraphs: CH2 LANE PROTOCOL, MALAYALAM TEXT RULE + DUAL
  ASPECT, CAPTION PLACEMENT, DIRECTION.
- **Test B** = celshorts skill call: load
  `D:\models\jaisals_workbook\05-skills-library\acquired\celshorts\skills\celshorts\SKILL.md`,
  follow stages 0–6, `cel.py` + `celkit`, gates as artifacts (unattended),
  CH2 adaptations (VoiceStudio, `ml_text` captions, no music, dual aspect).
  Same fixed paragraphs.

### 2.3 Other inputs
- Caption assets: `benchmark_1224\assets\ml_text\` — 130 PNGs, 26 wrapped card
  names × {_v,_h} × {,_dark} + single-line set. Inventory (`*_h`):
  intro_1, intro_2_a/b, intro_3_a, intro_3_b_a_a/b, intro_3_b_b, loop_1_a_a/b,
  loop_1_b, loop_2_a, loop_2_b_a/b, loop_2_c_a/b, pivot_1_a/b, pivot_2_a_a/b,
  pivot_2_b, punch_1, punch_2_a/b, saturday_a/b, title_shunyan. (All 90 words
  covered; both runs used only 25 cards — see §5.)
- Work order: `02-ch2-pradhaana\board\WORKORDER_20261224_benchmark_17styles.md`
  (id BENCHMARK-1224-17). Story gate: `story-inbox\00_benchmark_ep1_scene1.md`
  (READY).
- Hard rules in force: no music (D041); one brain at a time, agent never starts
  models (D554); Malayalam on screen = pre-rendered assets only; dual aspect
  = one 16:9 master, centre 9:16 safe column x 420–1500; captions bottom-centre,
  bottom edge 150 px (9:16) / 100 px (16:9), native size, one card at a time.

### 2.4 Models / hardware
- **Muse Glimmer 1.5 NVFP4** (~22 GB, `D:\models\museglimmer`, :8105) — ran
  **both** tests (see §3.0).
- **Qwen4** (35B-A3B-MXFP8, 61.9 GB, `D:\basalt`, :8112) — ran **Test B**.
  The author pasted `TESTS_AB_muse.md` (the Muse-named file) into Qwen4's
  chat by mistake; the prompt hardcodes its save folder, so Qwen4's output
  landed in `muse\T15_celshorts\`. `qwen4\T15_celshorts\` is empty for this
  reason, not because Qwen4 did not run. Qwen4's other files are the old
  low-poly FAILED run (149 files, 12:31).
- **NemoChonk** (59.2 GB, :8110) — not involved.
- ComfyUI :8188, RTX 5090 34.2 GB VRAM, 62 GB RAM. Remotion 4.0.547 +
  `@remotion/three`. Python: rag venv (`scipy`/`Pillow`/`numpy`) and system
  Python 3.10.6. ffmpeg `D:\ffmpeg\ffmpeg-2025-08-25-git-1b62f9d3ae-full_build`.

---

## 3. TEST A — cartoon-3d-short + nano-code2video (Muse Glimmer)

### 3.0 Who ran it
Muse Glimmer. Output: `benchmark_1224\muse\T1_cartoon3d_short\` (RESULT.md,
renders, `scene\` files, QA sheets/stills, voice, words.json). Remotion
project location: **no `shunyan` folder exists under
`D:\models\shorts\remotion\src\`** and **no `Bridge.tsx` was saved in
`scene\`** (12 scene files + `captions.ts` = 13; the composition's
`Bridge.tsx` exists only in the pre-existing `bridge\`, `thames_muse\`,
`thames_nemochonk\`, `thames_v2\` folders). Where Muse actually rendered
from is not evidenced in the saved folder.

### 3.1 What the model did (per its RESULT.md + file evidence)
- 10 shots, one per narration beat, continuous camera paths, 6-frame
  crossfades. Hook: ease-out push-in inside the bus cabin. Tea shop, office,
  golden-hour cabin, street walk, Saturday reveal + title card.
- Voice: **edge-tts `ml-IN-MidhunNeural`, pitch −3 Hz, rate +5 %** — NOT
  VoiceStudio (brief named VoiceStudio; RESULT.md states honestly that
  edge-tts was used, "the local equivalent used in the prior T1 attempt").
  SentenceBoundary timings distributed by character length → `words.json`
  (90 words, speech ends 56.70 s). `mix.wav` 48 kHz, loudnorm I −16 LUFS,
  exactly 60.00 s, synthesized SFX only, no music.
- Captions: 25 cards, `*_h` on 16:9, `*_v` on 9:16, white variant, native
  size, bottom edge 100/150 px, one at a time, span = first word → last
  word + 0.35 s. **Caption gap (self-reported):** beat 3 sentences 3–4 and
  beat 4 sentences 1–3 — "no caption cards in `assets\ml_text\`" → no caption
  shown **27.4–35.4 s and 38.0–48.9 s (~22 s of 60 s)**. (Inventory in §2.3
  shows pivot_1_a/b, pivot_2_a_a/b, pivot_2_b, punch_1, punch_2_a/b DO exist —
  whether the gap was a mapping error is unconfirmed.)
- Look-check loop: `bridge-stills.mjs` stills + `sbs_sheet.py` side-by-sides
  vs `references\frames\`. Self-scores (1–5): colour 4, lighting 4, ink 4,
  textures 3, characters 3, depth 4, composition 4. Honest problems named:
  cabin interiors on plain Lambert ("twoTone shade flooded enclosed sets
  purple"); Kenney GLB trees/stalls do not exist on this machine → painted
  trees carry side dressing; characters "humanized from the bridge bean-head
  (smaller oval heads, dot eyes, slimmer torso, full body); **still
  card/billboard figures by design**".
- QA (`short_qa.py`, both cuts): 1800 frames, 60.011 s, no black, no
  unplanned white, no frozen spans ≥ 12 f, held frames 1 %, loudness
  I −16.3 LUFS. Frame 0 of each Remotion session captured blank (composer
  warm-up); fixed post-hoc by duplicating frame 1.
- Process evidence: ~100 debug/fix files in `qa_stills\` (`dbg_*`,
  `fix*`, `one15*`, `test15*`, …) — many render iterations fighting the
  cabin/world rendering.

### 3.2 Result videos (ffprobe-verified)
| File | Size | Resolution | FPS | Duration |
|---|---|---|---|---|
| `muse\T1_cartoon3d_short\shunyan_16x9.mp4` | 30.72 MB | 1920×1080 | 30 | 60.01 s |
| `muse\T1_cartoon3d_short\shunyan_9x16.mp4` | 21.31 MB | 1080×1920 | 30 | 60.01 s |

### 3.3 What it actually looks like (stills inspected by the agent)
- **Hook frame (f3):** two bean-head figures with black bowl-cut hair, dot
  eyes and small straight mouths, sitting behind large red blocky bus seats.
  Flat green hills, a yellow sun disc, flat blue sky. The "humanized"
  characters are still bean-heads; the world is flat basic geometry.
- **Motion frame (f390):** a tan box tea shop with blue shutters, a palm, a
  flat purple bus rectangle, a tiny green stick figure, flat green field.
  Nothing soft or semi-realistic; no DOF visible.

---

## 4. TEST B — celshorts (on disk under muse\, author believed Qwen4)

### 4.0 Who ran it
**Qwen4** — but the author pasted `TESTS_AB_muse.md` into Qwen4's chat by
mistake. The prompt hardcodes the save folder (`muse\T15_celshorts`), so
Qwen4's output was filed under `muse\` (timestamps 15:06–15:40).
`qwen4\T15_celshorts\` is empty for this reason. Test A was Muse Glimmer,
correctly pasted.

### 4.1 What the model did (per its RESULT.md + file evidence)
- celshorts stages 0–6 with `cel.py` + `celkit`. Script embedded in
  `beats.py` (90 words, 5 beats 17/18/28/20/7). `cel.py audit`:
  **8 pass, 7 warn, 0 FAIL**.
- Palette locked (5 colours): blue `#4a6fd4`, skin `#e8694a`, pale `#f6efe0`,
  gold `#e3a63a`, green `#3aa860`. "Grey Shunyan" approximated as a muted
  dark silhouette (blue.shade/ink tones) because celshorts locks colours.
- Cast (`cast.py`, original): Shunyan (lead, height 1000), Amma
  (tea-shop woman, 900), Office man (950).
- 5 shots, one per beat: WIDE (0–9.6 s, bus interior), MEDIUM (9.6–20.1,
  street), WIDE (20.1–37.9, office), CU (37.9–51.9, face), WIDE
  (51.9–57.3, street). Audit warns: script density 1.57 w/s, avg shot
  11.46 s / longest 17.77 s, missing INSERT/REACTION rhythm, 0.7 SFX/10 s,
  camera clamped on 1259 frames, longest face hold 4.50 s.
- Voice: **edge-tts `ml-IN-MidhunNeural` again** (not VoiceStudio).
  `audio\voice.wav` 60.0 s 48 kHz mono; word times positional, 90 words,
  0 mismatches.
- Captions: 25 cards, same asset gaps as A — **29 of 90 words uncaptioned**
  (27.37–35.36 s and 38.02–48.87 s), attributed to
  `CARD_FROM_END` handling / asset limitation.
- Dual aspect: `story.py` (1920×1080) + `story_9x16.py` (1080×1920),
  centre re-render with `_v` captions (not a crop).
- Environment note: used system Python 3.10.6 because it claimed the
  `rag.venv` was missing (actual path `D:\models\vsCodeMcp\rag\.venv`).
- Duration 57.3 s (last word 56.703 s + 0.6 s tail), not the target 60 s.

### 4.2 Result videos (ffprobe-verified)
| File | Size | Resolution | FPS | Duration |
|---|---|---|---|---|
| `muse\T15_celshorts\shunyan_16x9.mp4` | 189.67 MB | 1920×1080 | 30 | 57.30 s |
| `muse\T15_celshorts\shunyan_9x16.mp4` | 184.89 MB | 1080×1920 | 30 | 57.30 s |
| `muse\T15_celshorts\build\final.mp4` (pre-caption master) | 265.38 MB | 1920×1080 | 30 | — |
| `muse\T15_celshorts\build916\final.mp4` (pre-caption master) | 266.38 MB | 1080×1920 | 30 | — |

### 4.3 What it actually looks like (contact sheet inspected by the agent)
- Characters are **bald men with large black moustaches** in blue jackets —
  the same moustached figure repeated in every shot. This is **not
  Shunyan** (a grey silhouette man) and not the locked cast the design sheet
  described. Sets: flat green mountains, palms, a small hut, a blue building
  with orange windows. Malayalam text under the contact-sheet shots renders
  as tofu boxes (missing Malayalam glyphs in the contact-sheet font).

---

## 5. OBSERVED PROBLEMS (facts, not diagnosis)

1. **No visual screenplay was given.** Only story text + a DIRECTION
   paragraph instructing the model to invent its own shot list. Both models
   invented visuals; both invented badly (bean-heads in A, bald moustaches
   in B).
2. **Voice substitution in both runs:** edge-tts instead of VoiceStudio,
   despite both briefs naming VoiceStudio.
3. **Identical caption gaps in both runs** (~22 s of 60 s uncaptioned) with
   the same "no cards available" explanation — while the asset folder
   contains pivot/punch cards for those beats (§2.3). Root cause unconfirmed
   (mapping error vs. real gap).
4. **Character rework failed in A** (still bean-heads, self-scored 3/5) and
   **cast failed in B** (bald moustached figures, not the designed cast).
5. **Worlds are flat/basic in both** — no soft semi-realistic 3D, no visible
   DOF. Test A self-scored textures 3/5; Test B's world is flat 2D by
   design.
6. **Process sprawl in A:** ~100 debug/fix iteration files; composition
   (`Bridge.tsx`) not saved with the result; no `shunyan` project folder in
   `remotion\src\`.
7. **Paste error misfiled Test B:** the author pasted `TESTS_AB_muse.md`
   into Qwen4's chat; the prompt's hardcoded save folder put Qwen4's output
   under `muse\T15_celshorts\`. `qwen4\T1_cartoon3d_short` and
   `qwen4\T15_celshorts` are empty. The `TESTS_AB_<model>.md` files are
   model-specific by hardcoded folder — pasting the wrong one misfiles the
   run (and any model attribution in the result).
8. **Duration drift in B:** 57.3 s vs the 60 s target.

---

## 6. AVAILABLE ARSENAL (for Claude's replication plan)
- Local LLMs: Muse Glimmer 1.5 NVFP4 :8105 (~22 GB); Qwen4
  35B-A3B-MXFP8 :8112 (61.9 GB); NemoChonk :8110 (59.2 GB).
- ComfyUI :8188 (RTX 5090): Krea2 turbo fp8 12.5 GB + `krea2RealVae_v10`
  + `krea2_t2i_env_cine.json`; MiniMax H3 pack (58 nodes) + Zuanfilm (10).
- Remotion 4.0.547 + `@remotion/three`; bridge template (13 files) with
  measured look values; proven Thames builds.
- celshorts kit (`cel.py` + `celkit`, stages 0–6, audit).
- HyperFrames (HTML/GSAP compositions, render contract, `character.md`
  type); `vendor\hyperframes` + skill at
  `C:\Users\user\.agents\skills\hyperframes\`.
- VoiceStudio (Malayalam voice — not yet used in either test; edge-tts was).
- `ml_text` caption assets (130 PNGs, fitted, outlined).
- nano-code2video (deterministic procedural-video discipline).
- Parked: `Ch2_comfy_way` (sprites + Krea2 plates + HyperFrames).
- Rules: no music (D041); agent never runs ComfyUI (D192); ComfyUI runs
  06:00–18:00 IST (D493); one brain at a time (D554).

---

## 7. THE QUESTION FOR CLAUDE
What went wrong in Tests A and B (above), and how can the **South Toons
animation** (flat-2D locked cast as sticker layers over soft semi-realistic
3D/painted worlds, DOF, warm light) be replicated **locally** with the
arsenal in §6? Specifically: what visual-screenplay / style-setup document
must exist before any model animates, which layer should come from which
tool, and what is the minimal reliable production pipeline?
