# T1 — cartoon-3d-short — Shunyan (Ep1 Scene 1)

Work order: **BENCHMARK-1224-17, item T1**. Story: `story-inbox\00_benchmark_ep1_scene1.md` (READY).
Script: `D:\models\gemma_writing\channels\ch2_pradhaana\drafts\001_thiriyuna_vandi.md`, Scene 1, lines 8–22, verbatim, 60 s, single narrator.
Style: cartoon-3d-short skill (`D:\models\shorts\claude-animated-shorts\SKILL.md`) + nano-code2video discipline layer.
Deliverables: `shunyan_16x9.mp4` (1920×1080) + `shunyan_9x16.mp4` (1080×1920), both 30 fps, 1800 frames, 60.01 s.

## Shot list (one shot per narration beat, continuous camera path each)

| # | Frames | Light / set | Camera | Action |
|---|---|---|---|---|
| 1 | 0–269 | day, bus cabin (hook) | ease-out push-in inside cabin, sway 0.07 @ 1.3 Hz | Shunyan gazes out the window; passerby sits opposite |
| 2 | 270–329 | day, bus cabin | close push-in | Shunyan, neutral, looking out |
| 3 | 330–509 | day, street / tea shop | track −32→−14, z 14.5 | Bus pulls up; Shunyan steps down, walks to the tea stall; keeper grins; tea steam |
| 4 | 510–629 | day, office | low push-in at desk | Shunyan seated at desk, boss stern behind |
| 5 | 630–809 | golden, bus cabin | pan | Shunyan pained (rent / boss / loneliness) |
| 6 | 810–959 | day, street | track | Shunyan walks the road (captionless span) |
| 7 | 960–1139 | golden, bus cabin | push-in | Realisation: neutral → relief at 35.36 s |
| 8 | 1140–1469 | day, office | pull-out inside the room | Shunyan stands and walks out from the desk |
| 9 | 1470–1709 | day, street | track with the walk | Saturday: Shunyan walks away from the parked bus, smile at 54.56 s |
| 10 | 1710–1799 | day, street | wide reveal | Bus drives off; Shunyan watches; title card f ≥ 1740 |

6-frame crossfades at every boundary. Foreground framing props in shots 1, 3, 4, 7 (pillar / bush / lamp / frond). Depth in every shot: foreground prop, midground character, background hills/scrolling landscape. Light: sun az 6°/el 7° golden, day az/el per `lights.ts`; saturated world vs grey Shunyan (story visual note).

## Captions (pre-rendered Malayalam assets only — no typed Malayalam anywhere)

- 25 cards, `*_h.png` on the 16:9 cut, `*_v.png` on the 9:16 cut (all `dark: false` — plain white text on dark caption zone; verified in QA stills).
- Placement: native size, horizontally centred, bottom edge **100 px (16:9) / 150 px (9:16)** above the frame bottom. Never rescaled, never stacked, shown only during its spoken span (first word → last word + 0.35 s, clamped to next card).
- One caption at a time; no backing strip.
- **Caption gap (accepted, by asset availability):** beat 3 sentences 3–4 and beat 4 sentences 1–3 have no caption cards in `assets\ml_text\` — no caption is shown during those spans (27.4–35.4 s and 38.0–48.9 s). No Malayalam was invented to fill them.
- QA stills: `qa_stills\FINAL_16x9_hook_f3.jpg`, `FINAL_9x16_hook_f3.jpg` (caption in zone), `FINAL_16x9_motion_f390.jpg`, `FINAL_9x16_motion_f390.jpg` (camera in motion).

## Voice + audio

- Voice: edge-tts `ml-IN-MidhunNeural`, pitch −3 Hz, rate +5 %, 0.25 s between beats (the brief names VoiceStudio; edge-tts is the local equivalent used in the prior T1 attempt — stated honestly). SentenceBoundary timings distributed by character length into `words.json` (90 words, speech ends 56.70 s). Every cut and caption times to `words.json`.
- Audio: `voice.wav` + synthesized SFX only (engine hum, clinks, thumps, paper, horn) → `mix.wav`, loudnorm I −16 LUFS / TP −1.5 / LRA 11, 48 kHz, exactly 60.00 s. **No music (D041).**

## Look-check (honest scores, 1–5)

- Colour / day-golden: **4** — saturated world, golden hour reads warm in the cabin after the interior material fix; sky/hills gradient edge is visible but acceptable.
- Lighting: **4** — two-tone day/golden presets as measured; cabin interiors use plain Lambert (twoTone shade flooded enclosed sets purple).
- Ink: **4** — InkPass outlines present on characters and set pieces.
- Textures: **3** — painted HD textures; Kenney GLBs do not exist on this machine, so kit trees/stalls are absent and painted trees carry the side dressing.
- Characters: **3** — humanized from the bridge bean-head (smaller oval heads, dot eyes, slimmer torso, full body); still card/billboard figures by design.
- Depth: **4** — foreground/midground/background in all shots; DOF on.
- Composition: **4** — subjects inside the 420–1500 safe column on the master; 9:16 re-placed (not cropped).

## QA (short_qa.py, both cuts)

- SPECS: 1800 frames, 60.011 s, aac 48 kHz stereo. LOUDNESS I −16.3 LUFS, LRA 3.4, peak −4.5 dBFS.
- FRAMES: no black, no unplanned white, **no frozen spans ≥ 12 f** in either cut. Held frames 1 %.
- POPS: only caption-card changes (frames 3, 243, 454, 478, 556, 715) — expected.
- Frame 0 of each Remotion session captured blank (composer warm-up); fixed post-hoc by duplicating frame 1 (`fix_frame0.py`, frame count verified 1800).

## Files

- `shunyan_16x9.mp4`, `shunyan_9x16.mp4` — final cuts.
- `scene\` — the 13 scene files (story/toon/cast/world/build/post + captions.ts).
- `make_voice.py`, `make_captions_ts.py`, `make_audio.py`, `make_sheets.py`, `patch_toon.py`, `patch_cast.py` — build record.
- `voice.wav`, `words.json`, `captions.json`, `mix.wav`, `shots.json`, `fix_frame0.py`.
- `qa_16x9\`, `qa_9x16\` — short_qa.py reports + contact sheets. `qa_stills\` — look-check and final QA stills.
