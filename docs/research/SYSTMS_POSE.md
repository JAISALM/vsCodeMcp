# SYSTMS-POSE (ComfyUI-SYSTMS-Pose + Sapiens2) — setup, test workflow, full combination sheet

Dedicated sheet (T952 rename — author: keep "systms pose" as the name; the deep-dive filename covered three unrelated finds).
Extracted from `DEEPDIVE_2026-12-08_pose-rig_layers_h3-reframe.md` section 1 + T951.

## 1. ComfyUI-SYSTMS-Pose (systms-ai)

- **Source:** x.com/thesystms/status/2129994680498790745 (12-07, 37.6K views, 458 likes) · reply: repo + 6 example workflows · [github.com/systms-ai/ComfyUI-SYSTMS-Pose](https://github.com/systms-ai/ComfyUI-SYSTMS-Pose) (MIT)
- **WHAT:** builds/animates a **Sapiens2 `raw_308` facial pose rig** from stills + expression images, then feeds the pose pass to pose-conditioned video models — **MiniMax H3** (Ref2V + Fun ControlNet-Union), Wan 2.2 Fun VACE, LTX 2.5 — or exports standalone dot sequences.
- **Nodes** (`SYSTMS-POSE/*`, V3/Nodes 2.0, tooltips, Advanced sections):
  - **Face**
    - `Face Expression Bank` — raw_308 landmarks from ANY number of expression images (auto-growing inputs, mixed resolutions); optional target image; ComfyUI-cached.
    - `Face Keypose Morph` — interpolates poses across `total_frames`; **anatomical retargeting works across identities AND 2D/stylized characters**; 9 easing presets; custom spline; per-pose holds; eye/brow lead stagger; frame-0 prepend so I2V doesn't pop.
    - `Face Expression Mixer` — curve-driven blendshapes (`weight_0..N`) + per-pose region routing (`0:brows,eyes; 1:mouth`).
    - `Face Feature Rig` — **16 grouped controls**: L/R brows, furrow, brow wave, L/R eye open/blink, squint, gaze X/Y, mouth open, smile/frown, pucker, mouth shift, lip sneer, nose scrunch, ear wiggle; `symmetry_lock`; every slider accepts a FLOAT **curve**; layers over an existing pose sequence.
    - `Face Motion FX` — **12 choreography templates**: `eyebrow_wave_wink` (Mexican-wave ripple + synced winks), `mouth_wave`, `rodent_chew_circle`, `strong_wink`, `soundwave_ripple`, `bass_shockwave`, `audio_eq_face`, `vocal_vibrato_trill`, `crossed_eyes_goofy`, `wall_eyed_derp`, `rubber_vortex`, `inhale_squash_pop`; direction/loop/BPM-lock; outputs a **`prompt_hint`** to append to the video prompt.
  - **Motion** — `Attach Head Motion`: 3D skull-pivot **yaw/pitch/roll** + translation + foreshortening-compensated scale, driven by a pose video (Sapiens2/OpenPose/DWPose), a music groove driver, or explicit degree curves; optional `depth_map`; mirrors occluded ears in 3D.
  - **Drivers** — `Music Band Drivers`: AUDIO → 6 beat-locked FLOAT curves (`kick_sub, bass, vocals_mid, snare_crack, hihat_air, beat_pulse`), `peak_on_beat` + visual-lead frames; `Curve Shaper`: per-feature ±60 scaling, invert, drop_pulse, bipolar modes.
  - **Render** — `Draw Sapiens2 Pose`: colored dots on black + preview overlay for alignment checks.
- **6 ready-to-drop example workflows** (`examples/workflows/`), incl. **`06_minimax_h3_fun_controlnet_pose.json`** — native H3 Ref2V + Fun ControlNet-Union (INT8 + 4-step Turbo, 576×768, 73f @ 24fps) → **directly in our lane**.
- **Requirements:** ComfyUI V3 (our tree ✓) + **kijai/ComfyUI-Sapiens2** (loader) + **sapiens2-pose checkpoint** in `models/sapiens2/` (facebook: 0.4b lightest / 0.8b / **1b recommended** / 5b).
- **Install plan (if author picks):** `git clone` both packs into `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes` + `pip install -r requirements.txt` (SYSTMS) + checkpoint download → **author restarts** (D192).
- **WHERE WE USE IT:**
  - **S1 (Jaisal):** real expression control on H3 renders (today: prompt-hope only) — determined sprint face, exhaustion beat; keypose morph between two acting beats; 3D head turns without re-render.
  - **Channel ① (2.5D lane, D398):** calm gaze direction / subtle expression on the still-man lane; "ghost mode" storytelling = expression drift via Motion FX templates.
  - **Pop-art / ads (author's call):** the Motion FX templates ARE pop-art choreography; music-driven face rig = an S1 option.
- **Known rough edges (from the same thread, community):** "eyes don't move properly" (@theccfl); nose/ear micro-motion gap (@Hjjjhhgtyu99) — v1, expect tuning passes.
- **Local fit:** H3 ref2va int8 ✓ · Wan 2.2 VACE weights **unverified** · LTX 2.5 weights **unverified** → H3 route (workflow 06) is the priority; missing = Sapiens2 pack + checkpoint + Fun ControlNet-Union.
- **SETUP STATUS (author's call, 12-08 evening: "lets set it up — install and prepare a workflow for testing"):**
  - **PACKS INSTALLED** (live tree `custom_nodes`): `kijai/ComfyUI-Sapiens2` + `systms-ai/ComfyUI-SYSTMS-Pose` (clone rc=0; SYSTMS requirements numpy/pillow/opencv-python already satisfied by the tree's python_embeded; Sapiens2 has no requirements.txt — uses existing torch).
  - **CHECKPOINT (downloading, job pwsh-303):** `sapiens2_1b_pose.safetensors` (6.08 GB, facebook/sapiens2-pose-1b — exact name from workflow 06's `Sapiens2Loader` widget) → `models\sapiens2\`.
  - **CONTROLNET-UNION (downloading, job pwsh-303):** `minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors` (**2.30 GB** — exact name match; Comfy-Org/MiniMax-H3/model_patches) → `models\model_patches\`. (bf16 = 4.2 GB, 2.0-variant = 4.5 GB — not needed.)
  - **TEST WORKFLOW SAVED:** `workflows\systms_pose\06_minimax_h3_fun_controlnet_pose.json` (25 nodes / 31 links, UI 0.4 numeric) — H3 Ref2V + Fun ControlNet-Union, `strong_wink` Face Motion FX, 576×768, 73f @24fps; LoadImage placeholder `target_portrait.png` = author drops in any target portrait (e.g. Jaisal's approved face reference).
  - **REST OF THE H3 CHAIN ALREADY LOCAL:** `minimax_h3_ref2va_pruned_int8_convrot` ✓ · `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16` ✓ · `qwen3vl_32b_minimax_h3_nvfp4_awq` ✓ · `minimax_h3_video_vae_int8_convrot` ✓ + `minimax_h3_audio_vae_fp32` ✓.
  - **VALIDATION 12-08 (pre-restart): exactly 5 errors = the 2 pending items** — 4× unknown SYSTMS/Sapiens2 classes (packs installed but the author's server not yet restarted) + 1× ControlNet-Union not yet in `model_patches` (downloading). Everything else resolved (incl. `MiniMaxH3FunControlNetApply` = core ✓). **→ after author restarts ComfyUI + download completes: expect 0/0.**

### T951 · SYSTMS-Pose COMBINATION SHEET (12-08 21:1x — author: "prompts for each and every combination i can try … prepare or append the details to the md sheet")

**TEST FILE:** `systms_pose\06_minimax_h3_fun_controlnet_pose.json` (UI Workflows tab; repo master `workflows\systms_pose\...`). **Audio REMOVED (T951):** H3 is an AV model and was generating its own audio (voice-like sounds on mouth motions) → `CreateVideo` audio input UNLINKED + audio decode pruned (validated 0/0 → output video is SILENT) + D041 line added to the node prompt. If you ever want audio back: reconnect `VAEDecodeAudio` (node 23) → `CreateVideo.audio` + set node 23 mode 0.

**THE FX NODE (node 5 `SystmsPoseFaceFX`) — widget order decoded from source:**
`[motion, total_frames, direction, playback, cycle_frames, bpm, beats_per_cycle, fps, wave_cycles, amplitude, secondary, phase_offset, f0_lock, mix, start_frame]`
Current default: `strong_wink · 73 · left_to_right · ping_pong · 24 · 0 · 2 · 24 · 1 · 1.0 · 1.0 · 0 · on · 1.0 · 0`

- **12 MOTIONS** (the `motion` dropdown): `eyebrow_wave_wink` · `mouth_wave` · `rodent_chew_circle` · `strong_wink` · `soundwave_ripple` · `bass_shockwave` · `audio_eq_face` · `vocal_vibrato_trill` · `crossed_eyes_goofy` · `wall_eyed_derp` · `rubber_vortex` · `inhale_squash_pop`
- **4 DIRECTIONS** (the `direction` dropdown): `left_to_right` · `right_to_left` · `center_out` · `outside_in` — wave/orbit travel sense (per-motion effect table below; 3 motions ignore it entirely).
- **PLAYBACK (your "once + 3 more" question — from source):** `loop` = cycle repeats continuously · `ping_pong` = cycle runs forward then in reverse, no seam (`strong_wink` ALTERNATES the winking eye each cycle) · `once` = ONE bell-shaped motion (0 → peak → settle), then HOLDS — best for wink/goofy one-shots · `driver_phase` = an external curve drives the phase (Music Band Drivers — leave unwired for basic tests). So: `playback` = the PATTERN (forever / back-and-forth / one-shot), `cycle_frames` (default 24 = 1 cycle per second @24 fps) = the SPEED, `bpm` (0 = off) = tempo lock.
- **`amplitude`** 0–2.5 (default 1.0; subtle 0.6, wild 1.5) · **`secondary`** 0–2.0 (default 1.0 — drives the secondary layer: cheek pull, nose twitch, synced winks; 0 = pure primary motion) · **`mix`** 1.0 (0 = node bypassed).
- **THE PROMPT SYSTEM (author's "what should the prompt be" question):** the node itself outputs a `prompt_hint` per motion (official strings, source `PROMPT_HINTS`) — the pack README: generic prompts work since the DOTS drive geometry, but **appending the hint helps for skin-deformation cues**. So every paste prompt below = SKELETON + motion hint + direction clause. **SKELETON (shared by all 48):**

> Close-up studio portrait of a ~26-year-old Indian man with wavy black hair and a plain black t-shirt, neutral dark grey studio background, soft even key light, head-and-shoulders framing, identity fully preserved, locked camera, crisp skin texture, no text, no watermark. The face performs: ⟨MOTION HINT⟩ ⟨DIRECTION CLAUSE⟩ NO music, NO voice, NO speech, NO soundtrack — natural room ambience only.

**PASTE-READY PROMPTS — ALL 48 COMBINATIONS** (select the matching row in the node, paste the prompt into the `MiniMaxH3ReferenceToVideo` node — node 15):

1. **eyebrow_wave_wink** (Mexican-wave ripple across both brows; each eye winks shut at its brow trough) — rec: loop · 1.0/1.0 · 24f
   - `left_to_right`: …The face performs: playful rhythmic eyebrow wave rippling from side to side across the forehead, with each eye winking smoothly shut in sync as the eyebrow above it dips to its lowest point — the wave travels from the left edge of the face to the right.
   - `right_to_left`: …(same hint) — the wave travels from the right edge of the face to the left.
   - `center_out`: …(same hint) — the ripple runs vertically down the face, spreading from the center.
   - `outside_in`: …(same hint) — the ripple converges vertically toward the face center.
2. **mouth_wave** (traveling sine wave across the lips, rubbery) — rec: loop · 1.0/1.0
   - `left_to_right`: …The face performs: surreal elastic mouth rippling sideways into a smooth fluid sine-wave shape, rubbery lips undulating continuously across the face — the wave travels from the left mouth corner to the right.
   - `right_to_left`: …(same hint) — the wave travels from the right mouth corner to the left.
   - `center_out`: …(same hint) — the ripple runs vertically, spreading from the center of the lip line.
   - `outside_in`: …(same hint) — the ripple converges from both mouth corners toward the center.
3. **rodent_chew_circle** (puckered orbiting nibble + trailing nose twitch) — rec: loop · 1.0/1.0
   - `left_to_right`: …The face performs: playful puckered lips nibbling and orbiting in tight circular rodent-like chewing motions, with the nose tip and nostrils twitching and circling subtly in sync — the orbit runs clockwise.
   - `right_to_left`: …(same hint) — the orbit runs counter-clockwise.
   - `center_out`: …(same hint) — the orbit runs clockwise.
   - `outside_in`: …(same hint) — the orbit runs counter-clockwise.
4. **strong_wink** (one-eyed slam + low brow + raised cheekbone + flared nostril + pulled mouth corner) — rec: **once** (ping_pong to alternate eyes) · 1.0/1.0
   - `left_to_right`: …The face performs: emphatic exaggerated one-eyed wink with the eyebrow pulled down low, tightly squeezed shut eye with prominent crow's-feet wrinkles, raised bunched cheekbone, flared nostril, and the same-side mouth corner pulled sharply upward toward the cheek — the wink lands on his right eye (left side of the frame).
   - `right_to_left`: …(same hint) — the wink lands on his left eye (right side of the frame).
   - `center_out`: …(same hint) — the wink lands on his right eye (left side of the frame).
   - `outside_in`: …(same hint) — the wink lands on his left eye (right side of the frame).
5. **soundwave_ripple** (whole-face oscilloscope ripple) — rec: loop · 1.0/0.5
   - `left_to_right`: …The face performs: surreal rubbery face rippling smoothly like a living audio soundwave, elastic undulation traveling continuously across eyebrows, eyes, cheeks, nose, and lips — the ripple runs horizontally, left to right.
   - `right_to_left`: …(same hint) — the ripple runs horizontally, right to left.
   - `center_out`: …(same hint) — the ripple runs vertically, crest traveling downward from the face center.
   - `outside_in`: …(same hint) — the ripple runs vertically, crest converging upward into the face center.
6. **bass_shockwave** (radial pressure wave from the mouth) — rec: **once** (or loop) · 1.0/1.0
   - `left_to_right`: …The face performs: dramatic concentric shockwave ripple expanding radially outward from the mouth across cheeks, eyes, eyebrows, and ears like a heavy bass-drop pressure wave — the wave bursts OUTWARD from the mouth.
   - `right_to_left`: …(same hint) — the wave COLLAPSES INWARD into the mouth.
   - `center_out`: …(same hint) — the wave bursts OUTWARD from the mouth.
   - `outside_in`: …(same hint) — the wave COLLAPSES INWARD into the mouth.
7. **audio_eq_face** (ears/brows/eyes/lips bouncing in staggered equalizer bands) — rec: loop · 1.0/1.0
   - `left_to_right`: …The face performs: rhythmic musical face pulsing across separate horizontal zones — ears, eyebrows, eyes, and lips bouncing in staggered harmonic sequence like an animated audio equalizer — the stagger cascades from his right side to his left.
   - `right_to_left`: …(same hint) — the stagger cascades from his left side to his right.
   - `center_out`: …(same hint) — the stagger cascades from his right side to his left.
   - `outside_in`: …(same hint) — the stagger cascades from his left side to his right.
8. **vocal_vibrato_trill** (elastic lip vibrato / synth wobble) — rec: loop · 1.0/0.5 · **direction has NO visual effect (any of the 4)**
   - `left_to_right` = `right_to_left` = `center_out` = `outside_in`: …The face performs: rapid expressive mouth vibrato and fluttering elastic lips quivering rhythmically like an energetic vocal trill or synth wobble with animated jaw and cheeks.
9. **crossed_eyes_goofy** (converged pupils + scrunched nose + puckered smirk) — rec: **once** · 1.0/1.0 · **direction has NO visual effect (any of the 4)**
   - `left_to_right` = `right_to_left` = `center_out` = `outside_in`: …The face performs: goofy cross-eyed expression with both pupils sharply converged inward toward the bridge of the nose, wide playful eyelids, raised eyebrows, and a cheeky scrunched nose and puckered smirk.
10. **wall_eyed_derp** (chameleon eyes orbiting in opposite directions) — rec: loop · 1.0/1.0
    - `left_to_right`: …The face performs: surreal cartoon chameleon eyes drifting and rolling independently in opposite outward directions with quirky asymmetrical brows and wide unblinking stare — the eyes orbit clockwise.
    - `right_to_left`: …(same hint) — the eyes orbit counter-clockwise.
    - `center_out`: …(same hint) — the eyes orbit clockwise.
    - `outside_in`: …(same hint) — the eyes orbit counter-clockwise.
11. **rubber_vortex** (elastic face swirl around the nose, head locked) — rec: loop (or ping_pong) · 1.0/1.0 (`secondary` unused here)
    - `left_to_right`: …The face performs: surreal elastic cartoon face twisting and swirling playfully around the nose tip like stretchy taffy while the head silhouette stays locked — the swirl twists CLOCKWISE.
    - `right_to_left`: …(same hint) — the swirl twists COUNTER-CLOCKWISE.
    - `center_out`: …(same hint) — the swirl twists CLOCKWISE.
    - `outside_in`: …(same hint) — the swirl twists COUNTER-CLOCKWISE.
12. **inhale_squash_pop** (sour-lemon squash → wide-eyed pop) — rec: **once** (ping_pong = continuous breathing) · 1.0/0.5 · **direction has NO visual effect (any of the 4)**
    - `left_to_right` = `right_to_left` = `center_out` = `outside_in`: …The face performs: exaggerated cartoon squash-and-stretch expression, pinching tightly inward toward the nose like sucking a sour lemon before bursting outward into wide-eyed shocked surprise.

**HOW TO RUN EACH:** Workflows tab → `systms_pose\06_...` → node 5: pick `motion` + `direction` + `playback` (per recommendations) → node 15: paste the matching prompt (or keep the hint + direction clause appended) → your Queue (D192). Output prefix `SYSTMS_POSE/minimax_h3_pose_*.mp4` in `output\`. **EXPERIMENTS TO LOG after each run (D291):** which combination landed, amplitude feel at 1.0, any H3 drift (style/identity), face-geometry glitches (known community rough edges: eyes, nose/ear micro-motion).
