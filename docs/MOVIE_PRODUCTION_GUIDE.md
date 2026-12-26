# Movie Production Guide — the ONE synced workflow (2026-12-25)

**Problem (author, 12-25):** "we have lots of tools, i would say we are saturated
with helpers and tools, all we are missing is a proper guide / workflow."
This file is that guide. Every tool below has exactly ONE stage and ONE job.
If a tool has no stage here, it is parked (see §6).

**Scope:** the Jaisal movie (2 men, rural Kerala, 6 scenes, H3 R2V, NO MUSIC
D041) + the CH2 Ep1 60 s short that proves the same chain first.
**Target (author proposal, UNCONFIRMED):** Jan 10 — gates in §7. Jan 5 is dead.

## 1. Truth table — verified 2026-12-25 (evidence, not memory)

| Piece | State | Evidence |
|---|---|---|
| CH2 scripts (4 eps) | READY | `gemma_writing/channels/ch2_pradhaana/drafts/001..004_*.md` |
| Movie scene list (6 scenes) | READY | `project-memory/MOVIE_RESUME.md` S1-S6 (no boat) |
| Movie dialogue script | UNVERIFIED | writer track `episode1/` (Gemma4) — state not checked this session |
| Visual screenplay (Claude format) | Scene 1 ONLY | `F:\claude_ch2_handoff\01_SCENE1_VISUAL_SCREENPLAY.md` (SH01-SH09, 7 plates) |
| Design spec (actors/look) | Scene 1 ONLY | `F:\claude_ch2_handoff\02_SCENE1_DESIGN_SPEC.md` (Shunyan all-grey) |
| Character LoRAs v3 | LOCKED | `channels/the-jaisal-cut/README.md` — jaiv3/zidv3, T18 portrait recipe LOCKED 12-19 |
| Character sheets | BUILT, PARTIAL | `workflows/movies/image/krea2_*`, `LEEBLAAB-QwenImage21-Character-SHEET*`, `09j_QWEN21_JAISAL_sheet.json` |
| Environment / 360 | BUILT, UNTESTED / BLOCKED | A13 `PANO_qi21__360_t2i__v01` validated 0/0, never run · A14 blocked on `t5xxl_fp8_e4m3fn` (~6.7 GB) + `clip_l` (~250 MB) |
| Motion (H3 CINE lanes) | BUILT + VALIDATED | `workflows/movies/motion/CINE_*` (A1/A32/A18 crisp set, gray-fix applied) |
| Audio EN (H3 native) | TECHNIQUE FOUND, UNTESTED | `MiniMaxH3ReferenceToVideo.ref_audios` (<=3) + `<Audio j>` tags — live object_info 12-25 |
| Audio ML (VoiceStudio) | PROVEN | backend :3900, generation proven, Claude spec 9 chunks, bed recipe measured |
| Audio consistency (TTS Suite) | BUILT (3rd-party), UNVERDICTED | `workflows/movies/audio/TTS_Suite_*_REFERENCE.json` (diodiogod) — CharacterVoices + zero-shot cloning |
| Captions | DONE | `utilities/ml_text_assets.py` (D566/D567), `benchmark_1224/assets/ml_text/` 130 PNGs |
| Assembly/QA | DONE (patterns) | `gen_scene1.py` join, `short_qa.py`, SeedVR2 upscale lanes |

## 2. The pipeline — 8 stages, one flow

```
S1 Script  ->  S2 Visual screenplay  ->  S3 Design spec  ->  S4 Character sheets
           ->  S5 Environments (plates + 360)  ->  S6 Motion (H3)
           ->  S7 Audio (EN native / ML dub)  ->  S8 Assembly + captions + QA
```

**S1 Script.** Source: CH2 drafts (ready) / movie `episode1/` writer track
(verify state first). Rule: no stage starts without a script file on disk.
**S2 Visual screenplay.** Claude pack format (`01_SCENE1_VISUAL_SCREENPLAY.md`):
shots SH01.., plates P1.., sprites, one technique per shot (pick from
`docs/FILM_TECHNIQUES.md`, fetch its page for the shot-list line). Author gate:
screenplay approved BEFORE any image is generated.
**S3 Design spec.** `02_SCENE1_DESIGN_SPEC.md` format: PLATE_STYLE + SPRITE_STYLE,
hex palette, outline px, sprite poses. One spec per scene, not per movie.
**S4 Character sheets.** Movie: T18 portrait recipe (LOCKED) + fullbody action
variant. CH2: single-sheet sprite generation (Claude `03_SKILL_ch2-plate-sprite.md`).
PromptDexter fits HERE ONLY (see §5). Gate: author approves the sheet before
S5/S6 — face-lock from a bad base is garbage in, garbage out (D183 lesson).
**S5 Environments.** Krea2 plates (style-locked prompts, no people) OR 360
panorama A13 (test once; A14 only if A13 fails and encoders are downloaded).
One approved plate = the environment for every shot in that scene.
**S6 Motion.** CINE lanes (`workflows/movies/motion/CINE_*`): ref images =
character sheet + plate, ref audio = see §3, seed 261662374822964 fixed,
NO music (D041), H3 realism guide levers (§10 of `docs/H3_REALISM_PROMPTING_GUIDE.md`).
Runs 06:00-18:00 IST only (D493). Author runs; agent validates only (D192).
**S7 Audio.** §3 (dual track — the biggest risk, handled first).
**S8 Assembly.** `gen_scene1.py` join pattern (48 kHz mono, crossfade 40 ms,
edge fade 8 ms) -> bed mix (Claude `06_BED_PLAN_S01.md` recipe, A/B -31/-34/-38
dBFS, author picks) -> captions (pre-rendered assets only, one card per spoken
span, never stacked) -> SeedVR2 upscale if needed -> `short_qa.py` + stills.

## 3. Audio — the biggest risk, dual track

### 3.1 Malayalam (PROVEN — dub track, keep consistency)
VoiceStudio cloned profiles, one per character, cloned from the SAME session
(two reference clips per spec: calm + rhetorical, `benchmark_1224/scene01/RECORD_REFERENCE_CLIPS.md`).
Speeds 0.66-0.72 per Claude `05_NARRATION_SPEC_S01.yaml`; calibrate L01 once,
correct once. Consistency = same profile_id + same mic/session refs + plain
text (tags create cuts — measured). Bed: natural ambience at -34 dBFS RMS,
tonal-peak guard <=8 dB. NO music (D041).

### 3.2 English (MiniMax native — technique verified, UNTESTED)
H3 generates video + audio jointly. `MiniMaxH3ReferenceToVideo` accepts
`ref_audios` (max 3 AUDIO inputs, tagged `<Audio 0>`, `<Audio 1>`, `<Audio 2>`
in the prompt, same convention as `<Picture i>` / `<Video k>`). Technique:
1. **One reference clip per character** (5-10 s of that character's voice,
   clean, same session). Load the SAME file into the same `ref_audio_N` slot
   for every shot that character speaks in.
2. **Identical voice-description string** in every prompt for that character
   (age, timbre, pace) — never re-word it shot to shot.
3. **Seed pinned** 261662374822964 (D490) in every lane.
4. Prompt the dialogue with the `<Audio j>` tag inline (see R2V guide).
**Gate (author run, one shot):** first English shot with a ref clip vs the same
shot without — listen. If the voice drifts, the FALLBACK below is already built.
No claim of success until that run exists.

### 3.3 Fallback / second path — TTS Suite (the "consistency workflow")
`workflows/movies/audio/TTS_Suite_TTS_SRT_REFERENCE.json` (diodiogod pack):
engine-agnostic (ChatterBox / Higgs 2 / F5-TTS), `CharacterVoicesNode` loads a
narrator from a Voices folder, zero-shot cloning from a Load Audio reference,
SRT mode with crash protection. Use it to generate consistent dialogue audio
OFFLINE, then mux over H3 video generated silent. This is the path if 3.2
drifts — and the path for any character whose voice H3 won't hold.

### 3.4 Higgs v3 Mithun test — parked until verdict
`workflows/movies/audio/higgs_v3_mithun_30w_test.json`: voice conversion
(words/timing preserved, timbre swapped) + Higgs v3 4B re-speak. A test, not a
pipeline stage, until the author judges its 6 outputs.

## 4. Prompt sources (what to use where)

- **H3 video prompts:** `docs/H3_REALISM_PROMPTING_GUIDE.md` (4 pitfalls,
  negative list) + `docs/MINIMAX_H3_R2V_PROMPTING_GUIDE.md` (R2V style,
  `<Picture>/<Video>/<Audio>` tags). These outrank everything else for video.
- **Image prompts (S4/S5):** PromptDexter 6-section structure (Character /
  Pose / Clothing / Style / Environment / Camera & light) as a PHRASE
  REFERENCE only — pick phrases, then write the final prompt in our style
  lock. PromptDexter does not do video, Malayalam, or shot lists; it is not a
  dependency and nothing downloads from it.
- **Shot lists:** `docs/FILM_TECHNIQUES.md` (263, local index) +
  `docs/CAMERA_SHOT_VOCABULARY.md` (StudioBinder phrase shapes).

## 5. Tool saturation — one job each (retire the rest)

| Tool | ONE job | Stage |
|---|---|---|
| Krea2 | plates + character sheets (LOCKED recipes) | S4, S5 |
| Qwen Image 2.1 + pe_i2i | character sheets, 360 (A13) | S4, S5 |
| Flux 2 Klein | 360 outpaint (A14, blocked) + consistency datasets | S5 (fallback) |
| H3 CINE lanes | all motion, EN native audio | S6, S7.2 |
| VoiceStudio | Malayalam narration/dub, bed source | S7.1 |
| TTS Suite | EN dialogue fallback, consistent voices | S7.3 |
| HyperFrames / cartoon-3d-short | CH2 alternative chains (frozen benchmark) | parked |
| celshorts | CH2 alternative chain | parked |
| Claude plate/sprite compositor | CH2 Scene 1 assembly | S6 alt (CH2) |
| Qwen4 Streaming Ear | audio INPUT analysis | PARKED (research) |
| Screenweaver index | shot-list phrasing | S2 |
| PromptDexter | image-prompt phrase reference | S4, S5 |
| Product Text Restore | product-ads lane only | NOT movie |

## 6. Parked (do not touch until Jan 10 gate passes)

Benchmark 17-block (frozen) · Ear fork build · A14 360 outpaint · Higgs v3
test verdict · viggle_remake edit · Blender MCP · MengTo (blog/web only).

## 7. Jan 10 plan — gates, not promises

- **By Dec 27:** CH2 Ep1 ships (proves S2-S8 end to end on the 60 s short).
- **By Dec 30:** (a) movie `episode1/` script state verified; (b) ONE English
  H3 shot with `ref_audio_0` run and listened to (3.2 gate); (c) A13 360 run
  once (or dropped — plates only).
- **Jan 1-5:** character sheets for the 6 scenes (S4) + one design spec per
  scene (S3). No motion before sheets are approved.
- **Jan 6-9:** motion + audio per scene (S6/S7), assembly (S8).
- **Jan 10:** release — CH2 Ep1 already out; movie = **trailer/short** (90 s
  cut from the 6 scenes). Full feature follows after the job lands.
If the Dec 30 audio gate fails, English goes to the TTS Suite fallback and the
date still holds — the fallback is already built. If the script state is empty,
Jan 10 becomes "screenplay + sheets + first scene", and the author re-decides.
