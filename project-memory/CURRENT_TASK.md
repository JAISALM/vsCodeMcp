# CURRENT TASK

## Thames Barrier short — "The Gate for the River" (D314) — 2026-11-30 evening
**Author approved the story at 20:12 and ordered the full build ("i want nothing but a
proper video, just as the reference we have, i dont want any disappointment").**
Pipeline = their SKILL.md (adopted, D314 in DECISIONS.md) run as our D312 loop
(domain agents per file, meter + frame evidence, author gate).

### State (as of 22:50)
**POST-CHAIN BLANK BUG FIXED (D315, ~22:45) — the pipeline blocker is gone.** Root cause:
`@react-three/postprocessing` wrapper builds its composer in a passive useEffect that runs
AFTER `@remotion/three`'s two `advance()` calls (onCreated + mount effect), and advance()
never runs again → the priority-1 render never fires while suppressing R3F's default render
→ silent byte-identical blank (both Thames and Bridge comps). Fix = raw `postprocessing`
EffectComposer driven from a priority-1 `useFrame` in `post.tsx` (lazy build + size check +
autoClear guard; lens pre/main get SEPARATE EffectPasses — "Convolution effects cannot be
merged"). Verified full-comp stills: f60 (storm estuary + ink outlines) ✓ · f1150 (DOF snap —
city blurred, engineer sharp) ✓ · f1850 (night city, lit windows, moon glow) ✓.
**ALL 11 FULL-COMP STILLS RENDERED** `out\thames_stills\F1_{60,200,450,600,780,1000,1150,1400,1650,1850,2050}.png`
(3 probes inspected ✓; 8 more pending review). tsc clean.

### REMAINING (in order)
1. **Review the 8 unseen stills** (200/450/600/780/1000/1400/1650/2050) + run
   `closeness_meter.py` (ref = `session_tmp\proof\refC_source.mp4`, judge :8100).
2. **FINAL 2K render**: `cmd /c "npx remotion render Thames out\thames_final_2k.mp4 --scale=1.3333"`
   (1080×1920 × 1.3333 = 1440×2560, ~9–12 min).
3. **Author gate** — inspect frames BEFORE showing.
4. Memory: D315 recorded in DECISIONS.md. `PostTest.tsx` = the diagnostic comp (keep;
   it's the proven raw-composer pattern + priority probes).

### History (earlier today)
Stages 1–8 done (script/voice/shot-plan/world/char/post/audio/comp) · world verified
(palette determinism fix = pure fns of f; gates bottom-hinged; city lowered; tap on
cooker; cameras retuned ×2 rounds; waterUp 2.6). WorldTest stills all good.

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
