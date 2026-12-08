# DEEPDIVE 2026-12-08 — facial pose rig · image layer split · H3 reframe

Author finds (X + Reddit), 12-08 18:05 IST. Fetched via CDP :9222 (author's Brave) + fxtwitter JSON tier; full READMEs via raw GitHub/HF.
**Status: research complete — NO installs yet (D367: author's call).**

## 0. Summary table

| # | Tool | Lane use | Already local | Missing (author's call) |
|---|------|----------|---------------|-------------------------|
| 1 | **ComfyUI-SYSTMS-Pose** (systms-ai, MIT) + Sapiens2 | expression / keypose / 3D-head rig → drives **MiniMax H3**, Wan 2.2 VACE, LTX 2.5 | H3 `minimax_h3_ref2va_pruned_int8` ✓ · WanVideoWrapper ✓ · LTXVideo ✓ | Sapiens2 pack (kijai) · `sapiens2-pose` checkpoint (0.4b/0.8b/**1b rec**/5b) · Fun ControlNet-Union (H3 route) |
| 2 | **LayerGen** (cocktailpeanut, MIT) + Ming-Image-0.2-Design-Layer (MIT) | image → 1–32 editable RGBA layers; peel + generate hidden parts; 2D rigging; pop-art; ads | 5090 32 GB + 64 GB RAM ✓ (20 GB card measured working) | 19.24 GB model set (pinned SHA-256) · own ComfyUI v0.47.0 engine → run on port 8189 (avoid our :8188) |
| 3 | **ReFrameVideo H3 LoRA** (VoidEclipseAI, H3 community license) | reposition / reframe / fill inside H3 video; position adjusting; 9:16 channel reframe | `minimax_h3_ref2va_pruned_int8` ✓ (card says int8_convrot — verify load) · **`pika_h3_flex_ref2va` ✓ — card's own speed-up LoRA** | `ReFrameVideo-H3-LoRA-v1.safetensors` (small) · ComfyUI-Reframe node pack (`ReframeH3InpaintMask`) |

---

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

## 2. LayerGen (cocktailpeanut) + Ming-Image-0.2-Design-Layer

- **Source:** x.com/cocktailpeanut/status/2129986771802869863 (12-07, 112.6K views, 1.2K likes) + **author's 5 explanation replies (captured):** (1) Pinokio 1-click, Mac/Linux/Windows, "NVIDIA GPU, around 12 GB+ VRAM, test on lower and tell me"; (2) "not a background remover — splits into MULTIPLE layers in one go, prompt each object, **actually generates the objects** — the pen layer becomes a full pen, not just the visible part"; (3) Windows/Linux: ComfyUI studio + job queue, quantized weights, **workflow adapted from Kijai's example** (Comfy-Org/Ming-Image); (4) Mac: MLX port (kikutadev/ming-layer-mlx); (5) specs/speed article on pinokio.co.
- **Reddit:** r/StableDiffusion `1yf91xs` (u/cocktail_peanut, 12-08, "Resource - Update") — same announcement.
- **Repo:** [github.com/cocktailpeanut/LayerGen](https://github.com/cocktailpeanut/LayerGen) (MIT) · **model: inclusionAI Ming-Image-0.2-Design-Layer — open-sourced under MIT 12-02** (@AntLingAGI) · [Pinokio 1-click](https://pinokio.co/apps/github-com-cocktailpeanut-layergen).
- **WHAT:** browser studio that splits any image into **1–32 transparent PNG layers**; type "make three layers: the lamp, the table, the background"; drag objects off (Alt-drag = copy); model **completes hidden/occluded content**; bounding-box target `[l,t,r,b]` 0–999; resolution 512/1024; **Exact vs Fast** (EasyCache step-skip; Fast ≈ half time, min PSNR 34.6 dB at edges); **local HTTP API** (`POST /studio/jobs` multipart → job poll → `layers.zip`); canvases auto-save.
- **MEASURED (author's README, real numbers):**
  - Windows + **20 GB RTX A4500** + 28 GB RAM: 6-layer 512 split = **75 s first / 47 s later / 30 s Fast**; 1024 = 290 s / 161 s Fast; ~19 GB RAM held with models loaded.
  - M1 Max 64 GB: 13 m 42 s (MLX) / 31 m 21 s (ComfyUI engine).
  - Model set = INT8 diffusion + W4A8 text encoder + BF16 VAE = **19.24 GB**, pinned revision + SHA-256.
- **Local fit:** 5090 32 GB > the 20 GB card measured working ✓ · 64 GB RAM ✓. Runs its OWN ComfyUI v0.47.0 + env (isolated) — **start on port 8189**, not 8188.
- **WHERE WE USE IT:**
  - **2.5D lane (D398) / 2D rigging:** peel man / Quran / tree out of a Krea2 render into layers → animate each element independently in HyperFrames without re-render.
  - **Pop-art storytelling (author):** peel, flat re-composition, layer swaps.
  - **Ghost mode (author):** alpha layers → transparency/dissolve storytelling.
  - **Ads (author):** asset peel-off with generated occluded parts (product-shot feel).
  - **Profile pic ② (ML account):** peel the man from the approved Kiarostami render → recompose in a different palette/angle.
  - **6:42 verse series:** element extraction for the next verse's 2D/2.5D frames.
- **Author's call:** install route (Pinokio 1-click vs manual clone) + 19.24 GB download.
- **WORKFLOWS DOWNLOADED (author, 12-08 18:20: "download the workflows, keep a folder for layerdesign") → `workflows\layergen\`** (all UI 0.4, validated against the live :8188 server):
  1. `kijai_ming_image_design_layer.json` — 18 nodes, 18/18 converted. **Kijai's design-layer graph** (the anchor from discussion #1 #6ab52d..., via pastebin UcuZbgs6): input image + layer-plan prompt ("Decompose this image into N layers…") in `TextEncodeMingImageEdit` → `EmptyQwenImageLayeredLatentImage` (1024², N layers, batch) → `SamplerCustomAdvanced` (euler, 12 steps, CFGGuider 2, zero-out negative) → VAEDecode → `LatentCutToBatch` → N RGBA PNGs.
  2. `comfy_org_ming_image_t2i.json` — subgraph template, 23/23 converted (0.2 Design t2i; `TextGenerateV2`).
  3. `comfy_org_ming_image_image_edit.json` — subgraph template, **89/89 converted** (0.2 Design edit; bounding boxes + `CreateBoundingBoxes` + `BuildJsonPromptIdeogram`; 6 benign unreachable-helper warnings).
  **VERDICT: NO missing node classes in any file — Ming-Image nodes (incl. `TextEncodeMingImageEdit`, `EmptyQwenImageLayeredLatentImage`, `TextGenerateV2`) are CORE on our live tree (v0.4x) — NO custom packs needed. ONLY GAP = model files:** `ming_image_0.1_design_layer_int8_convrot` / `ming_image_0.2_design_int8_convrot` (diffusion) · `ming_image_0.1_ling_mini_2.0_layer_int8_convrot` / `ming_image_0.2_ling_mini_2.0_int8_convrot` (text encoder) · `ming_image_vae_bf16` — i.e. the 19.24 GB set (Comfy-Org/Ming-Image files or LayerGen-pinned). **Author's call: download the set?** (then test peel on the approved Kiarostami render — D192, his Queue)
- **DOWNLOAD FINALIZED + STARTED (author: "kick in the downloading session", 12-08 evening):** the LayerGen-pinned **0.2 layer set — 19.24 GB exactly** (job pwsh-303, size-verified, resume-safe): `ming_image_0.2_design_layer_int8_convrot.safetensors` (6.175 GB → `diffusion_models\`) + `ming_image_0.2_ling_mini_2.0_layer_w4a8.safetensors` (12.814 GB → `text_encoders\`) + `ming_image_vae_bf16.safetensors` (254 MB → `vae\`). **Kijai's layer workflow ADAPTED to the 0.2 names** (`kijai_ming_image_design_layer.json`: 0.1 names + `Ming-image\` subfolder prefix → top-level 0.2 filenames; re-fetched fresh from pastebin, literal replacements — JSON parse OK: 18 nodes / 24 links / version 0.4 numeric; 0.2-design ×2 + 0.2-ling-w4a8 ×2; zero 0.1 remnants; no BOM). Optional extras NOT downloaded (add later if wanted): `ming_image_0.2_design_int8_convrot` (6.2 GB, official t2i/edit templates) + `ming_image_0.2_ling_mini_2.0_int8_convrot` (19.5 GB).
- **E-DRIVE CLEANUP (author's call, 12-08):** `qwen_image_edit_2511_bf16.safetensors` (38.05 GB) → **moved to `F:\comfyui_parked\`** (only consumer = `QWEN_click_multiple_character_angles-v1.0.json` — author will retry that workflow with local `qwen_image_2.1_bf16`; if it fails, bring 2511 back) · `Krea2Realism_V1.safetensors` (12.5 GB) → **deleted** (superseded by `Krea2-realism-V2` LoRA + base model; only old S1 sheet workflows referenced it) · **text-encoder audit: NO Krea2Realism-specific text encoder exists in either tree's `text_encoders\`** — nothing to delete there; the Krea2 chain's `qwen3vl_4b_fp8_scaled` (5 GB) is shared with Qwen workflows → kept per author's constraint · E free: 20.5 GB → **70.8 GB**.

## 3. ReFrameVideo H3 LoRA (VoidEclipseAI)

- **Source:** [HF model card](https://huggingface.co/VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA) (full card captured) · [github.com/VoidEclipseAI/ReFrameVideo](https://github.com/VoidEclipseAI/ReFrameVideo) (editor + node pack) · ModelScope mirror.
- **WHAT:** LoRA for **MiniMax H3 (Ref2VA)** that turns a roughly-edited video into a finished clip. In the ReFrameVideo editor, video elements become **layers — move / scale / delete like Photoshop**, or change aspect ratio with reference images; H3 then regenerates the whole clip and fills the gaps the edit left.
- **HOW (protocol):** rough cut (subjects in new positions, empty areas painted flat **grey RGB 128**) + **per-pixel redraw mask** (empty areas + thin blending band) + optional clean **first-frame reference** + H3 6-section prompt. The LoRA teaches H3 that **grey 128 = "empty, fill me"** — fills with scene-fitting background, keeps moved subjects, blends edges.
- **Recommended setup (card):** `minimax_h3_ref2va_int8_convrot.safetensors` — **we have `minimax_h3_ref2va_pruned_int8_convrot` (19,999 MB)** ✓ (verify the pruned variant loads) · `ReFrameVideo-H3-LoRA-v1.safetensors` @ **1.0** · **`pika_h3_flex_ref2va_v1_bf16.safetensors` @ 1.0 — WE HAVE IT** ✓ (the card's own 6-step speed-up) · **6 steps** · 768p (e.g. 1344×768) · ~4–5 min per 5 s clip on a 4090 (5090 faster).
- **Node pack:** `ComfyUI-Reframe` (`ReframeH3InpaintMask`) — NOT installed. ReFrameVideo's **Export** emits the exact `workflow_api.json` + rough cut + mask + references + prompt as a zip.
- **Limitations (card):** no true 3D understanding (occlusion errors under strong camera motion — static/gentle shots best) · trained on live action (stylized may generalize worse) · large holes can fill with a new person · hands degrade · background drifts without first-frame reference · output is full-model (unmasked regions may change slightly) · **v1, experimental**.
- **License:** MiniMax H3 Community License (region OK for India; commercial allowed).
- **WHERE WE USE IT:**
  - **S1 (author's words): position adjusting inside generated H3 sequences** — fix a bad beat without regenerating the whole clip; reposition Jaisal mid-stride; remove a stray object.
  - **9:16 channel reframe:** 16:9 H3 render → 1080×1920 with subject repositioned and edges filled — vertical format without re-generating.
  - **6:42 / future verses:** fix a composition miss in `d_visual` (element too close to frame edge) post-hoc instead of re-rolling.
- **Author's call:** download the small LoRA + install `ComfyUI-Reframe` → agent builds + validates the reframe workflow (D192), author queues.
- **SETUP STATUS (T949, author: "reframe lora is needed man, lets download it… prepare a workflow for test it out" — APPROVED, 12-08 ~19:0x IST):**
  - **LoRA DOWNLOADED + SIZE-VERIFIED** (job pwsh-307, 294 s): `ReFrameVideo-H3-LoRA-v1.safetensors` = **596,446,800 B (569 MB)** ✓ → live tree `models\loras\`.
  - **Node pack LOCATED + INSTALLED (zero deps):** the card's `VoidEclipseAI/ComfyUI-Reframe` path does NOT exist — the pack lives **inside the editor repo** at `VoidEclipseAI/ReFrameVideo/comfyui/ComfyUI-Reframe/` (AGPL-3.0, `pyproject.toml` deps = []). Copied into live tree `custom_nodes\ComfyUI-Reframe\` (7 files: `ReframeH3InpaintMask` + `Reframe*Input/Output` IO markers). V3 node API (`comfy_api.latest`), pure torch — **no pip needed**.
  - **Node semantics (from source):** pixel mask → H3's exact repaint unit = **32×32 px cell over a temporal group** (VAE 16× + 2×2 patch); a cell repaints if ANY pixel in ANY frame of its group is white in `redraw_mask`; inputs `samples`(LATENT) + `vae` + `redraw_mask` + optional `protect_mask`/`hole_mask`/`partial_mask`(+`partial_strength`); outputs masked latent + cell-map **preview** + JSON **report**. Enforces 17k+5 frames + same VAE as the encoded latent.
  - **Authoritative graph = `app/engine.py::build_h3_graph`** (the editor's own H3 workflow): rough cut → GetVideoComponents → VAEEncode → **ReframeH3InpaintMask** → `MiniMaxH3ReferenceToVideo` (prompt native, `ref_image_size="match"`, width/height/`length` widgets, optional `ref_images`/`ref_videos`) → audio via `LTXVSeparateAVLatent`/`LTXVConcatAVLatent` → **SamplerCustomAdvanced** (`res_multistep` + `simple`) → VAEDecode → CreateVideo → SaveVideo. Editor defaults: 20 steps (no LoRA) / 6 steps with the speed-up LoRA (card setup).
  - **TEST WORKFLOW BUILT + VALIDATED:** `workflows\reframe\reframe_h3_inpaint_test.json` (28 nodes / 31 links, UI 0.4 numeric) — UNET `minimax_h3_ref2va_pruned_int8_convrot` → ReFrame LoRA @1.0 → pika flex @1.0 → H3 R2V (1344×768, 124f, 6 steps, denoise 1.0) + LoadVideo rough cut + LoadVideo mask (white = repaint) + optional first-frame ref + PreviewImage cell-map diagnostic. **Validation (live :8188): exactly 1 error = `ReframeH3InpaintMask` (pack installed, server not restarted — same pending state as SYSTMS); 0/0 expected after the author's ONE restart.**
  - **AUTHOR'S TEST INPUTS (D192, his Queue):** rough cut `rough_cut_1344x768_124f.mp4` (empties painted flat grey 128) + mask `mask_1344x768_124f.png` (white = repaint) + optional `first_frame_ref.png` + his H3 6-section prompt in the R2V node (placeholder supplied, neutral).
  - **POST-RESTART (12-08 20:3x — author restarted ComfyUI):** `ReframeH3InpaintMask` LOADED ✓; real widget bug surfaced — `conflict` combo = **`redraw` / `protect`** (not `redraw_wins`) → fixed in the JSON (1 occurrence) → **ReFrame test workflow: valid 0/0 errors, 27/27 converted — READY** · **Kijai layer workflow: valid 0/0 (18/18) — READY** · SYSTMS: 4 pack errors GONE (loaded ✓), exactly 1 remaining = `fun_controlnet_union` (last file, 41% at check, ~6 min) → ready moments after that file lands.
  - **FINAL STATE (12-08 ~21:0x): ALL DOWNLOADS COMPLETE + VERIFIED** — batch job pwsh-303 `failures: 0`, all 5 files size-verified ON DISK (6,175,255,481 / 12,813,574,339 / 253,816,696 / 6,079,194,752 / 2,296,635,360 B) + ReFrame LoRA (596,446,800 B) = **6/6 files verified** · **ALL THREE TEST WORKFLOWS VALID 0/0 ERRORS** (SYSTMS 06 = 24/24 · Kijai layer = 18/18 · ReFrame = 27/27) — E free 44.5 GB. **READY FOR AUTHOR'S QUEUE (D192): ① SYSTMS 06 wink (his portrait) ② Kijai layer peel (Kiarostami render) ③ ReFrame reframe (rough cut + mask + 6-section prompt).**
  - **"Agent" question (T949) — ANSWERED + FIXED:** the link→recipe capability EXISTS as the T927 DEEP-DIVE contract (RECONSTRUCTION_PLAN §1.3, A→E stages; STEP 3-iv = per-artifact download plan) and was executed by yesterday's deep-dive; the missing piece was packaging it as one-link-in → one-recipe-out. **NOW BUILT: `utilities\link2recipe.py`** (zero deps, urllib only) — paste HF / X / GitHub / Civitai link → artifacts + sizes + target `models\<folder>\` + resume-safe `curl.exe -L -C -` + size-verify line + after-step; X path = fxtwitter JSON (post + replies) with one-hop recursion into linked repos; live-tested 12-08 on the ReFrame LoRA link (HF ✓), the SYSTMS X post (parse ✓), the SYSTMS GitHub pack (pack-detect + clone + pip recipe ✓).

## 4. Decision queue (D367 — 12-08 evening: ① SYSTMS-Pose + ② LayerGen 19.24 GB set + ③ ReFrameVideo H3 LoRA all APPROVED & set up (packs installed, LoRA verified, 27.6 GB downloading job pwsh-303, test workflows built + validated — ALL awaiting the author's ONE ComfyUI restart); ④ LayerGen standalone app still open)

| Priority option | Action | Cost | Serves |
|---|---|---|---|
| **3. ReFrameVideo** | download LoRA (small) + install ComfyUI-Reframe pack | tiny; both recommended models ALREADY local | S1 position fixes · 9:16 channel verticals |
| **1. SYSTMS-Pose** | install kijai Sapiens2 pack + SYSTMS-Pose + `sapiens2-pose-1b` + (H3 route) Fun ControlNet-Union | medium (checkpoint GBs) | expressions across S1 + channels + ads |
| **2. LayerGen** | Pinokio 1-click (or manual clone) + 19.24 GB models | high (disk + one-time download) | 2.5D lane · pop-art · ghost mode · ads · profile pic ② |

(Options listed in author's order of mention; no ranking intended beyond cost column — the call is his.)

## 5. Evidence trail

- X post 1 (thesystms) + 6 replies — CDP :9222 (author's Brave) + fxtwitter JSON ✓
- X post 2 (cocktailpeanut) + 5 replies + quoted @AntLingAGI — CDP + fxtwitter ✓
- Reddit `1yf91xs` — CDP (title/author; body = cross-post of the X thread; X replies captured in full) ✓
- READMEs: SYSTMS-Pose `main` raw ✓ · LayerGen `main` raw ✓ (full: studio usage, measured perf, API, licenses) · ReFrameVideo HF raw README ✓ (full: protocol, setup, limits, license)
- Local fit verified against `custom_nodes` + `models/{unet,diffusion_models,loras}` listings, 12-08 18:0x IST ✓
