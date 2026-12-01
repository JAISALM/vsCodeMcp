# STYLE PIPELINES — voice-over channel (2026-12-01, D319)

Author directive: *"these items can be used with various styles right? so for a
voice-over channel we can switch the pattern and it will be interesting to see
how people react"* + *"see how these kind of items can be integrated and keep
as pipeline for our usecase."*

**Core idea: the narration is the constant. The visual PATTERN is a variable.**
Same script → different visual style per episode → audience A/B. This repo
holds BOTH lanes, fully integrated (cloned, not just analyzed):

## The two lanes

| Lane | Where | Proven? | Style switching |
|---|---|---|---|
| **Remotion (SVG/React)** | `D:\models\shorts\remotion` | YES — football 2D + 3D comps, 2K pipeline | via the skills below + per-comp art direction |
| **HyperFrames (HTML/GSAP)** | `D:\models\vsCodeMcp\session_tmp\hyperframes_test\hf-demo` | YES — 10 s 1080p render in 13.7 s | built-in: `style-sampling` skill (5 proven styles) + ~450-block registry |

## Integrated assets (this is the "keep as pipeline" part)

1. **`tools/remotion-skills/`** — official `remotion-dev/skills`, 14 skill
   areas: best-practices, captions, create, docs, elements, interactivity,
   license, maps, markup, multimedia, render, saas, studio, upgrade.
   Read the relevant SKILL.md when building any Remotion comp.
   Alternative install into an agent: `npx skills add remotion-dev/remotion`.
2. **`tools/remotion-motion-graphics-skill/`** — community
   `Liamrjohnston/remotion-motion-graphics-skill`, 4 skills:
   **`cinematic-camera`** (continuous-scene camera system: one shared
   world 2–2.5× viewport, one keyframe timeline for focal point + zoom,
   beat choreography open-tight → hold → reveal → travel → settle,
   camera moves 14–24 frames, first-pass rejection gate),
   **`motion-graphics`** (the artist skill: intake gate, approved-reference
   gate, visual critic, promptible gate, reference gallery),
   **`article-highlights`** + **`terminal-inserts`** (editor-ready clip
   types). Read the skill files when doing motion-graphics work in Remotion.
3. **HyperFrames agent skills** — already registered in the agent catalog:
   `hyperframes` (render contract), `hyperframes-cli`, `hyperframes-registry`
   (~450 editable blocks: transitions, overlays, kinetic type, charts, 3D,
   camera moves), `style-sampling` (5 proven styles: Collage Explainer,
   Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D
   True Crime), `reverse-any-video` (rebuild any reference video as an
   editable HyperFrames project — the "copy this style" path), `media-use`
   (free local TTS/SFX, HeyGen for the rest).
4. **Remotion 2D flat-design comp** — `shorts/remotion/src/football2d/`
   (the football explainer, v3 — BASIC storytelling angles per D319b:
   side view default, behind over-the-shoulder hook/strike, net-cam with a
   REAL net, face insert, macro; one consistent world, real goal
   proportion = 1.35× player height, no aerial/fancy gimmicks). This is
   the template for "explainer with 2D camera cuts."

## Per-episode workflow (style switching)

1. **Narration first** (edge-tts Ryan +14%, English, one steady voice) →
   `sentences.json` (real SentenceBoundary timings).
2. **Pick the pattern**:
   - factual/explainer story → HyperFrames `style-sampling` (pick a style)
     or a Remotion flat-design comp (football2d as template),
   - kinetic-type heavy → motion-graphics skill,
   - "make it look like THAT video" → `reverse-any-video` on the reference,
3. **Build** — captions ON (verbatim lines, real timings), 1080×1920@30,
   **NO music ever (D041)** — natural ambience/SFX only,
4. **Render**: Remotion 1× + `ffmpeg -vf scale=1440:2560:flags=lanczos
   -c:v libx264 -crf 17 -preset medium -c:a copy` (2K) · HyperFrames:
   `npx hyperframes render`,
5. **Publish + watch retention per style** → the reaction data decides next
   episode's pattern.

## Rules

- HyperFrames skill contract: `.clip` + `data-start`/`data-duration`
  (seconds), no `Date.now()`/unseeded random/network/timers in timelines,
  `<audio>` needs an id, bundled fonts only, shorts = 1080×1920 viewport.
- Telemetry beacon: **never send without author consent** (skipped in the
  hf-demo proof).
- Remotion: D315 raw `postprocessing` if post is needed (never the wrapper),
  D315b never `--scale 1.3333`.
- Memory: `project-memory/DECISIONS.md` D318/D319.
