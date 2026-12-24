# RESULT — T1 style-doodle (Muse) · SHUNYAN Ep1, Scene 1 "The Infinite Loop"

## Deliverable

- **`episode.mp4`** — 1080×1920, 30 fps, H.264 + AAC, **79.2 s**, 2,375 frames, −14.9 LUFS.
  Inside the 60–90 s brief. All Scene 1 narration (source lines 12, 15, 18, 20, 22) reused verbatim.
- Supporting files: `script.md` (beat table), `timeline.json`, `src/` (renderer + audio scripts),
  `audio/beats/*.mp3` + `timings.json`, `audio/ambient.wav`, `audio/mix.wav`,
  `video_only.mp4` / `episode_raw.mp4` (intermediates), `frames/final_*.png`, `QA/` (short_qa report + contact sheets).

## What I did

1. **Read the recipe first**: `style-doodle/SKILL.md`, `DOODLE_SHORTS_LOOP.md`, and
   `DOODLE_EXPLAINER_PIPELINE.md` in ≤8 KB chunks; source Scene 1 from `001_thiriyuna_vandi.md`.
2. **Narration**: edge-tts `ml-IN-MidhunNeural`, rate −18% / pitch −3 Hz (slow, measured).
   Per-beat MP3s (11.95 / 13.20 / 22.42 / 17.64 / 6.12 s). `ml-IN` voices return only
   `SentenceBoundary` events, so word timings were derived sentence-anchored, split by
   word length (`src/make_narration.py`).
3. **Visuals**: no Remotion / browser / Krea2 / H3 was available, and the production
   pipeline queues those author-side (D192) with no reference MP4 for the
   `closeness_meter` gate. So I built the staged equivalent in Python/PIL:
   `world.py` (flat 2D Kerala world: red bus interior with scrolling palm/hills/houses,
   tea shop, coconut tree, grey office desk, face close-up, bus-door exit) →
   `character.py` (parametric rigged-SVG-class Shunyan: jointed arms/legs, poses
   sit/stand/walk, expressions; always grey, breathing only, never jittered) →
   slow camera zoom in `render.py` → screen-space one-word captions (Nirmala, white +
   black outline). The world vibrates (40–47 Hz jitter on props only); Beat 4 progressively
   desaturates the world toward grey for the punchline.
4. **Audio**: narration + synthesised ambient only — engine hum, filtered wind, bird
   chirps, one tea-glass clink, office hum/keyboard clicks (`src/make_ambient.py`).
   **No music / melody / beat / instruments anywhere.** Two-pass loudnorm → −14.9 LUFS
   (gate −14 ±1), peak −0.8 dBFS, no silences.
5. **QA**: `short_qa.py` every frame — specs PASS, loudness PASS, no black/white frames,
   no silences. Frozen spans are exactly the five planned 0.7 s ambient gaps.

## What I hit

- **Skill gate vs. reality**: the skill requires Remotion + author-queued H3/Krea2 +
  a VLM `closeness_meter` judge against a reference MP4. None existed in this
  environment (no browser, no Remotion, no ref video, no `:8100` judge). I did not
  fake a gate: QA here is mechanical (`short_qa.py` + ffprobe + ebur128) and the
  deviation is recorded here. Format is 1080×1920 **@30** (pipeline's measured ref
  format), not the skill gate's 60 fps.
- **edge-tts word boundaries**: `WordBoundary` events never arrive for `ml-IN` voices —
  first run produced 0 word timings. Fixed with sentence-anchored proportional split.
- **Loudnorm undershoot**: input was −22.76 LUFS with a hot true peak (−5.19 dBFS);
  single-pass loudnorm stopped at −15.3 LUFS. Needed a proper two-pass run
  (`measured_*` + `offset=1.31`, dynamic) to land at −14.9.
- **Renderer bugs caught by looking at frames, not code**: bus-window landscape drawn
  in frame coords instead of window coords; arm angle convention pointed forearms
  upward; loop-arrow head was a giant kite; character stood *on* the office desk
  instead of behind it; end-card title overflowed the frame. All fixed and re-rendered
  (two full renders, ~70 s each).
- **short_qa "POPS"**: ~40 frame-diff spikes in Beats 2–3. These are the intended
  40–47 Hz world-vibration aliasing at 30 fps plus scrolling palms wrapping — visually
  the "world vibrates" effect, not encoding glitches. Flagging honestly rather than
  smoothing it away.

## What I'd change next

- Real per-word alignment (a Malayalam forced aligner, or a voice that emits
  `WordBoundary`) instead of length-proportional caption timing.
- Port `world.py`/`character.py` concepts to a Remotion comp (stage 0) so the
  production loop (staged gates, `closeness_meter` vs. author reference frames) can
  run as written; keep this PIL renderer as the fast CPU fallback.
- Lower the world-vibration frequency (~12–16 Hz) or add motion blur so `short_qa`
  stops flagging it, while keeping the still-grey-Shunyan contrast.
- A Malayalam-capable bold face (Nirmala bold is TTC index 1 here; check shaping
  ligatures on long words) and a proper author voice instead of TTS.
- 60 fps render once the comp is in Remotion (this PIL pipeline renders 30 fps in
  ~70 s; 60 fps would double that for no test-episode benefit).
