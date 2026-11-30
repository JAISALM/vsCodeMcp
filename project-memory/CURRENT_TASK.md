# CURRENT TASK

## Thames Barrier short — "The Gate for the River" (D314) — 2026-11-30 evening
**Author approved the story at 20:12 and ordered the full build ("i want nothing but a
proper video, just as the reference we have, i dont want any disappointment").**
Pipeline = their SKILL.md (adopted, D314 in DECISIONS.md) run as our D312 loop
(domain agents per file, meter + frame evidence, author gate).

### State (as of 22:05, all in `D:\models\shorts\remotion\src\thames\`, tsc clean)
STAGES DONE: 1–2 script (SCRIPT.md) · 3 voice (voice.wav 70.30 s + sentences.json +
beats.json) · 4 shot plan (story.ts, 10 shots + KICKS + DOF + flash + world state
machine) · 5–7 world/char/post (world.tsx / char.tsx / post.tsx) · 8 audio
(thames_audio.wav, D041 no-music) · comp (Thames.tsx) + Root registration +
WorldTest harness.
**FIX ROUND 1 DONE (21:5x, from the 4 world stills):** palette determinism bug
(module-state lerp never accumulates in Remotion — now pure fns of f: `palAt(f)` /
`winAt(f)` 20-f lerp at shot boundaries) · gates bottom-hinged (flat→vertical, no
floating) · city lowered (≤8.4) + far (z−10.5) · kitchen tap on the cooker top ·
cameras S1/S2/S6/S7/S9/S10 retuned. **VERIFIED stills:** night (f1850) = lit
windows + closed gates = the money shot ✓ · snap (f1150) gate standing from
waterline ✓ · kitchen (f1400) tap on cooker + hiss ✓ · hook (f100) storm palette ✓.
**CAMERA TWEAK ROUND 2 (applied 22:0x, stills re-rendering):** S1 lower + tilt down
(water presence) · S6 pulled up/over the gate (upstream-high contrast) · S7 window
into frame.
**ROUND 3 (22:1x, verified):** upstream water rise 1.35 → **2.6** (above gate top
2.42 — the snap's "higher on one side" contrast is now visible as a water ribbon
over the gates; toon exaggeration = emphasis) · S7 pulled back (z 5.6→5.4) for the
full cooker. **WORLD VERIFIED COMPLETE** (7 stills across all light states +
scenes). stage9_stills.ps1 fixed (`still` subcommand + `cmd /c npx`) → 11 full-comp
stills (world+char+post) running → next: review 11 stills → 2K render.

### REMAINING (in order — ~30 min)
1. **Inspect the 4 world stills** `out\wt\wt_{100,1150,1400,1850}.png`
   (storm hook / snap water-contrast / kitchen tap / night city). Fix any broken
   shot in its owning file (world.tsx = world, char.tsx = char, post.tsx = post,
   story.ts = cam). Re-render that still.
2. **Full-comp stills**: `stage9_stills.ps1` — 11 frames through the full comp
   (`npx remotion still Thames out\thames_stills\t<f>.png --frame=<f>`).
3. **Look check**: my frame review + `D:\models\vsCodeMcp\utilities\closeness_meter.py`
   (ref = `session_tmp\proof\refC_source.mp4`; judge = Qwen brain :8100; D312: fix
   rounds ≤3, one domain owner per file).
4. **FINAL 2K render** (their export rule):
   `cmd /c "npx remotion render Thames out\thames_final_2k.mp4 --scale=1.3333"`
   (1080×1920 comp × 1.3333 = 1440×2560, ~9–12 min).
5. **Author gate** — inspect frames BEFORE showing (the v1/v2/v3 lesson).

### Gotchas (full list in DECISIONS.md D314)
- pwsh EAP=Stop blocks `npx` → `cmd /c "npx ..."`; embedded python =
  `E:\comfyUi_latest\ComfyUI_windows_portable\python_embeded\python.exe`.
- Remotion stills = `still` subcommand (`render --frame` is rejected).
- edge-tts 7.4.2: chunk types lowercase, SentenceBoundary only (no word events).
- world.tsx = unlit materials on purpose (light = material colors).
- char: flat→"neutral", worried→"nervous" (toon.ts Expr enum).
- `public/thames_audio.wav` = copy of `out/thames/thames_audio.wav` (re-copy if stage8 re-runs).
- D041 = no music ever · their rule = NO captions in the video.
- First world agent (7d5f3e89) burned its whole budget on planning, produced nothing
  → controller built world.tsx directly; future agent prompts: API essentials inline,
  small evidence set, "write the file first, then evidence".
