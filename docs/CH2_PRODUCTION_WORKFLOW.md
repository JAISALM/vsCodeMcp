# CH2 PRODUCTION WORKFLOW — options + data (D570, 2026-12-24)
Author: content is ready (Ep1 script, 484 ML words, 32 beats). What is missing
is a production-level workflow. Options below are DATA, not a decision (D367).
The author picks; the agent wires only what is named.

## What is proven (evidence, 12-22)
- The cartoon-3d-short pipeline runs locally end-to-end: Muse built
  `src/thames_muse` from templates/bridge (2039f, 67.97 s, QA clean) and Nemo
  built `src/thames_nemochonk` (2039f, 67.97 s, QA clean) — both from the same
  template, both with honest flaws (flat Lambert water, gates as dark slabs,
  small kitchen panel). The pipeline works; the world needs craft passes.
- The skill's look-match scores after 4 verifier rounds: colour day 7,
  golden 5-6, lighting 5-6, ink 6, textures 5-6, characters 7, depth 6-7,
  composition 6-7 (from 5/3/4/5/4/7/4/6). The world/camera/post are the
  strongest parts. The character design (bean-head stick figures) is the part
  that does NOT match South Toons.

## Option A — cartoon-3d-short + nano-code2video discipline (fastest to production)
- World/camera/post: reuse measured values from templates/bridge (13 files).
- Characters: REWORK toon.ts/cast.ts toward South Toons humanoid kids
  (proper body, dot/oval eyes, flat-colour clothes) — the unproven step.
- Voice: VoiceStudio ML narrator -> words.json. Captions: ml_text assets.
  No music (D041). Dual aspect: one 16:9 hybrid master -> both cuts.
- nano-code2video (staged 12-24, acquired/nanolize) loaded as a second,
  always-on layer: shot tables, deterministic seeds, A/V parity,
  1-2 pass contact-sheet look-dev. NOTE: it wants flat 1-4 file builds;
  the bridge template is 13 files — use its rules for NEW code, keep the
  template structure. nano-coding = lean general rules (optional).
- Cost: free, local. Time: one character-rework pass + one world pass.

## Option B — celshorts (fully local, no ComfyUI) — TEST B, SET UP 12-24
- Real, complete, code-only skill (Python kit, cel.py + celkit, stages 0-6).
  Example: "The Bell Seller" (11.6 s, 6 shots) — hand-inked 2D cels,
  duotone blue/pink, yellow captions, flat 2D painted worlds.
- Look: vintage cel, NOT South Toons (no 3D world, no DOF, no sticker cards).
  Value: fully local, no AI images, deterministic, gates force script/design
  approval before rendering. Good fallback / second style.
- CH2 adaptations in the test: VoiceStudio voice, ml_text caption assets
  (built-in captions OFF), no music (D041), dual aspect (16:9 master + 9:16
  cut). Gates run as artifacts (unattended, author away). Env verified 12-24:
  rag venv scipy/Pillow/numpy, ffmpeg, T15_celshorts folder.
- Test B block: benchmark_1224/TESTS_AB_<model>.md (save folder T15_celshorts).

## PARKED — Ch2_comfy_way (assembled South Toons chain: Pen API sprites + Krea2 plates + HyperFrames)
- PARKED 12-24 by author: needs ComfyUI up + manual plate generation (D192) —
  too much manual work on this channel for now. Try AFTER Tests A and B.
- Files: benchmark_1224/PARKED_Ch2_comfy_way.md +
  prompts/PARKED_Ch2_comfy_way_plates.txt (8 style-locked plate prompts).
  Plates would go to benchmark_1224/plates/ep1_scene1/.

## Option C — Zack pipeline, local rebuild (most work, most control)
- Shape (proven, ~$2.60/min paid): cast sheet -> stills -> animate -> narrate
  -> code edit (whips, word-timed captions). Paid parts and local substitutes:
  gpt-image-2 stills ($0.03) -> local ComfyUI image gen (Krea2/H3 image);
  Seedance clips ($0.03/s) -> local animation (Remotion/three.js);
  ElevenLabs voice -> VoiceStudio. Music bed -> DROP (D041).
- This is a rebuild of the generation steps, not a flag flip. Only if the
  author wants the Zack "what happens if" cutaway format for CH2.

## Option D — Blender MCP world plates (weak fit, parked)
- Blender MCP is NOT connected (localhost:9876 refused, 12-24; Blender not
  running with the addon). Blender could render world plates, but the
  South Toons look needs 2D cards, not 3D characters. CH3 (Football Talkies)
  is data-driven tactics boards in PIL — Blender fits neither channel.
  Revisit only if a future channel needs real 3D.

## MengTo (checked 12-24)
- 1,031 agent-skills: three.js *web* demos (water, god rays, camera lenses,
  procedural birds) + codex workflow skills. Useful for blog/web sections;
  NOT a video production pipeline. Individual techniques may inform
  world-building later.

## Decision points for the author
1. Primary style: A (cartoon-3d-short + character rework) or B (celshorts)?
   (C only if the Zack cutaway format is wanted; D parked.)
2. If A: accept the character rework as the one unproven step, or first try
   the bridge cast as-is on Ep1 Scene 1 to see it in Malayalam?
3. nano-code2video: load as discipline layer on top of the chosen skill
   (recommended by its own design: "always-on rules"), or keep the skill
   alone for the first run?


## ADDENDUM 2026-12-28 - all-cartoon approved; Option A (toon.ts rework) now favoured
Author approved ALL-CARTOON (flat characters + flat backgrounds, D582) and named proportions
as the biggest blocker. Thames investigation (SESSION_HANDOFF_1228.md): characters are
code-drawn via src\bridge\toon.ts (909-line Canvas2D Pen API) as billboards - proportions
are numbers, identical every frame. Option A above (toon.ts/cast.ts rework toward South
Toons humanoid kids) is now the favoured route: the unproven step is one design pass, not
per-frame AI supervision. Alternatives: flat Qwen 2.1 sprites + compose.py batch (identity
drifts per pose); Ideogram insert route REJECTED (D585). Author picks (D367).