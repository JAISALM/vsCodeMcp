# HANDOFF RETURN: replicating the South Toons look locally (CH2, Ep1 Scene 1)

**Date:** 2026-12-24
**Answers:** `HANDOFF.md` section 8 (skill type, prompts, pipeline).
**This pack:** `01_SCENE1_VISUAL_SCREENPLAY.md`, `02_SCENE1_DESIGN_SPEC.md`, `03_SKILL_ch2-plate-sprite.md`, `04_PROMPTS.md`.

---

## 1. The short answer

1. **The day wasn't wasted.** The two tests produced decisive evidence. Both models completed their pipelines (audit 0 FAIL in B, 60 s render in A) and reported honestly. What failed was the **input**, not the models or you.
2. **Change the method, not the model.** The South Toons look is two layers that need two different tools: **flat 2D sticker characters** (designed once, human-approved) over **painterly, semi-3D-looking worlds** (an image model's job, which you already have in Krea2). Code-drawn 3D worlds (test A) and flat cel worlds (test B) can't produce that second layer.
3. **The local models must never invent visuals again.** A human-approved visual screenplay and design spec go in. The models only wire, composite, render and check. Drafts of both for Scene 1 are in this pack.
4. **Three things were removed from agent scope** because they failed silently: voice (the author runs VoiceStudio), image generation (the author runs ComfyUI), and caption mapping (a manifest decides it, not a guess).

---

## 2. What the evidence says

| # | Finding | Evidence | Fix |
|---|---|---|---|
| 1 | No visual screenplay or design, so both models invented badly (bean-heads in A, bald moustached men in B) | Your section 7.1; images 2 and 3 | Sections 4 and 5 (human-approved specs) |
| 2 | Wrong technology for the look | Image 1 shows soft 3D-looking worlds with depth of field. Images 2 and 3 show flat shapes (hills, sun disc, palms). | Krea2 plates plus 2D sprites (section 3) |
| 3 | Agents silently substituted edge-tts for VoiceStudio | Your section 7.2 | Voice becomes a human step. Agents only read the wavs. |
| 4 | Identical caption gap in both runs (about 22 s uncaptioned) | Your section 7.3 | Likely cause below |
| 5 | No budgets or stop rules, so sprawl (about 100 debug files in A) | Your section 7.6 | Prompts in `04_PROMPTS.md` carry stop rules |
| 6 | The target may be vertical-native, not "16:9 with a centre strip" | Image 1 | Check first (section 7, step 0) |

**On finding 4.** Both models independently said "no caption cards" for the same two spans, while `pivot_*` and `punch_*` cards exist. A text model can't read the Malayalam inside a PNG, so it only has **file names**, and `pivot_1_a` doesn't say which words it shows. My best hypothesis is a **missing manifest** (card to exact text), not missing cards. It is unconfirmed. Check it in section 7, step 2.

**On finding 6.** In image 1, thirteen tiles show a bright vertical frame with a darkened, enlarged copy of the same picture filling the sides. Two tiles (4 and 15) are full-width. That matches your note of 13 Shorts and 2 long-form videos. A contact-sheet tool pads vertical Shorts like this, so the "16:9 with a 9:16 centre strip" rule may be a **display artifact**, not how South Toons is built. If you confirm on one of their Shorts that it's native 9:16, build **9:16 as the master** and derive 16:9 as a blurred pillarbox. That halves the layout work, and one caption set (`_v`) covers it. This is your call. The pack works either way (`aspect_master` in the spec).

---

## 3. The pipeline: layer to tool

| Layer | Made by | Tool | Output | Human step |
|---|---|---|---|---|
| Script lines | split from the script | Qwen4 or a script | `lines.csv` (line IDs) | approve |
| **Voice** | **author** | **VoiceStudio** | one wav per line, `S01_L01.wav` ... | listen and approve |
| Caption manifest | script plus author check | Python | `ml_text/manifest.json` (card to text, order) | confirm coverage |
| **Visual screenplay** | **human-approved** (draft in this pack) | markdown | shot list | approve |
| **Worlds (plates)** | **author runs** | **Krea2** in ComfyUI | 7 vertical plates | pick the best of each |
| **Characters (sprites)** | **author runs** | Krea2 character sheet, then cutout | transparent PNG poses, locked cast | pick and approve |
| Camera and compositing | agent | Python (Pillow, numpy, ffmpeg), spec-driven | master video | none |
| Captions | agent | `ml_text` PNGs via the manifest | baked in | none |
| SFX | agent | existing Python synth, **no music** | `sfx.wav` | none |
| Mix and mux | agent | ffmpeg | final mp4 | none |
| QA gates | agent | script | PASS or FAIL list | none |
| Look-check | Muse (vision) as a **flagger**, plus you | contact sheet | yes/no flags | you judge |

**Why not the existing skills?**
- `cartoon-3d-short` draws the worlds in 3D by code. Its own measured scores (textures 5 to 6 out of 10) show why it can't give painterly worlds, and your note says the bean-head characters don't match.
- `celshorts` is solid machinery (stages and an audit gate) but its worlds are flat painted cels. Keep it as a reference for gates, not for the look.
- `nano-code2video` is a discipline layer. Its rules (hard-coded spec, flat deliverable, ffprobe QA) are good and are folded into the compositor skill.
- HyperFrames could be the compositor. I chose plain Python because it is the most deterministic for a small model. If HyperFrames is easier for you, only `03_SKILL` changes.

**Skill type to give the models:** a narrow, mechanical **spec-driven composition skill** (contract, defaults, verify command), plus **human-approved creative files**. Not "technique tutorial" skills with their own taste.

---

## 4. Human-authored versus generated

| Human-authored or approved (done once, per episode) | Generated or wired by agents |
|---|---|
| Visual screenplay (shots, plates, poses, camera) | `shots.yaml` (a mechanical translation of the screenplay) |
| Character and set design | Compositor code and `verify` script |
| Plate and sprite picks | Camera maths, timing from audio durations |
| Voice takes | Caption placement, SFX, mix |
| Final judgement of the look | QA numbers, contact sheet |

---

## 5. Models, in order (only one runs at a time, and you start them)

1. **Qwen4 (:8112):** preflight, manifest, compositor build, assembly, QA. Evidence for it: test B ran a full gated pipeline cleanly.
2. **Restart, then Muse (:8105):** one look-check pass at the end, using its vision. Its answers are **flags**, not scores. You decide.
3. NemoChonk: not needed.

If Qwen4 stalls on the compositor build, tell me and I'll write `compose.py` directly.

---

## 6. QA gates (all numeric, run by script)

| Gate | Check | Pass |
|---|---|---|
| G0 preflight | all plates, sprites, wavs, manifest, fonts present | no missing path |
| G1 spec lint | every shot has plate, sprite or none, camera, line range | 0 gaps |
| G2 captions | manifest covers every spoken word, no overlaps, no stacked cards | 100% of 90 words |
| G3 timing | video duration equals audio duration plus tail | within 0.1 s |
| G4 format | resolution, fps, safe area (sprite boxes inside the safe column) | as spec |
| G5 audio | loudness near -16 LUFS, no music track, SFX only | pass |
| G6 frames | no black frames, no frozen span over 12 frames except planned holds | pass |
| G7 look-check | contact sheet plus Muse flags | **you** approve |

A FAIL means stop and report. It does not mean "fix and hope".

---

## 7. Execution order

| Step | Who | What | Time (my estimate) |
|---|---|---|---|
| 0 | you | Open one South Toons Short and confirm 9:16 native. Set `aspect_master`. | 2 min |
| 1 | you | VoiceStudio: generate the 5 Scene 1 lines (one wav each). Name `S01_L01.wav` ... | 15 to 30 min |
| 2 | you | Open the 25 caption PNGs once and fill `manifest_template.csv` (or have Prompt A try to extract it). | 10 to 20 min |
| 3 | you | Krea2: run 7 plates and 2 sprite sheets from `02_SCENE1_DESIGN_SPEC.md`. | 30 to 60 min, in your 06:00 window or a logged override |
| 4 | you | Pick the best plate per slot and the best sheet. Cut sprites to transparent PNGs. | 20 min |
| 5 | Qwen4 | Prompt A: preflight and manifest check | 20 min |
| 6 | Qwen4 | Prompt B: build the compositor once, tested on rectangles | 1 to 2 h |
| 7 | Qwen4 | Prompt C: assemble Scene 1, 10 s smoke, then full | 1 h |
| 8 | Muse and you | Look-check, then approval | 20 min |
| 9 | you | Lock the cast and plates. Scenes 2 to 7 reuse them. | |

**You don't have to do any of this tonight.** Steps 0 to 2 can be done in a quiet hour. Steps 3 onward need the next morning window. Expect first proper Scene 1 result by about midday tomorrow, and the whole of Ep1 a day or two after that. That is later than the 25th, which is what I suggested earlier, and CH1 doesn't depend on any of this.

---

## 8. Risks and unknowns (so nothing surprises you)

- **Character consistency from Krea2** is the main risk. The mitigation is one sheet with all poses in a single generation. If it fails, the fallback is hand-drawn SVG sprites.
- **VoiceStudio interface:** unknown to me, hence the human step.
- **Caption manifest** is a hypothesis (section 2).
- **v1 camera is 2D only** (push, pan, vibrate, blur, grade). Depth-based parallax is a later upgrade.
- **Look match** will be close, not identical. The plates carry most of it.
- **Original cast only.** Use the South Toons channel as a style reference. Don't copy its characters.

## 9. Decisions for you

1. Aspect master: 9:16 (my recommendation, after step 0) or 16:9?
2. Shunyan: all-grey (my default, from the script's "grey silhouette") or grey skin with muted colour clothes?
3. Run Krea2 tonight with a logged override, or wait for 06:00?
4. Compositor: plain Python (my default) or HyperFrames?
5. Is Scene 1's 9-shot plan right (`01_SCENE1_VISUAL_SCREENPLAY.md`)?
