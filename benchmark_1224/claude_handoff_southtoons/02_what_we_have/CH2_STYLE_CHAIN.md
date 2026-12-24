# CH2 STYLE CHAIN — what we are trying to achieve, and where each tool fits
(2026-12-24, D569 — author: "we have all the tools to achieve things, we have the
hardware, but we are not sure on how to do things properly — that's the missing piece")

## The target (measured, not guessed)
Evidence: `benchmark_1224\style_pick\southtoons_styles.png` + `boxman_styles.png`
(26 channel thumbnails) and `D:\models\shorts\claude-animated-shorts\references\`
(1,200 reference frames + 7 measured reports).

- **South Toons look:** flat-2D characters (bold ink outline, simple face, locked
  cast) composited as cards in a soft, semi-realistic **painted 3D world** —
  depth, depth-of-field, warm light, saturated colour. Characters are stickers
  *on* the world, not part of it.
- **BoXMan look:** same character grammar in **dark painterly** worlds
  (paper-bag mascot, horror light).
- **Neither is low-poly.** The 12-24 T1 "three.js low-poly world" brief failed
  on all 3 models because it pointed at the wrong look, not because the models
  were weak.

## The layers — one skill owns L1-L3, CH2 owns L4-L7
| Layer | What it is | Tool / file (authority) |
|---|---|---|
| L1 Character | bean-head 2D cards, plum ink #241726, 3.5 head-heights, camera-facing billboards, blinks/walk cycles | `cartoon-3d-short`: `toon.ts`, `cast.ts`, `cardshade.ts` |
| L2 World | painted 3D town/world, Canvas2D textures, sky shader, fog = horizon colour, two-tone shading, sun frozen per shot | `cartoon-3d-short`: `world.ts`, `paint.ts`, `build.ts`, `lights.ts`, `shade.ts` |
| L3 Camera/post | gliding cameras, DOF (cInf 10-16 px), ink pass, bloom, grade, MSAA 4 | `cartoon-3d-short`: `story.ts`, `ink.ts`, `lensblur.ts`, `grade.ts`, `Bridge.tsx` |
| L4 Voice | one steady narrator + word timings | VoiceStudio (single ML narrator) -> `words.json` |
| L5 Captions | pre-rendered Malayalam assets, Thames placement (bottom edge 150/100 px, native size) | `benchmark_1224\assets\ml_text\` + D316 port |
| L6 Sound | synthesized SFX only, NO music (D041) | skill audio templates, march score OFF |
| L7 Dual aspect | ONE 16:9 hybrid master (center 9:16 safe column x 420-1500) -> 16:9 + 9:16 center cut | CH2 adaptation (skill renders vertical only) |

## The chain (one block, one skill)
```
script (already written, verbatim)
  -> VoiceStudio voice + hand-fixed words.json
  -> copy templates/bridge/ (13 files) to src/videos/<name>/ + register in Root.tsx
  -> shot plan in story.ts (SHOTS / CAMS / DOF / FOREGROUND)
  -> world + cast adaptation (own cast/sets, skill rules 1-2)
  -> stills (bridge-stills.mjs, 0.5 scale)
  -> LOOK-CHECK LOOP: sbs_sheet.py vs references/frames/, score 7 areas, fix, re-render
  -> render both cuts + short_qa.py -> RESULT.md
```

## Where the other skills fit (audit, 12-24)
- **celshorts** — real skill, *different* look: hand-inked 2D cels, Python kit,
  3 user gates. Backup character engine, not the target.
- **zack-style-explainer-skill** (`explainer3d-reel`) — paid API pipeline
  (gpt-image-2 stills + Seedance clips + ElevenLabs, ~$2.61/min). Zack D Films
  cutaway reel: different style + paid. Parked.
- **hyperframes / media-use** — compositing fallback (2D layer over a background
  image). Second line for the SOUTH look.
- **manim, motion-canvas, three-js, lottie-web, rembg, qwen-svg,
  mcp-for-blender, shader-skills, vork, finn-vox-maps, effectcraft, hallmark,
  impeccable, taste-skill, mengto-skills** — libraries or unrelated grammars
  (math, motion graphics, vector, web design). They are not South Toons skills;
  their blocks measure other things. (8 of the 20 acquired dirs have no SKILL.md
  at all — they are libraries, not skills.)

## CH2 deltas from the skill's defaults (everything else stays as the skill says)
Malayalam (not English) · VoiceStudio (not ElevenLabs) · captions ON (assets) ·
no music (D041) · dual aspect (not vertical-only) · original cast/sets.

## What was wrong before (D569)
BLOCK 1 was a from-scratch "three.js low-poly world" brief: it never loaded
`D:\models\shorts\claude-animated-shorts\SKILL.md` and never copied
`templates/bridge/`. The skill was already local, proven (Bridge short, 67 s),
and wired (`D:\models\shorts\remotion\src\bridge\` hash-identical to
`templates/bridge\`, Remotion 4.0.547 + @remotion/three, Root.tsx registered,
look-check scripts present). BLOCK 1 is now rebuilt as a proper skill call.
