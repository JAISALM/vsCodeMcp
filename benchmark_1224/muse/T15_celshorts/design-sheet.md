# Design Sheet — Thiriyuna Vandi (തിരിയുന്ന വണ്ടി), Ep1 Scene 1

**Work order:** BENCHMARK-1224-17 · **Item:** T15 (celshorts) · **Style skill:** celshorts
**Source script:** `story-inbox/00_benchmark_ep1_scene1.md` (READY) ← `gemma_writing/.../001_thiriyuna_vandi.md` Scene 1.

## Style
celshorts — old hand-inked cartoon cel style, code-drawn via the `cel.py` + `celkit` kit.
Flat cel shading, ink contours, saturated colour world. No music (D041): synthesized SFX only.

## Palette (LOCKED — `world.py`)
`Palette(blue="#4a6fd4", skin="#e8694a", pale="#f6efe0", accents={"gold":"#e3a63a","green":"#3aa860"})`
- **blue** `#4a6fd4` — primary; office man's shirt, Shunyan's muted coat (via `blue.shade`/`ink`).
- **skin** `#e8694a` — warm skin tone.
- **pale** `#f6efe0` — paper / pale ground.
- **accents:** gold `#e3a63a` (Amma's sari), green `#3aa860` (foliage / landscape).
Auto-derived tones (k.shade, k.light, skin.shade/light, eye, mouth, ink, day.sky) come from the kit.

## "Grey Shunyan" decision
celshorts locks colours, so grey is rendered as a **muted dark silhouette** (blue.shade / ink tones)
against the saturated world — Shunyan reads as drained/grey while the town stays vivid.

## Cast (`cast.py`) — original characters, never the example cast
- **Shunyan** (lead, `height=1000`): muted dark coat. Heads: `neutral, blink, grief, shock, joy, anger`.
- **Amma** (tea-shop woman, `height=900`): gold. Heads: `neutral, blink, joy, shock`.
- **Office man** (`height=950`): blue. Heads: `neutral, blink, anger, shock, joy`.

## Sets (`sets.py`) — day, sun at 42°
- **BUS** — bus shell + scrolling landscape (hook + pivot + reveal beats).
- **STREET** — sky + town + road (loop + saturday beats).
- **OFFICE** — wall + desk (pivot beat).

## Camera / direction
One shot per narration beat (5 beats), each with a moving camera (no static hold >2s),
subject action, prop-FX, and fg/mg/bg depth. Light direction stated per shot.
Framing sequence: WIDE → MEDIUM → WIDE → CU → WIDE (no adjacent repeats).

## Voice
edge-tts `ml-IN-MidhunNeural`, rate +5%, pitch −3Hz. 90 words, 60.0s.
Malayalam on-screen text ONLY from pre-rendered assets in `assets/ml_text/` (MALAYALAM TEXT RULE).