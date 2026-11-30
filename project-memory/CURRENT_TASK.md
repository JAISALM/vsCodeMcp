# CURRENT TASK

## Thames Barrier short — "The Gate for the River" (D314) — 2026-11-30 evening
**Author approved the story at 20:12 and ordered the full build ("i want nothing but a
proper video, just as the reference we have, i dont want any disappointment").**
Pipeline = their SKILL.md (adopted, D314 in DECISIONS.md) run as our D312 loop
(domain agents per file, meter + frame evidence, author gate).

### State (as of 23:10)
**FINAL VIDEO DELIVERED + METERED — awaiting author gate.**
- **`out\thames_final_2k.mp4`** (1440×2560, 71.616 s @ 30, h264+aac, 50.6 MB) = the author's 2K spec.
  Rendered at 1× (1080×1920, `thames_final_1080.mp4` 29.8 MB, exit 0) then ffmpeg lanczos
  upscale (crf 17) — because literal `--scale=1.3333` → 1920×1.3333=2559.936 = **non-integer,
  Remotion's stitcher rejects it** ("height must be an integer"). The author's "--scale 1.3333"
  = ×4/3 intent; 1×+lanczos achieves exactly 1440×2560. **GOTCHA for future: Remotion `--scale`
  must produce integer dimensions — use 1×+ffmpeg or a scale that divides evenly.**
- **Meter (D311) vs `refC_source.mp4`: verdict FAIL overall=1 conf=0.90** (`out\thames\meter_final.json`,
  sheet `out\thames\meter_final_sheet.png`) — **EXPECTED content mismatch**: refC is the OLD
  doodle-proof reference (dam/farm/generator story, orange-vest worker, white captions, bright
  green). Our Thames = the AUTHOR-COMMISSIONED different story (storm→night arc, blue-uniform
  engineer, NO captions per their spec). Judge's 5 fixes = all content/identity items (story
  scenes, outfit, captions), NOT style items — the style family (doodle wobble lines, flat
  colors, simple round-head character) matches. **Reported to author with the sheet; author
  decides: approve as-is vs look-tweaks (brighter palette / outfit / captions — captions are
  against their own spec).**
**POST-CHAIN BLANK BUG FIXED (D315, ~22:45) — the pipeline blocker is gone.** Root cause:
`@react-three/postprocessing` wrapper builds its composer in a passive useEffect that runs
AFTER `@remotion/three`'s two `advance()` calls (onCreated + mount effect), and advance()
never runs again → the priority-1 render never fires while suppressing R3F's default render
→ silent byte-identical blank (both Thames and Bridge comps). Fix = raw `postprocessing`
EffectComposer driven from a priority-1 `useFrame` in `post.tsx` (lazy build + size check +
autoClear guard; lens pre/main get SEPARATE EffectPasses — "Convolution effects cannot be
merged"). Verified full-comp stills: f60 (storm estuary + ink outlines) ✓ · f1150 (DOF snap —
city blurred, engineer sharp) ✓ · f1850 (night city, lit windows, moon glow) ✓.
**ALL 11 FULL-COMP STILLS RENDERED + REVIEWED ✓** `out\thames_stills\F1_{60,200,450,600,780,1000,1150,1400,1650,1850,2050}.png`. tsc clean.

### REMAINING
**AUTHOR GATE FAILED ON QUALITY (23:1x review — 7 items: narration flat, flicker ×2, mechanical
pace, boat meaningless + character absent 18 s, water reads as pavement + dot line, no weather
life "no creativity", "cheap ripoff"). CAPTIONS NOW ON (D316 — supersedes no-captions rule;
they were off only because an earlier agent populated them wrong; captions = verbatim script
lines + actual edge-tts SentenceBoundary timings, DOM layer, pure fn of f, lower-third).**
**NO RUNS TONIGHT (author order). Tomorrow 06:30 (IF author confirms): time-boxed fix round —
45 m: flicker fix (KICK ×0.5 + kill boundary white-dip = evidence in) · water rework (wider,
wave-streaks, weather-scaled bob, remove dot line) · life layer (tree sway/rain/cloud speed
by weather, lightning flick, gate splash) · engineer in setting beat · boat on its line ·
kitchen model · CAPTIONS layer. STILL GATE 07:15 (author 5-min check) → render 08:00 ONLY if
passed. Fail the gate = stop, no render, report (D316 protocol).**
1. Author confirms the 06:30 start (+ subtitles style: sentence-level, refC-like, lower-third).
2. If he declines: consider v1 a failure (his words) — pipeline + memory stay; movie project
   resumes; next video = first D316-protocol run when it happens.

### History (earlier today)
Stages 1–8 done (script/voice/shot-plan/world/char/post/audio/comp) · world verified
(palette determinism = pure fns of f; gates bottom-hinged; city lowered; tap on cooker;
cameras ×2 rounds; waterUp 2.6) · **D315 post-chain blank bug root-caused + fixed**
(`@react-three/postprocessing` wrapper dead in Remotion still pipeline → raw composer in
priority-1 useFrame) · **ALL 11 full-comp stills reviewed ✓** (hook/setting storm f60/200/450 ·
day actions f600 hammer+building gates / f780 gates rising / f1000 closed gates · DOF snap
f1150 · kitchen tap f1400 · gates row f1650 · night f1850 · callback f2050) · final 2K
render + meter done ~23:0x.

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
