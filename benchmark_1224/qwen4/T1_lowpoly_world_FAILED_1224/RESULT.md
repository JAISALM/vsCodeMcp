# RESULT.md — BENCHMARK-1224-17 / T1 three.js low-poly world

**Work-order:** BENCHMARK-1224-17 · **Item:** T1 (three.js low-poly world) · **Model:** Qwen4 (:8112)
**Story:** Shunyan Ep1 Scene 1 "The Infinite Loop" · **Date:** 2026-12-24

## Deliverables

| File | Resolution | Duration | Size |
|------|-----------|----------|------|
| `shunyan_ep1_scene1_16x9.mp4` | 1920x1080 | 68.0 s | 20.8 MB |
| `shunyan_ep1_scene1_9x16.mp4` | 1080x1920 | 68.0 s | 13.0 MB |

Both rendered from ONE composition (HyperFrames, three.js seek protocol), 30 fps, H.264 + AAC.
Narration: Malayalam male voice (edge-tts `ml-IN-MidhunNeural`, rate -10%), Scene 1 verbatim (source lines 8–22), 5 paragraphs with 0.5 s gaps. NO music — narration only (D041).

## What I did

1. **Read first:** AGENT_REFERENCE Part B → work order → story-inbox (READY) → CH2_CHANNEL_DNA.md → source script `001_thiriyuna_vandi.md` (Scene 1 = lines 8–22, reused verbatim as voiceover).
2. **Pipeline:** HyperFrames (HTML→video) + staged three.js (`05-skills-library\acquired\three-js`, copied `three.module.js` + `three.core.js` into `lib/three-js/`). Seek protocol: every frame drawn from `hf-seek` time, deterministic.
3. **World (three.js, flat-shaded low-poly):** red bus (box body, cylinder wheels, yellow windows), tea shop (box + cone roof + counter), coconut trees (cylinder trunk + cone fronds + coconuts), office desk + chair, Kerala landscape (terrain plane, paddy stripes, 12 background palms, road with markings), saturated palette, warm key + cool fill light, fog for depth.
4. **Character:** flat 2D grey silhouette (#555 fill, #222 outline, 5 px stroke, dot eyes, line mouth) drawn on a 2D canvas overlay — NEVER a 3D model. Three poses (sitting / close-up / standing), same locked design every shot. World saturated, he stays grey.
5. **Captions:** pre-rendered PNG assets only (`assets/ml_text/`), NO typed Malayalam. `_h` set for 16:9, `_v` set for 9:16. Native size, bottom-centre, one card at a time, timed to narration paragraphs.
6. **Dual aspect:** one 16:9 hybrid master (set dressing fills sides, character+text in centre 9:16 column x 420–1500) + a separate 1080x1920 centre-cut composition (NOT a raw pixel crop — `_v` captions re-placed).
7. **Audio:** 5 TTS paragraphs as `<audio>` clips. No music, no melody, no beat.

## Caption placement numbers (Thames D316 port)

- **16:9 (1920x1080):** caption block bottom edge **100 px** above frame bottom (HyperFrames landscape range 80–120), horizontally centred, inside 80% title-safe (x 192–1728). Native size, never scaled.
- **9:16 (1080x1920):** caption block bottom edge **150 px** above frame bottom, horizontally centred. Native size, never scaled.
- One card at a time, shown only during its spoken span; no backing strip; captions never overlap the character (character sits mid-frame, captions in bottom zone).

## Shot list used (9 shots, one continuous camera path each, never static >2 s)

| # | Time | Angle | Movement | Subject | Light |
|---|------|-------|----------|---------|-------|
| 1 | 0–5.5 | Close, bus window | Push-in (moving at t=0) | Grey Shunyan at window | Warm sun right |
| 2 | 5.5–11.4 | Interior wide | Lateral track + sway | Shunyan sitting, still | Sun through window |
| 3 | 11.4–17.5 | High wide | Orbit around bus | Red bus looping | Morning sun left |
| 4 | 17.5–23.9 | Side tracking | Lateral track | Bus passes tea shop + tree | Midday overhead |
| 5 | 23.9–34 | Close-up, low | Push-in + sway | Shunyan's sad face | Dim cool interior |
| 6 | 34–44.4 | Over-shoulder | Push-in + pan | Silhouette, evening sky | Amber evening |
| 7 | 44.9–53 | Wide exterior | Orbit, world pulses | Saturated world vs grey man | High contrast |
| 8 | 53–61.5 | Low angle | Pull-out (reveal) | Punchline, loop repeats | Dramatic |
| 9 | 61.5–68 | Wide, bus door | Push-in | Shunyan at door, decision | Morning gold |

Hook = shot 1 (open in motion, no title card). Reveal (punchline) = shot 8, last ~10%. Cuts on spoken paragraph boundaries.

## QA stills (one per cut, caption in zone + camera in motion)

- 16:9: `qa_16x9_caption.png` (t=3.5 s, caption "നമ്മൾ എല്ലാവരും കാണാതെ" bottom-centre, bus push-in), `qa_16x9_motion.png` (t=14 s, high orbit, different angle)
- 9:16: `qa_9x16_caption.png` (t=3.5 s, `_v` caption bottom-centre 150 px), `qa_9x16_motion.png` (t=14 s)

## What I hit / what I changed

- **404 `three.core.js`:** `three.module.js` imports it; copied both build files into `lib/three-js/`. Fixed.
- **Lint errors (non-blocking):** three.js library internals use `performance.now()` / `requestAnimationFrame`; flagged by `hyperframes check` but the seek protocol makes renders deterministic (each frame drawn from `hf-seek` time, no rAF loop used). Render proceeded (`--strict` off).
- **PCFSoftShadowMap warning:** newer three.js removed it; falls back to PCFShadowMap. Cosmetic only.
- **9:16 not a crop:** built a separate 1080x1920 composition (vertical camera aspect, character re-centred at x=540, `_v` captions at 150 px) rather than cropping the 16:9 render, per the dual-aspect rule.
- **Character/bus alignment:** the 2D sprite is a screen-space overlay, so it does not perfectly track the 3D bus interior; acceptable for the benchmark's "grey silhouette in a colour world" read.

## Did the world read as low-poly 3D with a flat-2D grey character?

**Yes.** QA stills show flat-shaded low-poly geometry (box bus, cone-roof tea shop, cylinder+cone palms, faceted terrain) in saturated colour, with a bold-outlined grey 2D silhouette composited over it — clearly distinct from the 3D world, matching the South Toons / BoXMan DNA (flat 2D cast vs 3D/DOF backgrounds). Depth layering (FG bus/road, MG character, BG palms/sky) and the grey-vs-saturated contrast read correctly in both cuts.

## Files in this folder

- `shunyan_ep1_scene1_16x9.mp4`, `shunyan_ep1_scene1_9x16.mp4` — deliverables
- `index.html` (16:9 root), `index_9x16.html` (9:16 root), `index_16x9.html` (backup)
- `compositions/world.html`, `compositions/captions.html` (16:9)
- `compositions/world_9x16.html`, `compositions/captions_9x16.html` (9:16)
- `lib/three-js/` (three.module.js + three.core.js)
- `assets/captions/` (ml_text `_v`/`_h` PNGs), `assets/audio/` (narration_p1..5.mp3 + .txt + gen_tts.py)
- `SHOTLIST.md`, `qa_*.png`, `renders/` (draft tests)