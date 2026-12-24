# CH2 Channel DNA — "explain like South Toons + BoXManMalayalam" (measured)

Source: `docs/channel2_references/southtoons/deepdive.md` (15/15 videos) +
`docs/channel2_references/boxman/deepdive.md` (10/10 videos), as of 2026-12-09.
Visual/tool claims marked INFERRED in the deep-dives are labelled here.

## Common DNA (both channels, MEASURED)

1. **One locked character identity.** South Toons: flat 2D cast (bold black
   outlines, round heads, dot eyes, single-line mouths, flat-colour clothes).
   BoXMan: one paper-bag-head mascot (torn zigzag edge, big white eyes,
   band-aid), re-skinned per story. Zero face-identity cost.
2. **Backgrounds are NOT the character style.** South Toons: semi-realistic /
   DOF backdrops (library bookshelves blurred, night railway + moon + palms)
   — looks AI-generated or 3D-rendered, distinct from the flat 2D cast.
   BoXMan: painterly / sepia scenes (old house, cobblestone night street).
3. **Low-poly 3D props for explainer beats** (South Toons, MEASURED from
   thumbs: coconut, hourglass + table). Props carry the "explanation".
4. **Single consistent male Malayalam narrator**, third-person narration,
   dialogue quoted inside narration with attribution ("...paranju" / he said).
   Voice origin INFERRED: high-quality TTS or pro VA (no public evidence).
5. **Hook-first:** title = the story's first line + ".."; first 2 s hook;
   reveal at the end. Likes follow story, views follow hook (BoXMan, MEASURED).
6. **Format:** 9:16 shorts (60-90 s, ~70-110 words/60 s) + 16:9 longs.
   BoXMan shorts = 9:16 centre frame + blurred 16:9 side-fill.
7. **On-screen text:** 2-8 word Malayalam hooks, white / yellow / red with
   THICK outline; red brush-stroke accent; English never in the frame.

## Our constraints (do not import theirs)

- D041: NO music (both channels use BGM — we keep natural ambient only).
- Malayalam on screen = pre-rendered Chromium assets ONLY (never typed).
- Dual aspect: 9:16 + 16:9 from one hybrid wide master (D559).
- Captions: one card per spoken span, bottom-centre, Thames D316 (9:16
  150 px) / HyperFrames landscape (16:9 100 px, 80% title-safe box).

## Community-skill mapping (all staged + registered in 05-skills-library)

| DNA element | Community skill | Honest gap |
|---|---|---|
| Story pipeline, locked flat-colour cast, word captions, gated stages | **celshorts** (MIT) — hand-inked cel, code-drawn, 10-120 s, vertical default | Rule 1: NO AI-generated images — backgrounds are code-drawn, not generated DOF backdrops. Fixed style forever. |
| Motion vocabulary / shot beats (Remotion) | **video-shotcraft** (Apache-2.0) — 124 shot cards | Product-promo skill (Ink Press, page captures, BGM/SFX). Shot cards are reusable motion vocabulary; character/background system still ours to build. |
| Low-poly 3D explainer props | **three.js** (MIT) / **mcp-for-blender** (GPL-3.0) | Props only; no character system, no story pipeline. |
| Cutout cast on generated backgrounds | **lottie-web + rembg** (MIT) | No locked character system; collage look, not flat-2D inked. |
| Proven explainer styles | **hyperframes style-sampling** (Apache-2.0 framework) | 5 style templates are HeyGen **Pro-gated** — BLOCK 2 stopped at sign-in. Not usable. |

## Status

Author direction 2026-12-24 09:3x: drop the homegrown style-doodle lane
(built from refs B/C, D306) — "poorly built". CH2 lane candidate = a proven
community skill matching this DNA. BLOCK 1 replacement pending author pick.
