# Doodle Shorts Adoption Plan (D311, 2026-11-30)

Author (11-30): *"check that repo thoroughly and come up with a easy plan, i think we also can pull this off"* +
*"claude uses research whether the current video is already present or not, our mcp can do the same"*.

Source repo: `mromidev/claude-animated-shorts` (5,654★, MIT, 2026-11-01) — the skill from the videos
"Build 3D Cartoon Story Shorts With Three.js & Remotion" (youtube N90MEiRclvU / s97WHlJqRtI).
Their pipeline, verified from source: agent writes/repairs code → three.js world + Canvas2D character cards
(`toon.ts` Pen API) → Remotion renders every frame locally (Chrome headless) → `short_qa.py` frame gate →
VLM verifier (their "Opus max") on side-by-side sheets → 2K mp4. **No AI video generator anywhere.**

## Verdict: YES, we pull this off — we already have ~80% of it

| Their piece | Their tool | Ours (measured) |
|---|---|---|
| Agent that writes/repairs code | Claude | our local Qwen agent (this one) |
| Research stage: measure ref videos → STYLE_BIBLE (numbers, not adjectives) | per-topic analysis agents | **our REA fast path** (`utilities\rea_fast.py`, 6 min/ref → measured shots/camera/palette/captions) — author: "our mcp can do the same" = CONFIRMED, 1:1 |
| Verify stage: side-by-side sheets → verdict | "Opus max" agent (1–3 images, ≤200 words) | **our :8100 Qwen VLM** (multimodal, proven on REA + proof-v1 QA) |
| Frame QA gate | `short_qa.py` (black/white/frozen/pop + loudness + contact sheets) | copy as-is (plain numpy/PIL/ffmpeg — runs on our embedded python) |
| Character engine | `toon.ts` (Pen API, bean heads, 14 expressions, walk modes, effects) | adopt + swap cast (soldier → doodle worker) |
| Camera grammar | story.ts (ease-out bursts, creeping push-ins, flip kicks, DOF table) | adopt values (scale to 720p) |
| Renderer | Remotion + @remotion/three + Chrome headless | **only missing piece** — npm install (Node 25.6.1 ✓, Chrome ✓, 165 GB D: ✓) |
| Audio | synthesized SFX + march SCORE | ours: ambient-only (D041) + diegetic thumps (v2 pattern) + Malayalam TTS (ours) |
| Captions | none (their rule) | ours: Baloo 2 word-timed captions (ref C style — already built in v2) |

**We build to OUR ref (ref C flat-2D doodle), not their 3D-town style** — so we keep their ENGINE + DISCIPLINE,
swap their WORLD (painted town → our doodle scene) + CAST (soldiers → our worker) + AUDIO (score → ambient).

## Stages (each stage = one turn-block; author judges at gates)

### Stage 0 — setup (~30 min)
1. Clone repo → `D:\models\shorts\claude-animated-shorts`.
2. Minimal Remotion project `D:\models\shorts\remotion`: `npm.cmd install remotion @remotion/three three
   @react-three/fiber react react-dom` (npm via `.cmd` — pwsh execution-policy blocks npm.ps1).
3. Copy `templates/bridge` → `src/videos/bridge` (their proven comp as the engine proof).
4. **PITFALL (their own, measured): every Remotion bundle copies ~1.3 GB to TEMP** and never cleans it
   (they filled 60 GB, render died ENOSPC). Pin `TEMP`/`TMP` = `D:\models\shorts\remotion-tmp` (165 GB free ✓).
   JS strings use `/` not `\` (`\r` = carriage return).

### Stage 1 — engine proof (GO/NO-GO gate, ~1 h)
Render their bridge template AS-IS (or a 15 s subset) on this machine:
- Chrome headless WebGL works? bundle builds? measure fps at 720×1280 (their 2K = ~4 fps; 720p ≈ 2.25×
  fewer px → est. 8–9 fps → a 60 s video ≈ 7–8 min render).
- **Deliverable: a playable mp4 produced on our box + measured cost.** Author's gate before style work.
- GPU note (D192 spirit): Remotion ≠ ComfyUI, but run renders when the 5090 is idle (ComfyUI's turn).

### Stage 2 — doodle style swap (the real work, 2–3 turns)
New comp `src/videos/doodle/` copied from `templates/bridge/`:
- **`story.ts`** — our shot plan: Pradhaana Prashnma beat → `SHOTS` (a/b frames, light) + `CAMS`
  (pos/look/fov/roll, ease-out grammar, creeping push-in on holds) + `KICKS` (hammer-impact flips) +
  caption events (ref C phrases, word-timed from words.json).
- **`world`** — replace their painted town (`build.ts`/`world.ts`, genre-specific, NOT ported):
  our v2 doodle scene (forest layers, water, wall, ground) as Canvas2D layers on three.js planes under an
  orthographic camera (pan/zoom = their camera grammar in 2D). Our v2 drawing code ports 1:1 (same shapes).
- **`worker.ts`** (new, in their toon.ts style) — the doodle worker as a `Pen` character: their Pen API is
  directly reusable (poly/ell/line/inkRing/shadedFill/gradFill); their face library (14 expressions) reused
  as-is (grin/laugh/neutral...); add a `hammer` mode (eased 0.55 s cycle, brick-lands-on-strike, head bob)
  = the v2 motion system, now inside their engine with their walk-cycle discipline.
- **Audio** — delete `music.py` (D041 hard rule: NO march score). Keep their SFX-synthesis pattern
  (`sfx.py`/`dsp.py`/`mix.py`) → our ambient bed + diegetic hammer thumps (v2 recipe, −16 dB target).
  Voice = our Malayalam TTS → `words.json` word timings (OPEN ITEM: if our TTS lacks word timestamps,
  align via loudness envelope + VLM pass — their pipeline only needs words.json, any STT source).
- **Captions** — their template has NONE (their user rule); ours MUST (ref C). Caption layer from
  words.json: Baloo 2 800, white + thick black outline, bottom-centre, pop-in (v2 recipe).

### Stage 3 — look-match loop (their methodology, our tools)
Their loop: ① measure ref first (numbers, not adjectives) → ② one owner per file → ③ merge →
④ verify on side-by-side sheets (score/10 per area + numbered fixes) → repeat.
Our mapping:
- ① = **our REA on ref C** (already done: `ref_C_VIDEO.md` + keyframes = our STYLE_BIBLE).
- ② = me, one file per pass (cam/world/char/audio) — same discipline, sequential.
- ③④ = `sbs_sheet.py` (copy) → **our :8100 VLM** = their "Opus max" role (1–3 sheets, ≤200-word verdict)
  → `short_qa.py` (copy) as the mechanical gate on every render (black/white/frozen/pop/loudness).
- **REA-on-own-output diff** (our loop, proven 10 s run) = their "does it look like the ref yet" check.

### Stage 4 — first real beat (~1 turn after stage 3)
One 12–15 s Pradhaana Prashnma beat through the full pipeline: script → TTS → words.json → shot plan →
render → `short_qa.py` → VLM verdict → REA diff vs ref C → **author judges against ref C**.

## Cost (author's electricity sensitivity — measured estimates)
- Stage 0: negligible (npm install, CPU).
- Stage 1: one render ≈ 8–10 min at 720p (GPU-assisted WebGL, run when 5090 idle).
- Stage 2 iterations: stills 3–8 s each after a ~40 s bundle (their measured numbers) — cheap loop;
  full 15 s render ≈ 2 min @ 720p. Bundle rebuild only when code changes.
- TEMP pinned to D: (their ENOSPC pitfall). No film grain (their finding: 4× file size, YouTube mush).
- Remotion writes a silent audio track → mux with ffmpeg (v2 pattern).

## Open items / flags
1. **words.json from our TTS** — need word-level timestamps (open item; envelope+VLM fallback).
2. **Their style ≠ our style** — their final look values (ink px, DOF, albedos) are for the 3D-town look;
   OUR measured values come from ref C's REA. Their CAMERA GRAMMAR + QA DISCIPLINE are style-agnostic = adopted.
3. **Their audio template ships a march score** — deleted in our comp (D041).
4. **Node 25.6.1 + Chrome verified present**; npm via `.cmd` (execution policy). Remotion = project-local install.
5. **No agent-queued ComfyUI** (D192) — Remotion renders are separate (not ComfyUI); still run GPU renders
   when the 5090 is free for ComfyUI's author work.

## Files to copy from the repo (MIT)
`templates/scripts/short_qa.py` · `templates/scripts/sbs_sheet.py` · `templates/bridge/*` (engine proof) ·
`templates/bridge/toon.ts` (Pen API + face library + effects) · `templates/bridge/story.ts` (shot-plan shape) ·
`templates/audio/{sfx,dsp,mix}.py` (SFX synthesis pattern; `music.py` DROPPED) · `references/` (methodology only —
their reference channel is PRIVATE study material: never upload/publish/send, never copy their content).
