# SHUNYAN Ep1, Scene 1 "The Infinite Loop" — T1 Low-Poly World

**Deliverables**

| File | Spec | ffprobe |
|---|---|---|
| `SHUNYAN_Ep1_Scene1_16x9.mp4` | 1920×1080, 30 fps, h264 + AAC, 77.40 s, 24.3 MB | PASS |
| `SHUNYAN_Ep1_Scene1_9x16.mp4` | 1080×1920, 30 fps, h264 + AAC, 77.40 s, 15.5 MB | PASS |

Same scene graph and shot timeline rendered twice (hybrid wide master, re-framed
centre cut — not a pixel crop). 30 fps both cuts, per brief.

## What was done

- **World (three.js, local `build/three.module.js`)**: flat-shaded low-poly
  red bus with spinning wheels and bobbing body, tea shop (awning, counter,
  cups, steam FX, `sign_chaya_dark` board), coconut trees, grey office set
  (desk, glowing monitor, window), scrolling houses/palms, hills, clouds,
  road with dashes, sun/fog/hemisphere lighting. Day → sunset → morning mood
  lerp by shot.
- **Character**: flat 2D grey silhouette drawn on a separate 2D canvas and
  composited over the WebGL frame, anchored by projecting 3D points
  (bus window, tea counter, desk, walk path) every frame. Locked design:
  round head, dot eyes, single-line mouth, bold black outline, grey hoodie.
  Poses: seated / standing / face close-up; expressions neutral / sad /
  realisation. He is the only grey thing in a saturated colour world.
- **Narration**: Scene 1 lines 12/15/18/20/22 of
  `001_thiriyuna_vandi.md`, verbatim, `ml-IN-MidhunNeural` (rate −18%,
  pitch −3 Hz). SentenceBoundary timings distributed proportionally by word
  length (ml-IN voices emit no WordBoundary). Beats: 11.94 / 13.20 / 24.26 /
  17.64 / 6.12 s, 0.2 s lead, 0.7 s gaps, 1.4 s tail = 77.41 s.
- **Captions**: only pre-rendered assets, never typed. One card at a time,
  first word → last word + 0.35 s. 16:9 uses `*_h`, 9:16 uses `*_v`, white
  variants. Card → word-index map verified by reading every asset
  (see `script.md`). Word ranges with no asset stay caption-free.
- **Audio**: narration + procedural ambience only (filtered wind, sparse
  bird chirps, 55 Hz bus hum) — **no music, no melody, no beat**. Loudnorm
  −16 LUFS.

## Shot list (all moving, one continuous path each)

| Shot | Beat | Camera | Action |
|---|---|---|---|
| S1 hook | 1 | Low wide push-in on bus window | Bus rolling, houses/palms scrolling past |
| S2 | 2a | Wide track right | Tea shop, steam, he stands at counter |
| S3 | 2b | High-angle push-in | He walks past the coconut tree |
| S4 | 2c | Over-shoulder slow pan | Grey office desk, monitor glow |
| S5 | 3a | Face close-up push-in | Sad face in the window |
| S6 | 3b | Orbit around bus | Sunset, he turns toward camera |
| S7 | 4 | Slow pull-out | Grey wash creeps over the world, realisation |
| S8 | 5 | Track back | He steps off the bus, walks to camera, bus drives off |

## Caption placement (Thames D316)

Native asset size, horizontally centred, drawn at
`y = H − margin − assetH`: **16:9 margin 100 px** (1920×1080),
**9:16 margin 150 px** (1080×1920). No backing strip. One card at a time.
One exception, forced by the assets themselves: `intro_2_h` is 1114 px tall
in a 1080 frame, so for that one asset the margin shrinks to 0 px — the
asset is still native-sized and unscaled; this only keeps its first line
from being clipped. Tall `_v` cards (up to 1030 px) extend above the
bottom-18% zone; bus/face shots were re-framed (higher look line, longer
push-in) so the character sits above the caption block.

QA stills (extracted from the final MP4s): `QA/qa_motion_16x9.png`,
`QA/qa_caption_16x9.png`, `QA/qa_face_16x9.png`, `QA/qa_motion_9x16.png`,
`QA/qa_caption_9x16.png`, `QA/qa_face_9x16.png`.

## What was hit / what changed

- `file://` blocks ES-module imports (CORS) → served the project over a
  local HTTP server for rendering.
- `three.module.js` needs its sibling `three.core.js` → both vendored.
- `window.__ready` is a Promise; waiting for `=== true` hung → added
  `__readyFlag`.
- First `setMood` call used a null previous-mood snapshot → crash; fixed.
- Beat-local word time used as an absolute shot boundary (`beat3Cut`),
  which swallowed the face close-up → made absolute.
- Sign PNGs carry ~65–75% transparent margin (text in the left quarter):
  textures are UV-cropped to the measured alpha bbox and scaled to their
  boards; captions were never re-wrapped or re-sized.
- Portrait FOV made walk/orbit shots lose the character → camera look now
  follows the walking anchor / window anchor in both aspects.
- Clouds rendered as grey slabs under Lambert lighting → basic-material
  white.
- `amix` filter had a duplicated `[0:a]` input → fixed.

## Verdict

**Yes — the world reads as low-poly 3D with a flat-2D grey character.**
Flat-shaded boxes/cones, saturated day/sunset palettes, depth layering
(foreground palms, midground bus/sets, hills/sky) against a single locked
grey canvas-drawn silhouette whose head, mouth and pose change while the
design never does. Known limit: the unwrapped `intro_2` cards are nearly
frame-height in both aspects and pass over the bus (not the face) — a
property of the supplied asset, not the render.
