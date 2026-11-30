# 2D Doodle-Explainer Video Pipeline (9:16 vertical)

**Status: ACTIVE (2026-11-30, D306)** — target format for **Pradhaana Prashnma** (author's new
script project) and future **football shorts**. Built from frame-level analysis of the author's
reference videos B (`67NZfM4Cdu7K6w`) and C (`G8fA5W-VC5gqsw`).

## 0. What this pipeline makes (evidence-based definition)

Both reference videos are **composites of a flat 2D doodle-style animated explainer**:

| Element | Evidence (refs B/C) |
|---|---|
| Format | 720×1280 (9:16) @30 fps, H264, ~70–112 s |
| Art | Flat 2D hand-drawn cartoon: **thick black outlines on every element, flat solid colours, NO gradients, NO 3D shading**, chibi proportions (big head), simple dot-and-line faces, children's-book explainer look |
| Backgrounds | Flat layered 2D: rolling hills, simple round trees (flat colour, brown trunk), flat white round clouds, light rays |
| Props/FX | 2D props (ladder, pipes, umbrella, thermometer, red arrows, label cards, starburst explosions, rain streaks) |
| Camera | Slow pans/tracks across the 2D scene (not static) |
| Captions | **Screen-space**: flat bottom-centre word, white + black outline, one word at a time, synced to narration. NEVER rendered inside the scene |
| Audio | Narration + ambient. **No music (D041)** |

**NOT 3D toon, NOT low-poly primitives, NOT live-action** (live footage may be mixed in by
choice, but the base format is 2D doodle). The 2026-11-30 first demo
(`session_tmp\demo_short_desert.mp4`) failed this target because it used 3D primitives +
3D in-scene text — wrong tool, wrong text plane. Banked as a negative example.

## 1. Inputs

- **Script** (author's narration text — Pradhaana Prashnma / football) — verbatim, word order
  matters: captions are per-word from this text.
- **Character bible** (per series):
  - Pradhaana Prashnma: define the lead character(s) once (face, clothes, style).
  - Football: **Jaisal** (wavy black hair, black t-shirt) / **Zidhan** (top bun, white t-shirt)
    — D137; face-locked refs already exist: `krea2_char{1,2}_face_{a,b,c}_*.png` (D023).

## 2. Step 1 — Script → beat table (agent builds from your script)

One beat = one shot = **one 5 s H3 clip** + its caption words. Agent produces this table from
your script before anything is queued:

| BEAT | NARRATION (verbatim) | VISUAL (2D doodle description) | CAPTION TIMING | PROPS/LABELS |
|---|---|---|---|---|
| 01 | "The river" | Engineer at dam wall, water flowing out of pipes | `The|0.0|2.0` `river|2.0|4.5` | cracked ground |

- Caption timing = when the word is spoken (author marks, or agent estimates ~0.5–0.8 s/word
  for Hindi/Marathi narration pace; author corrects).
- Every beat lists its props/label cards (e.g. `HOOVER DAM 1935` card, red arrow).
- Beat count ≈ total seconds / 5.

## 3. Step 2 — Style lock (ONCE per series, Krea2 — author queues, D192)

**STYLE BIBLE (paste-ready, every still + every H3 prompt starts with this):**

```
flat 2D hand-drawn doodle cartoon style, thick black outlines on every element, flat solid
colours, no gradients, no 3D shading, no realistic lighting, chibi proportions (big round
head, small body), simple dot-and-line faces, bold clean lineart, children's-book explainer
illustration look, bright saturated flat palette, layered flat 2D background (flat rolling
hills, simple round trees with brown trunks, flat white round clouds, soft diagonal light
rays), 9:16 vertical frame, no text, no words, no captions, no watermark in the image
```

- **Character sheet**: Krea2 t2i, one image per character (STYLE BIBLE + character description).
- **Face lock**: identity-edit (D023, `krea2_identity_edit` v1.2, `ref_boost` 4.0) from the
  sheet face — football: use the existing `krea2_char{1,2}_face_*` refs directly.
- **Style-locked still set**: 2–3 Krea2 stills in STYLE BIBLE for the series' key scenes
  (D021) — these anchor H3 i2v so the look holds across clips.

## 4. Step 3 — Per-beat stills (Krea2 — author queues, D192)

- One still per beat, **9:16** (1080×1920), STYLE BIBLE + beat's visual description.
- Character beats: identity-edit with the character face ref (D023) + STYLE BIBLE.
- Acceptance per still: style holds (flat 2D, black outlines, no 3D shading) · character
  identity holds · bottom third is clean (no text) · composition leaves room for the label
  card.

## 5. Step 4 — Animate the beats (H3 i2v — author queues, D192)

- Template: **`video_minimax_h3_t2v`** (gallery, free/local — verified 2026-11-30) for the
  probe; for beat animation use the H3 **i2v** graph with `ref_image_0` = the beat still.
- **2–3 refs max, 1-to-1 job mapping** (D020): `ref_image_0` = beat still (frame anchor +
  style) · optional `ref_image_1` = character face ref (identity).
- **Short motion-only prompt** — describe ONLY the motion + camera, not the look (the ref
  carries the look):

```
[reference generation] The shot begins from <Picture 1>. The character bounces in place with
both arms raised, grinning. The camera slowly pans down the dam wall. No text appears.
```

- 5 s per beat, 9:16. Style drift → add the style-locked still as 2nd ref (D021).
- **Every beat: ACCEPTANCE CHECK** — style hold · character hold · motion matches beat ·
  bottom third clean. Re-seed on failure (D301 standard).

## 6. Step 5 — Screen-space compositing (ffmpeg, local, NO GPU — agent does this)

Captions/cards/arrow overlays are composited ON TOP of the rendered clips — never inside the
scene. From the beat table:

```
# caption timing file:  word|start|end   (seconds, clip-relative)
# ffmpeg overlay (per beat clip, 720x1280 @30):
ffmpeg -i beat01.mp4 -vf "\
drawtext=text='The':fontfile=C\:/Windows/Fonts/arialbd.ttf:fontsize=58:\
fontcolor=white:borderw=6:bordercolor=black:x=(w-text_w)/2:y=h*0.80:\
enable='between(t,0,2)',\
drawtext=text='river':...:enable='between(t,2,4.5)',\
drawtext=text='HOOVER DAM 1935':fontsize=44:box=1:boxcolor=white@0.9:\
x=w-30-text_w:y=40:enable='between(t,1,4.5)'" beat01_capped.mp4
```

- Caption: bold sans (Arial Black / equivalent), white, black border 6 px, bottom-centre
  at ~80 % height, one word at a time from the timing file.
- Label cards: white box + bold text, top-right (like `HOOVER DAM 1935`).
- Arrows/FX: PNG overlays with fade-in (`enable='between(t,a,b)'` + `fade`).
- All overlays at **clip level**; the concat never re-renders them.

## 7. Step 6 — Assembly + audio

- Normalise every beat to exactly 720×1280 @30 (scale+pad if a beat came out slightly off).
- `ffmpeg concat` demuxer (re-encode, libx264, yuv420p, crf 18).
- Audio: narration (author's voice or TTS) laid under the full timeline, word-aligned to the
  caption timing file · per-beat ambient where needed · **NO music (D041)** — the H3 clips'
  native audio is ambient-only by prompt; if a beat's native audio is wrong, mute it
  (`-an`) and lay clean ambient.

## 8. Quality gates (acceptance checks, D301)

- Per beat still: style / identity / clean bottom third / label room.
- Per beat clip: style hold to last frame · character identity · motion · no in-frame text.
- Final: caption↔narration sync (word on screen = word being spoken) · pacing (no dead beats)
  · audio level · format (720×1280@30, H264).

## 9. PROBE + REVERSE-ENGINEERING (author queues, D192)

**PROBE RESULT (2026-11-30, verified from frames):**
- **v1 `doodle_style_test_C.json`** (single anchor + weak action verb): style hold ✓ (flat 2D, zero 3D drift), camera pan ✓, water audio ✓ — but **character FROZEN in the ref pose** (arms-in-V identical at 0.5/2/4 s; the "bounces" never happened). Root cause: a single still anchor = the model holds that *state*; a small cyclic verb loses to pose anchoring, and the clip's motion budget goes to the camera. Community-confirmed i2v failure pattern (OpenAI community thread: static first frame → "output is 99% static"; LTX issue #438: audio plays, visual doesn't move).
- **v2 `doodle_style_test_C_2anchor.json`** (2 anchors = explicit state change, D020): ref0 = `doodle_ref_c05.png` (worker on dam TOP holding drill) + ref1 = `doodle_ref_c48.png` (worker small at right edge near base, caption band cropped). Verified from `doodle_style_test2_00001_.mp4` (14:55): **worker actually MOVES** (walking right at 0.5 s → mid-wall at 2 s → right edge at 3.5–5 s), **camera pans down + pulls back**, scene interpolates toward `<Picture 2>` (cracks + grout pipes appear), **style held**, **no text/label cards leaked**, ambient-only audio. Author: "comparatively good". → **PROBE PASSED: the 2-anchor i2v rule works in the doodle style.** Production beats = 2 anchors per beat (start state + end state) from Krea2 style-locked stills; action language = state-change + cartoon-loop verbs ("begins from `<Picture 1>` and ends on `<Picture 2>`").

**REVERSE-ENGINEERING — PRIMARY ROUTE (D310, 2026-11-30): `utilities\rea_fast.py` — the FAST PATH, NO ComfyUI.** The node's own shot-detection / camera / report code (imported from the pack's `rea_clip` package — zero duplication) with the per-shot VLM read routed through the **local Qwen3.8-27B multimodal brain on :8100** (a full VLM: `input_modalities [text, image, video]`, 80–100 tok/s, already running — zero new VRAM/RAM; D192-safe since D192 is ComfyUI-only). Run: `python_embeded\python.exe D:\models\vsCodeMcp\utilities\rea_fast.py --video <mp4> --prefix <name>` (embedded python has cv2/numpy; ffmpeg on PATH). Internals: cv2 extraction (10 fps subsample, 512 px) → `detect_shots` (sensitivity 0.4, **min_shot 1.0 s** → 10 shots on ref C vs ~40–60 micro-shots at node defaults) + `camera_motion` (CPU, seconds) → per-shot 6 keyframes as base64 PNG → OpenAI multimodal POST to :8100 (`reasoning_effort: low`, **max_tokens 1536** — 768 measured truncating the 8-field JSON mid-value) → `parse_record` → pack renderers. **VERIFIED FULL RUN on ref C (17:11–17:17): 10/10 shots, 2173–2624 chars each, "2D animation 100%", TOTAL 375 s = 6.25 min** (vs ~3 h ComfyUI estimate; v1 author-stopped at 51 min/29%). Outputs: `ref_C_VIDEO.md` (per-shot report) · `ref_C_shot_prompts.txt` (one ready-to-use video prompt per shot) · `ref_C_breakdown.json` · `ref_C_keyframes/shot_XX.png` · `ref_C_run.log` (per-shot timing evidence). **NEVER-STOP (author: "if REA is not available, we should not get stuck or stop the process"):** `--shots-only` (CPU structure + camera, seconds) · `--text-only` (VLM without images) · per-shot failure → record degraded, run continues, outputs always written. **BACKUP TIER (ComfyUI, author-queued, D192): `ref_C_reverse_eng_v2.json`** (v1 = `ref_C_reverse_eng.json` ran 51 min → stopped at 29%: node-default dials cost ~3 h + RAM 97% — D308/D309). v2 = the installed **`ReaVideoBreakdown`** node on the **8B VLM** (`qwen3vl_8b_int8_convrot.safetensors`, CLIPLoader type **`joyimage`** = the recipe's "qwen3-vl 8B") with tuned dials (`max_length` 768, `frames_per_shot` 6, **`min_shot_seconds` 1.0**, `sensitivity` 0.4, `select_every_nth` 4 = 838 frames @ 7.5 fps, ~4.6 GB batch, RAM ~35–40%, ~15–25 min); fallback = flip CLIPLoader to `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` / `minimax` (~30–40 min). Graph: `VHS_LoadVideo` (`ref_c_reverseng.mp4` in input, every 4th frame) → `ReaVideoBreakdown` → 3× `SaveText` + `SaveImage` keyframes. Validated 0/0, live Workflows tab + repo mirror.

**ALTERNATE (no-ref t2v): `doodle_probe_h3_t2v.json`** — gallery template
`video_minimax_h3_t2v` (8-step turbo), 9:16, 5 s, probe prompt embedded, prefix
`doodle_probe`. Use if you want to test t2v style-hold without a ref image.

**Judgement (author):** style hold (flat 2D, outlines, no 3D shading) · character readable ·
character PERFORMS the action · camera moves · bottom third clean.
- **v2 passed** → production rule = **2 anchors per beat** (start + end state stills from Krea2,
  state-change prompt); t2v only for character-less simple beats; character beats = i2v + face
  ref (D020/D023).
- If a future beat still drifts to 3D/toy look → all beats = i2v from Krea2
  style-locked stills (the stills carry the look; H3 only animates).

**Duration scaling (author: "gradually move from 5 to 15 or 1 minute"):** H3 native clip =
5–15 s. 5 s = the cheap feel-test. Scale path: beat length 5 → 10–15 s (set the seconds
widget / `length` accordingly), and **1 minute = 4–6 beats concatenated** (Step 6) — the
pipeline's assembly is exactly how the long refs B/C (71 s / 112 s) are built.

**Probe prompt (already embedded in the H3 node — paste copy for reference):**
```
[reference generation]
subject_definitions: <Subject 1> = a small cartoon construction worker: orange hi-vis safety
vest with white reflective stripes, yellow hard hat, dark brown skin, big round head (chibi
proportions, head larger than torso), simple face (two dot eyes, wide open-mouth grin), flat
2D hand-drawn doodle cartoon style — thick black outlines on every element, flat solid
colours, no gradients, no 3D shading, no realistic lighting, children's-book explainer
illustration look.
summary: [text to video] A 5-second 9:16 vertical cartoon shot: <Subject 1> stands
triumphantly on top of a tall grey concrete dam wall beside a large flat blue reservoir;
behind: flat green rolling hills, simple round flat trees, flat blue sky with flat white
round clouds, soft diagonal light rays. The character bounces in place with both arms raised
in a V, grinning. The camera slowly pans downward along the dam wall. No text, no words, no
captions, no watermark anywhere in the frame — the bottom third stays clean.
detailed_description: [Shot 1] At 00:00.000 Flat 2D doodle cartoon, 9:16 vertical. <Subject
1> stands on the top edge of a tall grey concrete dam wall (wall slopes down to the right,
flat blue water with simple wavy lines on the left). He bounces up and down, both arms
raised in a V, big grin, hard hat stays on. Background: layered flat green hills, simple
round trees with brown trunks, flat blue sky, flat white round clouds, two soft diagonal
light rays from top-left. Camera slowly pans downward following the dam wall. Flat solid
colours, thick black outlines throughout. No text, no words, no captions.
overall_soundscape: Natural ambient only: soft wind, distant low water rumble.
non_diegetic_music: NO music, NO instrumental music, NO musical instruments, NO melody, NO
beat, NO rhythm, NO soundtrack, NO song. Natural ambient sounds only.
```

## 10. Football application

- Same pipeline end-to-end. Characters = Jaisal/Zidhan (D137), face refs already
  Krea2-locked (`krea2_char{1,2}_face_*`, D023) — skip sheet generation, go straight to
  identity-edit beats.
- Football beats example: `THE FINAL — 6 PM` (L08), 5-a-side, dry red/orange laterite ground
  (D024), no 1950 floodlights, colour survivors = tees/fire/watch only.
- Style choice: doodle style (this pipeline) for shorts/explainers; the film itself stays
  H3 live-action + Krea2 style lock (D021) — do NOT cross-contaminate the two looks.

## 11. Rules

- **D192**: author queues every Krea2/H3 run — agent builds prompts/workflows, never queues.
- **D041**: no music anywhere (narration + ambient only).
- **D020/D021**: 2–3 refs max per H3 run; style-locked stills anchor the look.
- Captions/cards/arrows = **screen-space compositing only** (ffmpeg), never in-scene 3D text.
- Beat = 5 s = one H3 clip; captions per-word from the verbatim script.
- Every output gets an acceptance check (D301) before it enters the timeline.
