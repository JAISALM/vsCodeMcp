# SHUNYAN — Ep 1: The Circling Vehicle
## Scene 1: The Infinite Loop — style-doodle DUAL-ASPECT test episode

- **Channel:** pradhaana_prashnam (CH2 Pradhaana) · **Language:** Malayalam
- **Source:** `D:\models\gemma_writing\channels\ch2_pradhaana\drafts\001_thiriyuna_vandi.md`,
  Scene 1 (lines 8–22). Narration is reused **verbatim** (lines 12, 15, 18, 20, 22)
  from the existing `audio/beats/*.mp3` + `audio/beats/timings.json` (edge-tts
  `ml-IN-MidhunNeural`, rate −18%, pitch −3 Hz — slow, measured). No wording changed.
- **Style:** flat 2D hand-drawn doodle — thick black outlines, flat solid colours,
  no gradients, no 3D shading; chibi proportions (big round head, small body),
  dot-and-line faces. Saturated Kerala world vs. grey Shunyan (rigged-SVG-class
  parametric character, breathing only; the world vibrates around him).
- **Dual aspect (hybrid wide master):** ONE composition logic rendered twice.
  - 16:9 master `SHUNYAN_Ep1_Scene1_16x9.mp4` (1920×1080): full-width real
    side dressing (scrolling skyline, palms, houses, tea-shop counter, office
    cabinets, sun/clouds); character, key action and ALL text inside the centre
    9:16 safe column x 420–1500.
  - 9:16 cut `SHUNYAN_Ep1_Scene1_9x16.mp4` (1080×1920): re-composed at vertical
    resolution with the proven `world.py`/`character.py` scenes and `_v`
    captions re-placed — NOT a pixel crop of the 16:9 render.
  - Both: 30 fps, H.264 + AAC, 79.2 s, −14.9 LUFS.
- **On-screen Malayalam (HARD RULE):** NEVER typed. All Malayalam glyphs are
  pre-rendered transparent PNGs from
  `D:\models\vsCodeMcp\benchmark_1224\assets\ml_text\`, pasted as image layers
  by `src/dual_assets.py` (0 Malayalam characters in `render_dual.py`,
  `dual_assets.py`, `mux_dual.py` — script-audited). 16:9 uses `*_h` /
  `*_h_dark`; 9:16 uses `*_v` / `*_v_dark` (white = dark backgrounds,
  `_dark` = light backgrounds). Long lines play in card order `_a` → `_b` →
  `_c`, keyed to word indices in `timings.json`. Caption assets are pasted at
  their **native canvas size** (no resize, no bbox crop), centred horizontally,
  bottom-anchored at H−30 in the bottom-18% safe zone, after the camera zoom.
  Only the single-line assets (`title_shunyan_*`, `sign_chaya_dark`,
  `sign_kerala_dark`) are scaled, to fit their element. English-only text
  (title/end cards) is typed with Arial Bold.
- **Audio:** narration + natural ambient only (engine hum, wind, birds,
  tea-glass clink, office hum). **No music, no instruments, no melody,
  no beat, no soundtrack.** (D041)

## Beat table (timeline.json — identical for both cuts)

| Beat | Visual (16:9 / 9:16) | Caption cards (word indices) |
|---|---|---|
| Title (1.4 s) | Red bus front, `title_shunyan_h` / `_v` + English subtitle | — |
| 1. Bus window | Bus interior panel in safe column, scrolling Kerala landscape; 9:16: full bus interior | `intro_1` 0–1 → `intro_2` 2–6 → `intro_3_a` 7–10 → `intro_3_b` 11–16 (white) |
| 2. Loop montage ×3 | Same tea shop → same coconut tree → same grey office desk (signs `sign_chaya_dark`, `sign_kerala_dark`); sides: skyline, rickshaw, cabinets | `loop_1_a` 0–4 → `loop_1_b` 5 → `loop_2_a` 6–8 → `loop_2_b` 9–12 → `loop_2_c` 13–17 (`_dark`) |
| 3. Sadness → pivot | Sad face close-up, then evening bus | `pivot_1_a` 0–2 → `pivot_1_b` 3–5 → `pivot_2_a` 6–8 → `pivot_2_b` 9 (`_dark`) → `punch_1` 25–27 (white, evening bus) |
| 4. Realisation | Bus at dusk; world progressively desaturates, Shunyan stays grey | `punch_2` 16–19 (white) |
| 5. Saturday | Shunyan stands, steps off the bus; loop circle breaks | `saturday_a` 0–2 → `saturday_b` 3–6 (white) |
| End (2.2 s) | Grey card, `title_shunyan` + English "SHUNYAN - EP 1" | — |

Gaps of 0.7 s (ambient only) between beats. Total 79.18 s (60–90 s brief).

## Asset gaps (no invention)

No pre-rendered assets exist for beat 3 words 10–24 ("സാധാരണ മനുഷ്യർ…")
or beat 4 words 0–15 ("പണമില്ലാത്തതോ…") — those spans play visual-only
(face → bus; dusk desaturation). No Malayalam was typed to fill them.
