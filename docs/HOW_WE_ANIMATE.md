# HOW OUR VIDEOS ARE MADE — plain-language version (D254, so it can be explained to people who don't use AI)

**The one-line version:** we do NOT use a video editor at all — no After Effects,
no Blender, no HTML, no timeline. A small **Python program draws every frame of
the video with code**, and a standard tool (**ffmpeg**) stitches the frames into
an MP4. AI is used for only two optional things: cinematic "hero shots" (ComfyUI)
and the spoken narration (OmniVoice Studio). Everything else is plain,
deterministic code.

## What is actually running (four standard tools, no exotic software)

1. **Python + PIL (Pillow) = the "hands".** For every 1/60th of a second, code
   computes where each element is — position, size, opacity — and draws the frame
   as a picture (cards, text, lines, circles, stars, gradients). 40 s of video =
   2400 pictures, drawn one by one.
2. **Formulas instead of keyframes = the "animation".** In After Effects a person
   drags a dot along a timeline (keyframes). Here the motion is *written as
   math* — e.g. "this line slides up 40 px and fades in over 0.6 s with a
   slow-out curve" (easing functions: ease-out, smoothstep). The computer then
   draws all 2400 frames from those formulas. Think of it as a **flipbook where
   a program draws every page** — same principle as stop-motion, but the hands
   are code. That is what "procedural animation" means.
3. **NumPy = the sounds.** The whooshes, door creaks and footsteps are
   *synthesized* — mathematically generated tones (low-frequency sines, filtered
   noise), not recorded samples. No audio files are ever imported (and no music,
   ever — natural sounds only).
4. **FFmpeg = the projector.** It stitches the 2400 pictures into an H.264 MP4,
   mixes the synthesized audio in, and makes the 2×20 s distribution cuts.
   FFmpeg is the industry-standard open video tool (used by YouTube itself).

## Where AI actually sits (two optional layers — everything else is code)

| Layer | What | Who runs it |
|---|---|---|
| **Procedural core (always)** | PIL frame-drawing + formulas + numpy sounds + ffmpeg | the build script, one command, seconds–minutes, no GPU |
| **Narration (per video)** | spoken voice per beat | OmniVoice Studio (the author's own app) — human-approved text |
| **Hero shots (rare, optional)** | 1–2 cinematic moments per video: an AI image (Krea2) turned into AI video (MiniMax H3) | ComfyUI — **the author queues it** (shared GPU) |

The AI layer is *spice on top of a code-determined video*: if a hero shot is
skipped, the video is still complete (text cards + procedural motion carry it).

## Why built this way (the engineering reasons)

- **Daily content needs a one-command pipeline.** A day's video is a JSON table
  of beats (times + text); the machine draws everything from that table. No
  hand-keyframing, no editor licenses, no manual timeline work.
- **Reproducible:** same input table → identical video, every time. A day's
  deliverable (40 s + 2×20 s) is produced and ffprobe-verified by ONE command.
- **Cheap & parallel:** the procedural core uses the CPU only (no GPU), so it
  never fights the shared GPU (ComfyUI / local LLM) — which is exactly why the
  AI layer is rare and manually queued.
- **The football channel is data-driven**: the tactics board (pitch, player
  dots, arrows, shot/XG markers) is DRAWN BY CODE from scraped match data
  (understat/fbref JSON) — the same "program draws the frame" principle, with
  numbers from the real match.

## What each channel uses

| Channel | Procedural (code) | Narration | AI hero shots |
|---|---|---|---|
| 1 — Islamic daily | Template B text cards + line-art; **6:42 film lane = HyperFrames v2 dawn-light film (rules below)** | OmniVoice (EN+ML) | none planned |
| 2 — pradhana | punchline cards + visual metaphor; **Thames/doodle pipeline candidate (below)** | OmniVoice (ML) | optional, rare |
| 3 — football | **data-drawn tactics board** + stat callouts | author's voice / OmniVoice | optional player-story moment |
| 4 — Jaisal Cut | (artist lane) | — | Krea2/ComfyUI is the main tool here |
| Film (episode 1) | — | — | Krea2 refs → MiniMax H3 R2V is the main tool (bespoke cinematic film) |

## Channel 1 — learnhadithAndQuranDaily: film rules (author, 2026-12-08, after the 6:42 bakeoff)

These are the standing rules for the next hadith video in this lane. They came out of
the author judging four 6:42 versions on 2026-12-08.

1. **One lane only.** The 3D (three.js) and the procedural-tree "rich" versions are
   OUT OF SCOPE — author: "2nd and 3rd video are out of scope and we dont want it".
   Build on the single HyperFrames film lane and iterate inside it.
2. **No leaf illustration, no tree-as-hero.** Author: "lets not create leaf, we need
   to have a better visual medium". The visual medium is the DAWN LIGHT LANGUAGE:
   dawn gradient sky, three slow light-shafts (screen-blend, blur), drifting motes,
   warm horizon glow, one seated silhouette on a stone. Light and type carry the
   story; illustrated botanicals do not. *(Refined by rule 8: a growing OUTLINE
   tree with a per-lane canopy signal is now part of the scene — what rule 2
   forbids is leaf-fills, photoreal botanicals and tree-as-hero framing.)*
3. **Text FLOWS — never a wall of text in one frame.** Author: "the text should be
   flowing, do not keep the entire text at single second, the readers should read
   it". Every caption line is split into word spans at load and revealed one word
   at a time at reading pace (~0.30-0.34 s per word, ~3 words/s). A long line stays
   on screen only as long as it takes to read it. The verse (beat 3) is staged as
   TWO half-verse frames, each flowing word by word, then the cite.
4. **Sound: a soothing ambient bed, never music.** Author: "lets have an ambient
   islamic sound or some soothing sound". Standing method (same as the procedural
   channel): SYNTHESIZED bed — filtered-noise wind (1/f + lowpass roll-off, slow
   LFO swells) plus a faint high air-shimmer; 40 s, faded in/out, muxed after the
   silent render with ffmpeg (`-c:v copy -c:a aac`). D041 still governs: NO music,
   NO instruments, NO melody, NO Quran recitation — ambient/natural only. If the
   author wants a recorded source (courtyard wind, etc.) the pipeline swaps the wav;
   the mix step does not change.
5. **Locked constants:** 1080×1920 @ 30 fps, ~40 s, silent render + ambient mux,
   B_indigo dawn palette, Cormorant Garamond (verse/lines) + Cinzel (kicker/cite),
   watermark bottom edge, script words LOCKED (locked wording, staged pacing),
   one HyperFrames ledger row per episode (`q_<episode>`), ffprobe gate on every
   delivery (codec/size/fps/duration/frames).
6. **Stills gate before every full render (D316).** Snapshot at 5/15/25/35 s, the
   author looks, then render. No full render before his eyes.
7. **Thames/doodle pipeline = the next medium to try (author 12-08: "why are you
   not creating the thames kind of animation which we decided for pradhaaana
   prashnam? we will try that approach too").** That lane is the Remotion pipeline
   at `D:\models\shorts\remotion` (D306/D311: flat 2D hand-drawn doodle explainer,
   thick ink outlines, screen-space word captions one word at a time, numpy-synthesized
   SFX). For hadith videos it is the candidate medium when a video needs a narrated
   explainer shape rather than the dawn-light film; prototype lives in
   `session_tmp\hf_6_42_doodle\`.
8. **A tree must read as a tree — canopy signal per lane (author 12-08: "again u
   missed this little details regarding leaves … i need some leaves or something
   that has saying that its a tree").** The outline-only skeleton (stroke-draw
   growth, trunk → limbs → twigs) is the GROWTH animation, but it must end in a
   canopy signal in the lane's own language: dawn lane = glowing ORB CLUSTERS
   blooming at the drawn branch tips (soft gold radial spheres + halo + bright
   dots; the glow and the drops falling from the sky fit the mood, so KEEP them —
   author: "the glow and drops from the sky on v2 fits perfectly since thats the
   mood it has"); ink lane = a HAND-DRAWN WAVY CANOPY OUTLINE drawn on last
   (author's own sketch: one closed wobbly blob + two inner scribbles, no fill).
   Not a leaf field, not a photoreal tree — enough signal to say "tree".
9. **Motion must be alive, not sliding (author 12-08).** The walking figure gets a
   real walk cycle: legs pivot at the hip, arms counter-swing at the shoulder,
   step-synced body bob (0.55 s half-cycle). Small animals get the same treatment
   (chicken legs scissor at 0.18 s + body bob). Background life moves: birds
   drift, clouds drift.
10. **Ink/doodle lane: no decorative glyph marks (author 12-08: "dont keep the
    + symbol").** Authenticity comes from living things, not symbols: drifting
    birds, drifting clouds, and a chicken walking/running across the ground to
    "make it more natural and feel authentic". The dawn lane keeps its glow orbs
    and falling drops unchanged.

**Bottom line for the non-AI explainer:** "It's mostly a program that draws
2400 pictures with math and ffmpeg joins them — like stop-motion where a
computer draws each page. AI only paints one or two fancy background shots and
speaks the narration."
