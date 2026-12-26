# CH2 plan — 2026-12-26 (output first, no compromises)

## Own-up first
- Remotion/Thames output was judged BAD by the author. "Proven" only meant
  it ran. Its three.js low-poly worlds look cheap vs South Toons' soft
  3D-rendered worlds. Agent pushed it as the engine too hard. Retired as
  the CH2 engine unless a retest with the design spec + frames proves
  otherwise.
- GitHub searched directly by STYLE (5 repo queries): billboard sprite 3D
  world (3 Unity games), sprite sheet three.js (7 demos), toon character
  3D scene (0), remotion billboard character (0), cutout animation python
  (proscenio = Spine alternative, hand-paint + Blender rig; rest games).
  **No production-ready skill for this look exists.** Own build it is.

## The look (from 23 extracted South Toons frames)
Soft 3D-rendered world (warm, semi-realistic) + flat 2D sticker character
on top (bold outline, bean head adults / proportioned kids, stick limbs,
flat-colour clothes). Camera moves through the world; character stays
readable. White captions, dark outline, bottom centre.
=> Worlds need painterly/soft AI plates (Krea2). Characters need ONE
sprite sheet (identity locked by construction). Motion: camera first,
H3 cycles as the upgrade.

## Plan — gates, not promises
### GATE 0 — today, author runs (ComfyUI window 06:00-18:00)
- ONE sprite sheet: 5 poses, all-grey Shunyan (02_SCENE1_DESIGN_SPEC.md §2)
- ONE plate: P1, no people
- Judge BOTH against `references\southtoons_frames\lookcheck_sheet.jpg`.
- Sheet fail -> Qwen Image 2.1 + pe_i2i + PoseStudio LoRA. Both fail ->
  STOP, rethink characters before any more work.
### GATE 1 — agent builds compositor (Prompt B, steps 1-4)
- `compose.py` with the REAL sheet + REAL P1 + real captions (ml_text) +
  real audio. SH01 10 s smoke test + contact sheet.
- Author judges SH01 vs the frames. Only on "go": all 9 shots, verify
  G0-G6. Mechanism already proven (compose_test.py: 150 frames, 5.000 s).
### GATE 2 — motion upgrade, author runs (Higgsfield pattern)
- Key-pose -> H3 R2V (camera-locked, one action) -> ffmpeg frames ->
  rembg -> cycle sheet. One idle/sit cycle for Shunyan.
- Holds identity -> cycles feed the compositor. Drifts -> ship
  camera-only, revisit later. Scene 1 does not wait for this.
### After Scene 1 ships
- Scenes 2-7 repeat the proven chain (screenplay -> plates -> sheet ->
  compose -> verify). Skill packaging (STYLE_BIBLE from the 23 frames +
  gates) written once, so repeats are mechanical.
- Audio (parallel, afternoon): author records all 7 scenes -> clean chain
  (Demucs HF -> highpass 70 -> peak -5 -> trim -> measure) -> mix_bed.py.

## What is NOT in the plan
- Thames/Remotion engine (output judged bad).
- Design/gallery voices (byte-identical collapse, no Malayalam).
- More voice experiments (author locked: record all scenes himself).
- Music (D041). Piracy (CC0/CC-BY only).
