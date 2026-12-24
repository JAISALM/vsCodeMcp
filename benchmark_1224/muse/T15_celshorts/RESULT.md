# RESULT — BENCHMARK-1224-17 · T15 (celshorts)

**Work order:** BENCHMARK-1224-17, item T15 (celshorts)
**Task:** 60-second animated short in the **celshorts** style from "Shunyan" (തിരിയുന്ന വണ്ടി / Thiriyuna Vandi) Ep1 Scene 1.
**Status:** COMPLETE — both cuts delivered, `cel.py audit` clean (**0 FAIL**).

## Deliverables

| File | Resolution | Duration | Notes |
|---|---|---|---|
| [shunyan_16x9.mp4](shunyan_16x9.mp4) | 1920×1080 | 57.3 s | 16:9 cut · white captions · bottom edge 100 px |
| [shunyan_9x16.mp4](shunyan_9x16.mp4) | 1080×1920 | 57.3 s | 9:16 cut · white captions · bottom edge 150 px |

Master renders (pre-caption): `build/final.mp4` (16:9), `build916/final.mp4` (9:16). Both 30 fps, ffprobe-verified.

## Script / intake
- Source: `story-inbox/00_benchmark_ep1_scene1.md` (READY).
- Script embedded in `beats.py` (`SCRIPT`, 90 words, 5 beats: 17/18/28/20/7).
- Shot word ranges: beat1 = 0–16, beat2 = 17–34, beat3 = 35–62, beat4 = 63–82, beat5 = 83–89.

## Style & palette
- **celshorts**: code-drawn old hand-inked cartoon cel style (celkit).
- Palette (`world.py`): `Palette(blue="#4a6fd4", skin="#e8694a", pale="#f6efe0", accents={"gold":"#e3a63a","green":"#3aa860"})` — 5 colours locked (audit PASS).
- **"Grey Shunyan"**: celshorts locks colours, so grey = a muted dark silhouette (blue.shade/ink tones) against the saturated world.
- Light: warm day sun from screen-right (`sun=42°`).

## Cast (`cast.py`) — original, never the example cast
- **Shunyan** (lead, height 1000) — muted dark coat (blue.shade/ink); heads: neutral, blink, grief, shock, joy, anger, neutral+look_r, neutral+look_l.
- **Amma** (tea-shop woman, height 900) — gold; heads: neutral, blink, joy, shock, neutral+look_l.
- **Office man** (height 950) — blue; heads: neutral, blink, anger, shock, joy, neutral+look_l.

## Shot list — [shot-list.md](shot-list.md) + [build/contact-sheet.png](build/contact-sheet.png)

| # | beat | set | framing | time | camera (angle + movement) |
|---|---|---|---|---|---|
| 1 | hook | BUS | WIDE | 0.0–9.6 s | interior 3/4, lateral drift L→R, zoom .92→1.0 |
| 2 | loop | STREET | MEDIUM | 9.6–20.1 s | street-level drift following the bus, zoom .88→.96 |
| 3 | pivot | OFFICE | WIDE | 20.1–37.9 s | interior push-in on the desk, zoom 1.06→1.30 |
| 4 | punch | BUS | CU | 37.9–51.9 s | close on the face, push to the eyes, zoom 1.42→1.72 |
| 5 | saturday | STREET | WIDE | 51.9–57.3 s | street-level drift as he steps off, zoom .94→1.02 |

Framings **WIDE, MEDIUM, WIDE, CU, WIDE** — no adjacent repeats (audit PASS). Pacing: hook opens in motion (no title card, no static frame in first 2 s) → loop → pivot → punch (realisation) → reveal in the last 10% (he steps off). Cuts land on spoken words; one continuous camera path per shot; depth fg/mg/bg in every shot.

## Voice
- edge-tts `ml-IN-MidhunNeural`, rate +5%, pitch −3 Hz (`make_voice.py`).
- 90 words; `audio/voice.wav` 60.0 s 48 kHz mono; word times in `audio/voice.words.json`.
- Malayalam alignment is positional (script and voice.words.json share identical word count + order) — 90 words, 0 mismatches.

## Captions
- **Pre-rendered assets only** (`D:\models\vsCodeMcp\benchmark_1224\assets\ml_text\`); skill's built-in yellow captions OFF.
- **White variant** (no `--dark`): 16:9 uses `*_h.png`, 9:16 uses `*_v.png` — bottom-of-frame is saturated mid/dark across shots; matches the proven T1 sibling (dark:false).
- **Placement numbers:** centred horizontally; bottom edge **100 px (16:9)** / **150 px (9:16)** above frame bottom; native size, never rescaled. 16:9 cards (1536 px wide) sit exactly inside the 80% title-safe box (x 192–1728).
- ONE card at a time, shown only during its spoken span (first word → last word + 0.35 s), never stacked. 25 cards, overlaid via ffmpeg (`overlay_captions.py`).
- QA stills (caption in the zone): `qa_cap_16x9_{1.0,10.0,21.0,36.0,53.0}.png`, `qa_cap_9x16_{1.0,10.0,21.0,36.0,53.0}.png`.

## Dual aspect
- ONE 16:9 master; side space filled with real set dressing.
- Character / key action / ALL text held in the centre 9:16 safe column (world x within ±540 of camera).
- TWO cuts rendered from one composition (`story.py` 1920×1080, `story_9x16.py` 1080×1920).
- 9:16 is a true centre re-render with `_v` captions re-placed — **not** a raw pixel crop.

## Audit result — `cel.py audit story.py`
**8 pass, 7 warn, 0 fail** — gate satisfied.
- PASS: caption chunks 1–3 words · never same framing twice in a row · second character reacts in ≥25% of shots (40%) · no hard cuts (all whip in) · palette locked (5 colours) · shunyan ≥5 heads (6) · motion in ≥95% of frames (99.9%) · captions clear of faces/hands.
- WARN (acceptable — lane block mandates one shot per beat): script density 1.57 w/s · avg shot 11.46 s / longest 17.77 s · missing INSERT/REACTION rhythm · 0.7 SFX/10 s · camera clamped on 1259 frames · longest face hold 4.50 s (shunyan 'shock' in punch).

## Sound
- **No music (D041):** synthesized SFX only (`synth_sfx=True`).

## Notes / limitations
- **57.3 s duration:** last word ends 56.703 s + TAIL 0.6 s = 57.3 s. `voice.wav` is 60.0 s with ~3.3 s trailing silence (TOTAL=60.0 padding); celshorts drives video length by word timing, not padded audio, and the mix trims audio to 57.28 s. Expected, not a bug.
- **venv substitution:** specified `D:\models\vsCodeMcp\rag.venv` missing; used `C:\Program Files\Python310\python.exe` (3.10.6, edge_tts 7.4.2, PIL, numpy, scipy).
- **Caption gaps:** 29 of 90 words carry no caption card (gaps 27.37–35.36 s and 38.02–48.87 s, mid beat3/beat4). Deliberate per `make_voice.py` (`CARD_FROM_END={'beat3_pivot':True,'beat4_punch':True}`) — a limitation of the pre-rendered asset set (lane block: pre-rendered assets only).

## Gate artifacts checklist
- [x] script copy (intake): `beats.py` + `story-inbox/00_benchmark_ep1_scene1.md`
- [x] design-sheet.png: `build/design-sheet.png` · design-sheet.md: [design-sheet.md](design-sheet.md)
- [x] shot-list.md: [shot-list.md](shot-list.md) · contact-sheet.png: `build/contact-sheet.png`
- [x] palette/cast decisions: `design-sheet.md` + this file
- [x] audit result (0 FAIL): 8 pass, 7 warn, 0 fail
- [x] QA stills per cut: `qa_cap_16x9_*.png`, `qa_cap_9x16_*.png`
- [x] placement numbers: bottom edge 100 px (16:9) / 150 px (9:16), centred, white variant