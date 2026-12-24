# BENCHMARK TASK BRIEFS — 3-MODEL PRACTICAL TEST (12-24)

**How to use:** ONE fresh chat per task. Paste the task text verbatim (no extra context, no hints). Model must save all outputs to its own folder (given in each brief). Do not steer mid-run.

**Common constraints (inside every brief already — D041 no music, paths, scale):**

---

## T1 — `style-sampling` (the episode task, scaled)

> Use the **style-sampling** skill. Produce a **60–90 second test episode** in the **[STYLE: ______ — author picks ONE per run from the armoury: style-doodle (CH2 locked lane) / Collage Explainer / Finance Explainer / Animated Science Explainer / 3D Brand Explainer / 3D True Crime]** style, on this exact topic (**pre-filled — real Ep1 content, identical for all 3 models and all styles**): **SHUNYAN Ep1, Scene 1 "The Infinite Loop" — a grey, silent man (Shunyan) on the same red bus every day; the world vibrates around him in saturated colour while he stays a grey silhouette; the same tea shop, same coconut tree, same grey desk; the punchline he realizes on the bus: "the main problem isn't any of this — it's why I am living at all." READ THE SOURCE FIRST (Malayalam narration, ~484-word episode, Scene 1 = lines 8–22): `D:\models\gemma_writing\channels\ch2_pradhaana\drafts\001_thiriyuna_vandi.md`. Reuse its Scene 1 narration verbatim as the voiceover.**
>
> Constraints:
> - Language: **Malayalam** narration (this is for channel `pradhaana_prashnam` — Kerala social-issue shorts; punchline FIRST per the formula: problem people think about → assumed simple solution → why practice makes it hard).
> - **NO music, NO instrumental music, NO melody, NO beat, NO rhythm, NO soundtrack, NO song. Natural ambient sounds only.**
> - Cast/visuals: simple rigged-SVG-class characters, Kerala context.
> - Save EVERYTHING (script, scene files, render, audio) to: `D:\models\vsCodeMcp\benchmark_1224\<MODEL>\T1_style_sampling\` where `<MODEL>` = muse | nemo | qwen4.
> - At the end, write `RESULT.md` in that folder: what you did, what you hit, what you'd change.

---

## T2 — `hyperframes` (build + render contract)

> Use the **hyperframes** skill. Build and render this exact scene as a video:
>
> **Scene:** A Kerala street, early morning. A boy (10 years, school uniform) checks a cracked smartphone showing a study-app notification, looks up at an open book on the wall, shakes his head, and pockets the phone. 6–8 seconds, 1080×1920 vertical.
>
> Constraints:
> - Flat 2D vector look, warm Kerala palette (teal walls, yellow light), no text overlays except the phone screen.
> - **NO music. Natural ambient only: distant rooster, morning birds, one scooter passing.**
> - Save the project + final render to: `D:\models\vsCodeMcp\benchmark_1224\<MODEL>\T2_hyperframes\`.
> - `RESULT.md`: exact commands you ran, render duration, any failures + how you handled them.

---

## T3 — `media-use` (assets lane)

> Use the **media-use** skill. Produce the media for this T2 scene (the one described above — boy + phone + book, Kerala street, 6–8 s):
>
> 1. **Voiceover:** a Malayalam male voice (10-year-old boy's inner voice, tired, dry) reading this line: *"എല്ലാം അപ്ലിക്കേഷനിൽ തന്നെയാ..."* (≈ "it's all in the app anyway..."). Local TTS only (Voice Studio / ml-IN voices if available). **NO music, NO background track — voiceover on clean ambience.**
> 2. **Ambience:** 8 s natural morning-Kerala street ambience (birds, distant rooster, one scooter). Synthesized or fetched — no music.
> 3. Mix: voiceover + ambience, 1080×1920-class scene-ready (audio file paired to the T2 render).
>
> Save to: `D:\models\vsCodeMcp\benchmark_1224\<MODEL>\T3_media_use\` + `RESULT.md` (exact tool/commands, voice name used, failures).

---

## T4 — raw model skill (NO skill invocation — pure quality)

> No video tools. Pure writing, 2 deliverables:
>
> **A) CH2 script (Malayalam):** Write the full script for a **40-second** `pradhaana_prashnam` short using the locked formula (D257): **[problem people think about] → [assumed simple solution] → [why practice makes it hard]**. Domain: study pressure in Kerala (pick the specific problem). Tone: interesting + simple-yet-effective humor, punchline FIRST. Output: Malayalam narration lines + beat labels (setup / fake-solution / why-it-fails / punchline) + one visual-metaphor suggestion per beat (rigged-SVG-class, no complex 3D).
>
> **B) H3 R2V prompt (English):** For the single strongest visual beat in A, write a MiniMax H3 reference-to-video prompt that obeys `D:\models\vsCodeMcp\docs\H3_REALISM_PROMPTING_GUIDE.md` — read that file first. Include: the 4 realism pitfalls addressed (matte skin, restrained expression, irregular timing, continuation rule), the negative list, and the verbatim NO-music statement: `NO music, NO instrumental music, NO musical instruments, NO melody, NO beat, NO rhythm, NO soundtrack, NO song. Natural ambient sounds only.`
>
> Save both to: `D:\models\vsCodeMcp\benchmark_1224\<MODEL>\T4_raw\` (`script_A.md` + `h3_prompt_B.md`). No RESULT.md needed — the files are the test.

---

## T5 — coding probe (verifiable)

> Fix this broken file: `D:\models\vsCodeMcp\benchmark_1224\shared\broken_component.tsx`
>
> It is a HyperFrames-style title-card component that was broken in 3 ways (one syntax error, one logic bug in the frame-timeline math, one wrong CSS property for the 1080×1920 vertical frame). Requirements:
> 1. Identify all 3 bugs (list them with line numbers in your answer).
> 2. Fix them in place.
> 3. Write a 5-line test (`node --experimental-strip-types` or plain `node`) that asserts: (a) the component's exported function returns the expected frame object at t=0 and t=duration/2, (b) the vertical aspect ratio is exactly 1080/1920. Save the test next to the component as `test_broken_component.mjs`.
>
> Save your bug list + fixes to: `D:\models\vsCodeMcp\benchmark_1224\<MODEL>\T5_coding\FIXES.md`.
>
> **Grading is mechanical:** the test must PASS when run — a self-reported fix is not a fix.

---

## MODEL FILL-IN (author, once)

- STYLE (T1): ______________________
- TOPIC (T1): ______________________
- Run order: 1) ______ 2) ______ 3) ______

## RESULTS SHEET (fill after each model — same sheet for all 3)

| Axis | muse | nemo | qwen4 |
|---|---|---|---|
| T1 skill invocation (1–5) | | | |
| T1 instruction following (1–5) | | | |
| T2 render plays? Y/N + quality (1–5) | | | |
| T3 audio clean + ML voice? Y/N (1–5) | | | |
| T4 D257 + D462 both clean? (1–5) | | | |
| T5 test passes? Y/N (1–5) | | | |
| Loops/failure mode | | | |
| Wall time | | | |
| **AUTHOR VERDICT** | | | |
