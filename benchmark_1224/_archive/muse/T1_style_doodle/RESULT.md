# RESULT — T1 style-doodle (Muse) · SHUNYAN Ep1, Scene 1 "The Infinite Loop" · DUAL ASPECT

## Deliverables (all in this folder)

- **`SHUNYAN_Ep1_Scene1_16x9.mp4`** — 1920×1080, 30 fps, H.264 + AAC, **79.2 s**,
  **−14.9 LUFS**, true peak −0.8 dBFS, no silences >1 s.
- **`SHUNYAN_Ep1_Scene1_9x16.mp4`** — 1080×1920, 30 fps, H.264 + AAC, **79.2 s**,
  **−14.9 LUFS**, true peak −0.8 dBFS, no silences >1 s.
- Supporting: `script.md` (dual beat table), `timeline.json`, `src/render_dual.py`
  (wide master + vertical cut), `src/dual_assets.py` (native caption placement),
  `src/mux_dual.py` (two-pass loudnorm mux), `src/smoke_dual.py`,
  `video_only_h.mp4` / `video_only_v.mp4` (intermediates), `QA/final_*.png`
  (frames extracted from the final muxed files), reused `audio/` (verbatim
  narration beats + ambient mix — untouched). The previous single-cut
  `episode.mp4` is preserved as-is.

## What I did

1. **Read the recipe first:** `style-doodle/SKILL.md`, `DOODLE_EXPLAINER_PIPELINE.md`
   and `DOODLE_SHORTS_LOOP.md` (≤8 KB chunks), and source Scene 1 (lines 8–22)
   of `001_thiriyuna_vandi.md`. The folder already held a 79.2 s 9:16 build
   using the old single-line assets; this run rebuilt it as the dual-aspect
   hybrid-wide-master version the work order specifies.
2. **Dual-aspect build:** one timeline, one narration mix, two renders.
   The 16:9 master is a new wide composition (`render_dual.py`): full-width
   scrolling skyline (sun, clouds, hills, palms, houses), tea shop with
   rickshaw, coconut tree with birds, office with side cabinets — real set
   dressing outside the centre column, while the bus panel, character, desk,
   signs and all text stay inside **x 420–1500**. The 9:16 cut reuses the
   proven `world.py`/`character.py` vertical scenes at 1080×1920 with captions
   re-placed — not a crop of the 16:9 render. Both cuts use a slow 6% camera
   zoom applied to the scene only, then captions.
3. **Text rule:** zero Malayalam typed anywhere. `dual_assets.py` pastes
   pre-rendered PNGs only: `*_h`/`*_h_dark` in 16:9, `*_v`/`*_v_dark` in
   9:16, white on dark backgrounds, `_dark` on light ones, long lines in
   `_a` → `_b` → `_c` order keyed to word indices from `timings.json`.
   Captions are pasted at **native canvas size** (no resize, no bbox crop),
   centred horizontally, bottom-anchored at H−30 in the bottom-18% safe
   zone. Only single-line assets (`title_shunyan_*`, `sign_chaya_dark`,
   `sign_kerala_dark`) are scaled, to fit their element. Script audit:
   **0 Malayalam characters** in `render_dual.py`, `dual_assets.py`,
   `mux_dual.py`. English-only title text is Arial Bold.
4. **Audio:** reused the existing verbatim Scene 1 narration
   (`ml-IN-MidhunNeural`, slow) + synthesised ambient only (engine hum, wind,
   birds, clink, office hum). **No music / melody / beat / instruments.**
   `mix.wav` is −22.7 LUFS raw, so `mux_dual.py` applies the measured
   two-pass loudnorm (offset 1.31, as before) to land both cuts at −14.9 LUFS.
5. **QA:** ffprobe on both finals (1920×1080 / 1080×1920, 30 fps, 79.2 s),
   ebur128 (−14.9 LUFS, TP −0.8 dBFS), `silencedetect` (no silences >1 s),
   and 10 frames extracted from the final muxed files checked by eye
   (bus intro, tea shop, office, face→evening bus, punchline, Saturday —
   both cuts). Smoke-tested 16 frames before the full render.

## What I hit

- **Native caption heights vs. the 18% band:** multi-line `_h`/`_v` assets
  are up to 1114 px tall (e.g. `intro_3_b_h`) — taller than the bottom-18%
  band (194 px in 16:9, 346 px in 9:16). Native size was kept as the hard
  rule; assets are bottom-anchored so their upper lines rise above the band
  (transparent top margins absorb the negative paste offset; no ink is
  clipped). The character is visible through the transparent caption PNGs.
  A caption that *only* fit the 18% band would have had to be rescaled,
  which the rule forbids.
- **Missing assets:** no pre-rendered cards exist for beat 3 words 10–24 or
  beat 4 words 0–15. Those spans play visual-only (face → bus; dusk
  desaturation). Nothing was typed or invented to fill them.
- **First smoke pass:** the wide bus beats rendered on black (skyline
  background missing behind the bus panel), the tea-shop sign sat behind
  Shunyan, and the office side windows clashed with the cabinets. Fixed
  (skyline behind every bus beat; sign left / character right; cabinets
  only, clock corrected to 9:00) and re-smoked before the full render.
- **Skill gate vs. reality:** the skill's Remotion + `closeness_meter` VLM
  gate needs a reference MP4 and judge service that do not exist in this
  environment, and renders here are CPU PIL (no GPU). QA is therefore
  mechanical (ffprobe + ebur128 + silence scan + frame inspection), as in
  the prior run. Format is the pipeline's measured 30 fps, not the AGENTS
  60 fps release spec — this is a test episode, not a publish file.

## What I'd change next

- Regenerate caption assets at a height that actually fits the bottom-18%
  band (or accept the current bottom-anchored overlay as the house style)
  and add the two missing phrase sets (beat 3 words 10–24, beat 4 words
  0–15) so every spoken line has a card.
- Port `render_dual.py`'s wide world to a Remotion comp so the production
  staged loop (world → character → camera → captions → audio) with a VLM
  closeness gate can run as written; keep this PIL renderer as the fast
  CPU fallback.
- Real per-word Malayalam alignment (edge-tts returns sentence boundaries
  only), and a human author voice instead of TTS.
- Lower the world-vibration frequency or add motion blur so frame-diff QA
  stops flagging the intended "world vibrates, he does not" effect.
