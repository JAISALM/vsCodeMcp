# CH2 Ep1 "Shunyan" — Visual + Audio Plan (LOCKED 2026-12-25)

**Status:** Scene 1 proven chain first; Scenes 2–7 repeat the same stages after
the Scene 1 gate passes. No promise of all 7 scenes by the 27th.
**Rules:** author runs all ComfyUI (D192) · window 06:00–18:00 IST (D493) ·
seed 261662374822964 (D490) · NO music (D041) · agent = scripts, validation,
measurement, memory only.

## Audio — LOCKED (no more experiments)

- **Author records everything** — all 7 scenes, own voice. Tomorrow (12-26):
  2 takes per scene, phone 10–15 cm, quietest room, blanket over phone if a
  hard wall is behind it (echo is recording-side — Demucs/afftdn measured
  ~1 dB only, echo survives every clean tool).
- **Clean chain (proven):** Demucs `--two-stems vocals` via HuggingFace
  (cache warm, `python -m demucs.separate -n htdemucs`) → highpass 70 Hz →
  peak −5 dBFS → trim silence → measure floor/peak. `mix_bed.py` for the bed
  (G5 gates: −15.5±1 LUFS, TP ≤ −1.5, continuity, tonal guard ≤ 8 dB).
- **Ambience (halal, no instruments/music):** `benchmark_1224\scene01\audio\ambience\`
  — OpenGameArt CC0 zip (rain, river, rainforest, ocean, forest, footsteps)
  + Commons (horns, engines, birdsong). Wind / whistle / tree rustle /
  feather movement = ffmpeg synthesis (proven in mix_bed.py) or cuts from
  the forest recordings. AustralWaves individual downloads are JS-gated —
  parked. Ambience is a separate layer (voice.wav / bed.wav / sfx/*.wav),
  never baked into the voice file.
- **Movie audio (locked, D581):** VoiceStudio **voice cloning only** — one
  locked clone per character, author records every character in the right
  age/tone. No RVC, no default voices, no design voices. Emotion comes from
  the performance in the reference recording. English movie track: same
  clones + H3 `ref_audio_0` gate (one author run to prove consistency).

## Visuals — Scene 1 chain (Claude pack, on disk)

All files under `D:\models\vsCodeMcp\benchmark_1224\scene01\`.

### Stage 0 — Tomorrow 12-26 (recording + ComfyUI window)
1. **Record:** Ep1 all 7 scenes (2 takes each) + 30–60 s ambience clips per
   location (birds / roadside / tea shop / office).
2. **Smoke test FIRST (gate):** ONE sprite sheet generation (5-pose prompt,
   `claude_pack/02_SCENE1_DESIGN_SPEC.md`). Krea2's flat-2D style is
   **unproven** (`krea2_t2i_flat.json` is realistic). If the sheet is not
   flat-2D sticker style → stop, author picks fallback: **Qwen Image 2.1 +
   pe_i2i + PoseStudio LoRAs** (pose control, on disk). No plates until
   this gate passes.

### Stage 1 — Plates (7 generations, NO people)
`02_SCENE1_DESIGN_SPEC.md` plate prompts → `assets\plates\`. Author approves
each plate's style lock. P6 (same bus) = i2i from P1
(`krea2_i2i_ref_plate.json`).

### Stage 2 — Sprite sheet (1 generation, 1 cut)
5 poses, all-grey Shunyan (skin #9B9B9B, shirt #7A7A7A, trousers #5E5E5E,
hair #3A3A3A, ink #241726). Author approves before compositor build.

### Stage 3 — Compositor build
Prompt B from `claude_pack/04_PROMPTS.md` → `compose.py build/verify/sheet`.
Agent validates `shots.yaml` against `01_SCENE1_VISUAL_SCREENPLAY.md`
(SH01–SH09, plates P1–P7) before the first render.

### Stage 4 — Assembly
Prompt C → 9 shots → **9:16 master**; 16:9 = blurred pillarbox (radius 40,
darkened 60%). Captions from pre-rendered `ml_text` assets only (native
size, one card per spoken span, bottom-centre, bottom edge 150 px above
frame bottom in 9:16).

### Stage 5 — QA + publish gate
Prompt D look-check + `short_qa.py`. Author ear + eye gates. Then Scenes
2–7 repeat Stages 0–5 per scene (each needs its own visual screenplay +
design spec first — Claude pack covers Scene 1 only).

## Movie visuals — after CH2 Ep1 ships

Per `docs\MOVIE_PRODUCTION_GUIDE.md` (8 stages S1–S8): script → visual
screenplay → design spec → character sheets (Qwen Image 2.1 + PoseStudio,
LoRAs jaiv3/zidv3 LOCKED) → environments (plates + 360 when A13 runs) →
H3 motion (CINE lanes) → dual-track audio (Malayalam clones / English
H3 ref_audio) → assembly. No movie build until CH2 Ep1 is published.

## Who does what
- **Author:** recording, all ComfyUI runs, plate/sheet approvals, ear + eye
  gates, publish.
- **Agent:** clean/measure scripts, shots.yaml validation, bed mixes, QA
  numbers, memory. Agent never starts models or ComfyUI runs.
