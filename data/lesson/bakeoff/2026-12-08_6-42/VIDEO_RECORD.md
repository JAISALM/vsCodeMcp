# Channel ① — Episode 1 video record (READY)

**Episode:** The Promise — Al-An'am 6:42 · locked 4-beat script (`script.md`, same folder)
**Channel:** LearnHadith & Quran Daily — @learnhadithAndQuranDaily
**Status:** author-approved **2026-12-08 12:07 IST** ("masha allah … the chanel 1, first video is ready"). Upload = author's call.
**Ledger row:** `q_6_42` (`data\lesson\ledger.jsonl`) — status `delivered`.

## Deliverables (this folder)

| File | Lane | Size |
|---|---|---|
| `d_visual_6_42.mp4` | dawn film (v2Fix) | ~13 MB |
| `d_doodle_6_42.mp4` | doodle ink lane | ~5 MB |

Keyframes: `kf4_b_5/15/25/35.png` + `hero_kf4_26s.png` (from the final film). Review sheets: `review\`.

## Specs (both lanes, ffprobe-gated per D240)

1080×1920 vertical · 30 fps · 1200 frames · 40.000000 s · h264 + AAC 128k mono · silent render + audio muxed post (`ffmpeg -c:v copy -c:a aac`).

## Lane 1 — dawn film (v2Fix)

Source: `session_tmp\hf_6_42_v2film` (HyperFrames CLI pinned 0.10.21).
Palette B_indigo dawn · fonts Cormorant Garamond (verse/lines) + Cinzel (kicker/cite) · watermark bottom edge.
Elements: light shafts · falling drops · tree = 12 stroke-draw grow paths (depth 1/2/3 at 1.2/3.2/5.4 s) · 7 glow-orb clusters blooming at branch tips from 5.0 s (`back.out(1.6)`) · walk-cycle walker from 1.0 s (legs ±24°, arms ±18° counter-swing, `svgOrigin` pivots — rule 11) · sits on the stone ~9.5 s and stays · birds drift 36 s · grass tufts + pebbles.
Captions: word-flow (`flow`/`sink`, 0.30–0.34 s/word) — b1a 0.8 · b2a 10.4 · b2b 12.4 · b3a 20.3 (verse, half-frames) · b3b 24.7 · b3c 26.4 · b4a 30.4 · b4b 32.0 · b4c 33.2.

## Lane 2 — doodle ink lane

Source: `session_tmp\hf_6_42_doodle`.
Paper `#f2e9d8`, ink `#17132e` · two hills + ground line · two drifting clouds + three birds.
Elements: tree = 10 ink grow paths (1.5–5.5 s) + scalloped cloud canopy swallowing the branch tips (rule 12) drawing on at 6.6 s · walker = same walk-cycle rig (hips `0 1676`, shoulders `0 1600`), sits ~9.5 s · **resident chicken** at the tree's right (x 900–1040) for all 40 s: leg scissor ±28°, body bob, 11 head-pecks every 3.4 s, patrol + facing flips at 10.3/20.8/31.3 s (rule 13) · sun rises behind the hill ~24 s.

## Audio — final v5 (author-approved 12-08)

ONE element: a varied, irregular **morning-birdsong field** — `session_tmp\synth_natural4.py` (seed 642): 8 chirp archetypes (slide-up/down, double-tick, trill, whistle, two-note, rattle, low distant call), exponential gaps 1.0–6.0 s (no period = no beat), near + delayed-far layers, random octaves, occasional call-response pairs. 40 s, faded in/out, muxed post-render.
**Rejected history (author's ear, four rounds):** wind bed = "noise" · high-shimmer bed = "noise" · voice-like hum = "motor sound" · walk-synced footsteps = "a beat for hip hop" · fixed chirp events = "too repetitive". **Standing lessons:** no continuous synthesized beds; no periodic/rhythmic foley; birdsong varied + irregular or not at all.
**Author-optional, NOT taken:** real dawn-chorus field recordings exist on Wikimedia Commons (all CC BY-SA = attribution + share-alike) as a swap-in bed — his call.

## Tooling

HyperFrames 0.10.21 (npx-pinned, check/snapshot/render gates) · D316 stills gate before every render · ffmpeg 2025-08-25 build (`D:\ffmpeg\ffmpeg-2025-08-25-git-1b62f9d3ae-full_build\bin`) · ffprobe gate D240 · D041 no-music audio rule · D367 author-decides loop.

## History in one line

3-style bake-off rejected as text-only (D397) → visual-language rebuild (stickman + tree + real motion) → v2 film lane + doodle lane → frame fixes (arm pivots · canopy · resident chicken) → five audio rounds → READY.