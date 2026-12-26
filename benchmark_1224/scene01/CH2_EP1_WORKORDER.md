# CH2 Ep1 "Shunyan" — Delivery Work Order (2026-12-25)

**Scope (honest):** Ep1 has **7 scenes** (`drafts/001_thiriyuna_vandi.md`:
S1 The Infinite Loop · S2 Permit · S3 Echo of Worthlessness · S4 Noise of
Visibility · S5 Digital Guardrail · S6 Premium Exit · S7 Final Loop).
Claude's pack covers **Scene 1 only**. This work order delivers **Scene 1
end-to-end as the proven chain** — S2–S7 repeat the same 8 stages per scene
after the Scene 1 gate passes. No promise of all 7 scenes by the 27th.

**Rule set:** author runs all ComfyUI (D192) · ComfyUI window 06:00–18:00 IST
(D493) · seed 261662374822964 (D490) · NO music (D041) · agent validates +
preps only. Everything below lives under
`D:\models\vsCodeMcp\benchmark_1224\scene01\`.

## Files ready (agent-prepped 12-25)

| File | What |
|---|---|
| `claude_pack/00_HANDOFF_RETURN.md` | Claude's return + decisions |
| `claude_pack/01_SCENE1_VISUAL_SCREENPLAY.md` | SH01–SH09, plates P1–P7, 5 lines |
| `claude_pack/02_SCENE1_DESIGN_SPEC.md` | PLATE_STYLE + SPRITE_STYLE, Shunyan hex, 7 plate prompts, 5-pose sheet prompt |
| `claude_pack/03_SKILL_ch2-plate-sprite.md` | compositor skill: shots.yaml, gates G0–G6 |
| `claude_pack/04_PROMPTS.md` | Prompt A preflight+manifest · B build compositor · C assemble · D look-check |
| `claude_audio/05_NARRATION_SPEC_S01.yaml` | 9 chunks, speeds 0.66–0.72, pauses, calibration |
| `claude_audio/06_BED_PLAN_S01.md` | bed targets + tested recipe + ambience map + G5 |
| `gen_scene1.py` | narration generator (calibrate / all / join) — PROFILES empty until clones |
| `RECORD_REFERENCE_CLIPS.md` | 2-clip recording script (calm + rhetorical) |
| `mix_bed.py` | bed synth + voice chain + loudness + G5 report (NEW 12-25) |
| `audio/test_S01_L01_*.wav` | 4 measured takes (best: clone b510bf57 plain, speed 0.85) |

## Day plan

### 12-25 (today) — AUTHOR
1. **17:00:** Learn Hadith & Quran first-release planning (author's block).
2. **After Juma:** record `A_calm.wav` + `B_rhetorical.wav` per
   `RECORD_REFERENCE_CLIPS.md` → `audio\refs\`. Clone both in VoiceStudio UI
   with the exact transcripts → send the 2 profile IDs.
3. CH1 ×2 uploads (existing plan).

### 12-26 — AUTHOR (ComfyUI window)
1. **Plates (7 gens, no people):** `02_SCENE1_DESIGN_SPEC.md` plate prompts →
   `assets\plates\`. Gate: author approves each plate's style lock before
   sprites. P1↔P6 same-bus: generate P6 by i2i from P1 (`krea2_i2i_ref_plate.json`).
2. **Sprite sheet (1 gen):** 5-pose prompt from the design spec →
   `assets\sprites\`. Gate: one generation, one cut — author approves before
   the compositor build.
3. **Compositor build:** Prompt B from `04_PROMPTS.md` (build once, in
   `scene01\` — `compose.py build/verify/sheet`). Agent validates the shots.yaml
   against the screenplay before the first render.

### 12-27 — AUTHOR + AGENT
1. **Narration:** agent fills `PROFILES` in `gen_scene1.py` → `calibrate`
   (L01 @ 0.72, one correction) → `all` (9 chunks) → `join` → `voice_S01.wav`.
   Author listen-gate per chunk.
2. **Bed:** `python mix_bed.py voice_S01.wav` → A/B re-run at --bed-level
   -31 / -34 / -38, author picks (G5 gate in the script's report).
3. **Assembly:** Prompt C → 9 shots → dual aspect (9:16 master; 16:9 =
   blurred pillarbox per Claude) → captions from pre-rendered assets only,
   one card per spoken span.
4. **QA:** Prompt D look-check + `short_qa.py` → publish gate.

## What is NOT in this work order (parked)
- Scenes 2–7 (same chain, after Scene 1 gate)
- 360 panoramas (A13 unrun / A14 blocked — plates only for Scene 1)
- Qwen4 Streaming Ear fork (research)
- CH3 movie (author: focus CH2 only)
- Benchmark 17-block (frozen)

## Open questions for the author
1. Bed: sustained pad/drone = music per D041 (flagged in bed plan §2) — allow
   melody-free drone, or ambience only?
2. Sprite sheet: one generation cut, or one pose per generation with same seed?
3. 9:16 master confirmed (Claude decision) — 16:9 = blurred pillarbox?
