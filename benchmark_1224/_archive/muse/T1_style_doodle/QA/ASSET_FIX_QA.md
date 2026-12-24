# Asset-fix QA — episode.mp4 (pre-rendered PNG text only)

Rebuilt 24 Dec 2026 after the typed-Malayalam caption build was superseded
by the HARD RULE: on-screen Malayalam only from `assets/ml_text/*.png`.
Prior build preserved as `episode_PRE_ASSET_FIX.mp4` + `RESULT_PRE_ASSET_FIX.md`;
its QA sheets are archived in `QA/prior_typed_ml/`.

## Specs (ffprobe)

```
codec_name=h264, width=1080, height=1920, avg_frame_rate=30/1
codec_name=aac, sample_rate=96000, channels=1
duration=79.200000, size=20787848
```

## Audio gate

- Loudness: **-14.9 LUFS**, LRA 4.4 LU, true peak **-0.8 dBFS**
  (gate -14 +/- 1 LUFS: PASS). Achieved with `src/loudnorm2.py`
  (measured two-pass: input -22.76 LUFS / TP -5.19 dBFS, offset 1.31);
  single-pass loudnorm gave -15.3 LUFS (undershoot, rejected).
- Silence scan: `silencedetect=noise=-50dB:d=1` -> **no silences**.
- Audio content: narration (edge-tts ml-IN-MidhunNeural, verbatim Scene 1
  lines 12, 15, 18, 20, 22) + synthesised ambient only. **No music /
  melody / beat / instruments.**

## Text-rule audit

- `render.py`, `src/ml_assets.py`, `src/captions.py`, `src/world.py`,
  `src/character.py`: **0 Malayalam characters** (scripted scan).
- All Malayalam on screen is pasted from `assets/ml_text/` PNGs
  (title_shunyan, intro_1/2/3, loop_1/2, pivot_1/2, punch_1/2, saturday,
  sign_chaya_dark, sign_kerala_dark), bbox-cropped and scaled in
  `src/ml_assets.py`. English only is typed (Arial Bold).
- `audio/beats/timings.json` word strings are used for card *timing
  indices* only; they are never drawn.

## Visual spot checks (extracted from final episode.mp4)

- `frames/final_0.7.png` title, `final_4.5.png` intro card,
  `final_17.png` tea shop + sign, `final_31.png` pivot, `final_49.png`
  punch_1, `final_67.5.png` punch_2 (world desaturated), `final_73.png`
  Saturday exit, `final_78.png` end card. Plus pre-render smoke tests
  `QA/test_*.png`. All checked by eye: grey Shunyan vs saturated world,
  cards legible on dark strip, signs legible on white boards.

## Known asset limitation (not fixed, by rule)

Several source assets (intro_2/3, loop_1/2, pivot_1/2, punch_1/2,
saturday) have glyphs running to x=5200, the right edge of the source
PNG, so the final word is clipped in the asset itself. They are placed
as-is; no Malayalam was re-typed to repair them. Regenerating those
assets with right-margin headroom is the fix.
