---
name: ch2-plate-sprite
description: Compose a CH2 short from approved plates (painted worlds) and sprites (flat 2D characters) using a shot spec, ID-named voice wavs and caption cards. Use only when the work order names this skill. Never invents visuals.
---

# ch2-plate-sprite (v1 draft)

A narrow, mechanical composition skill. It turns **approved files** into a video. It makes no creative choices.

## Inputs (all must exist, or STOP)
- `01_SCENE1_VISUAL_SCREENPLAY.md` (approved) and `02_SCENE1_DESIGN_SPEC.md`
- `scene01/assets/plates/P*.png`, `scene01/assets/sprites/*.png` (transparent)
- `scene01/audio/S01_Lnn.wav` (made by VoiceStudio, **never by you**)
- `ml_text/manifest.json` and the card PNGs
- an SFX synthesizer already on disk (no music, ever)

## Forbidden
- No three.js, no 3D, no procedural worlds, no hand-drawn replacement plates.
- No edge-tts or any other TTS. No music.
- No typed Malayalam in code or filters. Captions come only from cards.
- No running ComfyUI, no starting or stopping models.
- No change to the visual screenplay. Ambiguity goes in `questions.md`.

## Spec file you write: `shots.yaml` (a mechanical translation of the screenplay)

```yaml
spec: { aspect_master: 9x16, fps: 30, w: 1080, h: 1920, safe_col: [0.0, 1.0], tail_s: 0.6 }
lines: { S01_L01: S01_L01.wav, S01_L02: S01_L02.wav }     # durations are read from the wavs
shots:
  - id: SH01
    lines: [S01_L01]
    plate: P1
    sprites: [{ id: shunyan__sit_side, x: 0.50, y: 0.62, scale: 1.0 }]
    camera: { type: push_in, from: 100, to: 108 }
    fx: [{ vibrate: { target: plate, amp_px: 2, hz: 8 } }]
    sfx: [bus_engine, street_murmur]
```

Shot duration = sum of its lines' wav lengths (plus planned pauses). A shot may cover part of a line only if the screenplay gives a split, in which case the split is proportional to the card spans of that line.

## Rendering rules (defaults, do not tune by taste)
- **Canvas:** the plate is scaled to cover the frame. Camera percentages are of the plate (100 = full cover). Easing: ease-in-out.
- **Sprite integration (stops the "sticker" look):** soft contact shadow under the sprite (about 18% black, blur 12 px), and a global tint of 8% from the plate's average colour.
- **Vibrate:** random but **seeded** offset per frame, plate only.
- **Desat / blur / vignette:** linear in time across the shot (or across the stated lines).
- **Grain:** subtle, fixed strength 0.03, seeded.
- **Captions:** from the manifest. One card per spoken span (+0.35 s). Bottom centre. Bottom edge 150 px (9x16) or 100 px (16x9) above the frame bottom. Native size, never scaled, never stacked.
- **16x9 output:** if the master is 9x16, build the 16x9 as the master frame centred over a scaled, blurred (radius 40), darkened (60%) copy. Not a raw crop of the video.
- **Audio:** narration wavs placed back to back with the planned pauses, SFX under it, normalised to about -16 LUFS. Nothing else.

## Commands the build must provide
- `compose.py build shots.yaml --out DIR [--seconds N]`: render (N = smoke length)
- `compose.py verify DIR`: print the QA table below (never print PASS without running it)
- `compose.py sheet DIR`: contact sheet of 12 evenly spaced frames

## Verify (all must PASS)

| Gate | Check |
|---|---|
| G0 | every path in `shots.yaml` exists |
| G1 | every shot has plate, camera and a line range; no unknown IDs |
| G2 | caption coverage = 100% of words in the manifest, no overlap, never two cards at once |
| G3 | video length = audio length + tail, within 0.1 s |
| G4 | resolution and fps correct; every sprite box inside the safe area |
| G5 | integrated loudness within 2 LU of -16, no second music-like track |
| G6 | no black frames, no frozen span over 12 frames outside planned holds |

## Stop rules
- A missing input: STOP and list it.
- Any gate FAIL: STOP and report the named failure. Do not "improve" and re-run more than twice.
- 150 steps or 60 minutes (build) / 60 steps or 30 minutes (assembly): write `STATUS.md` and STOP.
- If you catch yourself substituting a tool, a voice, a font or a design: STOP.

## Report (RESULT.md)
Paste the real output of `verify`, the file list with sizes, `ffprobe` output for each video, and every assumption you made. Do not claim anything the output doesn't show.
