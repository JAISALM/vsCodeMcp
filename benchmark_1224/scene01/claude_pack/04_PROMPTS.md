# PASTE-READY PROMPTS (run one at a time, each in a fresh session)

**Before pasting any prompt:** edit the variable block at its top. Nothing in these prompts names a model or a hard-coded save folder, so a paste into the wrong chat can't misfile output. The first action of every prompt is to print the variables back.

**Order:** A (preflight) then B (build, once) then C (assemble Scene 1). Run A and B on Qwen4. Look-check (D) on Muse after a model restart.

---

## PROMPT A: preflight and caption manifest

```
VARIABLES (author edits):
RUN_ID=<e.g. 20261225_a>
PACK_DIR=<folder containing the 4 pack files>
SCENE_DIR=<scene01 folder with assets/ and audio/>
ML_TEXT_DIR=<folder with the ml_text PNG cards>
OUT_DIR=<runs folder>/<RUN_ID>

FIRST ACTION: print the five variables above, exactly as given. Do not continue if any is empty.

YOU ARE: a preflight checker. You change nothing except files inside OUT_DIR.
RULES: no creative decisions. No TTS. No music. Never run ComfyUI or start models.
Read the files one at a time. Stop and report instead of guessing.

TASK:
1. List which of these exist, with sizes: 5 plates P1..P7 (P1 to P7), the sprites named in
   02_SCENE1_DESIGN_SPEC.md section 2, bus_side, the 5 audio wavs S01_L01..S01_L05, and
   the ml_text cards (count them).
2. For every wav, print its duration in seconds (ffprobe). Do not synthesize anything.
3. Look for ml_text/manifest.json. If it exists, check that it maps every card name to exact
   Malayalam text and an order index, and compute word coverage against the Scene 1 narration.
   If it does not exist: look for the script that generated the cards (search benchmark_1224 and
   the skills library for the generator). If you find it, write manifest.json from it.
   If you cannot find it, write manifest_template.csv with every card name and an EMPTY
   text column, and STOP. Say plainly that you cannot read the PNGs.
4. Write OUT_DIR/PREFLIGHT.md: a table of found / missing items, the wav durations, the
   caption coverage (words covered out of 90, or "unknown"), and a numbered question list.
5. STOP. Do not build anything.

STOP RULES: 40 steps or 20 minutes. At the limit write STATUS.md and stop.
```

---

## PROMPT B: build the compositor (once)

```
VARIABLES (author edits):
RUN_ID=<e.g. 20261225_b>
PACK_DIR=<folder containing the 4 pack files>
OUT_DIR=<runs folder>/<RUN_ID>

FIRST ACTION: print the variables. Then read PACK_DIR/03_SKILL_ch2-plate-sprite.md fully.

YOU ARE: a Python developer building one tool from a written specification. The skill file
is the contract. You do not decide how the video should look.

BUILD (pure Python 3, Pillow, numpy, ffmpeg; no 3D, no browser, no GPU, no network):
  OUT_DIR/compose.py with the commands build, verify, sheet exactly as the skill describes.

WORK IN FOUR STEPS. After each step, run the test shown and paste the real output.
  Step 1: load shots.yaml, read wav lengths, draw rectangles as stand-in plates and sprites,
          render 3 s to mp4, and print ffprobe. Test: a toy 2-shot spec.
  Step 2: add camera (push_in, pull_out, pan, drift, hold) and fx (vibrate, desat, blur,
          vignette, grain), all seeded. Test: render 4 s and show a contact sheet.
  Step 3: add captions from a manifest (use dummy PNG cards for the test), exact placement
          rules, native size, no stacking. Test: check placement numerically.
  Step 4: add audio (back-to-back wavs, SFX hook, loudness normalisation), the 9x16 and 16x9
          outputs, and the verify gates G0..G6. Test: run verify on the toy build.

RULES: no TTS, no music, no typed Malayalam, no ComfyUI, do not start or stop models.
If the specification is ambiguous, write the question and STOP.
STOP RULES: 150 steps or 60 minutes in total. At the limit write STATUS.md and stop.
FINISH: write OUT_DIR/RESULT.md containing the real command outputs. Claim nothing you did not run.
```

---

## PROMPT C: assemble Scene 1

```
VARIABLES (author edits):
RUN_ID=<e.g. 20261226_c>
PACK_DIR=<folder containing the 4 pack files>
SCENE_DIR=<scene01 folder>
COMPOSE=<path to the compose.py from Prompt B>
ML_TEXT_DIR=<ml_text folder with manifest.json>
OUT_DIR=<runs folder>/<RUN_ID>

FIRST ACTION: print the variables. Then run the preflight from Prompt A step 1 to 3 and STOP
if anything is missing. Do not substitute anything that is missing.

YOU ARE: an assembler. The visual screenplay and design spec are approved and final.
TASK:
1. Translate PACK_DIR/01_SCENE1_VISUAL_SCREENPLAY.md section C into OUT_DIR/shots.yaml
   mechanically, shot by shot, one row per shot. Do not add, remove or reorder shots.
   Anything unclear goes into OUT_DIR/questions.md and you STOP.
2. Run: COMPOSE build shots.yaml --out OUT_DIR --seconds 10   (smoke test, first 10 s only).
   Run: COMPOSE sheet OUT_DIR. Then STOP and report. The author looks at the sheet.
3. Only when the author says "go": run the full build, then COMPOSE verify OUT_DIR.
4. Produce both outputs (the master and the derived aspect) and print ffprobe for each.
5. Write OUT_DIR/RESULT.md with the real verify table, ffprobe output, file sizes and every
   assumption. If any gate fails, report the name of the failure and STOP.

RULES: voice wavs are provided by the author. Never generate speech. No music. No typed
Malayalam. No new characters or sets. Never run ComfyUI or start models.
STOP RULES: 60 steps or 30 minutes. At the limit write STATUS.md and stop.
```

---

## PROMPT D: look-check (Muse, optional, after a model restart)

```
VARIABLES (author edits): RUN_ID=<id>  OUT_DIR=<runs>/<RUN_ID>  REF_SHEET=<path to 1_southtoons_target.png>

FIRST ACTION: print the variables.
YOU ARE: a flagger, not a judge. Look at OUT_DIR/sheet.png (12 frames) and REF_SHEET.
Answer ONLY these questions, one line each: yes / no / unsure, plus a five-word reason.
 1. Do the characters look like flat 2D stickers with outlines and dot eyes?
 2. Are the worlds soft, painterly and semi-realistic, not flat geometric shapes?
 3. Is the main character the same person in every frame where he appears?
 4. Is there any readable text inside the pictures other than the captions?
 5. Is the main character grey while the world is colourful?
 6. Is any character cut off or outside the central safe area?
Do not give scores. Do not suggest changes. Write OUT_DIR/LOOKCHECK.md and stop.
```
