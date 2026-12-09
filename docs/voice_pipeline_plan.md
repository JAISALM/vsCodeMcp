# One-Man Malayalam Multi-Voice Dialogue Pipeline (Local)

Hand this file to the local LLM. It is a **plan and specification**, not code. The LLM's job is to turn it into a working local setup (folder layout, config files, batch scripts, a README) and to report what it could not verify.

---

## 1. Goal

One person acts every line of Malayalam dialogue. A local voice-conversion step changes **only the voice colour** (age, gender, timbre) so each character sounds like a different person.

Must be preserved from the original performance:
- every word and Malayalam pronunciation (including retroflex, aspirated and geminate consonants)
- emotion, timing, pauses, breaths, laughs, slang, dialect

Must change:
- apparent speaker identity (age, gender, timbre)

Hardware: Windows PC, RTX 5090, 64 GB RAM. Everything runs locally.

## 2. Voices required (one project)

| ID | Voice | Typical source performance | Target voice source |
|----|-------|---------------------------|---------------------|
| V1 | Elder man (60+) | Own voice, low, slow, rough, falling line endings | Friend's voice or consented elder reference |
| V2 | Middle-aged man (40-55) | Own voice, firmer, flatter, slower | Friend's voice (if his range fits) |
| V3 | Boy child | Light head voice, fast, not squeaky | Consented child reference only (see consent rules) |
| V4 | Lady 40-50 | **Mother performs and records herself** (no conversion needed) | Mother's own voice |
| V5 | Lady 25-30 | Own performance, softer, brighter, upward inflection | Consented female reference (friend, relative, or licensed dataset) |

Narrator and the main young male voice can stay as the creator's own voice or the existing TTS.

## 3. Honest feasibility

| Question | Answer |
|----------|--------|
| Can one person do this alone? | **Yes for the workflow.** Acting, recording, converting and mixing are all doable solo. |
| Easy | Male-to-male conversion (V1, V2). Mother's lady voice (V4) if she records herself. |
| Hard | Male-to-young-female (V5) and male-to-child (V3). Conversion follows the source pitch and prosody, so a deep male take converted to a young female voice sounds off or robotic. |
| Risk | Malayalam consonants may smear in some models trained mostly on English/Chinese/Japanese. Must be tested, not assumed. |
| Not possible | A fully automatic "one click" cast of five distinct, expressive voices from one man's voice with zero artifacts. Expect some manual takes, re-records and fixes. |

Practical rule: **the further the target is from the source voice, the more the source performance must move toward the target** (pitch, speed, breathiness) before conversion.

## 4. Consent and sources (non-negotiable)

- Use only: own voice, mother, friend (each with **written or recorded consent** stating the project and that the voice may be converted/used), or properly licensed datasets.
- Keep a `consent/` folder with a signed or recorded consent note per voice source.
- Do **not** clone public figures, actors or anyone who has not agreed.
- Do not clone a child's voice from a real child without a parent's written consent. Prefer a synthetic or heavily performed adult-acted child voice.
- Keep a `voices.md` log: voice ID, source person, consent file, date, license.

## 5. Pipeline stages

### Stage A: Reference collection
- Record each reference speaker reading 2-5 minutes of **Malayalam** text (varied sentences, questions, emotional lines), dry, quiet room, 48 kHz, mono, no music or echo.
- Also record 30-60 s of relaxed natural speech.
- Store as `refs/<voice_id>/`. Keep originals untouched; work on copies.

### Stage B: Performance recording
- One file per line: `scene_line_character.wav`, 48 kHz, 24-bit, mono, dry.
- Act the line fully. Match the target character's pace and energy, not just the words.
- Record 2-3 takes of important lines.

### Stage C: Clean-up
- Denoise lightly, trim silence, normalise level.
- Do **not** over-process; artifacts get amplified by conversion.

### Stage D: Voice conversion
- Evaluate in this order (the LLM must check current repos/docs; tool status changes fast):
  1. **Zero-shot voice conversion** (Seed-VC or a similar current tool): needs only a reference clip.
  2. **RVC-style trained models**: train one model per target voice from the reference recordings, for consistency across a whole film.
  3. Any newer open-source speech-to-speech converter with Malayalam-friendly results.
- Controls to expose per run: target voice ID, pitch shift in semitones (to move the source toward the target range), diffusion/inference steps, f0 handling, output sample rate.
- For male-to-female or male-to-child targets, add a **pre-shift step** (small pitch/formant move) before conversion rather than relying on the model alone.

### Stage E: Post-processing
- Per-character EQ difference, room tone, scene reverb, distance (close vs far).
- Keep breaths and laughs from the original; do not remove them.

### Stage F: Review and lock
- Listen to a mixed scene with all voices together. Characters must be distinguishable with eyes closed.
- Lock each voice's settings once approved, so a character sounds the same in every scene.

## 6. Folder layout the LLM should create

```
/voice_project
  /consent        # consent notes per source person
  /refs           # per voice ID reference recordings
  /raw            # dry performance takes
  /clean          # denoised takes
  /converted      # output per voice ID
  /final          # mixed and approved lines
  /configs        # one config per voice ID (shift, steps, model)
  voices.md       # voice log
  README.md       # how to run each stage
```

## 7. Test plan (do this before committing to the pipeline)

1. **Pronunciation test line**: one 20-second Malayalam paragraph packed with tricky sounds (retroflex ള്ള/ഴ/റ്റ, aspirates, conjuncts like ന്ത/ങ്ക, long vowels).
2. Record it in five styles: elder, middle-aged, child, lady 40-50 attempt, lady 25-30 attempt.
3. Convert each with every candidate tool.
4. Score each output (pass/fail per row):

| Check | Pass condition |
|-------|----------------|
| Words intact | Every word still understandable, none dropped or garbled |
| Pronunciation | Retroflex/geminate sounds match the source |
| Emotion kept | Anger, sadness, laughter still audible |
| Identity shift | Sounds like a clearly different person |
| Artifacts | No metallic buzz, warble or clipped consonants |
| Consistency | Same voice across 10 different lines |

5. Pick the best tool per voice. Different voices may use different tools.

## 8. Fallback decisions

- If male-to-female (V5) sounds bad after pre-shift: have a consented female speaker (friend, relative) **record the lines herself**, using the creator's script and direction. Or convert her take to a second female voice for variety.
- If child (V3) fails: the performer acts the child in head voice and the output is converted lightly, or the child's lines are cut, kept off-screen, or written as few short lines.
- If a tool smears Malayalam consonants: switch tool or use RVC with a model trained on real Malayalam reference data.
- Background and extra voices: reuse the existing voices with EQ and pitch variation instead of creating new identities.

## 9. What the local LLM must deliver

1. The folder structure above.
2. A short README with the exact install steps for the chosen tools on Windows with an RTX 5090 (verify CUDA and driver compatibility for the 50-series GPU; older tool builds may not support it).
3. Config files for V1-V5, with sensible defaults.
4. Batch scripts to run Stage C-E over a whole folder and to log results.
5. A scoring sheet template for the test plan in section 7.
6. A clear list of **anything it could not verify** (tool versions, Malayalam quality, GPU compatibility). It must not claim a tool works without a source.

## 10. Limits of the local LLM

A 27B model at Q4 can write scripts and configs but cannot hear audio. It must not judge voice quality. Quality judgments (section 7 table) are made by the creator by ear, then reported back for the next iteration. Its knowledge of voice-conversion tools may be out of date, so every tool name, repo and version must be checked against the current project page before use.

## 11. Build order

1. Collect references (mother, friend, own) with consent notes.
2. Run the pronunciation test across candidate tools.
3. Choose tools per voice and lock configs.
4. Pilot one 60-second scene with all five voices.
5. Review by ear, fix weak voices, then scale to the full project.
