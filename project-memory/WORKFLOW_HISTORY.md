# Workflow History

Newest changes first.

---

## 2026-12-05 — `test_C_race_15s_olympic.json`: ROUTE C (FastH3 OmniRef) A/B twin + FACE-DRIFT FIXES in both race files (author turn-864, D376)

**Purpose (author: "significant quality drop … try the other workflow also … figure out why the face is drifting … chain the refiner … how our production workflow will look like for a scene"):**
1. **`test_C_race_15s_olympic.json`** = Route C (FastH3 OmniRef — D200 rank 2/DEFAULT, author's favourite, `fasth3_omniref_8step_pruned_int8_convrot` 22.2 GB, 8 steps euler, VSA sparse attention 2x at 362 frames) built from `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE.json` (`session_tmp\setup_c_race_and_refiner.py`): 137 → sheet, 138 → the 15 s race prompt, 136 `ref_image_size 'match' → 'max'` + length widget 362, **NEW node 162 LoadImage `jaisal_face_ref.png` → ref_image_1 (link 305)**, template's demo ref-VIDEO (distracted_guide.mp4, nodes 200/201) MUTED mode 4 + links 300-304 deleted, NKD race arc (160, M Guide, 362) + MiniMaxH3AddGuide (161) spliced (270 retargeted; 306-309 new), 92 prefix `test_C_race_15s`. **A/B twin of the pika-flex race: same refs, same prompt, same curve — only the route differs** = clean quality comparison for the face-drift verdict.
2. **Face-drift fixes in BOTH race files** (root causes: sheet ref downsampled at 'match' → few face tokens; wide shot = head small; pika-flex = speed distillation smooths identity): `ref_image_size 'match' → 'max'` (2048px short edge = best identity fidelity, refs ride through every sampling step; slower) + **face close-up 2nd ref** (`ref_image_1` = `input\jaisal_face_ref.png` = Jaisal movie-look face, same person, already the refiner's face ref) = the D020 two-ref pattern.
3. **Refiner chained = the production scene chain:** `h3_face_refine_pose_test.json` (face-track YOLO → per-frame face crop → per-frame denoise → H3 resynth with face ref → stitch back → audio-locked) pointed at the race clip: node 1 VHS_LoadVideoPath = `input\test_h3_race_15s.mp4`, node 8 duration 15.08; node 8 audio combo = valid placeholder (`h3_pose_output_00012.mp4`) — **the combo validates against `input\` files, a future filename FAILS validation** → author picks `test_h3_race_15s.mp4` from the combo AFTER staging. **NEW utility `utilities\stage_h3_clip.py`** (newest `output\<prefix>_*.mp4` → `input\test_h3_race_15s.mp4`; default prefix `test_h3_race_15s`, arg = `test_C_race_15s`). **PRODUCTION SCENE CHAIN = GENERATE (either race workflow) → STAGE (`stage_h3_clip.py`) → FACE-REFINE (node 8 combo pick + queue → `output\video\FaceRefined\output\`).** Two queue pushes = standing two-pass pattern (the refiner consumes a FILE, not a tensor).
**All 3 validated 0/0** (C=25/25, pika-flex=25/25, refiner=21/21), spends_credits:false. The author's 15 s race run already existed in output\ (`test_h3_race_15s_00001_.mp4`, 13.7 MB) and was staged to `input\test_h3_race_15s.mp4`.

---

## 2026-12-05 — `test_h3_race_15s_olympic.json`: 15 s OLYMPIC 100 m RACE = the identity-drift test (author turn-863, D375)

**Purpose (author: "tried the first run, im not convinced … lets take 15 second video … olympics track, 100 meters … watch entire race, he has to win … that the only we can check the identity drift"):** the 5 s run test was inconclusive to him → the verdict is now a FULL RACE: `MiniMaxH3ReferenceToVideo` length 124 → **362 frames** (15.08 s @24 — H3's trained max; kitchen formula node 131 + `PrimitiveFloat` 132 set 5→15 does the alignment: `round(360)%17=3 → 360+2=362`). Built as a clone of `test_h3_run_09j_sheet.json` (which already carries the NKD + AddGuide wiring — no rewiring needed), `session_tmp\build_h3_race_15s.py`: (1) 132 → [15], 136 length-widget → 362; (2) **NKD node 160 race arc** (M Guide, `length` 124→362): `[[0,0.2],[0.06,0.6],[0.2,0.9],[0.72,0.9],[0.85,0.95],[1,0.3]]` = blocks launch → drive out → full sprint → long middle hold → finish push → ease off after crossing; (3) prompt node 138 → D017 three-shot 15 s: [Shot 1] 0-5 s Olympic track start (8 lanes, Jaisal lane 4, pistol, launch, low tracking from behind) → [Shot 2] 5-11.5 s hip-level tracking full sprint, field beside/behind in generic kits → [Shot 3] 11.5-15 s wide, he crosses the line FIRST (wins) and eases off; D041 no-music, natural race soundscape (gun crack, footfalls, crowd roar). Ref unchanged = 09j sheet only (ref_image_0). **Validated 0/0, 24/24, spends_credits:false.** Fallback if 362-frame OOMs on the 5090 = the 480p kitchen rig. AUTHOR RUN: fresh tab `test_h3_race_15s_olympic` (re-stage the sheet first if he ran a fresh 09j: `utilities\stage_09j_sheet.py`) → queue (~3-4 min) → judge: identity+kit held across ALL 15 s (the drift test), sprint where the curve is high, he crosses first, side-view outline consistent in motion.

---

## 2026-12-05 — `test_h3_run_09j_sheet.json`: H3 5s RUN TEST with the 09j sheet + NKD event curve (author turn-862)

**Purpose (author: "lets prepare a pika h3 reference workflow for the test … lets keep the action alone, that jaisal is running towards the end of the ground … maybe we can check that nekodi custom node for telling the action with the graph, so when he runs fastly or acceleration we can predict"):** the MiniMax-turnaround test = one 5-second Pika H3 Flex ref2va shot with the 09j sheet as the ONLY reference (author confirmed: no separate clothing reference — the sheet carries face + kit + turnarounds). Base = clone of `movies\motion\pika_h3_flex_ref2va_kitchen_LOCAL.json` (23 nodes: `MiniMaxH3ReferenceToVideo` 136 @1344×768/124 frames (5 s @24) / `MiniMaxH3Ref2Va` UNET `minimax_h3_ref2va_pruned_int8_convrot` + LoRA `pika_h3_flex\pika_h3_flex_ref2va_v1_bf16` @1.0 + ManualSigmas 6 steps + H3MemoryOptimization/H3SparseAttention; ~67 s on the 5090). **Changes** (`session_tmp\build_h3_run_test.py` + `fix_run_test_links.py`): (1) LoadImage 149 → `QWEN21_JAISAL_sheet.png` (staged into `input\` by **NEW utility `utilities\stage_09j_sheet.py`** — copies the NEWEST `output\charsheet\QWEN21_JAISAL_*.png` → `input\QWEN21_JAISAL_sheet.png`; the sheet lands in `output\`, LoadImage reads `input\` — the gotcha the author hits on run day); (2) prompt node 138 → D017 six-section R2V (kit character per the sheet; `[reference generation]`; `<Picture 1>` sole identity+wardrobe ref; `[Shot 1]` = wide low tracking shot, jog → full sprint → ease off near the far edge, wet post-harvest paddy field, no music D041); (3) SaveVideo prefix → `test_h3_run_09j`; (4) **NEW node 160 `NKDEventCurveAudio`** (😺NKD Event Curve, pack ComfyUI-NKD-Basic-Tools — D364 doc): `guide = M Guide` (motor = acceleration), `shape = custom`, curve `[0,0.15]→[0.3,0.9]→[0.7,0.9]→[1,0.25]` (jog start → full sprint by 30% → hold → decel), `length = 124` (MUST equal the latent frame count), `fps = 24`, `strength = 0.5`; (5) **NEW node 161 `MiniMaxH3AddGuide`** (shape copied verbatim from the proven `H3_Recast_LOCAL.json` node 81) anchoring the synthesized 32 kHz guide track at `frame_idx = 0`: 136.positive → 161.positive (link 270 retargeted) → 161.positive → 126.conditioning (link 301) → 125 → decode → SaveVideo; 136.LATENT fan-out link 302 → 161.latent; 120.audio-vae fan-out link 303 → 161.audio_vae; 160.guide link 304 → 161.audio. **GOTCHA hit:** node 126's `conditioning` input still referenced link 270 (which after the splice points at 161) → the converter wired 126 straight from 136 and 161 was orphaned ("feeds no output — pruned" warning) → **fix: set 126's input `link` field to 301** — when splicing a node into a link, EVERY target input's `link` field must be retargeted, not just the links-array entry. **Validated 0 errors, 0 warnings, 24/24 nodes, `spends_credits:false`.** AUTHOR RUN ORDER: (1) 09j fresh tab → queue → sheet in `output\charsheet\`; (2) `& "E:\comfyUi_latest\ComfyUI_windows_portable\python_embeded\python.exe" "D:\models\vsCodeMcp\utilities\stage_09j_sheet.py"`; (3) C fresh tab → verify 25/1.0/euler → queue; (4) `test_h3_run_09j_sheet` fresh tab → queue → judge: identity+kit held across the clip? acceleration visible where the curve is high? turnaround consistency in motion? (5) send outputs. **NKD curve tuning (author: "predict when he runs fast"):** the curve graph on node 160 = action intensity over time; move the `[0.3, 0.9]` point earlier/later to shift the sprint onset; the node's `preview` output renders the curve as frames to stack under the clip. P Guide = discrete footstep thumps (binary); M Guide = acceleration hum (what's wired). **D374 recorded.**

---

## 2026-12-05 — `09j_QWEN21_JAISAL_sheet.json`: frozen-prompt bypass (node 600) + `C_CCS_JAISAL.json` stale-canvas verdict

**09j frozen prompt (author: "cant we simply copy this and paste and keep it common … reduce prompt generation time"):** the sheet's prompt chain was `555 Character Sheet Prompt Maker subgraph` (architect system prompt → StringReplace `{{name}}`→JAISAL → `ThinkingLLM_QwenVL_GGUF_Advanced` node 549 on `[local] Qwen-Image-2.1-PE-I2I.Q4_K_M.gguf`, temp 0.95, max_tokens 32768) → 558 PreviewAny → **459 "Image Edit (Qwen Image 2.1)" slot 0** (link 985). 459 internal = KSampler [seed 0, fixed, 25 steps, cfg 1, euler, simple, denoise 1] + UNET `qwen_image_2.1_bf16` + CLIP `qwen3vl_8b_fp8_scaled` + VAE `qwen_image_2.1_vae_bf16` → VAEDecode → VAEDeGrid. `utilities\patch_09j_frozen_prompt.py`: new top-level node **600 `PrimitiveStringMultiline`** carrying the author-pasted 9258-char 10-section sheet expansion (10 sections: canvas/palette, metadata column, hero view, turnaround row, action panel, silhouette study, expression study, detail grid, typography discipline, identity-preservation + negatives) → new link **999** → 459 slot 0; link 985 removed (558's output unlinked); PE maker chain 555→558 KEPT (regenerate + preview for the next character; the sheet is now deterministic on the frozen text). `last_node_id` 600 / `last_link_id` 999. **Validated `valid:true`, 0 errors, 23/23 nodes, `spends_credits:false`** (only warning = pre-existing orphan node 485 ImageResizeKJv2). **WHY: PE at temp 0.95 re-derives the spec every run = run-to-run turnaround quality variation + ~minutes per run; freezing kills both. Frozen text is tied to this ref (3-panel grid) + kit — swap ref/kit → regenerate PE once and re-freeze. Clothing in the frozen text = tiles 4-5 (fabric weave, track pants); the flat-lay clothing panel line lives only in node 555's input prompt (PE path) — author decision to add it to the frozen text.**
**C_CCS_JAISAL stale canvas (author: "i dont think u understood the assignment"):** 11:47 screenshot = generator showing `[42, 1, "euler", "simple", "simple"]` (seed 42 ✓ but 步数=1, CFG=euler, 采样器=simple red) while the file on disk carries `[42, 25, 1.0, "euler", "simple"]` + all 5 widget markers, mtime 11:19:48 (my last patch; never UI re-saved) → the tab is a **stale in-memory canvas** from the pre-marker window. Generator source (`CharacterCardGeneratorSingle`, `simple_nodes.py` L292) = plain INT seed, **no `control_after_generate`** (hidden-widget theory ruled out). Frontend v1.58.5 CRDT store (`widgetOrderForValues`): values map over the server widget order skipping linked widget inputs → a fresh canvas maps the file 1:1 correctly. **Author action: close the C tab, open fresh, verify 步数=25 / CFG=1.0 / 采样器=euler, then queue.**
**Strategy frame (author's, confirmed):** the frozen-prompt 09j run is the test — Qwen 2.1 handles turnaround + clothing well → sole sheet source (MiniMax needs 1 ref/character); else A/B sheet + separate clothing workflow (2 refs).
**09j FINALIZED 12-05 15:0x (author: "i still see the silhouette and the turnaround is not as big as we need … we can get some space if we remove silhouette right?"):** frozen text (node 600) edited in place (`session_tmp\finalize_09j_sheet.py`, backup `09j…json.pre_final.bak`): (1) section 6 SILHOUETTE STUDY + Zone E DELETED (six zones; D369 verdict = no documented AI-video standard includes flat-black silhouette panels); (2) **turnaround row bigger**: Zone C y 8-30% → **y 8-45%** (~65% taller), Zone D 30-62% → 45-72%, bottom strip (expression + detail grid) → y 72-97%; (3) section 4 = "three LARGE full-body views … each figure head-to-feet spanning 85% of the panel height". Text 9258 → 8659 chars, sections renumbered 7-10 → 6-9. **Validated 0 errors 19/19** (only pre-existing orphan-485 warning). NO ComfyUI restart needed — files load from disk per tab open; close the 09j tab, open fresh. **Multi-clothing = YES by design:** sheet = face ref image (node 470) + clothing specified in text (kit lines in hero/turnaround/identity sections) — same face ref + different clothing text = a different sheet; H3 gets the sheet matching the scene's appearance state (D369 "appearance change = separate sheet"); a kit-flat-lay as a 2nd image ref = bigger rewire (09j subgraph takes 1 image input) — only if text-specified clothing proves insufficient in the H3 test. **Sheet workflows FINALIZED (09j + C + sheet_panels_char{1,2}) — phase = environment/background.**

---

## 2026-12-05 — `sheet_panels_char{1,2}.json` (Jaisal Cut CHARACTER MASTER SHEET — 5-panel turnaround, JoshDaws-style; author 12-05: "the important thing is to get started")

**Purpose:** the character-sheet workflow upgrade (author: "we dont have character sheet that has this much details") — JoshDaws "4K Reference Sheet Rule" system (see EXPERIMENTS 2026-12-05 entry): 5-panel master sheet + spec block + height ruler; the height/weight effectiveness question ("not sure whether minimax will be treating those details … we need to see") = open A/B.
**Builder:** `utilities\build_sheet_workflow.py` (deterministic; `--char char1|char2 --ref <face_ref.png>`; rebuild anytime). **Compositor:** `utilities\build_char_sheet.py` (PIL, AUTHOR RUNS: the 5 panel outputs → 3840×2160 sheet, JoshDaws layout = title + 5 labeled panels (FACE CLOSE UP / FRONT / BACK / LEFT PROFILE / RIGHT PROFILE) + NAME/AGE/HEIGHT/WEIGHT/GENDER/COSTUME spec block under the face panel + height ruler on the 4 full-body panels; `--clean` = panels-only A/B variant; `--height/--height-cm/--weight` fill the spec — height/weight default TBD = author's call).
**Chain (per file, 34 nodes / 56 links, validated 0/0):** `UNETLoader(krea2_turbo_fp8_scaled)` → `LoraLoader(krea2_identity_edit_v1_2 @1.0)` → `LoraLoader(RawGirlV3 @1.2)` → `Krea2EditModelPatch(ref_boost 4, ref_boost_a 1, fit)` (source from `VAEEncode` of the face ref; `target_latent` = panel-1 latent) · **5 parallel panel chains** (face / front / back / left / right profile): `EmptySD3LatentImage(1024×1408)` + `Krea2EditGroundedEncode(panel instruction, grounding_px 768)` + `KSampler(10 steps, cfg 1, euler/simple, denoise 1, seed randomize)` → `VAEDecode` → `SaveImage(sheet_{char}_{panel})` · shared negative encode (cfg 1 = barely used, shape requires the link) · one queue = 5 outputs.
**Panel prompts:** D137 descriptions (char1 = wavy black hair, slim, plain black t-shirt; char2 = top bun, slim, plain white t-shirt) + "ONLY ONE person, no duplicates" (D137 duplication quirk → 5 SEPARATE chains = 5 images, more robust than one 5-in-1 image; 5-in-1 stays as a future test) + plain gray studio background.
**Face refs:** `krea2_char{1,2}_face_c_00001_.png` (c = rainy-street frontal, 2026-10-08 canonical set) — override with `--ref`.
**Validated:** both `valid:true` 0/0, `converted_node_count` 34/34, version 0.4 numeric, no `widgets_values_named`. Compositor render tested in-memory (full variant has spec ink; clean variant panels-only).
**Status:** AUTHOR RUNS (D192): open `sheet_panels_char1.json` in a FRESH tab → Queue → `output\sheet_char1_{face,front,back,left,right}_*.png` → `python build_char_sheet.py --char char1` (then `--clean` for the A/B). **A/B question:** same H3 shot with the full sheet vs the clean sheet → does the text (spec block/ruler) matter? **Knobs:** pants = "dark casual trousers" (D137 only defines the t-shirt — one-word change), RawGirlV3 @1.2 (photoreal), grounding_px 768 (lower if doubled/split compositions), panel res 1024×1408 (compositor upscales to 4K output — native-4K sheet = the separate H3-image route, D288).

---

## 2026-12-03 — `malabar_baller_profile.json` (D356 — LANE D: words-only QI2.1 T2I + BSAI PE enhancer, Malabar Baller profile)

**Purpose:** 4th profile lane — the author's "let qwen give the design from words" lane with the BSAI prompt-enhancer ("style node") doing the design-in-words expansion: `BSAI_Qwen_Prompt_Enhancer` (pack `BSAI-Qwen-Prompt-Enhancer`, internal id `comfyui_fearnworksnodes`) official-PE backend → `TextEncodeQwenImage21` → Qwen Image 2.1 T2I.
**Chain:** `UNETLoader(qwen_image_2.1_bf16)` + `CLIPLoader(qwen3vl_8b_int8_convrot, qwen_image)` + `VAELoader(qwen_image_2.1_vae_bf16)` + **`CLIPLoader(qwen3.5_9b_qwen_image_2.1_pe_i2i.int8_convrot) → BSAI_Qwen_Prompt_Enhancer.clip` (backend `Official PE (local Qwen3.5-9B)`; 42-widget shape from live object_info; `system_template`=`official_t2i`; `pe_mode`=T2I; design brief IN `prompt_text`)** → `ENHANCED_PROMPT` → `TextEncodeQwenImage21` (zero image slots = T2I) → `EmptySD3LatentImage(1024²)` → `KSampler(25 steps, cfg 1.0, euler, simple, seed randomize)` → `VAEDecode` → `SaveImage(malabar_baller_profile)`.
**Validated:** 10/10 nodes, 0 warnings, `spends_credits: false`; 1 known false-positive error (`autogrow_no_slots` on `TextEncodeQwenImage21.images` — PROVEN server-legal: `_io.py` Autogrow template `min: 0`; ComfyReel's own T2I reference trips the same error).
**Sibling lanes (same D355 spec):** `malabar_baller_profile_design.json` (A/B/C 3-way) · `malabar_baller_profile_poster_ab.json` (Krea2/QI2.1/H3 3-way) · `malabar_baller_profile_restyle_qwen.json` (superseded). 2026-12-03: all 3 siblings UNBLOCKED — their 3 CLIP files were missing from the LIVE tree (two-tree gotcha D281) → copied from the old staging tree (22.4 GB). **D358 UNBLOCK (same day, 22:1x): the Krea2 + H3-image UNET/LoRA/VAE files were ALSO old-tree-only (the CLIP copy above was not enough — `validate_workflow` passes even with model files missing, so these were invisible until a manual file audit)** → 8 more files copied old→live (34 GB): `krea2_turbo_fp8_scaled` + `minimax_h3_image_pruned_int8_convrot` (UNETs) + `krea2_lineart_v1_fp16`/`Typnosis_Krea2`/`Krea2_Cinematic_Artstyle`/`ig_tiktok_aesthetic_h3_lora_v1_500` (LoRAs) + `qwen_image_vae`/`minimax_h3_image_vae_fp16` (VAEs); **poster_ab chain C CLIP repointed** `qwen3vl_32b_minimax_h3_int8_convrot` (25.28 GB, old-only) → `nvfp4_awq` (14.61 GB, live). design chain C's `qwen_image_edit_2511_bf16` (38 GB) still old-tree-only = blocked until the E: storage analysis frees space (E: free now 4.5 GB). Runtime-readiness audit: all 3 workflows = every referenced model present except chain-C's 38 GB UNET.
**Status:** AUTHOR RUNS (D192). Output: `output\malabar_baller_profile_*.png`.

## 2026-12-03 — `malabar_baller_profile_h3styl3.json` (D359 — LANE E: H3 image + Ashmotv style-transfer LoRA + style ref + Kerala map ref, Malabar Baller profile)

**Purpose:** the author's "try the video style-transfer LoRA for image" experiment (plasm0 X-find) + a profile candidate: `MiniMaxH3ImageConditioning` with TWO autogrow references — `<Picture 1>` = `malabar_style_ref.jpg` (STYLE ref: flat 2D vector poster) + `<Picture 2>` = `kerala_map_ref.png` (CONTENT ref: use its EXACT silhouette as the home-turf element) — under the Ashmotv style-transfer LoRA (trigger `Styl3_transf3r`), content = the D358 profile brief (tactics board, ball character on the map, MALABA/BALLE + shared R + arrows).
**Chain:** `UNETLoader(minimax_h3_image_pruned_int8_convrot)` → **`LoraLoaderModelOnly(Style_transfer_v1.1_AIToolkit_step1600 @ 1.0)`** → `KSampler(6 steps, cfg 1.0, euler/simple, denoise 1.0, seed randomize)` · `CLIPLoader(qwen3vl_32b_minimax_h3_nvfp4_awq, minimax)` → conditioning.clip · `VAELoader(minimax_h3_image_vae_fp16)` → conditioning.vae + VAEDecode · `LoadImage(malabar_style_ref.jpg)` → `images.image_1` · `LoadImage(kerala_map_ref.png)` → `images.image_2` → `MiniMaxH3ImageConditioning(1024×1024, prompt w/ <Picture N> + trigger)` → positive×2 + LATENT → KSampler → VAEDecode → `SaveImage(h3styl3_profile)`.
**Status:** BUILT + validated **valid:true 0/0 (10/10 nodes)**; all referenced model files present in the live tree (LoRA downloaded this session). 10 nodes / 12 links, header verified (version 0.4 numeric, no BOM). AUTHOR RUNS (D192) → `output\h3styl3_profile_*.png`. Knobs: LoRA strength (1.0 → 0.7), steps (6 → 10), swap `<Picture 1>`, push more refs (`images.image_3..` = plasm0's multi-ref trick). If the LoRA shape-mismatches the image UNET → drop node 202 (conditioning-only fallback).

## 2026-11-29 — `h3image_t2i_env_pilot_vyrekai` (D288 — ADOPTED community workflow, adapted for our film)

**Source:** `vyrekai/minimax-h3-image-comfyui-workflows` (HuggingFace) — mirrored at `workflows\h3image_vyrekai\` (original `minimax_h3_image_16gb_vram.json` + adapted `h3image_t2i_env_pilot_vyrekai.json` + `MINIMAX_H3_IMAGE_PROMPT_GUIDE.md`). 38-node **ALL-NATIVE** graph (zero custom nodes) from community research (Reddit 1y3tdzk / 1y7hgrp / 1xvbwwg / 1y7jcl9 + the HF collection).

**Purpose:** H3-IMAGE side of the Krea2-vs-H3 A/B (5 env anchors, one queue) + base for the character phase (10 dormant reference slots pre-loaded with our character files).

**Chain:** `UNETLoader(minimax_h3_image_pruned_int8_convrot)` + `CLIPLoader(qwen3vl_32b_minimax_h3_nvfp4_awq, type=minimax)` + `VAELoader(minimax_h3_image_vae_fp16)` → **`MiniMaxH3ImageConditioning`** (VAE plugged in — "without it the face and the room drift"; width/height from `ResolutionSelector`) → `ConditioningZeroOut` (no negative) → **`RandomNoise` + `CFGGuider(1.0)` + `BasicScheduler(simple, 6, 1.0)` + `SamplerLCM(1.1→0.9, 0.0)` + `SamplerCustomAdvanced`** → `VAEDecode` (normal, 16 GB+) → `SaveImage`.

**Our adaptation (5 surgical edits):** ① `ResolutionSelector` = **`21:9 (Ultrawide)` @ 16.0 MP** (≈6272×2688, multiple 32) ② ref slots 41-50 **dormant (mode 2)** with `FACEFRONTAL_JAISAL_a` / `FACEFRONTAL2_ZIDANE_c` / `jaisal_face_locked` / `zidhan_face_ref` / `char{1,2}_sheet` pre-loaded in the dropdowns ③ new **`PixaromaPromptEach` node 200** (same 5 anchors as the Krea2 pilot) → `ComfySwitchNode.on_false` (link 7 repointed) = ONE queue → 5 plates ④ `SaveImage` prefix **`h3i_env`** ⑤ PE chain (`qwen3.5_9b_w4a8_gptq` + `TextGenerateV2`) wired but switch OFF (round 1).

**Sampler doctrine:** LCM s_noise 1.1→0.9, 6 steps, cfg 1, simple, no negative — the model is distilled for 6 steps; community consensus: LCM > euler for H3-IMAGE. Native 16 MP generation = the "more pixels" answer (not upscaling small images).

**Validated:** 0 errors / 0 warnings, `converted_node_count` 28 (= 39 nodes − 10 bypassed ref slots − 1 MarkdownNote), `spends_credits: false`. **Supersedes** `h3image_t2i_env_pilot_local.json` (9-node hand-built chain — kept as minimal reference). Paste file: `utilities\h3image_pilot5_prompts_paste.txt`.

**Next improvement:** character phase — flip a ref slot to mode 0 + wire it + `<Picture N>` tags in the prompt; round 2 = PE ON; quality pass = civitai 2924512 upscaler batch.

## 2026-11-19 — WORKFLOW TRIAGE: flat 207-file dir → `movies/<stage>/` (92 reusable, all models) + `special/` (110 one-offs)

**Context:** user: "there are lots of other workflows which is reusable and production pipeline… dont limit only for krea2. check for other models, experiments… i dont want the workflows folder to pile up, lets check and keep the reusable ones, and the special ones, redundant once we can remove."

**Method:** `session_tmp\workflow_inventory.py` scanned ALL 576 workflow files (canonical dir + `E:\minimax_workflow` staging) → per-file node-type signature + referenced model files (`session_tmp\workflow_triage_inventory.tsv`) → classified by **pipeline stage × model**. Executor: `session_tmp\workflow_triage_exec.py` (explicit lists, missing-file reporting, leftover check).

**Result (canonical `E:\comfyUi_latest\...\user\default\workflows\`):**
- `movies\sheets/` (30) — char sheets, ALL models: Krea2 (t2i/3-view/kit/frontal + batch PixaromaPromptEach + PE3 prompt-expansion), H3 (wide/fizgig/patreon/2-stage with Gemma4 TextGenerate), Qwen-Image-2.1 (PE-I2I GGUF composite, multi-angles QWEN_click, face i2i), VNCCS PoseStudio.
- `movies\identity/` (5) — Krea2 identity-edit v1.2 + batch rig · H3 FaceRefine auto/manual (face_yolov8m) · Zuanfilm face detailer (H3FaceStitch).
- `movies\motion/` (21) — H3 R2V + turbo · FastH3 omni · HyperFlow · seamless 15s/30s · BG-swap (fused refdelta + latent upscaler) · camera v20 · sam 2-char cinematic · recast · char-swap v1.1 FRO + v1.5 mask · pika H3 flex ×6 · viggle remake ×2.
- `movies\image/` (17) — H3 image (t2i-cine/20MP/pose-ref ×2) · Krea2 duo 2-char ×4 · quad 4-char ×5 · raw-bf16 recipe · 2-pass i2i ×2.
- `movies\grade/` (9) — **Zuanfilm Retrolab** (B&W emulsion + grain = 1950 grade; ektachrome = 2026 filmic) · seedVR2 ×4 (P6 2K master) · person-removal ×2 · RTX Post VFX · RIFE interpolation.
- `movies\world/` (2) — `world_pano_angles` (LC 360 View geometry layer) + `h3image_world_shot`.
- `movies\audio/` (3) — TTS_Suite ×3 (D041-clean: no music).
- `movies\utility/` (5) — sheet composite · SDPose ×3 · birefnet logo-transparent.
- `special/` (110) — char-specific (k2f S1–S6 oneclick ×2 sets, k2f scene sets, movie-shot 16x9 recipe variants, char-LoRA cine scenes, film tests, boar-grave, opencast, logo-fists) · test matrices (ABCD ×8, krea2_ab ×4, fair ×2, charlora ×2, mu/control/raw_qtest, face_lock ×7, v91 datasets ×4, lora-stack, vdn benchmark, sol_h3 ×2 [needs sol weights], viggle API-format ×2, 1-Click-Klein9b, H3-Contest base, Fizgig template, NativeAudio-MusicVideo [D041 — other content only]) · LoRA training (dataset ×3 + prograde + 1click, train_lora ×2, test_lora ×4) · intro-era (clussy_origin_story, ChatterBox voice).

**Deleted (redundant):** 11 `.bak` files (every one a pre-change backup of a live file) + top-level `krea2_identity_edit.json` (SHA256-identical duplicate of the `movies\identity\` copy).

**Mirror:** `workflows\movies\<stage>\` (92 files) — `resync_workflows.ps1` rewritten directory-based (`robocopy /MIR` on the `movies` subtree; old 52-file flat curated list retired). `special/` intentionally NOT mirrored (repo rule: one-shot tests never committed). Full record: `docs\WORKFLOW_TRIAGE_2026-11-19.md`.

**Promotion rule:** a `special/` file that later proves reusable → move to `movies\<stage>\` → enters the mirror on next resync. **`E:\minimax_workflow` staging untouched** (user's download area; download-dependent items out of scope until 11-24).

---

## 2026-11-19 — `movies/` folder: reusable movie-production workflows (1 NEW + 2 REUSE; user: "how many workflows… i dont want to spam… think like a senior engineer… reusable workflows for any movie production under one folder")

**Context:** Episode 1 bible v2 (`episode1\00–07` + v4 script) is complete — `07` = assembled paste-ready prompts for EVERY character (K01–K12 kids, R01–R03 Rockstar + team shots, A01–A04 adults, X01–X02 extras, P01–P11 1950 players, S01–S13 1950 supporting). User ask: a reusable workflow where they just copy-paste prompts from the guide. Senior-engineer constraints: NO workflow spam (lesson from the intro-video era), organized under ONE folder, local-only until 11-24 (minimal network).

**Built:** `E:\comfyUi_latest\...\user\default\workflows\movies\` (repo mirror `D:\models\vsCodeMcp\workflows\movies\`):
1. **`krea2_char_sheet_t2i.json` (NEW)** — the one character-sheet rig: UNET `krea2_turbo_bf16` · LoRA `krea2_turbo_3step_rank_64` @1.0 · CLIP `qwen3vl_4b_fp8_scaled`/"krea2" · VAE `qwen_image_vae` · KSampler `[0,"randomize",3,1,"euler","simple",1]` (t2i) · EmptyLatentImage **896×1152** default (3:4 anchor). ONE text node (CLIPTextEncode) = the paste point for `07` prompts (pre-filled = K01 RAYYAN face anchor). Per character: **FACE ANCHOR 896×1152 (3:4)** / **KIT SHEET 896×1344 (2:3)** / **TEAM 1344×768 (16:9)** — change the two size numbers + SaveImage prefix `e1_<id>_<name>_<anchor|kit>`; queue 2–3 seeds per shot; then face-lock with `krea2_identity_edit.json`. MarkdownNote node = the runbook (run order per 07, 1950-stay-colour rule). **Verified: validate 0/0, converted 10/10, version float 0.4, zero warnings.** All models local, no downloads.
2. **`krea2_identity_edit.json`** — COPY of the proven v1.2 face-lock (ref_boost 4.0). Reuse, no new build.
3. **`Zuanfilm_Retrolab.json`** — COPY of the user's 11-19 14:06 download (from `E:\minimax_workflow\production_experiments\`) = post-process node `ZuanfilmRetroLab` (colour/B&W emulsion, grain, halation, bloom, light leaks, solarization, white balance, anti-AI, noise, vignette, soft focus, exposure) → ImageCompare + SaveImageAdvanced. **GAP: the `ZuanfilmRetroLab` pack is NOT installed** (grep of all custom_nodes + live node search = 0) → one-time small pack clone + ComfyUI restart; USER DECIDES (minimal-network until 11-24; third-party code consent).

**REUSE (not copied yet):** the MOTION stage = existing `video_minimax_h3_r2v+turbo.json` — copy into `movies/` when we reach it. **OUT OF SCOPE until 11-24 (download-dependent, per user):** `E:\minimax_workflow\consistent_environment`, `sol_h3_weights`, `NVlabs-Sana-sol-engine`, anything model-download-dependent.

**Next:** user opens `movies\krea2_char_sheet_t2i.json` in a FRESH tab → queue 2–3 seeds for Rayyan's anchor → pick best → identity-edit lock → kit sheet → next character (Alan → Govind → …).

---

## 2026-11-16 — `world_pano_angles.json` (3 nodes) — THE GEOMETRY LAYER: 360° angle sets without hallucinated geometry (user: "i dont see any panorama makers, or world makers" + the "We Open Sourced World Generation" video = Mickmumpitz's **Panorama Stickers**, the Higgsfield winner we already had installed from 11-11 as `custom_nodes\ComfyUI-Panorama-Stickers`)

**Context:** the user challenged whether the H3 reference-anchor world rig is the ideal way to do location consistency. Answer: it is the **APPEARANCE layer** (character + same-angle world at max detail); the Panorama-Stickers chain (verified live: `PanoramaStudio`, `PanoramaSeamPrep`, `PanoramaPreview`, `PanoramaStickers`, `PanoramaCutout`, `MoGePanoramaInference`, `LC 360 View 🧭` — all 8 nodes loaded on :8188) is the **GEOMETRY layer**. They STACK: the H3 2:1 ERP panorama is the geometry layer's Sky input; the H3 shot rig is the Studio's "fix the shot, put it back where it was" model. For short-form content (kids' short app, D135) the Stickers chain alone is the complete world pipeline.

**New workflow built + validated:** `world_pano_angles.json` — 3 nodes: LoadImage (`world_bridge_pano.png`, the 2:1 equirectangular master from the H3 PANO pass) → `LC 360 View 🧭` (Kijai MaskMaker) → SaveImageAdvanced (prefix `world_bridge_angles`). LC 360 View projects FLAT views from the same panorama pixels — zero re-derivation: `yaw` 0 = pano centre (+ = right), `pitch` + = up (−3..−6 = seated-camera tilt), `fov` 70; the `views` box takes a set at once (`name: yaw, pitch, fov` per line): pre-filled `hero: 0, -4` / `left bank: -70, -4` / `right bank: 70, -4` / `up mist: 0, 15, 55` → 4× 1920×1080 batch. `close_seam=true` blends an imperfect ERP's left/right edges (proper fix = `PanoramaSeamPrep` + seam-band inpaint). **Widget-shape audit (the 11-16 rule):** `lc_360_view.js` addWidgets ONE button ("➕ Add this view to views") with `serialize = false` + a DOM viewer widget also `serialize: false` → file `widgets_values` = exactly the 7 server widgets `[yaw, pitch, fov, width, height, views, close_seam]` in object_info order, no hidden control widget. **Verification:** `validate_workflow` 0/0, converted 3/3, zero warnings · real-frontend wire check **2/2 links** (screenshot `wirecheck_angles.png`: N: 3 [3], both wires, LoadImage "Image failed to load" = EXPECTED until the pano exists) · `version` = JSON number `0.4` (float). Builder: `session_tmp\build_world_angles.py` (clones the native LoadImage/SaveImageAdvanced shapes from `h3image_world_shot.json`). **STAGE-1 CHANGE:** the PANO pass now has TWO width/height variants — 3392×1184 (21:9 cinematic, appearance layer) AND **4096×2048 (true 2:1 equirectangular, geometry input)**. `docs/WORLD_CONSISTENCY.md` rewritten: Stage 2 = Tier 1 geometric (this rig) / Tier 2 H3 re-derivation (fallback only); Stage 4 gains the `PanoramaStudio` keyframed-camera video route (R2V stays the default for character takes). **USER NEXT:** PANO pass at 4096×2048 → save `input\world_bridge_pano.png` → queue `world_pano_angles.json` → compare geometric angles vs the old H3 re-derivation.

---

## 2026-11-16 — `h3image_world_shot.json` (13 nodes) — WORLD/LOCATION-CONSISTENCY RIG + the WORLD BOOK system (user: "location consistency, scene consistency… panorama view… feed to minimax for video")

**New workflow built + validated:** `h3image_world_shot.json` — a byte-level clone of the verified `h3image_pose_ref_simple.json` (same 13 nodes, same 15 links, same H3-Image Kijai 6-step stack), with the pose LoadImage replaced by a **WORLD reference** LoadImage: `image_0` = face (identity, `jaisal_face_frontal.png`) · `image_1` = location panorama (`world_bridge_pano.png`, placeholder until generated) · `image_2..4` free (pose ref / 2nd world angle / style seed). Prompt template = character + action + "The location is EXACTLY the second reference image: same architecture, same railings, same river, same props, same light" + `[SCENE]`. Save prefix `h3image_world`. Two passes in one rig: **PANO** (face unwired, prompt = location bible + "empty scene, no people", 3392×1184 21:9) and **SHOT** (face wired, 2560×1440). **Verification:** `validate_workflow` 0/0 + converted 13/13 · UI wire check in the real frontend = **15/15 links** (screenshot `wirecheck_world.png`: all nodes wired, face preview renders, world LoadImage "Image failed to load" = EXPECTED — the panorama doesn't exist yet) · `version` = JSON number `0.4` (float — the 11-16 rule). Builder: `session_tmp\build_world_shot.py`.
**THE WORLD BOOK system (docs/WORLD_CONSISTENCY.md):** location consistency = one canonical **master panorama per location** (single source of truth) + a fixed **location bible** (6-8 verbatim lines: architecture, props, materials, light, weather, palette — the character-bible discipline applied to worlds) + an optional **angle set** (2-4 views, because one panorama = one camera angle and other angles re-derive geometry) → SHOT STILLS via this rig (face + world [+ pose] refs) → VIDEO via the existing H3 R2V rig (shot still = first frame, face = identity, panorama = world anchor, D017/D020 2-3-ref rule) → side-by-side continuity QA against the bible's signature lines. Krea2 i2i denoise 0.3 = surgical reframe/crop with the world frozen; VNCCS = pose-only tweak on the finished still (user's confirmed split: H3-Image = max-detail cinematic shot, VNCCS/pose = position tweaks). Multi-person is orthogonal (one face ref per character, world refs shift up the slots). **USER NEXT:** queue the PANO pass for LOC-A (the bridge) → pick a take → save as `input\world_bridge_pano.png` → SHOT pass → R2V.

---

## 2026-11-15 — Pose quality: VNCCS drop on selected poses + the H3-Image pose-ref route (user: "trying with vncc utils, quality issue when we select few poses — other workflows? pose image one? we need high quality")

**Problem:** in the VNCCS PoseStudio rig (`VNCCS_PoseStudio_QI2.1_REFERENCE.json`), quality drops on some selected poses. **Likely cause:** the rig runs the pose-specialized LoRA `VNCCS_QI2_PoseStudioV1` @1.0 — LoRAs are strong inside their training pose-distribution and degrade on poses outside it (extreme angles / unusual hands / partial keypoint coverage). Secondary cause: sparse pose-render input → QI2.1 must re-derive the body and hallucinates.

**Key finding (11-15):** THREE VNCCS LoRA versions are on disk in `models\loras\QI2.1\VNCCS\` — `VNCCS_QI2_PoseStudioV1` (0.15 GB, what the reference rig is pinned to) + **`VNCCS_QI2_PoseStudioV1.1`** + **`VNCCS_QI2_PoseStudioV2`** (0.15 GB each) — the two newer versions are UNUSED. **Immediate zero-cost A/B (user, in the UI): on the same failing poses, swap the LoRA name widget V1 → V1.1 → V2, same seed — if V2 covers more pose diversity it's the quality fix without any rebuild.**

**New workflow built + validated 11-15: `h3image_pose_ref_cine.json` (34 nodes) — THE "POSE IMAGE ONE" ROUTE, high-quality leg.** Built by `session_tmp\build_h3image_pose_ref.py` as a copy of `h3image_20mp_cine.json` (author baseline kept as `*.preposeref.bak`):
- **What it does:** H3-Image (`MiniMaxH3ImageConditioning` node 61 natively takes **5 ref images** `image_0..4`) composes a full character IN a pose from TWO refs — `image_0` = character/face ref (identity), `image_1` = pose ref (body position). This is the 11-12 decision "H3 pose control = pose REFERENCE IMAGES, not skeleton input" applied to H3-Image, and it's the same architecture as civitai 3045966 (FoxFurEssence's all-in-one H3-Image+Pose-Studio) — **but ours runs fully local, no civitai click needed** (model already on disk).
- **Changes from the author's file (4):** ① node 88 LoadImage → `jaisal_face_frontal.png` (titled "CHARACTER reference (image_0)") ② NEW node 96 LoadImage (exact native shape of 88) → `jaisal_3_running.png` (titled "POSE reference (image_1)") ③ link 254: node 96 → node 61 `images.image_1` (was null; `last_link_id` 253→254) ④ node 13 prompt = Jaisal identity anchor + "EXACTLY in the pose of the second reference image… keep the face EXACTLY like the first reference image" + `[SCENE: …]` template (Zidhan: swap both LoadImages to `zidane_face_frontal.png` + a Zidhan pose image).
- **Models (all on disk):** UNET `minimax_h3_image_pruned_int8_convrot` (19.54 GB) · VAE `minimax_h3_image_vae_fp16` (1.09 GB) · CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` (14.61 GB) · Kijai sampler `SamplerLCM` s_noise 1.10→0.90, 6 steps, cfg 1 · 21:9 @ 16 MP default (ResolutionSelector 14).
- **Pose-ref sources (no OpenPose render needed for the first test — character-in-pose images already in `input\`):** `jaisal_3_running.png` (running) · `jaisal_5_jump.png` (jump) · `jaisal_2_closeup.png` · `jaisal_4_middle.png` (bridge) · `attitude_00004_.png` (attitude pose). Stick-figure route = OpenPose Studio render → same `image_1` slot (or save its output and load it).
- **Validation:** `validate_workflow` = 3 errors + 1 warning, IDENTICAL set to the untouched author's `h3image_20mp_cine.json` (node 11 PE-branch CLIP `qwen3.8_27b_w4a8` not on disk — branch is OFF by default · node 13 Primitive widget artifact · node 91 dead `Fast Groups Bypasser (rgthree)` pruned) → **zero new errors introduced by the build**. `spends_credits: false`.
- **How to run (D192 — user queues):** fresh tab → queue → check: face = Jaisal (not a new face) · pose matches the pose ref · detail at 100% zoom vs the VNCCS output of the SAME pose. Swap the `[SCENE]` text for the target scene.

**PE-TRAP DISCOVERED + CINE FILE SLIMMED (11-15 ~16:25, user: "that workflow is messy, it took LOTS OF COMPUTING POWER")**: user's 16:12 run (interrupted at 463s) burned the whole budget on `Generating tokens: 1402/8096` @ 3.3 it/s ≈ 40 min + 14.6 GB `MiniMaxH3TEModel_` (Qwen3VL-32B TE = our nvfp4 CLIP) load. **ROOT CAUSE: ComfyUI switch nodes select an OUTPUT — they do NOT stop the unselected branch's upstream from executing.** The author's `TextGenerateV2` expander (node 15, `max_length` 8096, PE system prompt = xhigh-reasoning JSON-output instruction, fed by PE CLIP node 11 + face ref node 88) runs on **every queue** regardless of the "Use Prompt Expander?" `ComfySwitchNode` (121) position — the switch only picks which prompt string reaches the sampler. (The 11-11 "PE branch COLD" assumption was WRONG — cold only when the node is MUTED/DELETED, never with a plain switch.) Author's prompt chain: mode-switch 90 (T2I prompt 62 / EDIT prompt 87) → `StringReplace` 14 (user short prompt 13 inserted) → TextGenerateV2 15 → `JsonExtractString` 21 → `PreviewAny` 22 → switch 121 → conditioning 61 slot 7. **FIX (applied, `session_tmp\slim_cine_kill_pe.py`): DELETED the whole PE chain — nodes 11, 12, 14, 15, 21, 22, 62, 87, 90, 121 (10 nodes) + 13 links — and wired the user prompt (node 13, "User short prompt" = the Jaisal identity+pose template) DIRECTLY into conditioning 61 slot 7 (new link 255).** `h3image_pose_ref_cine.json` is now a straight-line 24-node pose-ref rig (loaders → face ref 88 → resize subgraph 119 → image_0 · pose ref 96 → image_1 · prompt 13 direct · width/height 92/93 ← resolution subgraph 105 → Kijai SamplerLCM 59 + BasicScheduler 30 + noise 28 + BasicGuider 29 + SamplerCustomAdvanced 27 → VAEDecode 8 → SaveImageAdvanced 86; plus previews 31/32, notes 122-124, dead rgthree widget 91 pruned). Validation = only the 2 pre-existing author artifacts (node 13 widget artifact + node 91 unknown class) → PE error gone, `spends_credits: false`. **RULE (new): a ComfyUI `ComfySwitchNode`/`Any Switch` never disables a branch — to truly kill a branch, DELETE or MUTE its upstream nodes. Never trust an "enable feature X?" switch to save compute.** Also: the completed `ComfyUI_00019_..00023_` outputs (14:21-15:35, DEFAULT prefix) are NOT from any H3-Image file (ours use `h3image20_cine`/`h3image_pose_simple` prefixes) = some other workflow's runs. **WARNING: `h3image_20mp_cine.json` (author's untouched original) still carries the PE trap — never run it; use the slimmed cine file or the simple file. Re-add PE later = copy nodes back from the author original (or `*.preposeref.bak`).**

**EXTRACTED-POSE REUSE LOOP WIRED + GALLERY INVENTORY (11-15 ~21:50, user: "how do we get the pose image? i want the reverse as well… with vncc utils we can generate random images with different pose… how effectively we can reuse things")**: user's thought process CONFIRMED as the standing architecture — the SDPose extractor OUTPUT (colored stick-figure on black, e.g. `ComfyUI_00024_.png` 1024²) IS a valid `image_1` pose ref: H3-Image reads the pose geometry from it (purest pose-only blueprint — zero identity/clothing bleed vs character-in-pose images). **Wired:** `output\ComfyUI_00024_.png` → copied to `input\pose_dwpose_00024.png` → set as `image_1` in BOTH `h3image_pose_ref_simple.json` + `h3image_pose_ref_cine.json` (next run = extract→generate→reuse end-to-end). **Confirmed on disk:** ① official SDPose utility workflows PRESENT (`utility_sdpose_ood_image_to_pose.json`, `utility_sdpose_ood_video_to_pose_map.json`, `utility_sdpose_multi_person_video.json` — user ran them 11-15; the 14:21-15:35 `ComfyUI_00019-24` outputs = these default-prefix runs, NOT H3-Image files) ② **OpenPose Studio ships 43 preset poses** in the pack's `poses\` folder (running/walking/jumping/sitting/seiza/wariza/boxing/fighting/kneeling/pointing/standing/dynamic/duo-holding-hands/… + `dev\` stickman formats) — THE pose gallery we already have; any folder can become a gallery via Settings → `openpose_poses`. **Reuse loop (docs/POSE_GALLERY.md "The REUSE LOOP"):** any image/video → SDPose extractor → stick-figure → [OpenPose Studio tweak] → `input\pose_<name>.png` → H3-Image (pose=`image_1` + face=`image_0`) OR VNCCS (LoRA route) → character-in-pose output = THREE assets: scene still (→video) + pose ref for the OTHER character (identity swaps, pose transfers) + re-extractable pose (→gallery). **"With LoRA?" = NO for H3-Image (refs only); the LoRA route = VNCCS/QI2.1.** **UI WIRE ISSUE — RESOLVED 11-16 (user: "still doesnt have the nodes linked… i dont know why youre keep on repeating the same mistake"):** ROOT CAUSE FOUND + PROVEN + FIXED. **The `version` field was the JSON STRING `"0.4"` instead of the NUMBER `0.4`.** The 0.45 frontend graph library's `configure` branches on strict `e.version === .4` (numeric compare); a string `"0.4"` falls into the LEGACY link path, which builds links via `LLink.create()` (expects OBJECT-form links `{id, origin_id, …}`) while the file carries ARRAY-form links `[id, from, fromSlot, to, toSlot, type]` → every link gets `id: undefined` → first link registers, the rest are rejected (console: `Link undefined belongs to graph … cannot overwrite it.` ×14 + rgthree "corrupt linking data" warning) → graph loads with ALL 13 nodes but **ZERO wires** — exactly the user's "NOTHING WIRED" (and it is NOT a cache/stale-tab problem; it is deterministic from the file bytes). **Proof chain (all in the REAL frontend at :8188 via headless Playwright harness `session_tmp\ui_wire_check.py`):** ① string-version file = 0/15 links, numeric-version twin (cine) = 25/25 ② data reaching `graph.configure` verified INTACT (15/15 links, ids correct) → drop is inside the graph library, not the validation pipeline ③ manual `node.connect()` after load succeeds on every socket (sockets/types fine — only the loader's link-creation path was broken) ④ `version` flipped `"0.4"`→`0.4` (one character of quotes) → **15/15 links connected + screenshot: all nodes wired** (UNET→scheduler→guider→sampler chain, CLIP/VAE→conditioning, face + stick-figure LoadImages→image_0/image_1). **Also debunked along the way:** link-id/node-id collisions are NOT a cause (author files with collisions work; renumbering simple's links 1-15→100-114 changed nothing — the renumber is kept anyway as good hygiene) · `last_link_id`/counters fine · node shapes fine. **Scan of all 100+ workflow files:** the ONLY file with string `"0.4"` was `h3image_pose_ref_simple.json` (now fixed); 45 author files carry string versions like `"7.8"`/`"1.0"` and WORK (consistent legacy handling — do NOT touch them). **PERMANENT RULE → AGENTS.md build checklist:** machine-built files MUST use JSON NUMBER `0.4` for `version` (verify `type(...) is float`), never the string. **USER:** fresh tab → `h3image_pose_ref_simple.json` → the canvas now shows all 15 wires → queue → expect Jaisal in the extracted DWPose running pose (`pose_dwpose_00024.png`).

**SIMPLE VARIANT BUILT + VALIDATED 11-15 (user: "lots of bypassed items — keep a simple one?")**: `h3image_pose_ref_simple.json` (13 nodes, **0/0 valid**, zero bypasses, zero custom packs) — the minimal pose-ref graph: UNETLoader `minimax_h3_image_pruned_int8_convrot` · CLIPLoader `qwen3vl_32b_minimax_h3_nvfp4_awq` (type `minimax`) · VAELoader `minimax_h3_image_vae_fp16` · 2× LoadImage (`jaisal_face_frontal.png` = `image_0` identity, `jaisal_3_running.png` = `image_1` pose) · `MiniMaxH3ImageConditioning` (prompt = Jaisal identity anchor + pose instruction, **2560×1440 default** — matches the 16:9 pose images; bump to 3840×2160 for finals) · Kijai path `SamplerLCM` [1.1, 0.9, 0] + `BasicScheduler` [simple, 6, cfg 1] + `RandomNoise` [77, fixed] + `BasicGuider` + `SamplerCustomAdvanced` · VAEDecode · `SaveImageAdvanced` (avif/sRGB/crf18, prefix `h3image_pose_simple`). Built by `session_tmp\build_h3image_pose_ref_simple.py` (node shapes copied verbatim from the cine file) + `patch_simple_guider.py` (added the missed guider→advanced link 15). **The author's "bypassed" items in the cine file are NOT junk — they are A/B TEST PATHS**: T2I mode (no-pose-image leg), PE caption-expansion branch (OFF by default), dual sampler path (stock euler vs Kijai), latent-upscale subgraph. **Keep BOTH files: simple = daily pose testing · cine = A/B + 20 MP finals.** **PE-CLIP fix (cine file):** the validator error `qwen3.8_27b_w4a8.safetensors` missing = the author's optional PE model (branch OFF by default → never loads — the file ran fine without it all along). **Repointed node 11 to the nvfp4 CLIP already on disk** (type `minimax`) → error gone, zero downloads; if the PE switch is ever flipped ON it works with our CLIP. If the author's EXACT 27B PE behaviour is wanted later, that model is a community quant (~15 GB, hunt on HF then — storage policy: not now).

**Ranked routes for high-quality pose→character (all local, zero new downloads):**
1. **`h3image_pose_ref_cine.json` (NEW — above)** — best quality ceiling (H3-Image >> QI2.1 for full-body from sparse refs); face ref + pose ref composition.
2. **VNCCS V1.1 / V2 LoRA A/B (30 s, one widget each)** — if the newer pose-LoRA covers the failing poses, the rig stays as-is (fastest, QI2.1 stack).
3. **`qwen21_face_test.json` rig WITHOUT the VNCCS LoRA (or @0.5)** — diagnostic A/B: isolates whether the LoRA itself causes the drop (no-LoRA + identity-anchor prompt + pose image ref). If no-LoRA wins on those poses → LoRA distribution problem; keep the LoRA only where it helps.
4. **`krea2_identity_edit.json` v1.2 (ref_boost 4.0)** — the proven face-lock tool; take a good character image → identity-edit into the new pose (pose from prompt + ref). Best FACE fidelity; pose control looser — for hero/sustained poses, not dynamic action.
5. **Stage ④ (after a posed still is locked):** pose image → action-pose slot of `minimax_h3_sam_r2v_2char_cinematic` + explicit motion job (2-anchor pattern, D020) — for VIDEO.

**Watch:** civitai 3045966 all-in-one (H3-Image+Pose-Studio) remains a user-browser item — now OPTIONAL (our local route 1 supersedes it for stills).

---

## 2026-11-14 — TEST QUEUE REFERENCE — the 4 tests + Viggle-Remake (LIVING DOC: user asks questions about a workflow → answer in chat + update its entry here; user re-checks from this block)

Plain-English "what are we trying to achieve" per workflow. All files in `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows`. Models all in `E:\ComfyUI_windows_portable\ComfyUI\models`.

### ① Multi-character replacement with selection

**Goal:** take a SOURCE VIDEO and replace its actor(s) with our characters (Jaisal/Zidhan) — the original motion, camera and scene stay; only the people change. "Selection" = **SAM3 masks** — the model auto-detects the person(s) in the video and the mask decides WHO gets replaced (that's the selection part; no hand-painted mask needed).

1. **`minimax_h3_sam_r2v_2char_cinematic.json`** (82 nodes) — **the main one, FIXED + validated 11-14 (valid:true)**
   - **What it does:** source video (node 153, currently placeholder `boar_grave_talking_camref.mp4`) → SAM3 detects the people → H3 **FL2VA** (first-last-video-audio) re-renders the clip with YOUR characters in their places → 124 frames @ 1344×768 → RTX Video SuperRes ×2 → out prefix `H3/r2v`.
   - **Why 4 images:** FL2VA has **NO starting frame** — "the 0.00-second mark is composed by combining the references" (note 224). The 4 = **2× identity** (who: `image_enhanced_…00026` / `…00042` = author's woman/old man) + **1× action-pose** (`action_pose_variation_…` = body position) + **1× facial-angle** (`facial_angle_variation_…` = where heads point). Model composes frame 0 from these, then animates.
   - **What you change in the UI:** ① 4 LoadImages → Jaisal + Zidhan refs (identity) + a pose ref + a face-angle ref ② the two text nodes `'woman in coral blouse'`/`'old man'` → our descriptions (D137: Jaisal = wavy black hair, black tee; Zidhan = top bun, white tee) ③ node 153 source clip + `start_time` (currently 5 s) ④ the omni-prompt node (author's demo text → your scene, `<Subject 1>`/`<Subject 2>` structure).
   - **Check:** both identities hold · **no face-swap between the two** · SAM masks picked the right people · source motion/camera preserved.
   - **Models (all on disk, verified 11-14):** UNET `minimax_h3_fl2va_int8_convrot` (31.7 GB) · turbo 8-step LoRA (1.82 GB) · video VAE fp16 + audio VAE fp32 · **CLIP `qwen3vl_32b_minimax_h3_int8_convrot` (25.277 GB — the one downloaded 11-14, was the author's "heretic" variant — swapped)** · SAM3 `sam3.1_multiplex_fp16` (the selection part) · node 223 LoRA slot = `minimax_h3_character_swap_v1.0_ref2va_r64_gl` @0.0 (author's MysticXXX not on disk; disabled no-op).
   - **Author's docs:** NOT found as a post — they live INSIDE the file: 8 Note nodes (224/225/258/259/260/265/266/276 — the `<Subject N>` structure, `True`/`Fasel` keyword system, noise guidance, soundscape format).
2. **`MiniMax-H3-Character-Swap-Mask_LOCAL.json`** (32 nodes) — **single** character swap, mask-driven (ref2va stack: `minimax_h3_ref2va_pruned_fp8_scaled` + nvfp4 CLIP + SAM3) — 1 image (`char1_sheet.png` → swap for Jaisal or Zidhan sheet). The H3 leg of test ④ too.
3. **`CharSwap_v1.1_fro_LOCAL.json`** (32 nodes) — same stack as #2, the **v1.1** variant (LoRA `minimax_h3_character_swap_v1.1_ref2va_fro`) — run both, compare which swap holds identity better.
4. **`H3_Face_Refine_Auto_Select.json`** / **`H3_Face_Refine_Manual_Select.json`** (36 nodes each) — the **selection** pair: Auto = the workflow picks the face to refine itself; Manual = you draw/choose. 2 images each (`character_reference.png` + `second_reference.png`). **FIXED + validated 11-14 (valid:true, 0/0):** ① stripped 5–6 stale `MiniMax H3\` prefixes (files all on disk: fl2va_pruned_int8 19.53 GB + turbo 8step + VAEs) ② node 108 `inputs: []` → proper 2-entry widget shape (validator: "weight_dtype missing") ③ **node 108 carried `properties["Node name for S&R"] = "UnetLoaderGGUF"`** (fearnworks pack, 1 input) — author's leftover from their muted-GGUF-route experiment, contradicted the file's own note ("Wired: UNETLoader… pruned int8") → S&R removed, node is now a plain core UNETLoader. Muted GGUF loaders (node 3 `CLIPLoaderGGUF` Q4_K_M, Manual node 11 `UnetLoaderGGUF`) left as-is (muted = not loaded). `bbox\face_yolov8m.pt` / `segm\person_yolov8m-seg.pt` (H3FaceTrackCrop/H3FaceSelect face-detection weights) — NOT flagged by the validator, left as the author shipped. The 10 Note nodes (100/110/111/112…) explain the whole thing: why face-refine exists (small head-in-frame = poor faces, crop→regen low-denoise→composite), wired-vs-muted model routes, audio→lipsync wiring, and the **LoRA/steps agreement rule** (8-step LoRA → steps=8, mismatch = mush).
5. **`H3_Recast_LOCAL.json`** (22 nodes) — **recast** (from the h3-recast challenge winner): 3 images (scene + 2 face refs — `distracted_scene_retirees`/`distracted_p2_face`/`distracted_p3_face`) — up to 3 people replaced in one pass + lip pass. Subgraph-based (models inside the subgraph, not at root).
6. **`minimaxH3BackgroundSwap_v21a_LOCAL.json`** (20 nodes) — the inverse: **background** swap, characters untouched (5 images: `Flux2-Klein_00502` + `guia_1..4`).

### ② Cinematic shot in Qwen 2.1 (user's current run)

**Goal:** character sheets / cinematic stills with Qwen Image 2.1 (the t2i leg that pairs with H3-Image in the A/B).
7. **`09j_QWEN21_JAISAL_sheet.json`** / **`09k_QWEN21_ZIDANE_sheet.json`** (14 nodes each) — 3-panel character sheets per character (ref `jaisal_sheet_ref_3panel.png` / `zidane_sheet_ref_3panel.png`); subgraph-based (models inside).
8. **`QWEN_click_multiple_character_angles-v1.0.json`** (11 nodes) — multi-angle sheet from ONE image (`title_moody_00006_.png` → 8 SaveImage outputs = different camera angles).
9. **`qwen21_face_test.json`** (17 nodes) — **face/identity test** — `qwen_image_2.1_bf16` (13.25 GB ✓) + `qwen3vl_8b_fp8` ✓ + 2.1 VAE ✓ — images `jaisal_face_frontal.png` / `zidane_face_frontal.png`. **Also = the QWEN SIDE of test ④.**

### ③ H3 image details

**Goal:** fine detail (skin/fabric/eyes) in H3-Image outputs — the A/B legs + a dedicated detailer pass.
10. **`h3image_20mp_cine.json`** (33 nodes) — H3-Image 20 MP leg with the Kijai sampler (`SamplerLCM s_noise 1.10→0.90, 6 steps, cfg 1` — the community 20MP workflow's headline difference vs stock euler); PE branch off (`qwen3.8_27b_w4a8` optional 6.8 GB, not on disk).
11. **`h3image_t2i_cine.json`** (5 root nodes) — the STOCK-template H3-Image t2i leg (16 MP 21:9, PE off, NVFP4 CLIP) — subgraph-based; A/B twin of #10.
12. **`WF-H3_zuanfilm-Face_Detailer.json`** (30 nodes) — **the details pass** (from the zuanfilm Face Detailer): fl2va_pruned_int8 + turbo 4-step 768p LoRA + 2 images (`second_reference.png` + `queen-face_.png` → swap for our face ref). **Check vs #10: skin/fabric/eye detail at 100% zoom.**

### ④ H3 vs Qwen edit

**Goal:** same scene/character, edit in H3 vs edit in Qwen 2.1 — side-by-side: identity fidelity / detail / artifacts / speed. Fair A/B = **same scene X on both sides**.
13. H3 side: `MiniMax-H3-Character-Swap-Mask_LOCAL.json` (item 2)
14. Qwen side: `qwen21_face_test.json` (item 9) — same scene/character, then compare.

### ⑤ Viggle-Remake (installed 11-14 — "Viggle-Animate v2")

**Goal:** "remake any video, just ask" — recast people, swap outfits, add/remove objects, change background/weather/light — **original motion, camera, timing kept**. The 5090 route = int8 files (base+LoRA pre-merged, downloading 11-14 night: `viggle_remake_{swap,edit}_pruned_int8_convrot` 19.53 GB each).
15. **`viggle_remake_remake_swap_ui.json`** (20 nodes) — **swap** mode (recast people). As-shipped it points at the 80-GB-card bf16 stack (`minimax_h3_fl2va_bf16` + bf16 CLIP + `viggle_remake_swap_comfyui` LoRA — NOT on our machine). **Our int8 wiring (2-node change per COMFYUI.md):** Load Diffusion Model → `viggle_remake_swap_pruned_int8_convrot` · delete the LoRA loader · CLIP → `qwen3vl_32b_minimax_h3_int8_convrot` (on disk) · VAEs already correct.
16. **`viggle_remake_remake_edit_ui.json`** (20 nodes) — **edit** mode (objects/background) — same int8 swap with the `edit` file.
- Node pack `ComfyUI-Viggle-Remake` installed in custom_nodes (Keyframe Until / Conditioning / Noise nodes) — **needs ComfyUI restart to appear** · example inputs in `input/` (`remake_swap_*`, `remake_edit_*`) · test order: their examples first (sanity), then our clips · **D041: their examples carry original soundtracks — technique test, never their audio.**

---

## 2026-11-11 — `h3image_t2i_cine.json` — H3-IMAGE T2I LEG FOR THE KREA2-HYBRID A/B (built 18:55 IST, server down → validate on first restart)

Adapted from the STOCK native ComfyUI template `image_minimax_h3_image_t2i` (v0.45.0+, native nodes only — fetched from `Comfy-Org/workflow_templates`, stock copy kept as `image_minimax_h3_image_t2i.json`). Purpose: USER'S HYBRID HYPOTHESIS (11-11) — **H3-Image generates the SCENE (16 MP, better composition/lighting), then `krea2_identity_edit.json` (ref_boost 4.0, face ref from v3 sheets) swaps in the character face** — sidesteps Krea2-trained LoRAs (jaiv3/zidv3) not applying to H3-Image. A/B = (a) Krea2 t2i + jaiv3/zidv3 single pass vs (b) this leg + identity-edit pass — user runs both (D192), same shot prompt.

- **Structure:** SaveImage(9) ← subgraph `b350fbfc-…` (Text to Image (MiniMax H3 Image)) fed by `ResolutionSelector`(14) → instance W/H. Inside: UNETLoader(1) → CLIPLoader(2, type `minimax`) → VAELoader(3) → `MiniMaxH3ImageConditioning`(5, makes empty latent + W/H) → `ConditioningZeroOut`(6) → KSampler(7) `[seed 42, randomize, 6, cfg 1, euler, simple, denoise 1]` → VAEDecode(8); PE branch = `TextGenerateV2`(15, 13-widget `on` shape) + `CLIPLoader`(16, `qwen3.5_9b`) + `ComfySwitchNode`(22).
- **Adaptations (instance 23 + internals, per D019 subgraph rule):** ① `ResolutionSelector` → `21:9 (Ultrawide)` + `16.0` MP (exact enum from object_info cache; bench = ~16 MP → 6272×2688 = our cine aspect) ② instance `switch` widget → `False` (PE OFF — PE model `qwen3.5_9b_w4a8_gptq` 6.8 GB not on disk; the jo-nike 600-prompt bench ran PE-off too) ③ CLIP → `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (14.6 GB, **ON DISK** — the int8 25.3 GB variant the template names is NOT on disk; the bench author made this exact swap) ④ SaveImage prefix → `h3image_cine` ⑤ prompt = placeholder (A/B prompt pasted by user, same text fed to the Krea2 leg).
- **Sampler (distillation-fixed, do not change):** 6 steps · cfg 1 · euler/simple · denoise 1 · no negative prompt (`ConditioningZeroOut`).
- **Models:** UNET `minimax_h3_image_pruned_int8_convrot.safetensors` 19.5 GB — **DOWNLOADING (night of 11-11)** · VAE `minimax_h3_image_vae_fp16.safetensors` 1.1 GB — on disk ✓ · CLIP NVFP4 — on disk ✓ · bench-proven on RTX 5080 16 GB (dynamic VRAM streaming) → 5090 32 GB comfortable.
- **Status:** built + mirrored (`workflows\`); **validate 0/0 on first v0.45.2 restart** (server was down during build; template is native so risk is low). **GATE: UNET download must finish first.**
- **Open items:** optional PE model (6.8 GB) if prompt-enhancement proves worth it · realism LoRA `mmh3_realism_v2` (71 MB, civitai 3041489) for H3 Editor finals (civitai API blocked tonight — browser tier or user click tomorrow).

---

## 2026-11-11 — `h3image_20mp_cine.json` — H3-IMAGE 20MP / KIJAi-SAMPLER VARIANT FOR THE A/B (built 20:20 IST, server down → validate on first restart)

Fetched from the community 20MP workflow (r/StableDiffusion u/LilBrownBebeShoes, HF storage bucket `buckets/n8te0/diffusion`, 208 KB, version 0.4, last_node_id 124 / last_link_id 253). The author's key claim: "the official ComfyUI workflows for MiniMax Image are pretty bad at showcasing the model's capabilities" — his settings come from **Kijai's MiniMax testing in Discord**. Purpose: the SECOND H3-Image leg of the A/B (alongside `h3image_t2i_cine.json` = stock-template leg) — if the stock euler sampler looks weak, this Kijai-sampler 20MP variant is the fallback.

- **Sampler (the headline difference):** `SamplerLCM`(59) `s_noise 1.10 → s_noise_end 0.90` + `BasicScheduler`(30) `simple · 6 steps · cfg 1` — vs the stock leg's plain euler. A second sampler path (`RandomNoise`(28)+`SamplerCustomAdvanced`(27)+`BasicGuider`(29), `VisualizeSigmasKJ`(31)) is also in the graph via switch groups — left untouched.
- **Structure:** T2I + **EDIT dual mode** (rgthree Any-Switch nodes 90/92/93 + `FastGroupsBypasser`(91) + `ComfySwitchNode`(121) = `False` default; note 123 = "Leave only one option enabled") · edit mode loads `LoadImage`(88) (author's `Historical_31_.jpg` — swap to our H3-Image output or v3 sheet when using edit mode) · PE caption-expansion branch = `TextGenerateV2`(15) + PE `CLIPLoader`(11, `qwen3.8_27b_w4a8.safetensors` — **NOT on disk**) · `Resolution Fix` subgraphs (instances 105/119) **derive W/H at runtime** from aspect+MP via `MathExpression|pysssss` (`round(sqrt(a/b·c·10⁶)/32)·32`) · latent-upscale subgraph (instance 119, `lanczos · 512 · disabled` default) · `SaveImageAdvanced`(86, avif/sRGB/crf18) · author's Notes (122-124) kept.
- **Adaptations (5, per `session_tmp\adapt_h3image_20mp.py`):** ① CLIP(2) → `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (author's int8 25.3 GB variant not on disk) ② T2I prompt(13) → empty (hand-paste rule) ③ `TextGenerateV2`(15) `sampling_mode` on→**off** (widgets 13→3, AGENTS.md dynamic-combo rule; PE branch stays COLD so the missing PE model never loads — re-enable later by downloading the 6.8 GB PE + flipping back) ④ SaveImage prefix → `h3image20_cine` ⑤ ResolutionSelector instance(105) author's `4:3 (Standard) @ 20MP` → **`21:9 (Ultrawide) @ 16MP`** (consistent with our stock leg; flip back to `["4:3 (Standard)",20]` for the author's headline 20MP 4:3 test).
- **Models:** UNET(78) `minimax_h3_image_pruned_int8_convrot.safetensors` = **the file downloading tonight** (19.5 GB) · VAE(3) `minimax_h3_image_vae_fp16` on disk ✓ · CLIP NVFP4 on disk ✓.
- **Status:** built + mirrored (`workflows\`); **validate 0/0 on first v0.45.2 restart** (server down during build). **GATE: UNET download must finish first.**
- **Open items:** author's PE `qwen3.8_27b_w4a8` (not on disk — optional) · edit-mode ref image = author's vintage portrait (swap when used) · all-in-one Pose-Studio variant = Civitai 3045966 (auth-walled API → user browser click).

---

## 2026-11-08 — `krea2_jaisal2_cine.json` + `krea2_zidane2_cine.json` — V3 A/B TEST WORKFLOWS ("jaisal2" / "zidane2") — VALIDATED 0/0 (11:24 IST)

Built by `session_tmp\build_jaisal2_zidane2.py` as EXACT copies of the proven single-char cine rig (`Krea2_jaisal_v2_cine.json` / `krea2_zidhan_v2_cine.json` — same node ids, positions, links, header), with only 3 nodes swapped per file: node 29 `LoraLoaderModelOnly` → the v3 LoRA @1.0 · node 5 positive prompt → v3 trigger + v3 identity head **verbatim from the v3 dataset captions** · node 9 SaveImage prefix.

- **`krea2_jaisal2_cine.json`** — `krea2jaisal_v3.safetensors` @1.0 · trigger `jaiv3` · identity = "South Asian man, mid-20s, light brown skin, wavy shoulder-length black hair, thin mustache and short chin stubble, brown eyes, straight medium nose, medium lips, slim build" (verbatim from `D:\lora_training\jaisalV3_3110` captions) · black tee · saves `jaisal2_cine`.
- **`krea2_zidane2_cine.json`** — `krea2zidane_v3.safetensors` @1.0 · trigger `zidv3` · identity = "Middle Eastern man, late 20s, light brown skin, short black hair with faded sides, short dark trimmed beard, brown eyes, straight medium nose, medium lips, average build" (verbatim from `D:\lora_training\zidaneV3_3110` captions) · white tee + dark trousers (matches zidhan's look) · saves `zidane2_cine`.
- **Purpose (user 11-08):** Jaisal + Zidane are the movie's 2 characters, each with 2 LoRA versions (v2 = 1st, v3 = 2nd = "jaisal2"/"zidane2"). These two files = the A/B test: run each vs its v2 counterpart (same scene, same seed behavior via randomize) → if v3 wins, **v3 becomes the FINAL Jaisal/Zidane**, and the **v2 LoRAs become 2 SEPARATE supporting characters** in the movie (fills quad `_3`/`_4` with already-trained LoRAs — no new training; the user will share the script later to name the supports).
- **Validation:** both 0/0, `converted_node_count` = 13 = total, no pruning. Mirrored to `D:\models\vsCodeMcp\workflows\`.
- **SCENE v2 (2026-11-08, user: "try different scenary man, the same one is not good"):** the shared golden-hour street scene replaced — **jaisal2 = rain-soaked old-world lane at night** (single flickering amber lamp, wet cobblestone reflections, deep teal shadows) · **zidane2 = concrete riverfront embankment at dusk** (open river, low overcast sky, thin pale-gold horizon, distant industrial haze). Both keep the 7-section structure + moody movie tone (D024 climate rule). Build emphasis also updated per the new canon (D218): jaisal = "very skinny slim build" · zidane = "muscular build with broad shoulders" (face features verbatim). Re-validated 0/0, re-mirrored.
- **A/B VERDICT (user 11-08): "both are good"** → v3 = FINAL Jaisal/Zidane (locked, D218).
- **SCENE v3 (user 11-08 feedback on the test run):** jaisal2 (rainy lane) = **GOOD** · zidane2 (dusk riverfront) = face came out under-lit + eyes read darker than the v3 samples → **zidane2 scene replaced = BRIGHT SUNNY GARDEN** (lush open garden, bright sunny daylight, dappled canopy light, "the man's face fully and evenly lit, gentle fill, no deep shadows on the face", palette fresh greens + warm golden sunlight; identity line now says "warm brown eyes"). Lesson: **low-key scenes under-light the face and darken iris reads — for any face-verification test use bright even light first.** Re-validated 0/0, re-mirrored.
- **SCENE v4 + STALE-TAB INCIDENT (user 11-08):** user's "still the sea background" run = **stale tab** — the file on disk was the garden version (mtime-verified), but the user re-queued from an open tab still holding the old dusk-river canvas (open tabs keep stale state and can RE-SAVE the file — known failure mode). **SCENE v4 applied: zidane2 = SEATED in the garden, MEDIUM CLOSE-UP (waist up)** — seated on a weathered wooden bench, "muscular build with broad shoulders visible in a fitted plain white t-shirt", face centered, shallow depth of field, bright sunny dappled light, face fully/evenly lit. Re-validated 0/0, re-mirrored.
- **USER (critical):** CLOSE the zidane2 tab fully (X on the tab) before reopening — a still-open tab re-saves the stale canvas over the file. Then fresh tab → queue → check: seated pose, waist-up framing, face fully lit, warm brown eyes, muscular shoulders in fitted tee.

## 2026-11-08 — CONSOLIDATED NOTE — PROVEN GOOD-IMAGE RECIPE (user ask: "keep a note of the workflow which we tried for getting good images")

The full proven rig (user-verified sharp: hair strands, skin texture, street detail — 11-02 pixel-comparison). Any new still-image work starts from here. Source files: `Krea2_jaisal_v2_cine.json` (single, the tested baseline) · `krea2_duo_zidhan_jaisal_cine.json` (duo) · `krea2_duo2pass_{base,inpaint}.json` (two-pass) · `krea2_quad_{base,inpaint_1..4}.json` (quad).

**The rig (copy AS-IS, never re-derive):**
| node | value | note |
|---|---|---|
| UNETLoader | `krea2_raw_bf16.safetensors` | base model, `default` dtype |
| CLIPLoader | `qwen3vl_4b_fp8_scaled.safetensors` · type `krea2` | Krea2's text encoder |
| VAELoader | `wan_2.1_vae.safetensors` | |
| flow shift | AuraFlow `(5, 'flow')` | |
| conditioning | ConditioningMultiply `1` | Krea2 conditioning patch |
| KSampler | 16 steps · cfg 2.5 · `euler` · `bong_tangent` · denoise 1.0 (t2i) / 0.25–0.3 (atmosphere-only i2i) | native 7-value `widgets_values` (hidden `randomize` at index 1) |
| ResolutionSelector | 21:9 · 3.0 MP (2712×1160) · multiple 8 | 4:3 / 2.0 MP for portraits (faces = more pixels) |
| style (optional) | `Krea2_Cinematic_Artstyle.safetensors` @0.7 | moody cinematic tone; 0.5 = face distortion, 0.8–1.0 = too much style (D025) |
| character | per-char LoRA @1.0 via **native `LoraLoaderModelOnly`** (D212 — never Power Lora Loader) | v2: `krea2jaisal_v2` (`jeskv`) / `krea2zidhan_v2` (`dlor`) · v3 (new chars): `krea2jaisal_v3` (`jaiv3`) / `krea2zidane_v3` (`zidv3`) |

**Prompt structure (7 sections, proven):** scene → Style/Lighting/Framing/Medium/Palette/Background → identity (verbatim from the LoRA's dataset captions — what the LoRA learned) → `ONLY ONE character, no other people, no duplicates` (Krea2 duplicates — count guards on every multi-char prompt: "EXACTLY N men… NOT N+1. No duplicates, no twins, no extra man").

**Identity consistency across a series:** ① solo = character LoRA @1.0 · ② scene-change without re-prompting identity = `krea2_identity_edit.json` v1.2 (`ref_boost` 4.0, KSampler 10 steps cfg 1 turbo, grounding 384–768px, 1 MP) · ③ skin-tone/lighting match: wire the style LoRA @0.7 + use an in-scene reference (D025).

**Speed paths:** reference sheets = turbo pass (10 steps cfg 1) or the 4-step turbo LoRA (`krea2_turbo_3step_rank_64_lora_comfyui`) · LoRA dataset generation = v91 dataset workflow (t2i + identity patch ref_boost 3.0 + identity-edit @1.0 + RemBG-cut refs, auto .txt captions) · LoRA training = V3 AI-Toolkit kit (LoKr linear-32, flowmatch, 5000 steps, lr 1e-4, qfloat8, 1024 res — `launch_*V3.bat`).

**Multi-character (the decisive rule — D214/D216):** LoRA-FREE base (distinct outfits + build words + relative contrast + count guards) → per-character MASK inpaint (MaskRectArea band + VAEEncodeForInpaint grow 6 + solo LoRA @1.0, denoise 1.0, sequential). Stacked LoRAs and spatial-bias routing (Composer) are EXHAUSTED — they bleed/duplicate (11-02 runs). See 11-03/11-04 entries above.

## 2026-11-04 — `krea2_quad_base.json` + `krea2_quad_inpaint_{1,2,3,4}.json` — FOUR-CHARACTER GENERATE + SEQUENTIAL-INPAINT KIT — VALIDATED 0/0 (06:30 IST)

**Generalization of the two-pass duo technique to N characters** (user created 2 more character LoRAs → 4 people needed for the movie). Built by `session_tmp\build_quad_kit.py` from the proven rig. **Key design change from the duo:** the base pass carries **NO character LoRA** — 4 generic men in distinct outfits (white/black/blue/yellow tees, left→right), count from the prompt only ("EXACTLY four men… NOT five, NOT three"). This kills base-bleed (the 06:30 duo observation: a full-frame character LoRA pulls ALL described slots toward it). Identity is then added per-slot in **4 sequential inpaint passes**, each a solo full-frame @1.0 LoRA on that person's band → solo face quality by design.

- **`krea2_quad_base.json`** (12 nodes): rig minus both character LoRAs → UNET(1)→AuraFlow(8)→KSampler(7) → VAEDecode(22) → SaveImage(`quad_base`) · 21:9 3MP rig · positive = 4-generic-men scene · negative = duo file's.
- **`krea2_quad_inpaint_{1..4}.json`** (13 nodes each): LoadImage(prev output) + `MaskRectArea` band + `VAEEncodeForInpaint`(grow 6) + one `LoraLoaderModelOnly` @1.0 + KSampler denoise 1.0. **Sequential chain** — each pass loads the previous pass's output:
  | file | loads | mask band (x,y,w,h,blur %) | LoRA (preset) | saves |
  |---|---|---|---|---|
  | `_1` | `quad_base_00001_.png` | 6,6,21,88,10 | `krea2zidhan_v2` (`dlor`) | `quad_final_1` |
  | `_2` | `quad_final_1_00001_.png` | 28,6,21,88,10 | `krea2jaisal_v2` (`jeskv`) | `quad_final_2` |
  | `_3` | `quad_final_2_00001_.png` | 50,6,21,88,10 | **placeholder** — pick new LoRA | `quad_final_3` |
  | `_4` | `quad_final_3_00001_.png` | 72,6,21,88,10 | **placeholder** — pick new LoRA | `quad_final_4` |
- **Slots (left→right):** 1 = zidhan (white tee, beard) · 2 = jaisal (black tee, wavy hair) · 3 = NEW char (blue tee) · 4 = NEW char (yellow tee). Inpaints 3/4 carry NEUTRAL prompts + jaisal LoRA as placeholder — **the user picks the correct new LoRA from the dropdown and (ideally) sets the trigger/description**; the neutral prompt is a safe default.
- **Per-shot flow:** fresh tab → queue `quad_base` (check: exactly 4 men, right positions) → queue `_1` → `_2` → `_3` → `_4` (each: verify the mask band covers that man, adjust `MaskRectArea` x/w if he's not centered in his band). 1 base + 4 queue clicks + 4 mask checks.
- **Why sequential:** each pass's `VAEEncodeForInpaint` (denoise 1.0) regenerates ONLY the masked band; the other 3 men are protected by the encode node, so earlier characters survive later passes. The final `quad_final_4` = all 4 at solo quality.
- **USER:** open `quad_base` in a FRESH tab → queue → then `_1`→`_4` in order, each fresh tab. **Pick the 2 new LoRAs** in the `_3`/`_4` LoRA dropdowns (currently placeholder `krea2jaisal_v2`).

## 2026-11-03 — `krea2_duo2pass_base.json` + `krea2_duo2pass_inpaint.json` — TWO-PASS DUO PIPELINE (generate + inpaint) — VALIDATED 0/0 (06:15 IST)

**THE duo technique (movie-pipeline ready).** Built by `session_tmp\build_duo2pass.py` from the proven `krea2_duo_zidhan_jaisal_cine.json` rig. **Community-verified method** (Reddit r/StableDiffusion + Civitai multi-char guides, researched on user's request): "create an image with the right number of characters, then inpaint each LoRA one at a time" — the only RELIABLE multi-LoRA-character method; stacking and spatial-bias routing both bleed/duplicate. **Why faces come out solo-quality:** each character gets a FULL-FRAME @1.0 solo-LoRA pass (the composer's "not as good as single lora" is fixed by design — no shared-weight compromise).

- **PASS 1 — `krea2_duo2pass_base.json`** (13 nodes): duo rig minus the zidhan LoRA → `krea2jaisal_v2` @1.0 → AuraFlow(5,'flow') → KSampler (16, cfg 2.5, euler, bong_tangent) · positive = D1 duo scene: LEFT = bearded white-tee man (placeholder, no LoRA), RIGHT = jaisal (LoRA + description) + "EXACTLY two men total… NOT three men. No duplicates" · negative = duo file's (count guards + bleed terms) · 21:9 3MP rig kept · saves `duo2pass_base_*.png`.
- **PASS 2 — `krea2_duo2pass_inpaint.json`** (13 nodes): LoadImage (pre-set `duo2pass_base_00001_.png` — pick from the dropdown if a newer base came out) → **`MaskRectArea`** (Impact Pack, percentage coords: **x8 y8 w30 h84 blur10 = left third — the user adjusts x/w per shot** so the mask covers the left man) → `VAEEncodeForInpaint` (grow 6) → **`krea2zidhan_v2` @1.0** → KSampler denoise **1.0** → VAEDecode → SaveImage `duo2pass_final_*.png`. Positive = full D1 duo scene + `dlor` trigger (zidhan).
- **Flow:** queue base → (check: exactly 2 men, right = jaisal) → open inpaint file (new tab) → verify the mask covers the left man (MaskRectArea widgets, % of frame) → queue → `duo2pass_final_*.png` = the duo shot. Per shot = 2 queue clicks + 1 mask check.
- **Count logic:** the count is set by the BASE prompt (2 men); the left man is then MASK-REPLACED by zidhan — even if the base pass bleeds a second jaisal into the left slot, the inpaint pass regenerates him as zidhan. If the base pass gives 3 men → re-queue base (seed randomizes).
- **Gotchas:** KSampler keeps the native 7-value widget shape (hidden `randomize` control — the 2026-11-02 rule). The duo source file carried stale link metadata (link 21 `from_node` 21→17 fix; node 1 dangling outputs `[22]`→`[56]`; CLIPLoader single-output slot holds both CLIP links `[67,68]`) — all fixed in the new files.
- **USER:** fresh tabs, queue base → check → inpaint → check. **If the left man in the base isn't in the left third** → move the mask (MaskRectArea x/w) before queueing pass 2.

## 2026-11-02 — `krea2_duo_composer.json` — SPATIAL-ROUTING DUO (Krea2 Multi-LoRA Composer) — EXHAUSTED (~21:45 IST, verdict ~22:15)
Built by `session_tmp\build_composer_duo.py` (rig nodes 1/8/12/21 copied AS-IS from the proven `krea2_duo_zidhan_jaisal_cine.json` — krea2_raw_bf16 UNET → AuraFlow(5,'flow') → **Krea2CharacterRouter(31)** → **Krea2SupersampledKSampler(32)** → SaveImage(`krea2_duo_composer`) + PreviewImage(35) on the router's `mask_preview` output + empty CLIPTextEncode(33) → negative per README). **Router config:** 2712×1160 (same 21:9 3MP as all duo runs — A/B apples-to-apples), feather 0.08, overlap nearest, softness 0.04, strict on, supersample_scale 1.0, canvas LoRA disabled. **Regions:** left x0.05-0.47 = `krea2zidhan_v2.safetensors` @1.0 trigger `dlor` (white tee + full beard) · right x0.53-0.95 = `krea2jaisal_v2.safetensors` @1.0 trigger `jeskv` (black tee + wavy hair) — each LoRA contributes ZERO outside its region (spatial adapter-delta routing). **Sampler:** seed 119124096740433 (same as rig — comparable A/B), 16 steps, cfg 2.5, euler, bong_tangent, denoise 1.0, downscale lanczos. Scene prompt = D1 golden street (shared block; character descriptions live in the region rows). **Why:** stacked 2-char LoRAs = hybrid faces/duplication ("3 people", identity drift at low strength) — the Composer routes per-character spatially (D213). **Pack:** `custom_nodes\ComfyUI-Krea2-MultiLoRA-Composer` (cloned 19:50, registered after user's restart). **USER:** FRESH tab (never opened before) → queue → outputs `krea2_duo_composer_*.png`; PreviewImage(35) shows the region masks; router `diagnostics` output = routing report. If masks look right but faces still collide → raise per-region strength or tighten the boxes.
**~21:50 FIX (user's queue error = "Invalid input" on the SuperSampler — cfg←'euler', denoise←'lanczos'):** the SuperSampler's `seed` widget declares `control_after_generate: True` in the pack source (`nodes.py:425`) → HIDDEN control widget at index 1 of the UI widget list (object_info omits it; `validate_workflow` does NOT catch it — 7-vs-8 values both pass backend validation). `widgets_values` rebuilt 7→8 values: `[119124096740433, "randomize", 16, 2.5, "euler", "bong_tangent", 1.0, "lanczos"]` (`session_tmp\fix_composer_sampler_widgets.py`). Router verified clean (no hidden widgets in source; its `web\character_router.js` only READS widgets — no `addWidget`). Re-validated 0/0. **Permanent rule added to AGENTS.md** (hidden control widgets shift every widget list — check node SOURCE, not object_info).
**~22:05 RUN #1 VERDICT + REGION FIX:** user run `krea2_duo_composer_00001_.png` (22:00) = identity routing WORKS (both faces good per user — the pack's core promise) BUT the wide right box (x 0.53-0.95) fit TWO jaisals → 3 people. **FIXED (`session_tmp\fix_composer_regions.py`, 0/0):** boxes narrowed to one-person width — left zidhan x0.08 w0.30 · right jaisal x0.62 w0.30 · per-region "standing ALONE, only ONE man in this area, no duplicate" · scene final line = "EXACTLY two men total… NOT three men. No duplicates, no twins, no extra man." Widget gotcha: `regions_json` = `widgets_values` index **3** (order: scene_prompt, width, height, regions_json, feather, overlap_policy, …). Next lever if still doubling: right box x0.66 w0.26.
**~22:15 RUN #2 VERDICT — ROUTE EXHAUSTED:** `krea2_duo_composer_00002_.png` (22:14, after the box fix) = STILL 3 people (zidhan left OK, two jaisals spanning ~55-95% — the second one OUTSIDE even the narrowed box). **Root cause: the Composer's routing is a SOFT attention BIAS, not a hard mask — it cannot prevent the LoRA's identity from spawning a 2nd instance.** Also: face quality "not as good as single lora" (user). → **D214: duo = two-pass generate+inpaint pipeline** (`krea2_duo2pass_base` + `krea2_duo2pass_inpaint`), the community-standard reliable method (Reddit/Civitai). Composer stays for reference only.

## 2026-10-31 — `train_lora_{jaisal,zidhan}.json` + `test_lora_{jaisal,zidhan}.json` — CHARACTER LoRA TRAINING + TEST (~23:05 IST) — AWAITING USER RUNS
Built by `utilities\build_lora_training.py` (UI format v0.4, 7 nodes each, 0/0 validated — test files carry the 1 expected lora_name error until the LoRA exists). **Purpose:** train per-character identity LoRAs on Krea2 Turbo from the 40-image v91 v2 dataset (`output\You did not name me Dataset 21\`, user's 22:40/22:53 runs), triggers `jeskvman` (Jaisal) / `dlorman` (Zidhan) per D137/D150.
**Dataset** (`utilities\prep_lora_dataset.py`): `input\lora_jaisal\` + `input\lora_zidhan\` — 20 png/.txt pairs each; captions = trigger + identity head (skin normalized to medium-fair — the 22:40 Jaisal batch was prompted "warm dark brown" from a pre-fix canvas but renders medium-fair, labels match images) + short scene (cut at craft markers).
**Train chain:** LCOptimizer (Krea 2 (Turbo) / Krealism_V3.1_int8_convrot.safetensors / qwen3VL-4B - Instruct-Heretic_v10.safetensors / hdrVAE_fp32.safetensors — node copied from v91 2888; positionals = v91 placeholders, REAL paths in `widgets_values_named` which the UI prefers) → LoadImageTextDataSetFromFolder (folder widget) → ShuffleImageTextDataset (seed 42) → MakeTrainingDataset → TrainLoraNode (batch 1, grad_acc 1, **steps 200** = 10 epochs × 20 imgs, **lr 0.0001, rank 16**, AdamW, MSE, seed 42, bf16/bf16, LoRA, gradient_checkpointing ON, existing_lora [None]) → SaveLoRA (prefix `loras/jeskvman_jaisal` / `loras/dlorman_zidhan`) + LossGraphNode (`lora_trainloss_<char>`).
**SaveLoRA output = `output\loras\<prefix>_00001_.safetensors`** (NOT models/loras — must be copied to `E:\ComfyUI_windows_portable\ComfyUI\models\loras\` + rename, then restart for the loras combo).
**Test chain:** LCOptimizer → LoraLoaderModelOnly (trigger lora @1.0) + CLIPTextEncode (trigger prompt) + EmptyLatentImage 896×1152 + KSampler (seed 13 fixed, 10 steps, cfg 1, euler/simple, denoise 1 — proven Krea2 turbo recipe from `krea2_t2i_char1`) + VAEDecode + SaveImage (`lora_test_<char>`).
**Converter gotchas (comfy_cli 1.18.0, proven by validation):** links must be 6-element LISTS (dict links silently dropped); KSampler widgets_values = 7 native values with a VALID control keyword (fixed/increment/decrement/randomize); KSampler input = `latent_image`; LCOptimizer real paths fail combo validation → keep placeholders positionally.

## 2026-10-31 — `krea2_v91_dataset_jaisal.json` — PROVEN v91 ADAPTED FOR OUR MACHINE (~20:45 IST) — VALIDATED 0/0
Built by `utilities\build_v91_jaisal.py` from `ref_krea2_v91_prograde_dataset.json` (Civitai 2805529, author lonecatone23). **Purpose:** primary LoRA-dataset batch generator (Krea2 Turbo t2i + identity patch ref_boost 2.0/0.9 + identity-edit LoRA @1.0 + RemBG-cut refs → clarity → adjust → auto-save to Dataset folder + .txt captions + face-similarity compare; fixed seed 13). **Changes from author file:** 13 dead nodes deleted (author-local classes not installed — verified feed no output), LoRA/refs/optimizer/aspect enums adapted to our machine, Jaisal's 10 setting prompts embedded in CR Prompt List node 2843 (LCIndexSwitch [5,8] → any_06 = 2843, 0-based). **Status:** 0/0 validated; AWAITING user run (fresh tab → Queue Prompt → images in `output\Dataset\`). Fallback: `lora_dataset_jaisal.json` (t2i + realism LoRA).
**~22:45 UPDATE (skin-tone correction):** user: face too dark — target = MEDIUM FAIR (not dark, not cream). All 334 identity heads + 13 mid-line mentions now say "medium fair skin with a soft natural tan and even complexion"; ref_boost 4.0 → 3.0 (refs are dark-skinned — anchor was dragging the face dark). Both files 0/0.
**~22:35 UPDATE (blonde-hair root cause):** node 2837 (LCPositive) still carried the AUTHOR's character text `["Blonde hair, fit, medium breasts"]` wired into the prompt chain → every prompt began with it → blonde hair in all 3 user batches (20:52 author-lists / 21:40 v1 / 22:11 v2 — proven via the run's .txt captions). Fixed in BOTH files: 2837 → `['']`, 2843 leftover prepend cleared; both 0/0. NEXT queue = first fully clean run. Audit lesson: when adapting an author's graph, inspect ALL prompt-chain text nodes (LCPositive etc.), not just the list bodies.
**~22:20 UPDATE:** the 8 CR Prompt List bodies now carry the **KERALA V2** lists (from `prompts\v91_dataset_prompts_kerala_v2.md` — verified clean: absolute Kerala identity block on every line, no fair-skin words, zero European residue, strong Kerala scene presence, 334/334 unique after fixing 4 cross-list dupes in LIST 8 via `utilities\fix_kerala_v2_dups.py`). Identity anchor raised to ref_boost 4.0/1.0 (node 169) in both files. Both 0/0, 63 nodes.
**~21:35 UPDATE (superseded for lists, machine fixes still valid):** the 8 CR Prompt List bodies now carry Claude-rewritten BOY lists (from `prompts\v91_dataset_prompts_jaisal_zidhan.md` — 16 sections verified: exact line counts, D137 rule on every line, feminine content properly converted). `krea2_v91_dataset_jaisal.json` = Jaisal lists; **`krea2_v91_dataset_zidhan.json`** = same machine fixes + Zidhan lists + `zidhan_final_ref.png` refs. Both 0/0. Run map: LCIndexSwitch index 0-7 → lists 1-8 (slot order 257,258,259,2770,2842,2843,260,2772; index 5 = current default). Full dataset = 147 images/character.

## 2026-10-31 — `lora_dataset_{jaisal,zidhan}.json` — REALISM LoRA WIRED (~20:12 IST)
Node 202 `LoraLoaderModelOnly` `Krea2-realism-V2.safetensors` @0.8 inserted between identity LoRA (71) and patch (79): chain 55→71→202→79→53 (`utilities\add_realism_lora.py`, backups `*.pre_realism.bak`). Both files validate 0/0 (17 nodes). **Also:** user-supplied v91 pro-grade dataset workflow (lonecatone23) inspected — same t2i architecture (ref_boost 2.0 = tuning data point), NOT runnable here (author's LC pack missing — `LCOptimizer` absent) → copied as reference `ref_krea2_v91_prograde_dataset.json`; its ideas (multi-angle prompt sets, .txt caption auto-save, ADAIN color-match, face-similarity compare) queued for later. LDS (perfectgf/lora-dataset-studio) deferred to curation/training phase (D208).

## 2026-10-31 — `lora_dataset_{jaisal,zidhan}.json` — REBUILT AS T2I (~19:5x IST) — AWAITING USER TEST
Root cause of the "fluke dataset" (11 identical outputs; see EXPERIMENTS): the KSampler base latent was the reference's own VAEEncode (link 73→53 slot 3) at denoise 0.4 → every output ≈ the reference shot + seed noise. **Fix (`utilities\fix_dataset_t2i.py`, backups `*.pre_t2i.bak`):** node 201 `EmptyLatentImage` 1024×1024 → KSampler latent (link 22 rewired 73→201); denoise 0.4 → 1.0; identity path UNCHANGED (patch source latent 73/92, ref_boost 4.0 / ref_boost_a 1.0, `krea2_identity_edit_v1_2` LoRA, grounded encodes 84/85). Both files validate 0/0 (16 nodes, no pruning). **USER:** fresh tab (close old first) → node 200 must show all 10 rows → queue ONE paddy-field prompt → verify setting + face → queue 10. Face drifts → ref_boost 5.5–6.

## 2026-10-31 — `lora_dataset_{jaisal,zidhan}.json` — PROMPT-EACH WIRE DROPS IN UI — ROOT CAUSE FOUND + FIXED (16:10 IST)
User report 15:00: both files open WITHOUT the wire (Prompt Each → positive encode)
+ UI warning **"Required input slots have no connection feeding them"** (user: the
workflow RUNS fine via backend — only the UI shows it broken). **ROOT CAUSE (proven
by comparing against the working files `krea2_cine_test` / `krea2_ab_A_baseline` /
`krea2_t2i_char1`, all user-run):** our builder wrote node 200 `PixaromaPromptEach`
in the WRONG SHAPE —
- working shape: `inputs: [{"text", "STRING", "link": null}]` + `outputs: [prompt STRING, index INT, total INT]` (3 outputs, first named **`prompt`**);
- ours was: `inputs: []` + `outputs: [text STRING, index INT]` (2 outputs, first named **`text`** — object_info output list is only 2, the UI adds `total` at runtime).
The missing `text` input entry (a `forceInput: true` socket in the definition) is
exactly what triggers the "Required input slots have no connection feeding them"
lint, and the mismatched outputs/slots made the UI drop link 100 at load.
Second deviation: node 84 `Krea2EditGroundedEncode` `inputs` array order differed
from object_info order (file: [clip, image, image_b, prompt, …] vs definition
[clip, prompt, image, image_b, …]) — the working files ALWAYS carry the
definition order (their link target `CLIPTextEncode` slot 1 = same order in file
and definition). **FIX (applied 16:10, `session_tmp\fix_dataset_shapes.py`):**
node 200 rebuilt to the working shape (text input entry `link: null`, outputs
`[prompt, index, total]`, state blob + `widgets_values_named` kept); node 84
inputs reordered to definition order [clip, prompt, image, image_b, grounding_px,
system_prompt] with link fields preserved; links-array `to_slot` remapped
(link 100 → to_slot 1; link 12 → 2; link 14 → 3; link 4 → 0). **VALIDATE CLEAN
0/0 both, 15 nodes, `converted_from_ui: true`** (the earlier build warned "node 200
feeds no output — pruned"; warning gone). Repo mirrors re-synced.
**FINAL ROOT CAUSE (16:25, user confirmed "perfect, its worked"):** the DECISIVE
difference was the file HEADER — our files carried `version: 0` (legacy marker →
converted view) + `last_node_id: 113` / `last_link_id: 24` while holding node 200 +
link 100 (inherited from the k2f base; the builder added node 200/link 100 without
bumping the counters). The UI canvas loader honors `last_node_id`/`last_link_id`
(drops content beyond them) and routes `version: 0` files through the legacy path —
while the backend queue path reads the node/link arrays directly and ignores the
header (exactly the user-observed split: run works, UI shows nothing). Every
working file carries `version: 0.4` + `config: {}` + `extra: {}` + `groups: []` +
consistent counters. **FIX (`session_tmp\add_native_header.py`):** header normalized
(`version: 0.4`, `config`/`extra`/`groups`, `last_node_id: 200`, `last_link_id: 100`)
→ wire renders, warning gone, user confirmed.
**RULE for ALL future builds (permanent — now the WORKFLOW BUILD CHECKLIST in
AGENTS.md):** (1) native header on every machine-built file: `version: 0.4`
(NEVER `0`), `config: {}`, `extra: {}`, `groups: []`, `revision: 0`;
(2) `last_node_id` = MAX node id, `last_link_id` = MAX link id — bump when
appending; (3) `PixaromaPromptEach` working shape — never `inputs: []`, never
output name `text`; (4) a node's `inputs` array in **object_info (definition)
order**; (5) `validate_workflow` MUST show `converted_node_count` = total nodes
with NO pruning warning; (6) user opens in a FRESH tab (close old tabs first);
(7) if a wire is ever dropped again, diff field-by-field against a known-working
file (`session_tmp\diff_good_bad.py`) before touching the user.

---

## 2026-10-31 — `lora_dataset_jaisal.json` + `lora_dataset_zidhan.json` — CHARACTER-LoRA DATASET GENERATORS (validate clean 0/0, user-run pending)

- **Built from** the LOCKED-face milestone recipes `k2f_jaisal_crookednose.json` / `k2f_zidhan_sharpnose.json` (D151 — originals unmodified). Chain: UNET `krea2_turbo_fp8_scaled` → LoRA `krea2_identity_edit_v1_2`@1.0 → `Krea2EditModelPatch` (ref_boost 4.0/1.0/fit) → KSampler **10 steps cfg 1 euler/simple, denoise 0.4** → VAEDecode → SaveImage; dual refs → dual `Krea2EditGroundedEncode` (positive wired, negative static per character).
- **Changes vs base:** (1) LoadImage 72+113 → `jaisal_final_ref.png` / `zidhan_final_ref.png` (the LOCKED faces — SHA256-verified against `data\character_finals\*_final.png`); (2) SaveImage prefix → `lora_ds_jaisal_` / `lora_ds_zidhan_`; (3) KSampler `control_after_generate` fixed → **randomize** (fresh seed per queue); (4) NEW `PixaromaPromptEach` node 200 (10 grounded-encode prompts per character — scenes/angles/lighting/clothing anchors per LORA_TRAINING_KIT §4) wired into positive grounded-encode `prompt` slot (link 100, slot 3); positive widget text kept as fallback.
- **Why:** the k2f chain is PROVEN (it produced the two locked faces) — same face, different scene/expression via the identity-edit LoRA (ref_boost 4.0 = D023 fidelity dial); realism = UNET + grounded prompt wording (no separate realism LoRA needed). This is the dataset route for `krea2fp_v3` (P3).
- **VALIDATE CLEAN** (0/0 both, 15 nodes). Builder `session_tmp\build_lora_dataset_workflows.py` (idempotent, re-runs from the k2f bases). Paste files `utilities\lora_dataset_{jaisal,zidhan}_prompts_paste.txt`. Repo mirrors in `workflows/`.
- **BUILDER GOTCHA (permanent):** appending a UI-format link = `wf["links"].append([id, from, 0, to, slot, "TYPE"])` — a `+` with a scalar list FLATTENS the entry (mixed list of lists + scalars) and silently breaks the wire; also `nodes[NNN] = {...}` on an id→node dict does NOT add the node to `wf["nodes"]` — must `.append()` the node object.
- **Status:** awaiting user Enter — open each in a FRESH tab, queue 2–3× per character (seed randomizes), verify the prompt-each → positive-encode wire is visible (if not, reconnect text→prompt). Outputs `output\lora_ds_{jaisal,zidhan}_*.png` → curation (KIT §4) → user approval → Fizgig `krea2fp_v3`.

## 2026-10-30 — `pika_h3_flex_ref2va_kitchen_480p_LOCAL.json` — PIKA REF2V + KITCHEN @ 480p (validate clean 0/0, user-run pending)

- **Built from** `pika_h3_flex_ref2va_kitchen_LOCAL.json` (kitchen chain 145→150→151→126 untouched). **Changes:** (1) `ResolutionSelector` (node 115) **deleted** + its width/height links (276/277) removed; (2) H3 node 136 width/height inputs unhooked and **widgets set to `['', 864, 480, 124, 'match']`** — 864×480 = 0.41 MP, nearest multiple-of-32 to true 480p 16:9 (ResolutionSelector's own multiple was 32); (3) duration stays 5 s via `PrimitiveFloat(132) → ComfyMathExpression(131) → 136.length` (set 132 to 15 for the 15 s run — grid auto 124/362 frames); (4) SaveVideo prefix `pika_480p_`; (5) note updated.
- **Why:** 480p is Pika's **native** resolution class (in-distribution) and 0.39× the pixels of 1 MP → per-step ~0.2–0.3× → **480p 15 s ≈ ~75–90 s vs ~230 s at 1 MP**; 480p 5 s ≈ ~40–45 s (vs 67 s 1 MP kitchen).
- **VALIDATE CLEAN** (0/0). Repo mirror `workflows/`.
- **Upscale pass after (pending user pick):** H3 official latent ×2 (`minimax_h3_latent_upscaler_3d_conv_v1_bf16`, 690 MB, both roots, `comfyui_Minimax_h3_latent_Upscaler` pack — fast, native) · **SeedVR2 sharp 7B** (`models\SEEDVR2\`, 16.5 GB + `ema_vae_fp16`, both roots, `seedvr2_videoupscaler` pack — quality king for hero/final 2K/4K) · LTX-2.5 22B distilled 4K refine (main root only — 21.5 GB int8-convrot + ×2 spatial upscalers + gemma-12b encoder) · RealESRGAN_x4plus/4x-UltraSharp (classic pixel, weak for video).
- **Status:** awaiting user Enter (5 s first, then duration→15).

## 2026-10-30 — `pika_h3_flex_ref2va_kitchen_LOCAL.json` — PIKA REF2V + KITCHEN SPARSE ATTENTION (validate clean 0/0, user-run pending)

- **Built from** `pika_h3_flex_ref2va_LOCAL.json` (5 s, 1344×768 = 1 MP, char1_sheet ref, six-NFE LCM contract untouched). **Change: two H3-Optimizations nodes inserted into the model chain** `145(LoRA) → 150(H3MemoryOptimization) → 151(H3SparseAttention) → 126(BasicGuider)`; SaveVideo prefix `pika_kitchen_`.
- **Node settings:** `H3MemoryOptimization` = ALL DEFAULTS `['auto','auto',4096,True,'Auto','Auto','Auto','Standard']` (8 widgets incl. hidden/legacy slots, object_info declaration order — pack says "leave at defaults") · `H3SparseAttention` = `[0.15, True]` (15% video budget + denser-early ramp = pack's recommended start point; backend default = `Kitchen INT8 64Q×64KV (Quality)`).
- **The pack ("kitchen attention") = `H3-Optimizations` (Zironic) — ALREADY INSTALLED + ALL 5 CLASSES LIVE on the running server** (`H3SparseAttention`, `H3SparseAttentionAdvanced`, `H3MemoryOptimization`, `H3VSAAttention`, `H3AIMDOResidencyLimiter`) → **no restart needed**. Native Windows binaries ship in-pack (no pip install), ComfyUI 0.33+ ✓.
- **Native shapes (copied from UI-saved example `withers_has_big_nattys_LOCAL.json` node 370):** H3SparseAttention size [384,84], inputs = [model (link slot 0), video_budget (FLOAT widget), denser_early_late_steps (BOOLEAN widget)], `widgets_values [0.15, true]`, `properties.cnr_id = h3-optimizations`. Link surgery: existing `145.0→126.0` (link 294) re-pointed to node 150; new links 150.0→151.0, 151.0→126.0 (MODEL).
- **VALIDATE CLEAN** (0/0, live object_info). Repo mirror `workflows/`.
- **Pack caveats:** standard Load LoRA node works with the pack (bypass-mode LoRAs don't — we're fine) · **VSA-trained checkpoints (our fasth3 bases) must use `H3VSAAttention` instead** — pika's regular ref2va base is the correct target for regular `H3SparseAttention` ✓ · if output drifts from the prompt: `video_budget` +0.1 (0.25, 0.35…), keep denser-early ramp on.
- **Status:** **USER RAN 2026-10-30 evening: 5 s 1 MP = `6/6 [00:29, 4.98 s/it]`, Prompt executed 66.86 s** (dense baseline was 114.40 s) — per-step 13.18 → 4.98 = **2.65× faster, the Kitchen INT8 kernel fired, and it BEATS the community's 8 s/step 5090 claim** (our 0.42.5 + kitchen 0.2.40 + sage 2.2.0 stack ahead of the community's). Expectation fix: the community "8 s" is per-step (×6 = 48 s sampling + ~30 s overhead ≈ 78 s total; ours 67 s). 15 s extrapolation ≈ ~230 s (~3.8 min). 15 s run = pending user. Optional next: 480p kitchen variant for live-class iteration (~30 s total 5 s clip).

## 2026-10-30 — `krea2_turbo3step_LOCAL.json` — KREA2 TURBO 3-STEP DISTILL, JASAIL i2i (validate clean 0/0, user-run pending)

- **Built from** the author's `krea2_turbo_3step_lora_t2i.json` (lvladikov, 11 nodes stock-only — kept untouched as reference; both mirrored to repo `workflows/`). **Changes only:** (1) CLIP → `qwen3vl_4b_fp8_scaled` (ours; author's bf16 4b not present — fp8 text-enc fine on NVIDIA); (2) t2i→**i2i**: deleted `EmptyLatentImage`, added `LoadImage` (`char1_sheet.png`, native shape with upload input) + `VAEEncode` → KSampler latent slot, **denoise 0.7** (was 1.0); (3) prompt → Jaisal rainy street (D137, single-character duplicate-quirk guard); (4) SaveImage prefix `krea2_3step_`; (5) note updated.
- **Untouched (author's contract):** UNET `krea2_turbo_bf16` (24.5 GB — swap to `krea2_turbo_fp8_scaled` 12.2 GB to halve VRAM; author: fp8 fine on NVIDIA, only cost = some fine detail) · LoRA `krea2_turbo_3step_rank_64_lora_comfyui` @ **1.0** (downloaded 0.41 GB, top-level loras/ → bare combo name) · VAE `qwen_image_vae` (official — already present) · KSampler **3 steps / cfg 1.0 / euler / simple**. **cfg 1.0 = no guidance** (Turbo is CFG-free); **cfg 0.0 in ComfyUI is NOT off — it drops the prompt and breaks the image**.
- **VALIDATE CLEAN** (0/0, live object_info). **GOTCHA (permanent): this ComfyUI's `VAEEncode` input is named `pixels`, not `images`** — native-shape builders must use `pixels` (validation error `required_input_missing: pixels` otherwise).
- **Author's known issues (chk00012000):** texture ~1.15× stronger than the 8-step teacher (grain 1.56×), faint doubled edges (hair/rain/thin limbs, worst at 768×1024/1024×768), occasional doubled parts, small faces in crowds weakest, 3 steps at same seed ≠ the 8-step picture. Strength dial is narrow: <1.0 = under-applied, 1.0 = trained point, 1.5 = extrapolation, >1.5 unmeasured.
- **Bonus mode (author):** same LoRA on `krea2_raw_bf16` (we have it) at **13 steps CFG 3.5** — unsupported, CFG must stay on (Raw falls apart at cfg ≤1).
- **Status:** **USER RAN (2026-10-31): "tried the krea2 3 step lora but this wasnt going well" — REJECTED** (no detail given; likely the author's known issues — texture 1.15× stronger, doubled edges, small faces weakest — plus the multi-panel sheet ref being off the trained grid). **Closed — do not re-run without a user request.** Benchmark context: 3 steps vs our 8-step stock / 10-step identity-edit Krea2 routes; the sheet is multi-panel (1152×2048 — off the author's trained 512×768…1440×1440/1824×1024 grid; in-distribution = 768×1024/960×1280-class sizes).

## 2026-10-30 — `pika_h3_flex_ref2va_LOCAL.json` — PIKA REF2V WIRED FOR JASAIL (validate clean 0/0, user-run pending)

- **Built from** the official `video_pika_h3_flex_ref2va.json` template (22→20 nodes after edits). **Changes only:** (1) node 149 `LoadImage` → `char1_sheet.png` = `<Picture 1>` (Jaisal identity); (2) second ref (node 150 `ref_subject_station.png` + link 298) **deleted** (single-ref per D020 — same setup as the user's favorite C route); (3) node 138 prompt → Jaisal street scene, R2V 6-section (D017) + D041 ambient-only (`NO music…` in non_diegetic_music); (4) node 92 SaveVideo prefix `pika_ref2va_`; (5) node 117 note updated; (6) **node 145 LoRA widget → `pika_h3_flex\pika_h3_flex_ref2va_v1_bf16.safetensors`** (folder prefix — see gotcha below).
- **Untouched (official contract):** UNETLoader `minimax_h3_ref2va_pruned_int8_convrot` (19.5 GB) · LoRA @ **1.0** · `KSamplerSelect=lcm` + `ManualSigmas=1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0` (six-NFE) · `SamplerCustomAdvanced`+`BasicGuider` · VAEs `minimax_h3_video_vae_int8_convrot` + `minimax_h3_audio_vae_fp32` · CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` · 5 s (124-frame grid) @ 1344×768 (16:9) · RandomNoise.
- **VALIDATE CLEAN** (0 errors / 0 warnings / no partner nodes / no spend, live object_info 127.0.0.1:8188). Repo mirror `D:\models\vsCodeMcp\workflows\`.
- **GOTCHA (permanent):** the running ComfyUI **recursively scans lora subfolders** and lists them with the folder prefix — a bare filename in the combo widget fails validation (`unknown_enum_value`; closest = `pika_h3_flex\pika_h3_flex_ref2va_v1_bf16.safetensors`). Files placed in `loras\<subfolder>\` must be referenced as `subfolder\file.safetensors`. **No server restart needed** — the live catalog already saw the new files.
- **Status:** **USER RAN 2026-10-30 evening:** 5 s = `6/6 [01:19, 13.18 s/it]` Prompt executed **114.40 s** · 15 s = `6/6 [08:43, 87.31 s/it]` Prompt executed **552.86 s** · graph breaks 0 both. Diagnosis (EXPERIMENTS 2026-10-30 (2)): run is CORRECT (contract ✓, same base as B) — the "1.8×/7s" claims are 8×B300 DiT-only vs fal H3Max, not local; 15 s superlinear = attention ~quadratic in frames (2.92× frames → 6.62× per-step); vs C (15 s no-video 166.1 s) pika = 3.3× slower total — pika distills the FULL H3 (expensive step, 8.3× vs vanilla 50-NFE), C = fasth3 cheap-step architecture. **Speed-up route = the kitchen variant below.** Optional variants: UNETLoader → `Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8` (community recipe #12, quasi-3D live-action look); add `ref_videos` for motion ref.

## 2026-10-30 — `video_pika_h3_flex_{ref2va,fl2va,t2v}.json` — PIKA H3 FLEX templates downloaded (D205, user-run pending)

- **What:** Pika Labs' open-sourced MiniMax H3 finetune (227u post 2026-10-30, `Pika-Labs/Pika-H3-Flex` on HF + `docs.comfy.org/tutorials/video/pika/pika-h3-flex`). In ComfyUI form = **two bf16 LoRAs** (1.82 GB each, strength 1.0, rank 128 / fused-QKV 384) on the native-layout H3 bases — NOT a checkpoint (the 204.8 GB repo is their Python-diffusers runtime; not downloaded — we own all pieces quantized).
- **LoRAs:** `E:\ComfyUI_windows_portable\ComfyUI\models\loras\pika_h3_flex\` — `pika_h3_flex_ref2va_v1_bf16.safetensors` + `pika_h3_flex_fl2va_v1_bf16.safetensors` (**renamed from Pika's `_comfy_bf16` names to the `_v1_bf16` names the templates' `LoraLoaderModelOnly` widgets expect**; SHA256 PASS vs Pika's `SHA256SUMS`, kept in-folder).
- **Templates:** `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\` — from `Comfy-Org/workflow_templates` (UI format; fl2va/t2v are subgraph templates, instance node `79dd8a95-ce9d-4c14-b264-2162e8bec5ce`, 20 inner nodes). **Pre-wired to our files:** ref2va → `minimax_h3_ref2va_pruned_int8_convrot` (19.5 GB) · fl2va/t2v → `minimax_h3_fl2va_pruned_int8_convrot` (19.5 GB) · `minimax_h3_video_vae_int8_convrot` (2.6 GB) + `minimax_h3_audio_vae_fp32` (0.6 GB) — all present.
- **Sampling contract (do NOT touch):** ManualSigmas six-NFE knots `1000/750/500/250/100/40/0` + video shift 12 + audio shift 3 + fresh intermediate noise, via `SamplerCustomAdvanced` + `BasicGuider` — a generic 6-step sampler does NOT reproduce it.
- **Caveats:** Pika's README: end-to-end ComfyUI render NOT verified by them (tensors were). License = MiniMax H3 Community (derivative). Unpruned 31.7 GB fl2va base = optional later A/B.
- **Status:** NO restart needed (the live catalog already lists the subfolder loras with the `pika_h3_flex\` prefix — see the `_LOCAL` entry above). → run `pika_h3_flex_ref2va_LOCAL.json` (Jaisal-wired) and fl2va (first-frame driven) → compare vs A/B/C/D baselines (C 16.2 s/it no-video / 569.8 s with-video = user favorite; B 36.7 s/it; D 22.2 s/it). Console checks: LoRA load line, graph breaks 0, no missing-module warnings.

## 2026-10-25 — `minimaxH3BackgroundSwap_v21a_LOCAL.json` — GREEN RUN (allocator fix CONFIRMED live)

- **User run 10:34–10:54 IST** (after the restart whose args carried `--disable-cuda-malloc`): SyncTile **30 regions** (10 tiles × 3 windows), canvas 2208×2848, 226 frames → completed ~22:50 total; output `output\Bruxos\teste_v001.mp4` (226 f 1104×1424, seed 454958688991025). **No `resource already mapped`** — the allocator fix (bat flag + upscaler sync patch) is PROVEN. SyncTile Stream Decode warned 15.9 GB needed vs 12.9 GB RAM free → it fell back to **half-resolution IMAGE decode** (harmless).
- **User quality verdict:** "that works" but "output was pretty lame" — pipeline is fine; weak spots = **prompt quality + mask quality** ("masking was not quite good") → next iteration = better prompt (R2V guide style) + mask; user will invest more time "when there is an actual need".
- Option A stage 2 (core 0.42.5 via `update_core_0425.bat`) still pending the next stop-window; `--disable-cuda-malloc` stays in the bat (flag exists upstream).

## 2026-10-25 — `minimaxH3BackgroundSwap_v21a_LOCAL.json` — FIRST LOCAL RUN: generation OK, upscaler crashed (root cause found, fix applied, retry after restart)

- **User run 07:57 IST** (input `video_2026-10-25_07-54-35.mp4` = 226 f 1080×1920@24 → 211 + 14 freeze): **SyncTile generation SUCCEEDED** (1 tile × 3 windows @ 640×832, carry 21 frames, per-model-call mode) → crash in the **`MinimaxH3LatentUpscaler3D`** 3.44× stage (latent 40×52 → 138×178 = 2208×2848 px; model `minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors` 345 M fp16; temporal chunking T=67, chunks=3, overlap=52) ~8 s into chunking: **`torch.AcceleratorError: CUDA error: resource already mapped`**, surfaced at `out.to(device="cpu", non_blocking=True)` (async kernel errors report at the next sync).
- **Root cause:** the **`cudaMallocAsync`** PyTorch allocator backend auto-enabled by ComfyUI 0.37.0 (torch 2.12 + CUDA ≥ 130; `ComfyUI/cuda_malloc.py`) + the upscaler's pinned-buffer `non_blocking=True` GPU→CPU transfer → UVA remap collision. NOT a workflow/model issue — **the v21a on-disk file needed no change**.
- **Fix applied (effective on next restart):** (1) `--disable-cuda-malloc` added to `run_nvidia_gpu.bat` (official switch; backup kept) → caching allocator; (2) upscaler node patched: `torch.cuda.synchronize()` before the transfer + blocking `to("cpu")` copies — safe under any launch path.
- **Retry:** restart via the patched bat (plus the `finish_nvvfx_upgrade.bat` step — see CURRENT_TASK top entry) → re-queue v21a with the same input. **Fallback if it still crashes:** lower `--reserve-vram` (currently 4) or disable the upscaler's temporal chunking / smaller chunks.
- **Status:** awaiting user restart + retry. Generation-side is proven good; only the 3D latent upscale stage remains.

## 2026-10-24 — `FastH3_Omni_R2V_LOCAL.json` — FASTH3 OMNI: faster t2v + ref2v (P10 item 1, `FastVideo/FastH3-Omni-Comfy` + tweet BennyDaBall_OG)

- **What:** FastH3 Omni (FastVideo + Nuva Lab, co-developed; thanks NVIDIA FastGen) — "final FastH3 Omni release": video + synchronized audio from prompt + **ordered image/video/audio references** (omni tags `<Picture 1>`, `<Video 1>`, `<Audio 1>`). 154K downloads, created 2026-10-20. License = MiniMax-H3 community license (same family we use).
- **ComfyUI-native:** standard H3 graph + `MiniMaxH3ReferenceToVideo` node — **no new pack needed**. **Settings per README: 8 steps, guidance 1.0, video shift 12.0, audio shift 3.0.** Audio VAE required for synchronized audio.
- **Models:** UNET `fasth3_omniref_qad_nvfp4_comfy.safetensors` (**NVFP4 QAD 13.1 GB — Blackwell/5090 optimal** — `FastVideo/FastH3-OmniRef-NVFP4-QAD-Comfy`) · fallback `fasth3_omniref_8step_pruned_int8_convrot` (21 GB, same format as our pruned ref2va) · other formats: FP8 Comfy (22 GB). CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` ✓ local (NVFP4 text encoding needs Blackwell = our 5090 ✓) · video VAE int8 convrot / audio VAE fp32 ✓ local. **Both UNETs downloading (pwsh-343, resumable).**
- **5090 BENCHMARK (author's tweet, WSL2):** 5 s clip w/ audio @832×480 = **10.07 s** · 10 s w/ audio @1344×768 = **69.06 s**.
- **LOCAL** = `user\default\workflows\FastH3_Omni_R2V_LOCAL.json` — built from the validated item-5 graph (swap LoRA + SAM3 chain removed): UNET→SigmaShift[12,3]→ModelAttentionBackend→{BasicGuider, BasicScheduler[simple,8,1]}→SamplerCustomAdvanced→VAEDecode→VHS_VideoCombine; refs: char1_sheet.png (`<Picture 1>`=Jaisal) + distracted_guide.mp4 (`<Video 1>` motion/scene + its audio). Prompt = Jaisal cinematic 16:9, D041 ambient-only. **VALIDATE CLEAN** (0 errors). **NOT run (D192).**
- **Movie relevance:** fastest route to H3 motion/scene shots with synced ambient audio; replaces the 20 GB pruned ref2va for generation (keep pruned for the recast/swap workflows).

## 2026-10-24 — `CharSwap_v1.1_fro_LOCAL.json` — CHARACTER SWAP v1.1 (Alissonerdx update) + swap-LoRA comparison (P10 item 2, tweet 2111649216653148305)

- **Tweet:** "Sorry folks, I know you're tired of Character Swap LoRAs 😅 but here's an update to my v1.0. I spent the last week training version after version to improve likeness, and I think I landed on a really nice one. I almost called it v2.0, but for that I'd want multiple characters." (2026-10-18)
- **Release:** `minimax_h3_character_swap_v1.1_ref2va_fro.safetensors` (76 MB — `Alissonerdx/Minimax-H3-ComfyUI/loras/`, repo updated same day) — **DOWNLOADED ✓** (`models\loras\`).
- **Swap-LoRA comparison (the swap ecosystem is growing — user asked to compare):**
  | LoRA | Author | Size | Where used | Notes |
  |---|---|---|---|---|
  | `h3_character_swap_v1.5` | Akatz (HF akatz-ai) | 148 MB | item-5 MASK workflow (current best) | ref2v LoRA + SAM3 mask composite |
  | `character_swap_v1.1_ref2va_fro` | Alissonerdx | **76 MB** | **this workflow** | new 2026-10-18; improved likeness; "almost v2.0 = needs multi-char support" |
  | `character_swap_v1.0_ref2va_r64_gl` | Alissonerdx (also on Civitai 2027766) | 591 MB | item-4 H3 Recast | original v1.0 (r64) |
  | `head_swap_v1.0_r32` | Alissonerdx | 295 MB | — | head-only swap (body preserved) — candidate for face-only fixes |
- **LOCAL** = `user\default\workflows\CharSwap_v1.1_fro_LOCAL.json` — item-5 graph, ONLY change = LoRA stack slot 1 → v1.1_fro @1 (turbo 8step v1.1 @0.85 kept, SAM3 mask + composite chain intact). **VALIDATE CLEAN** (0 errors). **NOT run (D192).**
- **A/B test recipe:** run the SAME clip through `MiniMax-H3-Character-Swap-Mask_LOCAL.json` (v1.5 Akatz) and this one (v1.1 Alissonerdx) → compare likeness. Author's family in the same repo: live_wallpaper (r32/r64), style_transfer (r64), vfx_edit (r128), lms r64 (item-2 bg-swap sharpening).

## 2026-10-24 — `H3_HyperFlow_Fast_LOCAL.json` — SOL-H3 (NVlabs/Sana sol-engine) usable path (P10 item 3)

- **What:** NVIDIA's Sol-Engine full-stack runtime for MiniMax-H3 (kernel optimization, Sol-Attn, caching, memory-efficient decode). **5090 benchmarks (5 s @1344×768 w/ audio, model loaded):** original H3 50-step BF16 = **989 s** → 8-step HyperFlow LoRA BF16 = **193.6 s** → **Sol-H3 one-stage (8-step FP8 DiT + Sol-Attn + compiled + fast VAE) = 67.2 s** → **two-stage (H3 draft + LTX refine) = 35.5 s (27.9×)**; 480p one-stage = 22 s. Multi-GPU numbers (8×B300): 5 s clip in 1.65 s.
- **⚠ Platform reality: LINUX-only** — Py3.12 + PyTorch 2.12 (CUDA 13) + Triton 3.7 + FastVideo + **FlashAttention 4 + SageAttention 2.2 built for SM120** + **≥90 GB host RAM (we have 64 GB)**. On our Windows machine → **WSL2 Ubuntu route** (author's FastH3 tweet ran WSL2 on a 5090). "Tricky to make work" confirmed.
- **ComfyUI integration:** `models/minimax_h3/Sol-H3-ComfyUI` = a custom-node pack (symlink into `custom_nodes`); the engine runs in a **separate worker process**; graph = single **`SolH3Generate`** node → `video_with_audio`; "Sol-H3 Studio" = full-screen UI overlay (gallery, progress, EN/ZH).
- **USABLE TODAY (no engine needed):** the **HyperFlow 8-step LoRA** (`videorebirth/hyperflow`, 2.7 GB) in the STANDARD H3 ComfyUI graph = 193.6 s path. `H3_HyperFlow_Fast_LOCAL.json` = item-1 graph with UNET → `minimax_h3_ref2va_pruned_int8_convrot` (local) + `LoraLoaderModelOnly` (`minimax_h3_hyperflow_8step_v1.0` @1.0, downloading) + 8 steps cfg 1. **Validate: 1 expected error** = hyperflow LoRA not yet on disk (pwsh-360).
- **Weights (pwsh-360, resumable):** `minimax_h3_hyperflow_8step_v1.0.safetensors` (2.7 GB → models/loras) · `fasth3_4step_dense_datafree_adapter.safetensors` (1.4 GB, PEFT adapter — Sol/FastVideo runtime only) · `fast_h3_vae_noncausal_24l.safetensors` (6.2 GB → models/vae — **Sol-H3-VAE**, distilled noncausal decoder, optional, ~10 s/clip faster).
- **Repo:** `E:\minimax_workflow\NVlabs-Sana-sol-engine` (branch `sol-engine`). Example workflows copied: `sol_h3_t2v.json`, `sol_h3_Sol-H3-Studio.json` (reference only). Tweets: xieenze_jr 2111123049571324395 (35.5 s 5090) · PixelAigc 2113186476322324913 (zh: 11× speedup, 1.65 s = 8-GPU numbers).
- **Movie relevance:** the two-stage 35.5 s path would cut our long-shot costs ~5× — worth the WSL2 effort ONLY if the user opts in (needs 90 GB RAM machine or WSL2 + RAM bump); until then HyperFlow + FastH3-Omni (item 1) cover speed. **NOT run (D192).**

## 2026-10-24 — `RTX_Post_VFX_LOCAL.json` — NVIDIA VFX POST PIPELINE (P10 item 4, `Comfy-Org/ComfyUI_Nvidia_VFX_Nodes` + blog)

- **Pack:** Comfy-Org official (formerly "Nvidia RTX Nodes") — GPU-accelerated VFX via the `nvidia-vfx` Python bindings (module import = **`nvvfx`**). 3 nodes:
  - `RTXVideoSuperResolution` (image/upscaling) — 1–4× or target dims (up to 8192 px), 19 quality modes: BICUBIC / LOW-MED-HIGH-ULTRA / DENOISE_* / DEBLUR_* (same-res clean-up — **our grainy-output fix**) / HIGHBITRATE_* (clean sources) / STREAMING_*; 8-bit or 10-bit RGB10A2; chunked to ≤16 MP.
  - `RTXVideoFrameGeneration` (video) — frame-rate multiplier 2×–16× or specific timestep; auto shot-change detection + manual mark; LOW/MED/HIGH quality.
  - `RTXTrueHDR` (image/enhancement) — SDR→BT.2020 HLG ("HDR") or PQ ("HDR PQ"); contrast/saturation (0–200), middle_gray (10–100), luminance (400–2000 nits), DL-Debander on.
- **Install:** pack cloned into `custom_nodes\ComfyUI_Nvidia_VFX_Nodes` ✓; binding = `nvidia-vfx` PyPI stub → real wheel from **`pypi.nvidia.com`** (`pip install nvidia-vfx --index-url https://pypi.nvidia.com` ✓ EXIT 0; default PyPI build fails: `wheel_stub` backend). **Torch requirement = cu130+; we run 2.12.0+cu130 ✓.** RTX 40-series+ for frame gen — 5090 ✓.
- **GOTCHA (found):** superseded old pack `comfyui_nvidia_rtx_nodes` (SR-class-only) was already installed → renamed `comfyui_nvidia_rtx_nodes.superseded_bak` (reversible). Running server currently has SR only (from the old pack) — after restart: all 3 classes from the new pack.
- **LOCAL** = `user\default\workflows\RTX_Post_VFX_LOCAL.json` — full blog pipeline: VHS_LoadVideo → SR (2×, ULTRA) → FrameGen (×2 MEDIUM = 24→48 fps slow-mo) → TrueHDR (HLG, 1000 nits, debanding on) → VHS_VideoCombine (48 fps). SR-only variant = wire 202→205 + frame_rate 24. **VALIDATE: 2 restart-gate errors** (FrameGen/TrueHDR not yet in live registry; SR already live). **NOT run (D192).**
- **Movie relevance:** post pipeline for ALL our video — Krea2 stills upscaling (1928×1088 → 4K), denoise passes for grainy outputs (DENOISE_ULTRA same-res), slow-mo shots (FrameGen), HDR delivery (TrueHDR → H.265 encode). Pack's `example_workflows/` = importable starters (rtx_video_upscale, rtx_video_full_workflow, rtx_video_hdr, rtx_long_video_hdr, rtx_image_upscale). Blog extras: **EXR 16/32-bit write** (Save Advanced) + improved EXR load — VFX-pipeline grade.

## 2026-10-24 — `H3-Person-Removal_LOCAL.json` — PERSON REMOVAL via H3 + SAM3.1 green-mask relay (P10 item 7, reddit 1x0kokb → `akatz-ai/MiniMax-H3-Person-Remover-LoRA`)

- **Purpose:** remove a selected person from a video and reconstruct the background with H3 Ref2VA. Workflow tracks the person with **SAM 3.1**, fills its mask **green**, and generates the replacement background in **overlapping windows** (H3 Relay 2.0 toolkit). **NOT covered before** — we had Akatz's character-swap v1.5, not the remover.
- **Location:** `user\default\workflows\H3-Person-Removal_LOCAL.json` (copy of `H3-Person-Removal-Relay-V2.json` from the HF repo, 44 nodes; saved as `_REFERENCE` too).
- **LOCAL FIX:** `SelectCLIPDevice` `gpu:0` → `default` (single-GPU box). **ALL 7 model refs LOCAL:** UNet `minimax_h3_ref2va_pruned_int8_convrot` ✓ · CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` ✓ (text_encoders) · video VAE `minimax_h3_video_vae_fp16` ✓ · audio VAE `minimax_h3_audio_vae_fp32` ✓ · LoRA `H3-Person-Remover-V1.safetensors` (147 MB — **downloaded** ✓) · SAM `sam3.1_multiplex_fp16` ✓.
- **PACK:** `akatz-ai/h3-relay` **cloned ✓** — provides the 8 `H3Relay*` classes (`h3_relay/toolkit.py`: WindowPlan/WindowInputs/ApplyHistory/AppendWindow/FinishWindows/ReviewWindows; `text_memory.py`: TextMemory/SamplingMemory). Window sizes follow **17n + 5** (22, 39, 56, 73, …).
- **VALIDATE (read-only):** 8 errors, ALL `unknown_class_type` = restart gate (the 8 H3Relay classes). No partner/credit nodes. 44 nodes converted. **NOT run (D192).**
- **Usage (README):** 24 fps source video, W/H divisible by 32, ~5 s continuous shot first; **clean first frame** (person removed in an image editor, same size/framing) into the green LoadImage; person description in the green CLIP text node (e.g. `man in gray shirt`); check the green-mask preview before the full run; inspect window previews, reroll weak sections.
- **Movie use:** clean **Krea2 duplicate-character** references (the duplication quirk — remove the duplicate, keep the keeper) + remove extras from background plates. Author caveat: experimental — background details, camera movement, shadows, hard cuts can still change.

## 2026-10-24 — `VNCCS_PoseStudio_QI2.1_REFERENCE.json` — POSE FROM IMAGE on Qwen-Image-2.1 (P10 item 8, reddit 1wmg9e8 → `MIUProject/VNCCS_PoseStudio_QI2.1`)

- **Purpose:** character image + pose image → **character in the pose-image's pose** on the QI2.1 stack (same architecture family as our Krea2 work). The `VNCCS_PoseStudio` node is an **interactive 3D posing environment** (body-shaping, camera, lighting, render, pose library) inside ComfyUI — generates pose control images without seed-hunting.
- **Location (source):** HF `MIUProject/VNCCS_PoseStudio_QI2.1` (2026-09-21, 62 likes) — 3 LoRAs `VNCCS_QI2_PoseStudio{V1,V1.1,V2}.safetensors` (152 MB each — **queued** in `hf_resumable_download.py` → `models\loras\QI2.1\VNCCS\`) + workflow `VNCCS_PoseStudio_QI2.1.json` → `user\default\workflows\VNCCS_PoseStudio_QI2.1_REFERENCE.json`.
- **Graph (19 links):** `LoadImage DancersBunny.png` (pose source) + `UNETLoader qwen_image_2.1_int8_convrot` (**queued**, 6.9 GB Comfy-Org/Qwen-Image-2.1) + `CLIPLoader qwen3vl_8b_int8_convrot` (qwen_image type, **queued** 8.9 GB) + `VAELoader qwen_image_2.1_vae_bf16` (**LOCAL** ✓) + EmptyLatentImage 1024×1024 + KSampler (25 steps, euler, simple, cfg 1, denoise 1) + `QwenImage21Cache` (gpu int8) + `TextEncodeQwenImage21` (prompt: "replace the pose of \<image 2\> with the pose of \<image 1\>…") + `VNCCS_PoseStudio` (schema v3 character JSON blob) + `LoraLoaderModelOnly QI2.1\VNCCS\VNCCS_QI2_PoseStudioV1@1.0` + `Image Comparer (rgthree)` + `GetImageSize` + SaveImage.
- **LIVE CLASSES (checked):** QwenImage21Cache ✓ · TextEncodeQwenImage21 ✓ · Image Comparer (rgthree) ✓ · GetImageSize ✓ — only `VNCCS_PoseStudio` restart-gated.
- **PACK:** `AHEKOT/ComfyUI_VNCCS_Utils` **v0.7.0 cloned ✓** (MIT; 10 nodes: Pose Studio, UniCanvas, 3D Factory — `vnccs_sam3d/` 3D scene workspace, `PromptLibrary/`). **Restart gate = 20 packs.**
- **VALIDATE:** not run on the reference (QI2.1 UNET/CLIP not yet on disk) — run `validate_workflow` after the 3 queued files complete. **NOT run (D192).**
- **Movie use:** Jaisal/Zidhan character sheet + a pose image (from any reference/3D pose) → posed Krea2-style **reference frames for R2V anchors** (D021 style set). The 3D posing node = consistent poses across the reference set without seed-hunting.

## 2026-10-24 — TTS-Audio-Suite v5.9.2 — AUDIO ORCHESTRATION RANKING (P10 item 9, `diodiogod/ComfyUI_ChatterBox_SRT_Voice` → evolved)

- **The user's repo = v3.4.4 (83 stars), which EVOLVED into `diodiogod/TTS-Audio-Suite` v5.9.2** (1,241 stars, pushed 2026-10-24) — **already installed** in `custom_nodes\TTS-Audio-Suite` (engines dir: omnivoice, qwen3_tts, rvc, f5tts, higgs_audio_v3, fish_audio_s2, index_tts, cosyvoice, dots_tts, dramabox, granite_asr, qwen3_asr, moss_tts, moss_soundeffect_v2, step_audio_editx, vibevoice_engine, video, adapters, processors, training).
- **RANK for our audio pipeline: #1 orchestration layer** — (1) **SRT-timing TTS node** (`smart_natural` shifting, `Adjusted_SRT` actual-timing output, segment-level caching) = line-accurate dubbing→TTS→timing sync for the movie; (2) **OmniVoice engine (600+ languages)** = the user's "omnivoice" — Malayalam candidate to A/B vs IndicF5; (3) **Qwen3-TTS engine = P10 item 6 lands here** (voice design + ASR; no separate venv needed); (4) character/narrator switching, bracket language switching, pause tags, iterative voice conversion, Audio Analyzer; (5) **DramaBox** = SRT-aware duration targeting; **Step Audio EditX** = 14-emotion/32-style second-pass editing; **Granite ASR** = diarization + word-level timestamps; **Higgs v3** = 100+ languages inline emotion/style/prosody/SFX tags; **Fish S2 Pro** (our parked TTS) + **VibeVoice** (90-min long-form, 4 speakers) + **IndexTTS 2/2.5** (8 emotion vectors).
- **vs our stack:** COMPLEMENTS (not replaces) — OpenVoice (timbre swap, audio→audio) + RVC (D050 movie VC path — the suite's RVC engine can host our trained models) + IndicF5 (ML-native TTS fallback). Engines pull weights on first use (3–18 GB each — pick per need).
- **Install caveat:** `install.py` is Manager-driven on restart; some engines may need a Python ≥3.11 venv (our venv = 3.10.6 — same class of block as SAM-Audio in vLo).

# Workflow History

## 2026-10-25 — POST-RESTART VERIFICATION (read-only, D192) + 2 workflow patches

- **Restart (user, 06:30 IST) loaded everything:** VNCCS (10 classes incl. `VNCCS_PoseStudio`, `VNCCS_3DFactory`, `VNCCS_UniCanvas`) · H3Relay (67 classes) · VRGDG (61) · SyncTile×4 (`SyncTileGuiderH3`/`SyncTileRef2VAConditioningH3`/`SyncTileI2VConditioningH3`/`SyncTileStreamDecodeVideoH3`) · clown-anchoring `H3BlockTailAnchor` · `String Literal` (giriss) · `LoadAudioBatchFromDir` · TTS-Audio-Suite incl. `Qwen3TTSEngineNode` + `UnifiedTTSSRTNode`.
- **Re-validation results:** `H3-Person-Removal_LOCAL.json` = 0 errors/0 warnings (was the biggest gate) · `VNCCS_PoseStudio_QI2.1_REFERENCE.json` = valid (2 benign edge_type_mismatch warnings: `VNCCS_PoseStudio` output is IMAGE,VIDEO multi-type) · `TTS_Suite_TTS_SRT_REFERENCE.json` = valid (6 `node_not_reachable_from_output` warnings = the alternative engines left in the reference graph, server prunes them — expected) · `withers_has_big_nattys_LOCAL.json` = **patched → 0/0** (see below) · `minimaxH3BackgroundSwap_v21a_LOCAL.json` = code-clean; 2 placeholder INPUT selections remain (`IMG_1242_1_1.mp4` node 231, `Flux2-Klein_00502_.png` node 232 — author's files, pick real inputs in UI) · `VRGDG_MiniMaxH3_2Pass_MusicVideo_LOCAL.json` = 1 error = missing class (see below).
- **PATCH `withers_has_big_nattys_LOCAL.json` (2026-10-25):** the obvpm pack now registers the class as **`LoadImageCrop (obvpm)`** (display "Load Image & Crop (obvpm)", pack `comfyui_fearnworksnodes` — class namespaced, same functionality). Remapped nodes 123/152/5427: type → `LoadImageCrop (obvpm)`, widget `upload` (IMAGEUPLOAD) → `aspect` COMBO ("free"), inputs rebuilt as pure widgets. Node 5450 `H3BlockTailAnchor`: author's sync-bug fix renamed `drop_17_frames` BOOLEAN → **`drop_frames` INT** — set to 17. Result: 0 errors, 0 warnings.
- **PATCH `minimaxH3BackgroundSwap_v21a_LOCAL.json` (2026-10-25):** NO patch needed — internal subgraph nodes 268/255 (`SyncTileGuiderH3`) already carried the new `temporal_mode` value `carry previous frames (sequential)` in both `widgets_values[11]` and named (the SyncTile pack's old enum `guide from previous window (1 frame)` was already updated when the workflow was built). The first validation pass reported the OLD value (stale converter artifact); re-validation = clean.
- **NEW PACK `comfyui-minimax-h3-audio-T8` (T8mars, cloned 2026-10-25):** provides `MiniMaxH3AVLatentSeparateT8` (separates pass-1 video+audio latents — required by the VRGDG 2-pass music-video workflow, per the VRGDG readme dependency table). NO extra python deps. → loads on the next restart (pack count 20→21). VRGDG workflow needs exactly this one more restart.
- **v21a input note:** `IMG_1242_1_1.mp4` / `Flux2-Klein_00502_.png` are the ORIGINAL AUTHOR's files (not on this machine, searched E: tree). Before running v21a: node 231 → pick the HIGH-RES character clip, node 232 → pick the new-background image.

## 2026-10-24 — `docs\IDEOGRAM_V4_ULTRAWIDE_FILM_LANGUAGE.md` — Ultrawide cinematic Ideogram v4 film language (P9 item 7, reddit 1ucdyvr → Civitai 2674413)

- **USER RULE (verbatim): KEEP prompts/film language ONLY — do NOT apply their settings — adapt for Krea2 later.** Nothing from the workflow applied; Ideogram-4 model set NOT downloaded; v3.0 workflow kept as reference at `E:\minimax_workflow\ideogramV4Workflow_v30.json` (NOT in runnable workflows).
- **Extracted (→ doc):** the structured **JSON prompt schema** (high_level / style{aesthetics, lighting, photo, medium, color_palette[hex]} / compositional{background, elements[{type obj|text, bbox[y,x,y,x] 0–1000 grid, desc, palette}]}) = Ideogram v4's bbox spatial control + in-image text rendering; full seashell-portrait example prompt; 4 verbatim film-language sections from the workflow (subject / background / camera / lighting); long-form natural-language example; the 2176-char negative prompt (image + temporal + anatomy — reference for our own prompts); D041-safe speech-only audio line; ultrawide resolution ladder (UWHD 2560×1080 → UW4K 5120×2160).
- **Krea2 ADAPTATION (doc §5):** JSON → natural-language blocks (hex → color WORDS, bbox → top/middle/bottom × left/center/right spatial language, `type:text` → "render the text ... in the {position}"), 21:9 aspect on the one-click Krea2 workflow, + our "ONLY ONE character" quirk rule. Paste-ready template in the doc. Movie relevance: the "memory-laden hall / ghostly portrait panels" example = strongest candidate for a Jaisal/Zidhan ultrawide shot.
- **Community:** settings tip (Euler not res_multistep — NOT APPLIED) · full prompt collection HF dataset **DELETED** (404) · gallery post [civitai.com/posts/29358642](https://civitai.com/posts/29358642) PNGs carry full prompts in metadata (best remaining source).

## 2026-10-24 — `withers_has_big_nattys_LOCAL.json` — SEAMLESS VLOG 1-CLICK (P9 item 6, reddit 1x84uym → `roycho87/Seamless_vlog_workflow`)

- **Purpose:** one-click seamless vlog — consecutive H3 R2V generations flow seamlessly via **CLOWN ANCHORING**: the latent from the video IN FRONT of a new generation is unpacked, placed at the END of the new generation and masked (`MiniMaxH3MotionContext`/`SaveLatent`/`LoadLatent` + `H3BlockTailAnchor`) = context motion. "Drop first 17 frames" switch (author fixed a sync bug for it). Audio: `LoadAudioBatchFromDir` batch-loads a directory; optional Whisper transcription (`TT-*`) + `FL_ChatterboxVC` re-voice branches (switches included — keep OFF for D041).
- **Location (source):** `E:\minimax_workflow\Seamless_vlog_workflow\withers_has_big_nattys.json` (demo character 'withers'; 5 subgraphs). **LOCAL** = `user\default\workflows\withers_has_big_nattys_LOCAL.json`.
- **LOCAL REMAPS:** UNET `SDFlux\minimax\MiniMax-H3-Ref2VA-pruned_int8_convrot` → local `minimax_h3_ref2va_pruned_int8_convrot` (×2). Turbo `minimaxloras\turbo\..._resized_avg_rank_64_bf16` (variant not found anywhere) → base `minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16` (×4; **downloaded** lightx2v). CLIP nvfp4_awq + video VAE int8 convrot + audio VAE fp32 = already local, no remap.
- **PACKS (all installed → shared restart):** `h3_clown_anchoring` (H3RepackAVLatent, H3BlockTailAnchor — roycho87) · `comfyui-load-audio-batch-from-dir` (LoadAudioBatchFromDir — roycho87) · `ComfyUI-TranscriptionTools` (royceschultz: TT-WhisperTranscription/TT-LoadWhisperModel/TT-ConvertVhsAudioToAudio) · `ComfyUI_Fill-ChatterBox` (filliptm: FL_ChatterboxVC + TTS family) · `giriss/comfy-image-saver` (**`String Literal`** — exact class match; 348★) · `Isi-dev/ComfyUI-Animation_Nodes_and_Workflows` (JoinVideos — for the combiner demo) · `JaredTherriault/ComfyUI-JNodes` (utility pack, bonus). Already loaded: `ComfyUI-H3-Motion-Context` (MiniMaxH3MotionContext×3 ✓), `comfyui-obvpm` (LoadImageCrop — class in source; verify after restart), KJ/LTXV/easy/WAS/Impact ✓.
- **VALIDATE (read-only):** 9 errors, ALL `unknown_class_type` = restart gate (LoadImageCrop×3, LoadAudioBatchFromDir, String Literal, TT-Whisper×3, H3BlockTailAnchor). No partner/credit nodes. 65 nodes converted. **NOT run (D192).**
- **Also copied (demo workflows from the node-pack repos):** `clussy_origin_story.json` (combiner demo: VHS concat + JoinVideos + audio trim/concat loops) + `you_do_not_know_what_kind_of_man_i_am.json` (audio-splitter demo: Whisper + Chatterbox + PainterAudioCut for-loop + SaveAudioAdvanced).
- **Community:** clown anchoring = same method as pull-forward (latent injected at back + masked); audio loader = modified inspire node; intro video in the demo was prompted individually (not the blanket withers prompt).
- **MOVIE USE:** continuation shots that flow seamlessly from an existing scene. D041-safe with audio-branch switches OFF. NOT run (D192).
- **2026-10-25 — USER RAN IT (10:58–11:07, died at 360.80 s = the whisper tail).** Everything BEFORE whisper worked: SAM3 tracking 107/107, `ref2va_pruned_fp8_scaled` (FLOW_AV, bf16), 10/10 steps in 3:35 → 268.85 s, then **node 5420 `TT-LoadWhisperModel` crashed**: `OSError: Can't load the model for 'openai/whisper-large-v3'` — the HF cache `C:\Users\user\.cache\huggingface\hub\models--openai--whisper-large-v3` was **weight-less** so the node triggered a runtime download that died mid-file on the **xet CDN** (`File reconstruction error: CAS Client Error … us.aws.cdn.hf.co/xorbs/…`). The pack (`ComfyUI-TranscriptionTools\components\load_whisper_model.py`) hardcodes a 12-entry model_id combo (default `openai/whisper-large-v3`, `use_safetensors=True`, no retry, **no local-path option**) → **fix = pre-populate the cache** (`data\whisper_preload_tmp.py` background job: 11 files — single `model.safetensors` ~3.1 GB + config/tokenizer set, fp32 shards skipped; 6×retry; verify `from_pretrained` from cache offline). After the cache is full the node loads 100 % offline — zero risk to the working setup. **Second latent blocker fixed:** `LoadAudioBatchFromDir` (#5206) + its paired #5451 PrimitiveNode pointed at **`W:\StableDiffusion\ComfyFlux\Comfy_UI_V61\ComfyUI\output\prepped_audio\withers`** — W: **does not exist on this machine** (author's drive). Both widget values (positional + named, 4 occurrences) → **`E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output\prepped_audio\withers`** (dir + README created: one audio file per vlog clip, alphabetical, D041 no music). Backup `withers_has_big_nattys_LOCAL.json.bak_audiofix_20261025`; node/link counts preserved. **Non-fatal, not chased:** 2× `int() argument must be a string... not 'NoneType'` warnings (11:06:23) = UUID-template nodes with unmapped optional INT widgets during prompt conversion — the run proceeded normally.

## 2026-10-24 — `MiniMax-H3-Character-Swap-Mask_LOCAL.json` — CHARACTER SWAP via H3 Reference-to-Video + LoRA, MASK variant (P9 item 5, reddit 1xbljy9 → NextDiffusion tutorial)

- **Purpose:** replace the character(s) in an existing video using a **character-sheet reference** — motion/scene/audio preserved. **MASK variant**: SAM3_VideoTrack tracks the original character → SAM3_TrackToMask → R2V pass (sheet + swap LoRA + turbo) → `ImageCompositeMasked` composites the result **only onto the tracked subject** (background untouched); original audio wired straight from VHS_LoadVideo to the combine (D041-safe).
- **Location (source):** `E:\minimax_workflow\MiniMax-H3-Character-Swap-Mask.json` (flat UI, 30 nodes, NextDiffusion storage download). **LOCAL** = `user\default\workflows\MiniMax-H3-Character-Swap-Mask_LOCAL.json`.
- **LOCAL CHANGES:** video → `distracted_guide.mp4`, ref → `char1_sheet.png` (use `char2_sheet.png` for Zidhan — both in `input\`), removed floating `VAEDecodeAudio` node (redundant — audio already wired from the loader, link 30). **NO model remaps needed** — workflow already references `qwen3vl_32b_minimax_h3_nvfp4_awq` (our standard).
- **Models (all local):** `minimax_h3_ref2va_pruned_fp8_scaled` (UNET — **downloaded** ✓ Comfy-Org) · `h3_character_swap_v1.5.safetensors` (akatz-ai — **downloaded ✓** 147 MB; newer than the `h3_character_swap_pro4500_1000` we had) · `minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16` (lightx2v — **downloaded** ✓; both stacked via rgthree Lora Loader Stack) · `sam3.1_multiplex_fp16.safetensors` (checkpoints — **downloaded** ✓ ~1.7 GB) · video VAE fp16 + audio VAE fp32 ✓ · CLIP nvfp4_awq ✓.
- **VALIDATE (read-only): CLEAN — valid=true, 0 errors, 0 warnings, no partner/credit nodes. NOT run (D192).**
- **Community (top comment):** inject a LITTLE noise/blur over the original subject before the reference node → less retention of the original character's features; use the MINIMUM needed (too much = lost facial expressions; keep it a toggle).
- **MOVIE USE:** fix a drifted face in a finished scene — swap Jaisal/Zidhan in via their sheets. Author limitations: likeness can drift, details may blend, scene cuts can drift timing (extra prompting helps). Character sheets with front/side/3-quarter views work best.
- **Related (not run):** tutorial page `nextdiffusion.ai/tutorials/minimax-h3-video-character-swap-with-reference-to-video-in-comfyui`. HF `WarmBloodAban/Minimax-h3_Singularity` repo = **Singularity ref2va v2 family** (v2_int8 34 GB full / v2_pruned_int8 20.9 GB / v1.3_int8 — we already have v1.3 **Pruned** int8 = the pruned line of this repo) + `MiniMax_H3_Singularity_Prompt_Writing_Specification_Enhanced_EN.md` (19 KB prompt spec — useful reference, keep at `E:\minimax_workflow\`).
- **2026-10-25 — user: "didnt really worked because of the prompt maybe" → DEPRIORITIZED** ("i will put some more time in this when there is an actual need, right now its good to have these"). Observations for the next attempt: main prompt (node #5) carries the author's typo `<Vdieo_1>` (harmless — H3 still mapped the tag — but fix when editing); SAM3 tracking word is `woman` (node #950 `CLIPTextEncode`) → use `man` / "the man in the white t-shirt" for Zidhan scenes; the R2V widget prompt (#26, `@Video0 @Image1…`) is generic and needs no per-scene edits. **Prep is now one command:** `utilities\prep_swap_run.py --template … --video <mp4> --sheet <png> --track <word>` (clones the template, swaps video/sheet/track + auto-substitutes the tracking word in the main prompt; template never modified; see CURRENT_TASK 2026-10-25 entry).

## 2026-10-24 — `H3_Recast_LOCAL.json` — H3 RECAST: swap up to 3 people in one pass (P9 item 4, reddit 1x9n0dl → `Bambushu/h3-recast`, MIT)

- **Purpose:** recast the people in an existing clip (1-3, one pass) — motion/set/clip's OWN audio stay (D041-safe: no music involved). Swap engine = H3 ref2va + **BFS character-swap LoRA** (NRDX). Optional FaceRefine lip-repair pass (reuses the swap from cache, ~2 min on 5090).
- **How:** one clip (single shot, no hard cuts) → edit ONE frame so everyone has their new look (scene reference) → one line per person (`the woman in the red dress becomes an old woman with long silver hair` — `becomes`/`turns into`/`->`/`=` splits current→new look) → Run. **HARD RULE: write a line for EVERYONE in the shot** (a person left out gets re-dressed). Motion/hands/lips/clothes from the CLIP; faces+bodies from the SCENE REFERENCE.
- **Location (source):** `E:\minimax_workflow\h3-recast\H3_Recast.json` (App mode, subgraphs; example inputs pre-copied to `ComfyUI\input\`: distracted_guide.mp4 + scene ref + 2 faces). **LOCAL** = `user\default\workflows\H3_Recast_LOCAL.json`.
- **LOCAL REMAPS:** CLIP `qwen3vl_32b_minimax_h3_int8_convrot` → local `qwen3vl_32b_minimax_h3_nvfp4_awq` (×2). `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_resized_avg_rank_21_bf16` NOT FOUND anywhere (HF lightx2v/Kijai, Civitai, web) → substituted base `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16` (lightx2v, already local 1865 MB).
- **Models:** `minimax_h3_character_swap_v1.0_ref2va_r64_gl` (BFS, Civitai 2027766/3401556 — **ALREADY LOCAL** ✓ 591 MB) · ref2va_pruned_int8_convrot ✓ · **fl2va_int8_convrot (lip repair) + fl2v_turbo_8step v1.0 — DOWNLOADING** (pwsh-274) · `taeh3.safetensors` (Kijai Tiny TAE, preview — **downloaded ✓** models/vae) · face_yolov8m.pt (models/ultralytics/bbox — **ALREADY LOCAL** ✓) · insightface buffalo_l auto-downloads on first lip-repair run.
- **PACKS:** `ComfyUI-H3-NativeAudioLock` (class `MiniMaxH3NativeAudioLock` — copied from `Shrek3OnVH5/MiniMax-H3-NativeAudio-MusicVideo-Workflow` into `custom_nodes`; **class already in live object_info = pack was already installed earlier** → no restart needed for it). FaceRefine pack loaded ✓ (H3FaceTrackCrop/H3FaceStitch/H3InjectVideoLatent/H3PerFrameDenoise/H3FaceSelect/H3FaceMaskSAM/H3FaceTransformInfo). GetNode/SetNode resolved (ComfyUI version OK).
- **VALIDATE (read-only):** 1 error = subgraph internal UNETLoader (1113/1108) `weight_dtype required_input_missing` — **CONFIRMED CONVERTER BLIND SPOT**: node is byte-identical to a native production UNETLoader and a standalone copy of the same node validates clean; the author's UI-saved file is the ground truth. 1 harmless warning (PrimitiveInt edge — INT is in the accepted list). 81 nodes converted. **NOT run (D192).**
- **Community (56 comment blocks, top):** AUTHOR confirms the 2-stage design — "the main swap takes ONE image: a frame of your clip with everyone edited… the identity source for the whole clip. There's a second step for likeness: the FaceRefine pass (lip repair toggle) — you give it a **face photo of a person** and it re-renders just their face crop, tracked through the whole clip, **with that photo as the reference**." (Our LOCAL already wires both stages.) Avoid the example video's child faces (community noise).
- **Movie relevance:** recast background people in a rendered scene (extras/crowds) or swap Jaisal/Zidhan into an existing clip. 16 GB VRAM + 64 GB RAM required — we have both (~18 min per 6 s / 3 people on a 5090).
- **Also copied:** Shrek3OnVH5's `MiniMaxH3_NativeAudio_MusicVideo_TEMPLATE.json` (**⚠ D041: music-video template**) + `RIFE_WAN_Method_Interpolation_TEMPLATE.json` (frame interpolation — relevant to item 6 seamless vlog) into `user\default\workflows\`.

## 2026-10-24 — `VRGDG_MiniMaxH3_2Pass_MusicVideo_LOCAL.json` — 2-pass H3 MUSIC-VIDEO recipe (P9 item 3, reddit 1xahodr → `vrgamegirl19/comfyui-vrgamedevgirl` Beta2.0)

- **Purpose:** theatrical singing-performance video, AUDIO-DRIVEN (the song drives the performance). **⚠ D041: music-driven — NOT for our no-music movie; user's other content.**
- **Recipe (author's exact settings):** Pass 1 = H3 **Singularity ref2va** (local `Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8`), **25 steps**, audio-driven (`LoadAudio` → `VRGDG_MiniMaxH3AudioDrive`). Pass 2 = **`minimax_h3_fl2v_turbo_8step` LoRA @ 4 steps, denoise 0.35** + LEARNED 3D latent upscale (`VRGDG_MiniMaxH3LatentUpscaleModelLoader` + `VRGDG_MiniMaxH3LearnedLatentUpscale` + `VRGDG_MiniMaxH3ReplaceUpscaledVideoLatent`) + `MiniMaxH3AVLatentSeparateT8` + `LTXVAudioVAEDecode` + `VHS_VideoCombine`.
- **Location (source):** `E:\minimax_workflow\VRGDG_MiniMaxH3_2Pass_MusicVideo_Shareable.json` (fetched raw from branch Beta2.0). **LOCAL** = `user\default\workflows\VRGDG_MiniMaxH3_2Pass_MusicVideo_LOCAL.json` (upscaler name remapped `minimax_h3_latent_upscaler_3d_bf16` → local `minimax_h3_latent_upscaler_3d_conv_v1_bf16` + Note node).
- **Models (all LOCAL ✓):** Singularity ref2va pruned v1.3 int8 · qwen3vl_32b nvfp4_awq · video VAE fp16 + audio VAE fp32 · **`minimax_h3_fl2v_turbo_8step_v1.0_768p_comfyui_bf16` (lightx2v/Minimax-h3-Turbo — DOWNLOADED ✓, was missing; we only had the 4step twin)** · upscaler conv_v1 bf16 (LBH).
- **PACK:** `comfyui-vrgamedevgirl` (v9.1.1, Beta2.0) = full builder app (builder/runner/MCP server/agent API/storyboard/LUTs). `__init__.py` is fault-tolerant (per-submodule try/except); the `minimax` modules the workflow needs import **nothing missing** → 4 VRGDG classes + T8 load on restart. **Copied into `custom_nodes\comfyui-vrgamedevgirl`** (source copy in `E:\minimax_workflow\`). Builder UI node = `VRGDG_MusicVideoBuilderUI` (community correction: docs' "VRGDG AI Video Builder UI" name is wrong).
- **Community (top comments):** ref2va only — **no start frames** (character/environment lock from H3 refs alone) · 2nd pass keeps far/background faces usable ("still blurry lol but helps") · full-video mode = the VRGDG Video Builder (agent-driven via MCP/API; Claude wrote all prompts, ~8% of a $20 plan) · story mode in development.
- **VALIDATE (read-only):** clean except the 5 VRGDG-pack classes (expected, restart-gated). **NOT run (D192).** **GATE:** shared restart.

## 2026-10-24 — `minimaxH3BackgroundSwap_v21a_LOCAL.json` — H3 BACKGROUND REPLACEMENT 4K 600+ frames (P9 item 2, reddit 1xbzw1o → `NyckM/Bruxosdovfx-SyncTile-MiniMax-H3-v5.4`)

- **Purpose:** replace the background of a person clip (keep the person, swap the
  background) at 4K, 600+ frames. Technique = overlapping spatial tiles × temporal
  windows; every model call predicts ALL regions and blends into one canvas → a
  SINGLE denoising trajectory (no tile seams, no chained clips, VRAM = one region).
- **Location (source):** `E:\minimax_workflow\Bruxosdovfx-SyncTile-MiniMax-H3-v5.4\workflow\minimaxH3BackgroundSwap_v21a_guiaFrameAnterior.json` (UI format, 4 subgraphs). **LOCAL ADAPTATION** (our build) = `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\minimaxH3BackgroundSwap_v21a_LOCAL.json` — 4 model references remapped to local files (see below) + a Note node documenting the remaps.
- **4 subgraphs:** (0) core model+LoRA (UNETLoader + CLIPLoader + 2× VAELoader + easy loraStack ×3 + loraStackApply); (1) input (ResizeImageMaskNode ×2 + EmptyMiniMaxH3LatentAV + ResolutionSelector); (2) SyncTile sampling (KSamplerSelect + LTXVSeparateAVLatent + SamplerCustomAdvanced + RandomNoise + SplitSigmas + BasicScheduler + ModelAttentionBackend + VAEDecodeTiled + **SyncTileGuiderH3** + **SyncTileRef2VAConditioningH3** + PrimitiveStringMultiline prompt); (3) 3D latent-upscale stage (MinimaxH3LatentUpscaler3D + SyncTileRef2VAConditioningH3 + SyncTileGuiderH3 + LTXVConcatAVLatent + ManualSigmas + SamplerCustomAdvanced + **SyncTileStreamDecodeVideoH3**).
- **LOCAL MODEL REMAPS (original → local):** UNET `Minimax\minimax_h3_fused_refdelta_r1024_turbo8_mystic07_int8_convrot` (21 GB, NOT local) → `minimax_h3_ref2va_pruned_int8_convrot.safetensors` (+PDMD 4-step distill LoRA @1.0 = the author's own stated alternative stack). Video VAE `Minimax\minimax_h3_lynnreal_light_vae_int8_convrot` → `minimax_h3_video_vae_int8_convrot.safetensors` (full VAE). Audio VAE `Minimax\minimax_h3_audio_vae_fp32` → same name minus the `Minimax\` subfolder. CLIP `qwen3vl_32b_minimax_h3_int8_convrot` → `qwen3vl_32b_minimax_h3_nvfp4_awq` (same model, nvfp4_awq quant).
- **LoRAs in stack** (`models/loras/minimax/`): `Background Replace v3.safetensors` @1.0 (5-way merge: Facial Realism CloseUp prithivMLmods 1.0 + H3 Character Swap Akatz Labs 1.0 + Realism People Lovis Odin/fal 1.0 + Head Swap v1.0 r32 Alissonerdx 0.2 + VFX Edit v1.0 r128 Alissonerdx 0.2 — BF16 ~1.91 GB, **downloaded ✓**), `minimax_h3_lms_v1.0_r64.safetensors` @0.3 (source-guided sharpening, Alissonerdx — **downloaded ✓**), `minimax_h3_pdmd_4step_lora_avg_rank_57_bf16.safetensors` @1.0 (Kijai PDMD 4-step distillation — **downloaded ✓ 532 MB**). Latent upscaler `minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors` (LBH-123-AI — **downloaded ✓ 658 MB**; + i2v/r2v example templates in `E:\minimax_workflow\`).
- **PACKS (awaiting shared restart):** `Bruxosdovfx-SyncTile` (SyncTile*H3 nodes) + `Video-Util-ComfYUI` (BruxosSaveVideoPro/BruxosLoadVideoPro/BruxosLoadImage) — both cloned into `custom_nodes`. LBH `MinimaxH3LatentUpscaler3D` already loaded. **No old `ComfyUI-SyncTile-H3` present** (nothing to delete). `easy loraStack`/`loraStackApply` = ComfyUI-Easy-Use (already installed). All native classes (ResizeImageMaskNode, ResolutionSelector, EmptyMiniMaxH3LatentAV, LTXV*, VAEDecodeTiled, etc.) verified against live object_info.
- **Community guidance (top comments):** NO mask needed · use the v21a workflow · **FEED HIGH-RES character clip** (low-res input = "pasted character" look) · the model follows the reference frame you send.
- **VALIDATE (read-only):** clean except the 6 new-pack classes (expected, restart-gated) + PDMD LoRA enum (resolves after download+refresh). **NOT run (D192).**
- **GATE:** shared ComfyUI restart (loads SyncTile + Bruxos packs). All models on disk. **D192: user runs.**

## 2026-10-24 — vLo (PxTicks/vlo) — local AI video editor repo cloned + analyzed (P9 item 1)

- **What:** free local open-source AI video editor (AGPL-3.0, v0.3.1). Full-stack web app (React/TS + PixiJS + mediabunny/webcodecs frontend, Python FastAPI backend) in a Chromium browser at `http://127.0.0.1:6332`. Frame-accurate NLE: color grading, keyframes/splines, transitions, blending modes, motion paths, mask algebra, beat detection.
- **AI:** SAM2 point masking + auto crop/stitch for video inpainting · SAM-Audio semantic stem separation (P1-relevant) · **LIVE ComfyUI bridge** — sends timeline selections/images/videos to ComfyUI with automatic aspect-ratio adjustment, runs any workflow back onto the timeline.
- **Ships default timeline-editing workflows** (`backend/assets/.config/default_workflows/`, each with a `.rules.json` sidecar): `vlo_minimax_h3_{i2v, inpaint, inpaint_flf2va, masked_guide, r2v, ttm, fun_controlnet_union}`, `vlo_krea2_turbo` (our P4 stills), `vlo_klein_multi` (our P3!), `vlo_gimm_vfi` (frame interpolation), `vlo_ltx2_5_{inpaint, clean_plate, ic_edit}`, `vlo_qwen_image_2_1_edit`.
- **Install:** git prerequisite only. `install.bat -y --profiles all --cuda-torch` provisions vlo-managed Node 22.22.1 + Python 3.13.12 (uv) + npm ci + frontend build + backend venv + CUDA 13.0 torch + SAM2 + SAM-Audio. **GOTCHA:** the `D:\models\ai-movie` junction breaks the vite build (absolute-filename emit) → run the installer from the REAL path `F:\ModelArchive\ai-movie\repos\vlo`. **INSTALL COMPLETE** (log `D:\models\ai-movie\logs\vlo_install2.log` tail: "[INFO] Installation complete / Run run.bat to start vlo"). **GAP:** SAM-Audio install FAILED — backend venv resolved to Python 3.10.6 but `sam-audio==0.1.0` requires ≥3.11 (unresolvable); vLo handles it gracefully (app reports the feature as blocked with a retry command). Everything else (SAM2, frontend, backend, 4 ComfyUI node packs) ✓.
- **Integration with OUR ComfyUI:** first-launch dialog → "Choose ComfyUI folder" → `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI`. vLo does NOT install nodes into a foreign ComfyUI → ran `scripts/install-comfyui-nodes.py` (COMPLETE ✓): cloned the 4 missing packs (kijai/ComfyUI-WanVideoWrapper, PxTicks/ComfyUI-vlo, Fannovel16/comfyui_controlnet_aux, kijai/ComfyUI-GIMM-VFI) + pip requirements for all 8. **All → shared restart list (P7).**
- **Env vars:** `COMFYUI_URL` (default = our 127.0.0.1:8188), `COMFYUI_INSTALL_DIR`, `SAM2_DEVICE`, `SAM2_MAX_PROPAGATION_FRAMES` (900). Update = `update.bat`. **Movie relevance:** background replacement (item 2), long shots (item 6), character replacement (items 4/5), P1 audio stems, DaVinci-complement grading. Details → REPOS.md "Video editing" section.

## 2026-10-24 — ONE-CLICK TEST BATCH (8 files) — built from the pack's shipped V.01 template (user directive: build workflows for post-restart testing)

**Builder:** `D:\models\vsCodeMcp\utilities\build_oneclick_workflows.py` (reusable —
config template + per-job list; outputs `k2f_<char>_<scene>_16x9_oneclick.json`).
**Template:** pack's shipped `Vionex - Krea 2 Film (V.01).json` (single `Krea2OneNode` +
MarkdownNotes). All settings = the pack's own expansion code (no hand-assembled nodes).
**Config per file:** mode i2i / `i2i.pipeline=identity_edit`, `uploads.image` =
`jaisal_final_ref.png` / `zidhan_final_ref.png` (canonical anchors in `input\`),
scene-specific prompts (identity clause + FINAL 6-scene set), 1928×1088 16:9 2MP,
Fast preset (8 steps, cfg 1, euler/simple, RES4LYF + 3-step 0.27 refine),
model `krea2_turbo_bf16.safetensors`, clip `qwen3vl_4b_fp8_scaled.safetensors`,
vae `wan_2.1_vae.safetensors` (official — auto-download), the TWO managed movie LoRAs
@1.0 (`Krea 2\canon_krea2` + `Krea 2\cinematic_movie_still_krea2` — auto-download),
DEFAULT_FILM_NEGATIVE.
**Files (all in `user\default\workflows\`):**
| File | Character | Scene | Seed |
|---|---|---|---|
| `k2f_jaisal_movie_shot_16x9_oneclick.json` | Jaisal | S1 paddy (original build; ref updated to `jaisal_final_ref.png`) | 90201 |
| `k2f_jaisal_S1_paddy_16x9_oneclick.json` | Jaisal | S1 paddy | 90201 |
| `k2f_jaisal_S2_house_16x9_oneclick.json` | Jaisal | S2 behind Kerala house | 90202 |
| `k2f_jaisal_S3_interior_16x9_oneclick.json` | Jaisal | S3 inside house | 90203 |
| `k2f_jaisal_S4_bike_16x9_oneclick.json` | Jaisal | S4 Kerala bike | 90204 |
| `k2f_jaisal_S5_7s_ground_16x9_oneclick.json` | Jaisal | S5 7-a-side ground | 90205 |
| `k2f_jaisal_S6_village_16x9_oneclick.json` | Jaisal | S6 village | 90206 |
| `k2f_zidhan_S1_paddy_16x9_oneclick.json` | Zidhan | S1 paddy | 90301 |

**Status:** all validated — ONLY error each = `Krea2OneNode unknown_class_type`
(FilmStudio pack not loaded — EXPECTED; everything else converts clean).
**GATE:** the shared ComfyUI restart (P7) loads FilmStudio. **USER TESTS AFTER
RESTART:** open a file → queue (first run auto-downloads the 2 movie LoRAs +
`wan_2.1_vae`, internet needed). Recommended order: S1 Jaisal (bar check) → S2–S6 →
Zidhan S1. Fallback if oneclick underdelivers: hand-built `..._qwenvae` variants.

---

## 2026-10-24 — `k2f_jaisal_movie_shot_16x9_oneclick.json` — THE PACK'S SHIPPED WORKFLOW, filled with our S1/Jaisal config (new top candidate)

**Purpose:** user directive — "just create a normal workflow out of the workflows they
provided." This IS their `Vionex - Krea 2 Film (V.01).json` (single `Krea2OneNode` +
MarkdownNotes), with node 13's JSON config widget filled: **mode i2i /
`i2i.pipeline=identity_edit`**, `uploads.image = jaisal_ref.png` (input\), S1 paddy
prompt (Jaisal identity clauses), 1928×1088 16:9 2MP, Fast preset (8 steps, cfg 1,
euler/simple, RES4LYF + 3-step 0.27 refine), seed 90201 fixed, model
`krea2_turbo_bf16.safetensors`, clip `qwen3vl_4b_fp8_scaled.safetensors`,
**vae `wan_2.1_vae.safetensors`** (official — auto-downloaded), **the two managed
movie LoRAs @1.0** (`Krea 2\canon_krea2` + `Krea 2\cinematic_movie_still_krea2` —
auto-downloaded), DEFAULT_FILM_NEGATIVE, refinement 3@0.27.
**Location:** `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\k2f_jaisal_movie_shot_16x9_oneclick.json`
**Status:** validated — ONLY error = `Krea2OneNode unknown_class_type` (FilmStudio pack
NOT loaded — EXPECTED). **GATE: the shared restart (P7) loads FilmStudio + Herrgotts +
LongTakeNoCuts. After restart: open this file → queue. First run fetches the 2 movie
LoRAs + wan_2.1_vae (internet).** This supersedes the hand-built variants (A/B/C/D/E/F)
for the movie-shot recipe. Details → EXPERIMENTS.md 2026-10-24 entry.

---

## 2026-10-24 — `k2f_jaisal_movie_shot_16x9.json` — Krea2 movie-shot still with the learned Film-Studio recipe

**Purpose:** first 16:9 movie-frame still (Jaisal, S1 paddy after harvest) built with the
Krea2 Film Studio technique WITHOUT the pack (all loaded nodes) — fixes the grainy /
black-spot / 9:16-portrait look of `k2f_jaisal_crookednose`.
**Location:** `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\k2f_jaisal_movie_shot_16x9.json`
(built by `utilities/build_k2f_movie_shot.py` from the k2f source file; seed 90201).
**Graph:** UNET `krea2_turbo_bf16` → `krea2_identity_edit_v1_2` @1.0 →
`Krea2EditModelPatch` (ref_boost 4.0, ref_a 1.0, fit_mode 'fit', vae `krea2RealVae_v10`,
source_image wired from `jaisal_ref.png` — pixel-fit path into the 16:9 canvas) →
`Krea2EditGroundedEncode` POS (S1 scene) + NEG (empty prompt) → `ClownsharKSampler_Beta`
#1 (RES4LYF multistep/res_2m + beta57, 10 steps, cfg 1, denoise 0.65) on
`EmptyLatentImage 1928×1088` → `ClownsharKSampler_Beta` #2 (3 steps, denoise 0.27
refine) → `VAEDecode` (`krea2RealVae_v10`) → `SaveImage` (prefix
`k2f_jaisal_movie_shot_16x9`).
**Status:** validated (valid, 0 errors). First-round runs (agent-run, before D192):
A (res_2m/beta57 + krea2RealVae_v10) = speckled; B (raw_bf16) = total collapse; C
(denoise 0.45) = character dropped; D (pack's exact samplers + krea2RealVae_v10) =
mottled paint texture. **USER REJECTED ALL FOUR** ("pixelated, grainy"). Root cause:
wrong VAE (`krea2RealVae_v10`); the pack's own code uses `qwen_image_vae` (the
user-approved k2f VAE).
**CORRECTED FILES (built + validated 2026-10-24, USER runs — D192 no agent runs):**
- `k2f_jaisal_movie_shot_16x9_qwenvae.json` — **E, TOP PICK** = A's graph (res_2m/beta57,
  10+3 steps, 0.65/0.27) + `qwen_image_vae`. Output prefix `..._qwenvae`.
- `k2f_jaisal_movie_shot_16x9_packrecipe_qwenvae.json` — **F, backup** = pack's exact
  sampler recipe (`linear/euler`+`beta` 12/15 → `exponential/res_4s_munthe-kaas`+
  `kl_optimal` 3/15) + `qwen_image_vae`.
**Run order (user):** E first → if clean, recipe locked for all 6 scenes; if still
speckled → F → if both bad, next knobs per EXPERIMENTS.md (grounding_px 384, seed,
cleaner ref from the Klein character sheets).
**Known issues:** none structural (both validate 0 errors). Details → EXPERIMENTS.md
2026-10-24 entry.
Details → EXPERIMENTS.md 2026-10-24 entry.

---

## 2026-10-24 — Krea2 Film Studio pack installed (Shrey-1o1/ComfyUI-Krea2-FilmStudio-Vionex) — shipped workflow V.02 noted

**Pack:** `Shrey-1o1/ComfyUI-Krea2-FilmStudio-Vionex` ("KREA 2 Film Studio" by VIONEX,
surfaced via reddit r/StableDiffusion 1vn7avz) cloned to
`E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\ComfyUI-Krea2-FilmStudio-Vionex`
(depth 1). **NOT loaded yet — same pending ComfyUI restart as the long-shot packs.**
Shipped workflow `Vionex - Krea 2 Film (V.02).json`: single `Krea2OneNode` (widgets =
JSON config blob: mode t2i, preset Fast, prompt, negative) + 3 MarkdownNotes; outputs
image/latent/used_seed. Pack classes: Krea2OneNode (+ MultiReferenceEncode,
ReferenceDownscale, ImageFit, PromptTemplate, PromptStyle, DiversityNoise, SaveImage).
**Stills-only — no MiniMax nodes.** Details + deps verification → EXPERIMENTS.md
2026-10-24 entry; catalog → REPOS.md.

---

## 2026-10-24 — Herrgotts-H3-Infinite-Continuation-Suite v1.4 INSTALLED + ANALYZED (FL2VA clip-chain long videos with native Masked AV continuation)

**Pack:** `HerrgottMargott/Herrgotts-H3-Infinite-Continuation-Suite` cloned to
`E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\Herrgotts-H3-Infinite-Continuation-Suite`
(depth 1). **NOT LOADED YET — same pending ComfyUI restart as H3-LongTakeNoCuts** (both load on
the same restart). GPL-3.0 code. Lazy runtime hooks (installed only when a continuation node first
executes, never at startup). Well-engineered: pure math modules, 7-file regression test suite,
VALIDATION.md, CHANGELOG.

**The 27 nodes (4 generations; v1.4 current, v1.3/v1.1/v1.0/v0.x kept for compat/A-B):**
v1.4 chain = `H3ContinuousStartV14` (clip 1, T2VA/I2VA/L2VA/FL2VA conditioning, optional First/
Last Frames) → `H3ContinuousContinueV14` (**native Masked AV continuation** — copies the previous
clip's FULL AV latent directly into the new target and protects it in-place via ComfyUI's native
per-stream denoise masks; `duration_mode` default **Net New Content**; `audio_tail_carryover`
default **Full Previous Tail**) → `H3ContinuousAnalyzeHandoverV14` (detects FL2VA's frozen/
unstable/brightness landing tail, snaps the safe visual endpoint backward to the latest exact
Masked-AV boundary — one shared boundary for stitch + next protected context) →
`H3ContinuousStitchOutputV14` (Full / Stitch Ready / Final Clip) → `H3ContinuousSeamlessJoinV14`
(context-aware video crossfade 4f + audio de-click 15 ms) → `H3ContinuousStitchSavedChainV14`
(**memory-bounded** — decodes one saved AV latent at a time; peak memory ≈ one clip, not the
whole chain) + `H3ContinuousSaveLatent` / `LoadLatent` / `LatentInfo` (full AV latent + handover
metadata save/load).

**Key mechanics (README + code verified):**
- Exact joint AV context lengths = `39 + 51k` pixel frames (39/90/141/192…); default **39 frames
  ≈ 1.625 s** @ 24 fps = 12 video-latent steps = 65 audio-latent ticks @ 40 Hz.
- Protected video prefix gets native denoise mask `0` (preserve); future video `1` (generate);
  audio independently protected (a spoken word can continue past the visual seam — **dialogue
  continuity**; the suite's killer feature for our dubbing pipeline).
- **Net New Content** = requested Duration counts NEWLY generated visible video after the
  39-frame head (5 s → 158 total frames, 119 new ≈ 4.96 s) — convenience, costs sampling
  time/memory (longer latent).
- **Quality resets:** repeated **Last Frame** keyframe anchors pull composition/identity/quality
  back toward a clean reference before drift accumulates; auto-growing **Qwen References**
  (Qwen-only pictures — identity/clothing/details; picture_map diagnostics).
- H3 runs 24 fps, `17k+5` frame grid.

**CRITICAL REQUIREMENT — VERIFIED SATISFIED:** v1.4 needs a current ComfyUI core with **PR
#15375 native per-stream H3 denoise masks** (the suite probes live capabilities, no shim). Our
core = **v0.37.0 @ 8d534945e (2026-09-27)** — `comfy/ldm/minimax/model.py` verified to carry
separate `denoise_mask` (video) + `audio_denoise_mask` (audio) in `forward()`, masked rows run at
`sigma = m * sigma_stream`. ✓✓

**Models: ALL PRESENT on disk** (referenced by the example workflows):
`minimax_h3_fl2va_pruned_int8_convrot.safetensors` ✓ · `qwen3vl_32b_minimax_h3_nvfp4_awq.
safetensors` ✓ · `minimax_h3_video_vae_fp16.safetensors` ✓ · `minimax_h3_audio_vae_fp32.
safetensors` ✓. Optional SageAttention KJ patch (KJNodes ✓ installed; SageAttention itself
optional — bypass if OOM/unstable).

**Example workflows (copied to `E:\minimax_workflow\Herrgotts-H3-Infinite-Continuation-Suite\`):**
`01_Start` (clip 1, First+Last frames) · `02_Continue` (loads previous AV latent + handover
metadata → clip 2+) · `03_3Clip_Showcase_AutoStitch` (Start → Continue ×2 → auto-stitch, one
queue) · `04_Stitch_Saved_Chain` (memory-bounded assembly of separately-generated clips) ·
README.md · **`Infinite-Continuation-Suite_v1.4_Example-1.mp4`** (6.7 MB — 11-clip stitched
v1.4 demo).

**Limitations (README):** no HQ audio reset — audio can drift over very long chains (visuals can
reset via Last Frames; audio cannot); `Full Previous Tail` preserves only audio that already
exists (a mid-word cut still needs regeneration); Net New Content = longer sampling; keyframe-FREE
continuation less tested; historical v1.3 bad-start issue (fixed by ComfyUI restart) — v1.4
designed to remove that failure mode, keep watching same-session stability.

**vs H3-LongTakeNoCuts (P7 first half):** LongTakeNoCuts = motion-CONTEXT chain + SAM3-masked
refine-blend (extends an R2V shot; low-level nodes; best for one continuous shot like a 360°
environment walk-through or the intro oner). Herrgotts suite = **FL2VA clip CHAIN** with
freeze-safe handover + quality resets + dialogue tail carryover + memory-bounded stitch (best for
long multi-clip scenes with known endpoints and DIALOGUE — e.g. movie scenes S2/S3/S5 where
characters talk across a 15–30 s continuous shot). Complementary, not competing — both load on
the same restart.

**Use cases for us:** (1) movie scenes with long dialogue (continuation keeps a spoken word
unbroken across the seam → feeds P1 lip-sync cleanly), (2) long environment/character takes with
Last-Frame quality resets, (3) memory-bounded assembly of very long projects (clip-by-clip
generation → one final stitch), (4) intro video alternative route.

**Status:** INSTALLED (not yet loaded) + ANALYZED + CORE CAPABILITY VERIFIED + MODELS VERIFIED +
EXAMPLES COPIED. NEXT: restart → validate the 4 example workflows → test run (03 showcase first)
→ P7. See PENDING_ITEMS.md P7.

---

## 2026-10-24 — H3-LongTakeNoCuts pack INSTALLED + example workflows copied (long oner / anti-degradation for MiniMax H3 motion-context)

**Pack:** `xyzDist/H3-LongTakeNoCuts` cloned to
`E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\H3-LongTakeNoCuts` (git, depth 1).
**NOT LOADED YET — needs a ComfyUI restart** to register the 4 nodes (do NOT restart while the user
is mid-Klein-workflow; restart at a convenient point, then verify the 4 nodes appear).

**The 4 nodes (category `H3-LongTakeNoCuts`):**
- **`H3BlendLatentsByFrames`** — per-frame blend of TWO H3 AV nested latents (video+audio via
  `comfy.nested_tensor.NestedTensor`). Keyframe schedule STRING in PIXEL frames (auto-scaled to
  latent frames by `latent_frames/pixel_frames`), e.g. `"0:0, 22:0, 44:1"` = frames 0–22 fully
  latent1, ramp to latent2 by frame 44; `linear` or `smooth` (cosine) interpolation. Optional MASK
  (spatial, downscale-on-CPU-first to avoid ~51 GB alloc) restricts the blend to masked (white)
  regions. Audio: take from one source (default latent1) or blend with same factors.
- **`H3VideoLock`** — sets `noise_mask` on ANY latent (auto-detects H3 AV nested / video / image):
  no mask = FULL LOCK (all zeros); with mask white=change/black=lock; `invert_mask` option; emits a
  report string. Audio mask left OPEN (1.0).
- **`KeyframeMask`** — builds a per-frame MASK `[F,H,W]` from a schedule string (`"5:1, 10:0"`),
  `linear`/`hold` interpolation; W/H + frame count can auto-follow a reference MASK input.
- **`MaskLevels`** — mask output-levels (black_level/white_level/gamma) — for softening SAM3 masks.

**Example workflows (copied to `E:\minimax_workflow\H3-LongTakeNoCuts\`):**
- `LongTakeNoCuts_example_workflow__v02.json` (45 nodes) = **the one to use** (user call). v1 (38
  nodes) kept for comparison. `character.png` (2 MB) = example character ref.
- v2 pipeline = native H3 **motion-context chain** (NikoDemon80 `comfyui-h3-motion-context` —
  INSTALLED ✓; README warns the `ComfyUI-H3-Motion-Context-MultiRef` fork breaks it — we do NOT
  have the fork ✓) + a **Refine resample pass** (few steps, denoise 0.5–0.6, character mask via
  core `SAM3_Detect` + `GrowMaskWithBlur`) + **`H3BlendLatentsByFrames`** that blends the refined
  latent back into the motion-context latent from frame 22→30 (v2 schedule `0:0, 22:0, 30:1`).
- **Key v2 nodes/widgets:** `MiniMaxH3ReferenceToVideo` `['', 1344, 768, 124, 'match']` ·
  `ResolutionSelector` `['16:9 (Widescreen)', 0.7, 32]` · `MiniMaxH3HybridLoader`
  `['H3\\minimax_h3_fl2va_pruned_int8_convrot.safetensors', 'H3\\minimax_h3_ref2va_pruned_int8_convrot.safetensors', 'block_range_adaln', 25, 49, False, ...]`
  (BOTH models present ✓) · `MiniMaxH3MotionContext` `['22', 24]` (22-frame overlap, 24 fps) ·
  `MiniMaxH3MotionContextChain` `[10, '']` (segment count) ·
  `MiniMaxH3MotionContextSaveLatent/LoadLatent` (`h3_context/clip`) · `MiniMaxH3MotionContextTrim`
  `[0, 24, 22]` · subgraphs: Model Loader (UNET/CLIP/VAE), Sampling/Decoding/Create (Basic sampler
  chain), Refine (19 nodes: refine KSampler + KeyframeMask + GrowMaskWithBlur + MiniMaxLowVRAM
  attention), if-shot1 check, Image Segment (SAM3) (CLIPTextEncode + `SAM3_Detect` (CORE node ✓) +
  CheckpointLoaderSimple — SAM3 model `sam3.1_multiplex_fp16.safetensors` present ✓).
- **Dependencies: ALL SATISFIED** — comfyui-h3-motion-context ✓, ComfyUI-KJNodes ✓,
  ComfyUI-Easy-Use ✓, ComfyUI-MiniMax-H3-Turbo ✓ (LowVRAM attention nodes), `SAM3_Detect` = core
  ComfyUI ✓.

**What it fixes:** H3 motion-context / latent-save-load extension WITHOUT cuts starts degrading at
segments 5–6 (the "photocopy effect": each segment loads the previous latent as ground truth,
drift + detail loss accumulate). Solution = extra few-step REFINE resample (denoise 0.5–0.6,
character-masked via SAM3) blended back into the chain latent at frames 22–44 (adjustable).
Repo demos a 3-MINUTE no-cut oner with character masking.

**Limitations (README):** not a true fresh-regen — a workaround; works best on MOVING shots; static
shots still drift toward higher contrast/saturation. Open question: audio artifacts under
motion-context.

**Use cases for us:** (1) the unfinished INTRO VIDEO (was blocked on audio — long shots generated
here, SFX/audio added later via P5), (2) any movie shot needing a LONG continuous take (character
walking through a known environment — 360°/location-detail images as H3 R2V refs, extended into a
long smooth oner via the chain), (3) the 6 movie scenes if any needs >5 s without a cut.

**Status:** INSTALLED (not yet loaded into the running ComfyUI) + ANALYZED. NEXT: restart →
validate v2 (expect the subgraph/Basic-node set to validate against our ComfyUI version) → test
run → P7. See PENDING_ITEMS.md P7–P9.

---

## 2026-10-24 — CHARACTER MILESTONE WORKFLOWS (LOCKED) — `k2f_jaisal_crookednose.json` + `k2f_zidhan_sharpnose.json` (face-lock nose edits, both validated 0/0)

**Purpose:** the FINAL character lock for the 2-man football movie (char1 Jaisal, char2 Zidhan).
Both characters are LOCKED 2026-10-24 via Krea2 Identity Edit (face-lock) NOSE edits, anchored on
each character's OWN locked ref so ONLY the nose changed (rest of face/hair/clothing/identity
preserved). These two .json files are the **CHARACTER MILESTONE WORKFLOWS** — the reproducible
recipes that produce the canonical character refs. **DO NOT MODIFY these .json files.**

**Locked canonical refs (1440×2560, 4MP):**
- **Jaisal:** `data\locked_refs\jaisal_LOCKED.png` (run `65468343_000`, `k2f_jaisal_crookednose`) —
  slim face, **crooked / naturally-bent nose** (distinct from Zidhan), medium wavy black hair
  (eyebrow length), clean-shaven / faint stubble, **black tee**, warm Keralite tan.
- **Zidhan:** `data\locked_refs\zidhan_LOCKED.png` (run `c6b83489_000`, `k2f_zidhan_sharpnose`) —
  rounder face, **sharp angular nose** (Dulquer-Salman-style), **full short dense beard**, short
  black hair, **white tee**, warm Keralite tan.

**Workflow recipe (both = `krea2_face_lock_v2.json` structure, Krea2 Identity Edit v1.2):**
- Chain: UNET `krea2_turbo_fp8_scaled` → identity LoRA `krea2_identity_edit_v1_2`@1.0 →
  `Krea2EditModelPatch` [ref_boost 4.0, ref_boost_a 1.0, 'fit'] → KSampler (10 steps, cfg 1,
  euler/simple, **denoise 0.4**) → VAEDecode → SaveImage.
- **Both image inputs = the character's OWN ref** (node 72 = node 113 = the ref) so the
  face/identity is locked to itself and only the instruction-driven nose edit applies.
- **Jaisal instruction:** "Keep face, MEDIUM WAVY hair (eyebrow length), identity, black tee,
  background, lighting EXACTLY the same. Change ONLY the nose: a slightly CROOKED naturally-bent
  nose (subtly deviated bridge, NOT straight, NOT soft-rounded, NOT sharp-angular)."
- **Zidhan instruction:** "Keep face, full short dense beard, identity, white tee, background,
  lighting EXACTLY the same. Change ONLY the nose: a SHARP straight well-defined prominent angular
  nose (NOT broad/wide/flat). Keep the full beard. Enhance crisp photorealistic skin detail."
- **Negative (both):** plastic/waxy/airbrushed skin, different/wrong face, face-swap seam,
  duplicate/multiple people, bad anatomy, watermark/text.
- **Models:** UNET `krea2_turbo_fp8_scaled.safetensors` · CLIP `qwen3vl_4b_fp8_scaled.safetensors`
  (type krea2) · VAE `qwen_image_vae.safetensors` · LoRA `krea2_identity_edit_v1_2.safetensors`.

**Provenance (the t2i bases these nose edits were anchored on):**
- Jaisal base t2i = `data\jaisal_zidhan_v3_run\ff8144a1_000.png` (`k2d_jaisal_v3`, seed 820,
  quality stack: turbo-LoRA 0.7 + `Krea2-realism-V2` 0.8 + `ApplyKrea2NegPiP`, 1440×2560).
- Zidhan base t2i = `data\jaisal_zidhan_v2_run\3f8b025e_000.png` (`k2c_zidhan_distinct2`, seed
  812, quality stack, 1440×2560) — the bearded ref the sharp-nose face-lock was anchored on.

**Status:** LOCKED (user-approved 2026-10-24: "zidane is good, lets lock zidane" + "good [Jaisal]
crooked nose"). Both refs copied to `data\locked_refs\`. **NEXT:** variation set (several seeds
per character, same description) → fresh character LoRA → retest with triggers
(`jeskvman`/`dlorman`). See DECISIONS.md D151 + EXPERIMENTS.md 2026-10-24 entry.

---

## 2026-10-20 — `1 Click Dataset (Klein 9b).json` (22 nodes) — Klein-9B DATASET pipeline; node 377 error = missing comfyroll pack (D166)

**Purpose:** the dataset stage (D143) — 20 scene prompts (list inside node 377) +
a reference image → face-consistent dataset images via flux-2-klein-9b.
**Models:** `flux-2-klein-9b.safetensors` (UNET) + `qwen_3_8b_fp8mixed.safetensors`
(CLIPLoader type `flux2`) + `flux2-vae.safetensors`.
**Chain:** 76 LoadImage `ref_woman.png` → 151 ImageScaleToTotalPixels → 153
GetImageSize (→ 179 EmptyFlux2LatentImage + 342 Flux2Scheduler [5,1024,1024]) →
155 VAEEncode → 154/156 ReferenceLatent → 359 **Flux2KleinRefLatentController**
[104.6, 0, "none", 0.5, false] → 355 **Flux2KleinTextRefBalance** [0.995, false] →
186 CFGGuider [1] (+ 159 ConditioningZeroOut negative) + 308 KSamplerSelect euler +
342 sigmas + 185 RandomNoise [385795140905191, fixed] + 179 latent → 188
SamplerCustomAdvanced → 143 VAEDecode → 280 SaveImage `Dataset\Test_woman\Image`.
379 = MarkdownNote ("Original workflow with Ref Latent Controller by u/Capitan01R").
**Node 377 `CR Prompt List`** (comfyroll pack) = the 20-prompt list + index widget →
selected prompt (link 687) → 351 CLIPTextEncode slot 1. **VALIDATE ERROR (found
2026-10-20):** `unknown_class_type 'CR Prompt List'` — the **comfyroll pack was
missing** from `custom_nodes` (wiped; user remembered it working before). Reinstalled
via direct git clone `Suzie1/ComfyUI_Comfyroll_CustomNodes` (registry install failed:
`pack_not_found` — CLI backend keys on `project_name`, which is None in the cached
entry). Pack verified (`node_mappings.py:60`).
**RAN + DATASET DONE (2026-10-20):** after the user restarted ComfyUI (loading
comfyroll) and ran both character datasets, **40 images exist**: latest-tree
`output\Dataset\Jaisal\Image_00001..00020_.png` + `output\Dataset\zidane\Image_00001..
00020_.png` (same pose/type across the set, per user). Older main-tree runs =
`E:\ComfyUI_windows_portable\ComfyUI\output\Dataset\{character_1,character-2,krea2_
character_2}` (previous generation). **STATUS: RAN — feeds the Krea2 character LoRA
(D143-revised, D167 — trained in Fizgig with LoRA Isolation, 2 subjects).**

## 2026-10-20 — `11_sheet_composite.json` (VALIDATE 0/0, 11 nodes) — COMBINE MULTIPLE IMAGES INTO ONE (D165)

**Purpose:** the user-requested "workflow for combining multiple images into one" —
the 3-panel sheet composite (face + top-right + bottom-right → the 2304×1536
reference that 09j/09k LoadImage node 470 reads). CORE nodes only — no custom packs.
**Layout (matches the 09j/09k PE spec):** white 2304×1536 canvas (`EmptyImage`
color 0xFFFFFF), LEFT = image A (face) scaled to full canvas height (width computed
from aspect — 864 for 1152×2048), TOP-RIGHT = image B (crest) 760² @ (1212,0),
BOTTOM-RIGHT = image C (kit) 760² @ (1212,776), 16px gaps.
**Chain (node ids):** 60 `EmptyImage` [2304,1536,1,16777215] → 67
`ImageCompositeMasked` (destination=canvas, source=face, [x,y,resize_source]=
[0,0,false]) → 68 (top 760² @ [1212,0,false]) → 69 (bot 760² @ [1212,776,false]) →
70 `SaveImage` `SHEET_COMPOSITE` (root; next counter `_00002_`). 61/62/63
`LoadImage` (native shape) = `zidane_portrait_front.png` / `zidane_crest_ref.png` /
`zidane_kit_ref.png` → 64/65/66 `ImageScale` ["lanczos", w, h, "center"].
**Builder:** `build_sheet_composite.py` (stages face → input, computes layout from
the actual face aspect, idempotent).
**Last successful result:** ran clean 5.4s (CPU-only, no GPU) →
`SHEET_COMPOSITE_00001_.png` verified = face left / green roundel top-right / dark
green kit bottom-right; staged → `input\zidane_sheet_ref_3panel.png` (2304×1536).
**Reuse:** swap the 3 LoadImage filenames for another character; `ImageScale`
width/height = slot sizes; `ImageCompositeMasked` x/y = panel positions. Simple
N-image strip (not the sheet layout): KJNodes `ImageConcatMulti` (inputcount,
direction, match_image_size — widgets [count, "right", true, null]).

## 2026-10-20 — `01_character_sheet.json` (id `krea2-t2i-character`) — THE "01 t2i" — true source of the refset_v7 faces

**Purpose:** the base Krea2 t2i face/portrait workflow behind refset_v7 — both characters.
**Chain (verified on disk):** `Krea2Realism_V1.safetensors` UNET (NOT turbo) →
`LoraLoaderModelOnly` `Krea2-realism-V2.safetensors` @1.0; `qwen3vl_4b_fp8_scaled`
CLIP (type `krea2`); `qwen_image_vae`. KSampler 8 steps euler/simple cfg 1.
**On-disk state = JAISAL's portrait:** latent 1152×2048, seed 42, save
`refset_v7/jaisal_portrait`, prompt = D142 natural-language jaisal portrait
(kr2realism trigger, medium close-up, wavy hair, patchy beard, black tee, 50mm),
negative = D142 clean verbatim.
**Zidane run:** SAME file, zidane prompt live-typed + seed 77 (never saved) →
`refset_v7\zidane_portrait_00001` → `03_hd_upscale` 4× → `zidane_portrait_HD_00001`
(4608×8192, the approved 3/4 face).
**Outputs (registry in PIPELINE.md):** `refset_v7\{jaisal,zidane}_portrait{,_HD}_00001`,
`refset_v7\{jaisal,zidane}_t2i_base_00001`, `zidane_clean{8,16}_00001`.
**Status:** canonical t2i face source. Cloned as the basis of
`10a_frontal_base_zidane.json` v3 (zidane FRONTAL re-roll, seed 77).

## 2026-10-20 — `10a_frontal_base_zidane.json` + `09k_QWEN21_ZIDANE_sheet.json` (VALIDATE 0/0) + zidane crest recolor (D155)

**Purpose:** the Zidane sheet via the winning 09j architecture, starting from a FRONTAL
face (the existing `zidane_portrait_HD.png` 4608×8192 is the sideways one).
**`10a_frontal_base_zidane.json`** (E: workflows, `build_10a_zidane.py`): **v1 = 10a-jaisal
clone — FAILED** (user: jaisal-like face, no hair — shared opening tokens → face
convergence + tag-stack). **v2 = char2 chain — SUPERSEDED** (wrong chain — the true
source is 01, not char2). **v3 = CLONE OF `01_character_sheet.json`** (the true source of
`refset_v7\zidane_portrait_HD_00001`): `Krea2Realism_V1.safetensors` +
`Krea2-realism-V2`@1.0, `qwen3vl_4b` (krea2), `qwen_image_vae` — prompt directly in
CLIPTextEncode: D142 natural-language (kr2realism trigger, medium close-up, 50mm style
mirroring 01's jaisal prompt; canonical attrs from the actual image: short black halal
cut, FULL short dark beard neatly trimmed, white tee) + dead-center FRONTAL emphasis;
negative = 01's exact D142 clean + pose/hair-lock. KSampler **seed 77 fixed / 8 steps**
euler/simple cfg 1, latent **1152×2048**, save `FACEFRONTAL2_ZIDANE` (no slash → output
ROOT). **VALIDATES 0/0.** **v4 (LOCK THE CHARACTER, D158):** v3 single-seed run gave no
choice ("doesnt produce 3 images to pick") → v4 = **3 t2i branches** (53/314/319 KSampler,
seeds **77/76/78** fixed, shared 01 chain + 300/301, latent 82 fanned out) →
`FACEFRONTAL2_ZIDANE_{a,b,c}` (root) **+ 1 i2i route**: `85 LoadImage
zidane_portrait_00001_.png` (the APPROVED 3/4 face) → `86 VAEEncode` → `323 KSampler
denoise 0.4` (seed 77, same model/prompt/negative) → `324 VAEDecode` → `325 SaveImage
FACEFRONTAL_I2I_ZIDANE` — his pixels anchor identity, only head rotation changes
(strongest lock). One run = 4 candidates. Native shapes (KSampler 7-value, LoadImage
COMBO+IMAGEUPLOAD, VAEEncode 0 widgets); fan-out links + output lists rebuilt from the
links array; wiring verified. **VALIDATES 0/0 (21 nodes).** **v5 (CURRENT, D161):**
REBUILT as a clean clone of the **WORKING `10a_frontal_base_jaisal.json`** (user: "can
we just use the jaisals workflow where we created these images? ... isnt that the
easiest way?") — chain `krea2_turbo_fp8_scaled` + `Krea2-realism-V2`@1.0 +
`famegrid_spicy_3167060`@0.7 + `FameGridColorFinish` [1.0, 0.6], 10 steps, **896×1120**,
3 branches (seeds randomize, displayed 77/76/78), saves `FACEFRONTAL2_ZIDANE_{a,b,c}`
(root, fresh counter). 300/313/318 = ZIDANE-LED prompt (round face — wider than a long
oval — LEAN and fit [the bulky instruction was a misguidance], short black halal cut,
FULL short dark beard, white tee; same style/length as jaisal's working prompt). 301 =
jaisal's negative minus "short haircut"/"perfectly groomed beard" + hair locks
(long/wavy/man-bun/topknot/ponytail/tied-up). i2i route DROPPED (v4's denoise 0.4 came
out = the input). **VALIDATES 0/0 (22 nodes).** **v5b:** first v5 prompt kept Jaisal's
first 80 chars (user caught it — D156 shared-opening failure) → 300/313/318 replaced
with a FULLY INDEPENDENT prompt (0 shared chars): "Realistic close-up photo of a young
Malayali footballer from Kerala..." — ROUND full-cheeked face (wider than a long
oval), defined facial features, halal cut, full short dark beard, lean and fit / slim
athletic (NOT bulky/muscular/fat), white tee, frontal half-smile. **VALIDATES 0/0.**
**v5/v5b FAILED:** ran on Jaisal's turbo chain → output = JAISAL'S FACE wearing
zidane's hair/tee (verified side-by-side; seed was randomize — not the seed, the CHAIN).
**v6 (CURRENT, D162):** REBUILT as clone of `01_character_sheet.json` — zidane's HOME
chain (`Krea2Realism_V1` + V2@1.0, `qwen3vl_4b` (krea2), `qwen_image_vae`, 8 steps,
**1152×2048**) + v4b prompt family (user-approved face; only the build line fixed:
lean and fit + ROUND face) + zidane negative. 3 branches seeds **77/76/78 FIXED** (77
= his approved face seed). Builder clones 01 + deepcopies branch a (53/54/29 → 314/315/317
seed 76, 319/320/322 seed 78) + fans MODEL (96) / LATENT (82) / COND (300/301) +
VAE (57) with new links; all input `link` fields + output lists rebuilt from the
links array. **VALIDATES 0/0 (16 nodes), wiring verified.** **v6 FAILED (D163):**
user: "the face is still somehow long ... a/b/c so identical to [earlier runs] ...
idealy it should create a different man altogether ... facial structure is still of
jaisals, definetly something in the underhood". Verified side-by-side: v6 output =
long face + stubble, NOT the approved zidane face. Root cause: the approved face's
ORIGINAL prompt was live-typed and NEVER SAVED — face = f(prompt, seed, chain,
resolution) needs all four; reconstructed prompts keep landing near Jaisal's face
region. **t2i re-rolling = DEAD END.**
**`10a_frontal3_zidane_i2i.json` — REJECTED (D164):** built as the D163 "lock" (i2i
FROM `zidane_portrait_00001_.png`, 01 home chain, 8 steps, 1152×2048, KSampler
[77, fixed, 8, 1, euler, simple, denoise 0.55], identity-anchor-first prompt,
builder `build_10a_frontal3_zidane_i2i.py`, VALIDATES 0/0 (11 nodes)) — **user
rejected i2i (image quality drift): DO NOT RUN.** File stays on disk as reference.
**v7 (CURRENT, D164 — ROOT-CAUSE FIX):** `10a_frontal_base_zidane.json` REBUILT —
01 home chain (8 steps, 1152×2048) + **GENUINELY NEW description** (face-shape-
first: "His face is round and full-cheeked — wide, soft, with a short strong
jaw…", different opening/words from every previous attempt — Jaisal's template
retired, kr2realism trigger kept) + **DISTANT seeds 250/777/4242 FIXED** (far from
42/76/77/78 and from each other) → three genuinely different men to pick from.
Root cause of v6's "same man" output: (1) v6's fixed ADJACENT seeds 76/77/78
(77 = the exact v4b seed → 00006 ≈ 00002); (2) every zidane prompt so far was
Jaisal's template with attributes swapped (the prompt description anchors the
face). Builder `build_10a_zidane.py` (clones 01 + branches 314/319, same as v6).
Saves `FACEFRONTAL2_ZIDANE_{a,b,c}` (root, next counter `_00007_`).
**VALIDATES 0/0 (16 nodes), wiring verified.**
**`09k_QWEN21_ZIDANE_sheet.json`** (BOTH copies, `build_09k_zidane.py`): 09j clone —
`470`→`zidane_sheet_ref_3panel.png`, `481`→`ZIDANE`, `461`→`charsheet/QWEN21_ZIDANE`,
`478` live spec + `555[0]` mirror → dark-green kit + green-ground crest (JAISAL→ZIDANE,
royal blue→dark green; asserts on every replacement). 13 = 3:2 @ 3.4MP, 459 layers
unchanged (D152/D153). Orphaned-485 warning = expected (harmless, pruned).
**`input\zidane_crest_ref.png`** BUILT NOW (`build_zidane_crest.py`): approved monochrome
1-fist roundel on DARK GREEN ground (38,73,63 sampled from `zidane_kit_ref.png`; roundel
pixels untouched). **`build_zidane_sheet_ref.py`** (run AFTER the face run): stages newest
`output\FACEFRONTAL_ZIDANE\_00001_.png` → `input\zidane_portrait_front.png` (or pass
a/b/c) → builds `input\zidane_sheet_ref_3panel.png` (2304×1536 3-panel).
**Status:** validate 0/0 — **USER RUNS** (fresh tabs): 10a → pick → agent runs the
builder → 09k → verify.

## 2026-10-20 — `09j_QWEN21_JAISAL_sheet`: 3-panel reference feed + live spec fix (D154)

**Purpose:** 4-way sheet A/B verdict → **09j wins**; fix the emblem-invention +
jersey-texture-missing + face-softening failure modes.
**Changes (both copies, `patch_09j_3panel.py`, validate 0 errors):**
- `470` LoadImage → `jaisal_sheet_ref_3panel.png` (NEW 2304×1536 3-panel composite:
  LEFT = face 896×1120 scaled to full height (dominant), TOP-RIGHT = crest 760² on royal
  blue, BOTTOM-RIGHT = kit 760² flat-lay; 16px white gaps; `build_3panel_ref.py`).
- Rewire: composite feeds PE `555.in0` AND generator `459.in6` (i2i `images.image_1`)
  directly; **VSR node `485` (nvidia_rtx_vsr) BYPASSED** (orphaned — harmless
  `node_not_reachable` warning; it soft-upscaled the face 896×1120→1368×1712 before the
  PE — half the blur).
- `478` (PE subgraph = **THE LIVE SPEC LAYER** — what the LLM actually receives): ← new
  REFERENCE IMAGE LAYOUT section (LEFT = SOLE identity, TOP-RIGHT = crest COPY target,
  BOTTOM-RIGHT = kit) + monochrome KIT SPEC. The OLD non-monochrome block had been in
  effect all along — the turn-53 monochrome spec had gone into 555 widget[0], a dead
  field (absent from the LLM input). 555[0] mirrored to the same combined spec.
- Unchanged: 451/453/454 model layers (D152/D153), 459 instance widgets (D153), `13`
  ResolutionSelector 3:2 @ 3.4MP, `481` "JAISAL", 569 stitch diagnostic.
**Status:** validates 0/0 — **USER RUNS (fresh tab)** → if crest = actual roundel +
jersey texture ✓ → 09j locked as the sheet route → dataset/LoRA stage.

## 2026-10-19 — BUILT `logo_transparent.json` (VALIDATE CLEAN 0/0, 5 nodes) — transparent-logo (background-removal) pipeline, crest v3 (D145-v3)

**Purpose:** user approved the monochrome 1-fist roundel (`LOGO_FISTS_H3_1fist_00002`) and
asked for an ABSTRACT/transparent version so the crest can be applied to t-shirts of any
color. **Chain:** LoadImage (`logo_1fist_mono.png` — copy of the approved logo, in
`input\`) → **PixaromaRemoveBackground** (`comfyui_fearnworksnodes` pack, BiRefNet) →
SaveImage `LOGO_TRANSPARENT/logo_1fist` (RGBA PNG) + PreviewImage (checkerboard check).
**Model:** `birefnet.safetensors` (424MB) already in
`E:\ComfyUI_windows_portable\ComfyUI\models\background_removal\` — no download.
**Generic:** change the LoadImage filename + SaveImage prefix to process the 3-fist
variant or any future logo. **Status:** built, validated, NOT YET RUN (D150 — user runs).
**Watch:** BiRefNet is a salient-object ML mask — the solid fist is safe; the thin white
ring may soften at edges. Fallback if the ring gets eaten: deterministic color-key
(solid blue background → alpha via PIL) — crisp for logos. On white shirts a white-fill
logo needs a black-fill variant.

**2026-10-19 update — RAN by user: the ring caveat materialized** (top arc of the thin
white ring lost to the ML mask). **Fixed deterministically** with
`utilities\logo_to_transparent.py` (blue-chroma alpha key, no GPU):
`data\crests\logo_1fist_{white,black}_transparent.png` — ring complete, corners
alpha=0; black variant = inverted luminance, same alpha (for white shirts). **Rule:**
thin-line logo elements → color-key, not BiRefNet; this workflow stays for solid-body
logos.

## 2026-10-18 — BUILT 8 SHEET-TEST workflows (D144) — `07_kit_ref_{jaisal,zidane}.json` (kit flat-lays) + `05a/05b/05c_charsheet_*.json` (A/B/C routes × 2 chars) — ALL VALIDATE CLEAN

**Purpose:** the user-directed A/B/C character-sheet test (which route wins) + the team-kit refs
(D144: blue/dark-green jerseys, fist-crest "PALESTINE RESISTANCE", name on back, track pants).

**`07_kit_ref_{jaisal,zidane}.json`** — 01-based Krea2 t2i (8 steps D142) → 1152×1152 jersey+track-
pants flat-lays. **Both ran first try** (crest + PALESTINE RESISTANCE text legible).
→ `input\{jaisal,zidane}_kit_ref.png`.

**`05a_charsheet_H3_{char}.json`** (A = 2BZ H3 2-stage, stage 2 OFF): node 16 =
`{char}_portrait_HD.png`, node 21 = `{char}_kit_ref.png`, 22/57/58/59 =
`neutral_placeholder.png`, node 106 = `charsheet/H3_{CHAR}_3VIEW`. **Stage-2-only nodes DELETED
(111/125/126/127)** + the character master prompt injected into **node 24's text** (H3 prompt
slot is linked from 24 — the node's own prompt widget is runtime-ignored). A-jaisal ran:
face+kit excellent, but **single cinematic view, not the 3-panel sheet** (H3 layout weakness).

**`05b_charsheet_QWEN_{char}.json`** (B = LEEBLAAB Qwen Image 2.1): 470 = `{char}_portrait_HD.png`,
459 widget0 = 10-section 7-zone design-sheet prompt (per char), **subgraph internals patched**
(451 = `qwen_image_2.1_bf16`, 453 = `qwen3vl_8b_int8_convrot`, 454 = `qwen_image_2.1_vae_bf16` —
instance widgets are runtime-ignored), 461 = `charsheet/QWEN_{CHAR}`. 30 steps.

**`05c_charsheet_KREA2_{char}.json`** (C = Krea2 t2i strip): 01-based, 300 = 3-view strip prompt
(front/side/back, kit + name-on-back), 82 = [2048,1152], 29 = `charsheet/KREA2_{CHAR}`, 8 steps.

**Builder:** `utilities\make_abc_sheet_variants.py` (regenerates all 6). **Status:** all 6 queued
(prompt ids in CURRENT_TASK.md); A-jaisal done, A-zidane running.

---

## 2026-10-18 — BUILT `03_hd_upscale.json` (VALIDATE CLEAN, 4 nodes) + Real-ESRGAN x4plus model — HD CHARACTER-REF PIPELINE (D142)

**Purpose:** true-HD clarity for character t2i refs (user: "clarity too off — cant we generate HD?").
**Location:** `challenge\consistent-short\workflows\03_hd_upscale.json` (UI format).
**Structure:** LoadImage (1; file in `input/`) → UpscaleModelLoader (2; `RealESRGAN_x4plus.pth` in
`models\upscale_models\`) → ImageUpscaleWithModel (3; input name is **`upscale_model`**, not `model`
— the first version failed validation) → SaveImage (4; prefix `refset_v7/zidane_portrait_HD`).
**Pipeline:** 01 t2i (D142 clean recipe, **portrait 1152×2048 head+shoulders close-up** — the face
framing is the key lever) → copy output to `input/` (LoadImage rule) → run 03 → **4608×8192 (37MP)**.
**Result:** `refset_v7\zidane_portrait_HD_00001` = photo-grade face at ~1:1 (individual eyebrow/beard
hairs, pores, catchlight, no grain).
**Model source:** `https://huggingface.co/schwgHao/RealESRGAN_x4plus/resolve/main/RealESRGAN_x4plus.pth`
(63MB; HF now 401s the original `xinntao/Real-ESRGAN` repo — gated).
**Next improvement:** Jaisal same pipeline; then feed the HD faces into the H3 character sheet (P3).

---

## 2026-10-12 — BUILT `minimax_h3_boar_grave_talking_r2v.json` (VALIDATE CLEAN, 0 errors) + `H3_FaceRefine_boar_grave.json` (VALIDATE CLEAN, 0 errors/0 warnings) — boar-grave talking scene ready (D119/D120)

**`minimax_h3_boar_grave_talking_r2v.json`** — the talking scene (char1 in the hole + char2 + dummy at the rim). Base = user's `minimax_h3_sam_r2v_2char_cinematic.json` (82 nodes). Edits: node 153 video = `boar_grave_talking_camref.mp4` (start_time 0); refs 137/143 = `boar_char1/char2_identity.png` (Krea2 face_00001 copies in `input/`), 142 = `boar_char1_pose_digging.png` + 139 = `boar_env_parambu.png` (pending Krea2 t2i); node 138 = `[video editing]` blue→char1 (rose-pink shirt, crouched digging) / red→char2 (white tee) + third plain man, parambu env, slow push-in, 2 timed shots, natural-only soundscape, NO MUSIC (D041); node 305 prefix `boar_grave`; models fixed per D120 (pruned int8 UNET, 4step 768p turbo LoRA, nvfp4_awq CLIP, root VAEs, SAM3 root ckpt — the template's `H3\`/`h3\`/`sam3\` subfolder names were stale after the models re-org). **Validates clean** (2 pre-existing pipeline warnings = ImageBlend type mismatch + VAEDecodeAudio unreachable, present in the user's original template too). **RUN (after screenplay, stop Qwen first):** Queue → `output\boar_grave_00001.mp4`.

**`H3_FaceRefine_boar_grave.json`** — long-shot facial consistency (D120): Auto-Select template adapted — video = `output\boar_grave_00001.mp4`, refs = both identities, char1 subject prompt, models = installed stack. **Fix applied: node 108 `properties["Node name for S&R"]` = `UnetLoaderGGUF` → `UNETLoader`** (the converter uses S&R as the schema class → weight_dtype was being dropped; gotcha + root cause in D120). Run AFTER the R2V take; multi-person = chain per subject (README in the boar-grave kit).

**Also:** boar-grave kit staged at `E:\minimax_workflow\blender+minimax\boar_grave\` (blend + 5 renders + camref mp4 + identity refs + both workflows + README); `face_yolov8m.pt` → `models\ultralytics\bbox\`; FaceRefine example templates saved (`H3_Face_Refine_Auto/Manual_Select.json`); camref render route = Blender PNG frames → `imageio_ffmpeg` binary encode (Blender 5.2 has NO FFMPEG image_format + `Action.fcurves` absent — skip interpolation).

---

## 2026-10-08 — BUILT `krea2_dataset_char1.json` + `krea2_dataset_char2.json` — 20-image-per-character DATASET pipeline (143 nodes each, validate clean); DELETED `krea2_char_dataset_lock.json` (user: "clear that workflow")

**Purpose:** the character dataset for LoRA training (D113). **Structure:** shared chain UNET `krea2_turbo_fp8_scaled` → LoraLoader `krea2_identity_edit_v1_2`@1.0, CLIPLoader `qwen3vl_4b_fp8_scaled` (krea2), VAELoader `qwen_image_vae` → 3 anchor LoadImage refs (id 210/211/212 = `krea2_ds_cN_ref_{a,b,c}.png` — user-approved anchors pre-copied to `input/`) → **17 identity-edit branches** (ids 300-435, 8 nodes each): VAEEncode(ref) + Krea2EditGroundedEncode (scene instruction, grounding_px 512) + negative encode (cfg>1 only) + EmptySD3LatentImage 896×1120 + Krea2EditModelPatch (ref_boost 4, ref_boost_a 1, fit) + KSampler (10 steps, cfg 1, euler/simple, denoise 1, seed randomize base 5000+num) + VAEDecode + SaveImage `krea2_ds_cN_XX`. **Scene list (17):** backwater-mist frontal close-up / temple-wall 3-4 / palm-path back / auto-rickshaw market / ferry deck / fishing jetty / coconut grove / houseboat edge / awning rain / dusk streetlamp / beach back / college bench / courtyard close-up / paddy field / houseboat-bow profile / rain-face close-up / water-edge jetty. **Anchor cycling:** frontal scene → ref c, 3/4 → ref b, profile/back → ref a. **char1 traits:** wavy medium hair down, round face, light stubble, dark tee; **char2:** man-bun, angular face, CLEAN-SHAVEN (user's approved anchors — beard spec superseded), white tee. char1 anchors 1152×2048, char2 896×1120; all outputs 896×1120. Builder bug history: closure `global lid` NameError → state dict; branch-13 patch id collided with Note (400) → Note moved to 500. **Next:** user queues both (fresh tabs) → 34 images → user review → keep 20/char → character LoRA training.

---

## 2026-10-08 — BUILT `krea2_char_dataset_lock.json` — 2-character FACE-LOCKED dataset pipeline (54 nodes, validate clean) — **DELETED 2026-10-08** (user: "the workflow which you created is also not working / not getting what i wanted, lets clear that workflow")

**Purpose:** the reliable character-dataset route after t2i face-lottery proved
unreliable for "two different consistent characters". **Structure:** shared
chain — UNETLoader `krea2_turbo_fp8_scaled` → LoraLoader `krea2_identity_edit_v1_2`@1.0
(NO style/RawGirlV3 LoRA), CLIPLoader `qwen3vl_4b_fp8_scaled` (krea2),
VAELoader `qwen_image_vae` → 2 LoadImage ref slots (id 210 = char1 REF, id 211
= char2 REF; user loads the picked best-face image) → **6 identity-edit
branches** (char1_a/b/c, char2_a/b/c; node ids 300-347): VAEEncode(ref) +
Krea2EditGroundedEncode (scene instruction, grounding_px 512) + negative encode
(cfg>1 only) + EmptySD3LatentImage 896×1120 + Krea2EditModelPatch (ref_boost 4,
ref_boost_a 1, fit_mode fit) + KSampler (10 steps, cfg 1, euler/simple, denoise
1, seed randomize) + VAEDecode + SaveImage `krea2_charN_face_X`. **USAGE:**
pick best char1 + char2 t2i images → load into REF nodes → Queue → 6
face-locked 896×1120 images. Bad branch → re-queue that branch only (new
seed). Builder: machine-built (pattern: `krea2_identity_edit.json` v1.2,
D023/D025). char1 instructions carry "wavy hair down, sparse beard, dark
tee"; char2 "man-bun, short dark beard, white tee" + "Preserve the exact
facial identity". **Status: ready for user pick-and-lock.**

---

## 2026-10-08 — (discovered, pre-existing) `E:\minimax_workflow\blender+minimax\` — Blender→MiniMax H3 R2V pipeline package (D112)

**Location:** `E:\minimax_workflow\blender+minimax\` (created 2026-10-06/07, same batch as the `kerala_grave` blockout renders in `D:\MCP\blender_mcp\renders\`). **Purpose:** render a scene in Blender as blocks (blockout) + a 5s square camera-motion reference → create the finished scene in **MiniMax H3 R2V**.
**Core workflow: `video_minimax_h3_r2v-workflow.json` (UI format, 25 nodes, 27 links):** `MiniMaxH3ReferenceToVideo` **node 136** (widgets `['', 1344, 768, 124, 'match']` = prompt, width 1344, height 768, 124 frames (5s @ 25fps), mode 'match') ← LoadImage 137 `character-ref-2.png` (**CHARACTER identity ref**) + LoadImage 139 `environment_reference.png` (**ENVIRONMENT ref**) + **LoadVideo 142 `camera_reference_5s_square (1).mp4`** (**CAMERA MOTION/TIMING ref** — R2V accepts a video reference) → SaveVideo 92 prefix `video/MiniMax_H3`. **Demo variant:** `video_minimax_h3_r2v_blender_Comfyui_demo.json` (29 nodes, same core 136/92 + LoadImage 153).
**Camera reference source:** `camera_reference_5s_square.blend` + `.mp4` (5s, square) built per `blender_camera_motion_prompt.txt` (Blender-MCP prompt: mannequin on checkerboard, soft light; speed-ramp orbit — quick settled holds + fast travels; single extreme closeup ~3.75s (both eyes visible); ends exactly at opening framing for a seamless loop; save editable .blend + render square mp4).
**R2V prompt template:** `minimax_h3_reference_to_video_prompt.txt` (female + male character variants): Image 1 = character identity (face/hair/outfit/proportions preserved), Image 2 = environment (place character there, extend with parallax, preserve style), supplied video = **CAMERA MOVEMENT AND TIMING ONLY** ("Do not copy its mannequin, gray background, checkerboard floor, lighting"). 5s sequence: frontal waist-up → quick push/ease → alternating L/R 3/4 sweeps → max ~35° at 2.8–3.0s → low side view 3.0–3.3s → single ECU 3.57–3.73s (both eyes, eye contact) → pull back to exact opening framing at 5.0s (seamless loop); motion blur on fast moves, crisp on holds.
**Also in package:** `Blender_to_MiniMax_Complete_Guide.pdf` (14.7 MB), `character-ref.png` / `character-ref (1).png` / `character-ref-2.png`, `environment_ref.png`, `video_minimax_h3_r2v-workflow.png` (screenshot).
**Application to the GRAVE scene (plan, after character lock-in):** environment ref = `D:\MCP\blender_mcp\renders\kerala_grave_side.png` (or `kerala_grave_upper.png`), character ref = locked dataset face image, camera ref = the 5s square ref (or a grave-specific one) → H3 R2V 1344×768 124f 'match' → finished grave scene. **User: the two existing blockout angles (side + upper) are ENOUGH — no rebuild.** Note: the `MiniMaxH3ReferenceToVideo` widget shape `[prompt, width, height, frames, 'match']` is native-verified from this file.

---

## 2026-10-08 — ALL SIX char workflows: REVERT to proven config (PE ON + concise prompts, D108 update 8)

**Trigger:** run #3 (GPT 320-380-word prompts + PE off) came out worse than the
PE-on runs — user attached the 6 "nearly perfect" earlier images as the
quality target. **Changes (all six files, validate clean):** (1) PE back ON —
TG 310/311/312 (and _pe TG 310) restored to the original 13-slot shape
`[prompt, 1024, "on", 0.7, 64, 0.95, 0.05, 1.05, 42, 0.0, false, true,
"off"]` + full 13-key `widgets_values_named` — the exact config that produced
the attached images; (2) prompts = proven concise style (~200-235 words):
identity block (Malayali anchor, male only, concrete beards — char2 "about 5-7
days of growth, slightly dense, more than stubble, NOT clean-shaven") + scene
(a = backwater three-quarter looking-back with beard on jaw side, b =
houseboat three-quarter profile, c = rain street with wet hair/beard + neutral
expression) + candid tail; (3) zero text/subtitle vocabulary in positives —
all no-text/no-woman/no-multi-people terms live ONLY in node 301 (GPT's
127-word negative kept); (4) base-file rows 1-3 = the concise prompts (rows
4-6 kept). **RULE: PE off = quality downgrade on these workflows;
negative-style instructions only in the negative; ~130-240 word band.**

---

## 2026-10-08 — ALL SIX char workflows: GPT-rewritten prompts wired in (D108 update 7)

**Input:** user's GPT pass on our package →
`d:\models\vsCodeMcp\prompts\KREA2_character_dataset_rewritten_2026-10-08.md`
(6 prompts char1_a/b/c + char2_a/b/c, 320-380 words each, repeated identity +
beard blocks, per-scene no-text/no-woman anchors, extended 127-word negative).
**Wiring:** `_pe3` files TG 310/311/312 = charN_a/b/c; `_pe` files TG 310 =
charN_a; base files node 200 rows 1-3 = charN_a/b/c (rows 4-6 campus/temple/
auto-rickshaw kept as-is); node 301 negative = GPT's (all 6 files). All six
validate clean (13/13/13/13/25/25 nodes, 0 errors). **Loop NOT started (user
instruction).** Run = the `_pe3` pair in fresh tabs → 6 images at 896×1120.

---

## 2026-10-08 — ALL SIX char workflows: Malayali anchor + concrete beards + PE OFF + text/woman negatives (after failed 896×1120 run #2)

**Trigger:** user's pe3 run #2 (896×1120) — char1_a = woman + mountains +
garbled burned-in subtitles; char1_b/c = right type, different faces, "lack
malayali touch"; char2 = no visible beard. **Changes (all six files, validate
clean):** (1) every prompt now starts "A candid phone snapshot of a 26-year-old
young Malayali man from Kerala, India (South Indian features, warm
medium-brown natural skin), a young MAN, male only (NOT a woman, NOT a girl),
..."; (2) beards made concrete — char1 "a short PATCHY BEARD (clearly visible
sparse uneven patches of dark hair on the chin and jawline, more than a
clean-shaven face, NOT a full beard, short and uneven, not well groomed)",
char2 "a clearly visible short dark BEARD on the chin and jawline (about 5-7
days of growth, slightly dense, a little more than stubble, NOT clean-shaven,
NOT a full long beard, short and a bit uneven, not well groomed)"; (3) every
prompt ends "ONLY ONE man in focus, no other people in the foreground, no text,
no subtitles, no captions, no watermark, no logo, no speech bubbles, no
dialogue text."; (4) negative (node 301) extended with text/subtitles/captions/
words/letters/writing/watermark/logo/screenshot/social media overlay/woman/
girl/female/other people/multiple people; (5) **PE expansion OFF** — TextGenerate
`sampling_mode = "off"` in all 4 PE files (raw prompt passthrough; KSampler
randomize keeps draw variance). **GOTCHA (AGENTS.md lesson):** `sampling_mode`
is a DYNAMIC combo — `off` mode has only 3 widgets; `widgets_values` must be
`[prompt, 1024, "off"]` + 3-key named dict (the 13-slot on-mode array broke
validation: thinking got float, mtp got 0.95). **GPT-ready package:**
`d:\models\vsCodeMcp\prompts\char_dataset_gpt_package.txt` (identity blocks +
all 6 exact prompts + negatives + acceptance criteria + ask of GPT). **Face
drift is inherent to t2i** — lock = `krea2_identity_edit.json` (ref_boost 4)
after picking the best face.

---

## 2026-10-08 (incident fix) — krea2_t2i_char1.json + krea2_t2i_char2.json REPAIRED (node 200 prompt list wiped by UI re-save) + final beard spec across all six files

**Incident:** user's run = same beardless face from both base files. **Root cause:** node 200 (PixaromaPromptEach) `widgets_values` wiped to `[]` when the UI re-saved the files (rows survived only in `properties.promptEachState.rows`, which the backend does NOT read → empty prompt → model default). **Fix:** node 200 rows rebuilt — rows 1-3 = exact scene prompts (backwater looking-back / houseboat / monsoon rain, taken from the _pe3 TG nodes), rows 4-6 = campus / temple wall / auto-rickshaw reconstructed in the same candid phone-shot style (original 4-6 text lost to the wipe); `promptEachState.rows` synced. **Beard spec finalized (D108 u4):** char1 = "a PATCHY beard (clearly visible short sparse patches on the chin and jaw, more than clean-shaven, short and uneven, NOT a full beard, not well groomed)"; char2 = "a slightly DENSE short beard (clearly visible on the chin and jaw, a little more than stubble, short and a bit uneven, NOT a full long beard, not well groomed)" — applied in all six files in `widgets_values` + `widgets_values_named` + `promptEachState.rows` (the PE files' named dicts had kept the OLD wording — the frontend may prefer named, so both were synced). All six validate clean (13/13/13/13/25/25 nodes, 0 errors, 0 warnings). **Dataset runs = the `_pe3` files (no node 200); base files repaired but watch for another empty-prompt-list UI wipe.**

---

## 2026-10-08 — krea2_t2i_char1_pe3.json + krea2_t2i_char2_pe3.json (new) — 3-image CHARACTER DATASET PE (D110 update) + resolution/beard changes across ALL char workflows

**Purpose:** single-prompt PE (D110) = good realism but ONE image per character; goal = 3 images per character for the dataset. **Built via `utilities\build_krea2_t2i_char_pe3.py`** (clones char files, removes `PixaromaPromptEach` node 200 + link 11, adds the 3rd branch + TG nodes 310/311/312). **3 PE branches per character** (each = TextGenerate → CLIPTextEncode → KSampler → VAEDecode → FameGridColorFinish → SaveImage; shared UNET(55)/CLIPLoader(56)/VAELoader(57)/LoRA(96 Krea2-realism-V2 @1.0 → 97 famegrid_spicy @0.7)/latent(82)/negative(301)):
- **a** = row 1 backwater "looking back" (approved): TG 310 → 300 → KS 53 (seed 42) → 54 → 302 → SI 29, prefix `krea2_charN_face_a`
- **b** = row 2 houseboat: TG 311 → 313 → KS 314 (seed 43) → 315 → 316 → SI 317, prefix `_b`
- **c** = row 3 monsoon rain: TG 312 → 318 → KS 319 (seed 44) → 320 → 321 → SI 322, prefix `_c`

All TG: on-mode 13-slot `widgets_values`, PE seed 42, max_length 1024, thinking OFF, mtp off. KSampler 10 steps cfg 1 euler/simple denoise 1, `control_after_generate` "randomize". New links: 14/15 (branch A TG), 36 = 56→313.clip, 37 = 56→318.clip (each cloned CLIPTextEncode needs its OWN clip link — builder bug caught by validation). 25 nodes / 36 links, both files validate clean (0 errors, 0 warnings). Rows 4–6 (campus, temple wall, auto-rickshaw) = one-line prompt-widget swap.

**Changes across ALL char workflows (char1, char2, _pe ×2, _pe3 ×2 — all re-validated clean):**
- **Resolution:** EmptySD3LatentImage(82) 1152×2048 → **896×1120 (exactly 1 MP, 4:5; both dims multiples of 32)** — user verdict: soft at 100% (2.36 MP upscale from ~1 MP native) AND 9:16 too tall.
- **char2 beard:** "a SHORT patchy beard (short length, sparse, not well groomed, NOT a full beard)" → "a SHORT dense beard (clearly visible on the chin and jaw, more than just stubble, short and a bit uneven, NOT a full long beard, not well groomed)" — 14 occurrences (char2.json 6 rows + _pe 2 + _pe3 6). char1 beard UNCHANGED (perfect).

**2K keepers (optional):** `seedvr2_image_upscale.json` — SeedVR2 7B sharp DiT (`seedvr2_ema_7b_sharp_fp16.safetensors`) + ema VAE, `SeedVR2VideoUpscaler` @ 1440×2560; set LoadImage node 1 = keeper png + SaveImage node 5 prefix, Queue → `output\seedvr2_2k_*_00001_.png`.

**Status:** BUILT + VALIDATED, awaiting user re-run (D100: stop Qwen first, fresh tab). Old 1152×2048 a/b/c outputs superseded. **RULE: keep Krea2 t2i in the ~1 MP native class (896×1120 4:5); for more pixels, SeedVR2 2K post — don't upscale the latent.**

---

## 2026-10-08 — krea2_t2i_char1_pe.json + krea2_t2i_char2_pe.json (new) — Krea 2 single-prompt PE variance (D110)

**Purpose:** no-LoRA character variance for the char1/char2 t2i workflows (D108) using the built-in `TextGenerate` LLM expansion (Reddit PSA technique — Qwen3VL 4B text encoder expands ONE strong prompt; variance = PE seed (dramatic) + KSampler seed (fine)). **Built via `utilities\build_krea2_t2i_char_pe.py`** (clones char1/char2, removes `PixaromaPromptEach` node 200 + link 11, inserts node 310 `TextGenerate`). **Chain:** UNETLoader(55 `krea2_turbo_fp8_scaled.safetensors`) → LoraLoaderModelOnly(96 `Krea2-realism-V2.safetensors` @1.0) → LoraLoaderModelOnly(97 `famegrid_spicy_3167060.safetensors` @0.7) → KSampler(53: seed 42, randomize, 10 steps, cfg 1, euler/simple, denoise 1) ← EmptySD3LatentImage(82, 1152×2048); CLIPLoader(56 `qwen3vl_4b_fp8_scaled.safetensors` type krea2) → CLIPTextEncode positive(300).text ← **TextGenerate(310).generated_text** (link 15) ← 310.clip (link 14 from 56); negative = CLIPTextEncode(301) as before; VAEDecode(54) → FameGridColorFinish(302, 1.0/0.6) → SaveImage(29, prefixes `krea2_char1_face`/`krea2_char2_face`). **Node 310 `TextGenerate` (on-mode, 13-slot expanded widgets_values):** prompt = one strong prompt per character (char1: round face, wavy hair, full beard, dark tee, backwater path; char2: angular face, man-bun, short patchy beard, white tee, same scene) = row 1 of the removed 6-row set; sampling_mode ON {temperature 0.7, top_k 64, top_p 0.95, min_p 0.05, repetition_penalty 1.05, **seed 42**, presence_penalty 0.0}, max_length 1024, thinking OFF, use_default_template ON, mtp OFF. **Variance nobs:** PE seed = node 310 `sampling_mode.seed` (dramatic); KSampler seed = node 53 "randomize" (fine, fresh each run). **Models used:** krea2_turbo_fp8_scaled.safetensors, qwen3vl_4b_fp8_scaled.safetensors, qwen_image_vae.safetensors, Krea2-realism-V2.safetensors, famegrid_spicy_3167060.safetensors (all present at main models path). **Important custom nodes:** none (TextGenerate + FameGridColorFinish; both core/verified live). **Resolution:** 1152×2048 portrait. **Known issues:** none — both VALIDATE CLEAN (13 nodes, 0 errors, 0 warnings, mcp validate_workflow, live 8188). **Last successful result:** n/a (awaiting user run). **Next improvement:** after user judges takes — tune PE temperature/max_length, or sampling_mode OFF for raw-prompt runs. **Run order (user, stop Qwen first, fresh tab):** open `_pe.json` → Queue Prompt → `output\krea2_charN_face_0000N_.png`.

## 2026-09-28 — krea2_identity_edit_small_mic.json (new) — Krea2 IDENTITY EDIT small-mic end reference (D096 update 7)

**Purpose:** t2i-from-scratch (update 6) threw away the scene (table, papers, chair, bulb, composition) — user rejected it: "we need to give the base image and then do the I2I with identity... keep the identity transfer workflow, don't forget things." **CORRECT TOOL = Krea2 Identity Edit v1.2** (`krea2_identity_edit.json`): takes the BASE image and regenerates it keeping the scene identity, applying only the instruction. **Built via `utilities/build_krea2_identity_small_mic.py` (clones `krea2_identity_edit.json`, validates clean 0 errors/0 warnings, 15 nodes):** node 72 LoadImage = `mic+paper.png` (base scene); node 84 = instruction ("Make the microphone SMALL and COMPACT, on a SHORT LOW stand... ONLY ONE microphone... Keep EVERYTHING ELSE exactly the same: papers, table, empty chair, bare bulb, black void, B&W cinematic. Preserve the entire original image exactly. No other changes. No people."); node 85 = negative ("large/tall mic, two mics, color, people, extra objects..."); node 29 SaveImage = `jaisal_cut/mic_small_id`; node 95 (Typnosis) BYPASSED. **Kept proven identity params:** node 79 `Krea2EditModelPatch` ref_boost=4 fit, node 83 `ResolutionSelector` 16:9 2MP, node 53 KSampler 10 steps cfg 1 euler/simple denoise 1, node 71 `LoraLoaderModelOnly` `krea2_identity_edit_v1_2.safetensors` @1.0, UNET `krea2_turbo_fp8_scaled.safetensors`, CLIP `qwen3vl_4b_fp8_scaled.safetensors` type `krea2`, VAE `qwen_image_vae.safetensors`. All krea2edit nodes LIVE; identity LoRA present. **G's node 139 (ref_image_1) points at `mic+paper_small.png`.** **Status:** BUILT + VALIDATED, awaiting user run. **Run order (user, stop Qwen first, fresh tab):** run `krea2_identity_edit_small_mic.json` → `output\jaisal_cut\mic_small_id_00001_.png` → copy to `input\mic+paper_small.png` → run `jaisal_intro_G_revolt.json` → restart Qwen. **RULE: to change ONE attribute of a scene while keeping the scene, use Krea2 Identity Edit v1.2 (base image + instruction, ref_boost=4) — NOT t2i (loses scene), NOT inpaint (region-shape prior).**

---

## 2026-09-28 — krea2_t2i_small_mic_end.json (new) — Krea2 TEXT-TO-IMAGE small-mic end reference (D096 update 6) — SUPERSEDED by identity edit (update 7)

**Purpose:** inpainting can't shrink the mic — the mask must cover the old big mic's FULL HEIGHT (head + tall stand) to erase it, so the region is TALL and the model fills it tall; "small" in the prompt can't beat the region shape + big-mic prior. **User chose: regenerate the end reference FROM SCRATCH** (no big-mic prior to fight). **Built via `utilities/build_krea2_t2i_small_mic_end.py` (validates clean 0 errors/0 warnings, 9 nodes, all standard):** UNETLoader `krea2_turbo_bf16.safetensors` + CLIPLoader `qwen3vl_4b_fp8_scaled.safetensors` type `krea2` + VAELoader `qwen_image_vae.safetensors` + CLIPTextEncode (positive = small mic on short low stand + papers + bare bulb + black void + B&W cinematic; negative = large/tall mic, color, people, chair, extra objects) + `EmptySD3LatentImage` (1920×1088) + KSampler (10 steps cfg 1.0 euler/simple denoise 1.0, seed 42 randomize) + VAEDecode + SaveImage `jaisal_cut/mic_small_end`. **G's node 139 (ref_image_1) points at `mic+paper_small.png`.** **Status:** BUILT + VALIDATED, awaiting user run. **Run order (user, stop Qwen first, fresh tab):** run `krea2_t2i_small_mic_end.json` → pick the best `output\jaisal_cut\mic_small_end_0000N_.png` → copy to `input\mic+paper_small.png` → run `jaisal_intro_G_revolt.json` → restart Qwen. **RULE: when the unwanted attribute is anchored by the region SHAPE (tall mic), regenerate from scratch (t2i), don't inpaint.**

---

## 2026-09-28 — krea2_inpaint_small_mic.json (new) — Krea2 INPAINT small-mic reference (D096 update 4) — SUPERSEDED by t2i (update 6)

**Purpose:** Qwen-Image-Edit failed twice (empty-latent = regeneration; VAEEncode = prior too strong, mic stayed big). The proven Krea2 SAM3 inpaint workflow (`krea2_inpaint_kf2_chair.json`) can't run — its `SAM3Segment` + `CR Upscale Image` nodes are NOT loaded in the live server (no SAM3 pack installed). **FINAL: manual mask + standard Krea2 inpaint.** **Built via `utilities/build_krea2_inpaint_small_mic_v2.py` (validates clean, 0 errors, 0 warnings, 11 nodes, ALL standard nodes):** (1) `utilities/make_mic_mask.py` → `input/mic_mask.png` (white = mic region: head ellipse + stand rect + base ellipse, GaussianBlur 12) — deterministic, no model; (2) workflow: LoadImage `mic+paper.png` + LoadImage `mic_mask.png` (MASK out) → `VAEEncodeForInpaint` (pixels+vae+mask) → KSampler (Krea2 `krea2_turbo_bf16.safetensors`, CLIPLoader `qwen3vl_4b_bf16.safetensors` type `krea2`, VAELoader `qwen_image_vae.safetensors`, 8 steps cfg 1.0 euler/simple denoise 1.0) → VAEDecode → SaveImage `jaisal_cut/mic_small`. `VAEEncodeForInpaint` keeps everything OUTSIDE the mask pixel-identical, regenerates only the mic. **G's node 139 (ref_image_1) points at `mic+paper_small.png`.** **v2 RUN FAILED (user: "the same thing")** — `VAEEncodeForInpaint` + denoise 1.0 does NOT set a noise mask → regenerated the WHOLE image (papers/chair/bulb all shifted, mic still big — confirmed in `output\jaisal_cut\mic_small_00007_.png`). The mask was correct. **v3 FIX (`utilities/build_krea2_inpaint_small_mic_v3.py`, validates clean 0 errors/0 warnings, 12 nodes):** correct mechanism = **`VAEEncode` (full image) + `SetLatentNoiseMask` (mask = mic region) → KSampler** — `SetLatentNoiseMask` restricts regeneration to the masked region; everything outside stays pixel-identical. Prompt strengthened ("its top well below the height of a tall broadcast mic" + negative `tall object`). **RULE: true region inpaint = `VAEEncode` + `SetLatentNoiseMask` + KSampler — NOT `VAEEncodeForInpaint`.** **Status:** v3 BUILT + VALIDATED, awaiting user run. **Run order (user, stop Qwen first, fresh tab):** run `krea2_inpaint_small_mic.json` → copy `output\jaisal_cut\mic_small_00008_.png` (next number) to `input\mic+paper_small.png` → run `jaisal_intro_G_revolt.json` → restart Qwen.

---

## 2026-09-28 — qwen_edit_small_mic.json (new) — Qwen-Image-Edit small-mic reference (D096 update 3) — SUPERSEDED by Krea2 inpaint (update 4)

**Purpose:** the G end reference `mic+paper.png` (1928×1088) shows a BIG broadcast mic on a tall stand — that anchors the huge mic in the G video; prompt words "small" can't beat a reference image. **Fix: EDIT the reference** with Qwen-Image-Edit-2509 GGUF to produce `mic+paper_small.png` (small compact mic on a short low stand, everything else identical), which becomes G's ref_image_1. **Built via `utilities/build_qwen_edit_small_mic.py` (validates clean, 0 errors, 0 warnings, 10 nodes).** **Chain:** LoadImage `mic+paper.png` → `TextEncodeQwenImageEdit` (positive "Make the microphone SMALL and COMPACT, on a SHORT LOW stand... Keep EVERYTHING ELSE exactly the same: papers, table, empty chair, bare bulb, black void, B&W cinematic style" + negative "large microphone, tall stand, color, people, extra objects") + `UnetLoaderGGUF` (`Qwen-Image-Edit-2509-Q8_0.gguf` 21.76 GB, fits 32 GB VRAM no offload) + **`CLIPLoader` (`qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_image`, `default`)** + `VAELoader` (`qwen_image_vae.safetensors`) + `EmptyQwenImageLayeredLatentImage` (1920×1088) + KSampler (8 steps, cfg 1.0, euler/simple, denoise 1.0, seed 123456789 randomize) + VAEDecode + SaveImage `jaisal_cut/mic_small`. **G's node 139 (ref_image_1) now points at `mic+paper_small.png`.** **Build bugs fixed:** (1) link 103 (VAE→node 5) was at slot 2 colliding with image — moved to slot 1 (native order clip/vae/image/prompt); (2) link 106 (negative conditioning) came from node 5 (positive) — must come from node 10 (negative TextEncode); (3) **TEXT-ENCODER DIMENSION MISMATCH** — first build used `CLIPLoaderGGUF` + `qwen3vl_4b_fp8_scaled.safetensors` (Qwen3-VL-4B, 2560-dim) → crashed at sample time `RuntimeError: Given normalized_shape=[3584], expected input with shape [*3584], but got input of size[1, 1152, 2560]`. The Qwen-Image-Edit-2509 UNet needs **3584-dim = Qwen2.5-VL-7B** → **`CLIPLoader` + `qwen_2.5_vl_7b_fp8_scaled.safetensors` + type `qwen_image`** (the 2.5-VL-7B file is `.safetensors`, not GGUF, so it needs the regular `CLIPLoader`); (4) **EDIT vs GENERATION WIRING** — user ran the first working build 6×: "no change... none of them has any changes apart from lighting". Root cause: `EmptyQwenImageLayeredLatentImage` (empty latent) + `denoise=1.0` = TEXT-TO-IMAGE, not an edit — the big-mic prior in the reference won each regeneration. **Fix: `VAEEncode` (pixels = LoadImage, vae = VAELoader) → KSampler `latent_image` = encoded latent, `denoise=1.0` (correct for a dedicated editing model), 20 steps.** **RULE: image-edit = `LoadImage → VAEEncode → KSampler(latent_image=encoded, denoise=1.0)`; never an empty latent for an edit.** **Status:** BUILT + VALIDATED (0 errors/0 warnings), awaiting user run. **Run order (user, stop Qwen first, fresh tab):** run `qwen_edit_small_mic.json` → `output\jaisal_cut\mic_small_00001_.png` → copy to `input\mic+paper_small.png` → run `jaisal_intro_G_revolt.json` (fresh tab) → restart Qwen.

---

## 2026-09-28 — jaisal_intro_G_revolt.json (new, then extended to 15s) — Shot G = SINGLE SEQUENTIAL take (D096)

**Purpose:** the G1/G2 split (D095) was overcomplicating it. The real structure = ONE continuous take where the character STAYS PRESENT at the table while a SEQUENCE of objects appear (each triggered by its specific Malayalam word), and the character disappears at ONE clean moment. **Built `jaisal_intro_G_revolt.json`** (cloned from `jaisal_intro_G_papers.json` via `utilities/build_G_revolt_11s.py`, then extended in-place to 15s). **5 refs:** ref_image_0 = `kf7a_v4.png` (start: character at table, dead plants), ref_image_1 = `mic+paper.png` (end: papers + mic), ref_image_2 = `obj_cricket_bat_00002_.png` (node 165), ref_image_3 = `obj_soccer_ball_00002_.png` (node 166), ref_image_4 = `obj_paper_smiley_00002_.png` (node 167). **Latent chain:** Load clip 7 (F2 tail) → Save clip 8. **Chain now A(1)→B(2)→C(3)→D(4)→E(5)→F1(6)→F2(7)→G(8).**

**11s version (264f) — RUN GOOD (user: "that was good"):** sequential one-action-at-a-time: question first (00:00–00:01) → PAPERS for "കഥകൾ" (00:02–00:03) → MIC for "രാഷ്ട്രീയം" (00:03–00:04) → BAT+BALL for "കായികം" (00:04–00:05) → SMILEY PAPER for "fantasy" (00:06–00:07) → Jaisal present through the sequence → disappears on "നോക്കാം" (00:09–00:10) → camera guy "നോക്കാം" (00:10–00:11). Prompt: `Jaisal-intro/prompts/shot_G_revolt_11s.txt`.

**15s version (360f) — CURRENT (D096 update):** user: "increase to 15s, the issues are the sudden removal of the character and the plant, give them proper details, second 14 light flickering, 15 complete black, rest same." **Changes:** (1) length 264→360; (2) **CHARACTER DISAPPEARANCE = 2-beat GRADUAL unraveling** — 00:09–00:10 "നോക്കാം": body BEGINS to come apart (outline softens, edges turn into paper sheets, form loses solidity — NOT a sudden pop); 00:10–00:11 COMPLETES (silhouette thins into final sheets, chair empty — SLOW, DETAILED, GRADUAL over 2s); (3) **PLANT BEHAVIOR section** — dead plants SLOWLY CRUMBLE and WITHER throughout the shot (leaves curl to dust, stems bend and sink), NOT a single-frame vanish; (4) **new tail:** 00:11–00:12 camera guy "നോക്കാം" → 00:12–00:13 still beat → **00:13–00:14 bulb FLICKERS once** → **00:14–00:15 COMPLETE BLACK, CUT TO BLACK**; (5) negatives += `Jaisal vanishing in a single frame, Jaisal popping out suddenly, the plants vanishing in a single frame, the plants popping out suddenly, the plants disappearing before the character`. **Prompt: `Jaisal-intro/prompts/shot_G_revolt_15s.txt` (14353 chars). Validates clean (0 errors, 29 nodes).**

**15s v2 (D096 update 2) — CURRENT:** user: "we're almost there. the first dialogue should come from the camera man, and the mic should be a little lower so we can see the character's face." **Changes (prompt `Jaisal-intro/prompts/shot_G_revolt_15s_v2.txt`, 15290 chars, synced in-place):** (1) **CAMERA-GUY VOICE = the PROVEN F1 timing-mimic workaround** — question = FULL 3s off-screen beat (00:00–00:03, Jaisal's mouth COMPLETELY CLOSED, he only listens) → Jaisal's first line starts IMMEDIATELY after (00:03, "പറഞ്ഞപോലെ... കഥകൾ...", NO long silent gap) + SPEAKER ATTRIBUTION (CRITICAL) block (<Subject 2> = AUDIO ONLY) + negatives `Jaisal speaking the question, lip-sync to the off-screen voice, Jaisal's lips opening before 00:03, a long silent gap between the question and Jaisal's first line`; (2) **LOW MIC** — settles LOW on the table, top BELOW Jaisal's face level so his face stays visible (negatives `the microphone blocking Jaisal's face, the microphone rising above Jaisal's face level`); (3) **timing shift:** everything after the question shifts +2s (papers 00:03–00:05 → mic 00:05–00:06 → bat+ball 00:06–00:07 → fantasy 00:08–00:09 → "നോക്കാം" + disappearance 00:11–00:13 → camera guy "നോക്കാം" 00:13–00:14 → bulb flicker + COMPLETE BLACK 00:14–00:15). **Validates clean (0 errors, 29 nodes).**

**15s v3 (D096 update 3) — CURRENT:** user: "the character is still speaking the dialogue, and the mic is still huge. we need a small mic." **Changes (prompt `Jaisal-intro/prompts/shot_G_revolt_15s_v3.txt`, 14862 chars, synced in-place):** (1) **QUESTION REMOVED FROM VIDEO** — the question's `<d>` line is dropped entirely; 00:00–00:03 is a pure silent-listen beat (Jaisal mouth closed), the camera-guy question is DUBBED IN POST (prompt-only attribution never fully holds, D090); (2) **SMALL MIC** — the mic is now SMALL + LOW (face visible); the huge-mic anchor is fixed by EDITING THE END REFERENCE (see `qwen_edit_small_mic.json` above) — G's node 139 (ref_image_1) now points at `mic+paper_small.png`. **Validates clean (0 errors, 29 nodes).**

**Status:** 11s RUN GOOD. 15s v3 BUILT + VALIDATED, awaiting small-mic ref + user run.

**Run order (user, stop Qwen first, fresh tab):** run `qwen_edit_small_mic.json` → copy `output\jaisal_cut\mic_small_00001_.png` to `input\mic+paper_small.png` → stage F2 last frame → G_revolt (15s v3) → restart Qwen.

**SUPERSEDED (do NOT run):** D095 G1/G2 split (`jaisal_intro_G1_burst.json`, `jaisal_intro_G2_aftermath.json`), `jaisal_intro_G_papers.json` (15s single), `jaisal_intro_G_vanish_burst.json` (old 3s) — keep as backups.

**Known issues:** none (validated clean).

---

## 2026-09-28 — jaisal_intro_G1_burst.json + jaisal_intro_G2_aftermath.json (new) — Shot G SPLIT (D095)

**Purpose:** the single 15s shot G (`jaisal_intro_G_papers.json`) came out with the CHARACTER STAYING — as soon as the paper burst happened the character should be GONE, but the identity prior won and he "stayed". One 15s shot asked MiniMax to hold the character + shrink plants + emerge a mic + enter 3 objects + burst the character into papers — too many simultaneous events. **Split into two chained shots** so the hard "disappear" moment is isolated and the aftermath has NO character reference at all.

**G1 = `jaisal_intro_G1_burst.json` (10s = 240f @ 24fps, 1344×768):** character present → camera-guy question (off-screen `<Subject 2>`) → Jaisal speaks ("As I said... stories, politics, sports, fantasy" + "I don't know if it'll work... Let's see.") + dead plants SLOWLY SHRINK and vanish → **00:08–00:10 JAISAL BURSTS INTO papers** (body EXPLODES OUTWARD, NOT a fade) → chair EMPTY. **Refs:** ref_image_0 = `kf7a_v4.png` (start: character at table, dead plants), ref_image_1 = `jaisal_gone_papers_alone.png` (END: papers only, empty chair, NO character). **2 refs only** (object-ref nodes 165/166/167 removed). **Latent chain:** Load clip 7 (F2 tail) → Save clip 8. **Prompt:** `Jaisal-intro\prompts\shot_G1_burst_10s.txt` (node 138).

**G2 = `jaisal_intro_G2_aftermath.json` (10s = 240f @ 24fps, 1344×768):** **NO character at any point** — papers-only start → camera guy's OFF-SCREEN voice "Let's see." (00:02–00:04) → mic emerges SEPARATELY (00:04–00:06) → cricket bat flies in (00:06–00:08) → soccer ball rolls in + smiley paper settles on bat (00:08–00:10). **Refs:** ref_image_0 = `jaisal_gone_papers_alone.png` (start: papers only, NO character), ref_image_1 = `mic+paper.png` (end: papers + mic), + object refs `obj_cricket_bat_00002_.png` (node 165), `obj_soccer_ball_00002_.png` (node 166), `obj_paper_smiley_00002_.png` (node 167). **Latent chain:** Load clip 8 (G1 tail) → Save clip 9. **Prompt:** `Jaisal-intro\prompts\shot_G2_aftermath_10s.txt` (node 138).

**WHY IT WORKS:** G2 has NO character reference, so the character CANNOT "stay" — MiniMax only has papers+objects to track. The hard "disappear" moment is isolated into G1 where the END ref (papers only, empty chair) forces the character out.

**Chain now A(1)→B(2)→C(3)→D(4)→E(5)→F1(6)→F2(7)→G1(8)→G2(9).**

**Built via:** `utilities\build_G1_G2_split.py` (clones `jaisal_intro_G_papers.json`, swaps refs/prompt/length/latent, removes object-ref nodes for G1). Both validate clean (0 errors; G1 26 nodes, G2 29 nodes; 2 known harmless orphan-math warnings 131/132).

**Status:** BUILT + VALIDATED. Awaiting user runs.

**Run order (user, stop Qwen first, fresh tabs):** stage F2 last frame → G1 → stage G1 last frame → G2 → restart Qwen.

**SUPERSEDED:** `jaisal_intro_G_papers.json` (15s single) + `jaisal_intro_G_vanish_burst.json` (old 3s) — do NOT run these; keep as backups.

**Known issues:** none (validated clean).

---

## 2026-09-28 — jaisal_intro_F1_plants_listen.json + jaisal_intro_F2_plants_wither.json (new) — Shot F SPLIT (D094)

**Purpose:** the single 17s shot F (`jaisal_intro_F_plants_die.json`) came out well (camera-guy voice, listening, plant sorrow, detailing) but `<pause>` tags didn't work (character talked through them), 17s > MiniMax ~15s limit, and micro-expressions were too weak. Split into two shots.
**F1 = `jaisal_intro_F1_plants_listen.json` (10s = 240f @ 24fps, 1344×768):** E's ending (plants blooming) → camera-guy question (off-screen `<Subject 2>`) → Jaisal LISTENS (micro-expressions) → speaks "Cinema... or if you want to tell a story... You need effort." Plants stay mostly blooming, left plant's top leaf just begins to droop. **Refs:** ref_image_0 = `kf5_plants_alive_v9_00004_.png` (start), ref_image_1 = `kf6_plants_dead_v9_00004_.png` (end direction). **Latent chain:** `MiniMaxH3MotionContextLoadLatent` (node 161, `["h3_context", 5]`) → `MiniMaxH3MotionContext` (node 162, `[22, 24]`) → `MiniMaxH3MotionContextTrim` (node 163, `[0, 24, True]`) → `MiniMaxH3MotionContextSaveLatent` (node 164, `["h3_context/clip", 6]`). **Prompt:** `Jaisal-intro\prompts\shot_F1_plants_listen.txt` (node 138).
**F2 = `jaisal_intro_F2_plants_wither.json` (12s = 288f @ 24fps, 1344×768):** first leaf drooping → fully wilted. "Or you need one or two people... I'm alone... limitations... let's try this show using AI." **Refs:** ref_image_0 = `shot_F1_lastframe.png` (USER STAGES after F1 run via `seedvr2_lastframe_2k.json` → `output\lastframe_2k_00001_.png` → copy to `input\shot_F1_lastframe.png`), ref_image_1 = `kf6_plants_dead_v9_00004_.png`. **Latent chain:** Load clip 6 → Save clip 7. **Prompt:** `Jaisal-intro\prompts\shot_F2_plants_wither.txt` (node 138).
**G updated:** `jaisal_intro_G_papers.json` LoadLatent 6→**7**, SaveLatent 7→**8**. **Chain now A(1)→B(2)→C(3)→D(4)→E(5)→F1(6)→F2(7)→G(8).**
**PAUSE FIX (key lesson):** MiniMax does NOT honor `<pause>`/`<long pause>` timing tags in `<d>` dialogue. Instead, make the pause a VISUAL PERFORMANCE: explicit SILENT mouth-closed beats as action lines ("SILENT beat — his mouth stays CLOSED. A slow, heavy blink. His gaze drops to the plant. A quiet, honest, almost tired look settles. His shoulders drop a little more. (NO mouth movement during this beat.)") + dedicated MICRO-EXPRESSIONS section (slow blink, gaze drop, subtle frown, small breath, shoulders dropping, eyes glisten, small swallow, determined glint) + negatives `talking through the pause, mouth moving during the silent beat`. Mood shift (bloom→wilt, hope→limitation→resolve) carried by VISUALS + plant action.
**Built via:** `utilities\build_F1_F2.py` (clones F, sets length 240/288, swaps prompt, sets F2 ref_image_0, bumps F2 latent 6→7, bumps G 7→8). All 3 validate clean (0 errors, 2 known harmless orphan-math warnings 131/132).
**Status:** BUILT + VALIDATED. Awaiting user runs (morning of 2026-09-29).
**Run order (user, stop Qwen first, fresh tabs):** F1 → stage F1 last frame → F2 → G → restart Qwen.
**Known issues:** none (validated clean). `jaisal_intro_F_plants_die.json` (the original single 17s F) is now SUPERSEDED by F1+F2 — keep as backup.

---

## 2026-09-20 — Continuation packs installed (Ep29 consistent-audio + NikoDemon80 latent-tail)

**Installed (staged into `custom_nodes\`, ComfyUI restart pending):**

- **`SatoDive/Minimax-H3-Latent-Continuation`** (24★, MIT, HEAD 4142527) — the
  **Ep29 consistent-audio continuation pack** (D092). All 8 Ep29 node classes
  confirmed present in source: `MiniMaxH3EasyVideoTailSlicer_SatoDive`,
  `MiniMaxH3EasySegmentDecode_SatoDive`, `MiniMaxH3EasyModelAdapter_SatoDive`,
  `MiniMaxH3EasyStitchContinuation_SatoDive`, `MiniMaxH3EasySegmentRender_SatoDive`,
  `MiniMaxH3EasySaveLatent_SatoDive`, `MiniMaxH3EasyLoadLatent_SatoDive`,
  `MiniMaxH3EasyContextSegments_SatoDive`. No extra pip deps.
- **`NikoDemon80/ComfyUI-H3-Motion-Context`** (988★, v0.6.2, HEAD 5335715) —
  visual latent-tail slicing (D091). Nodes: H3 Motion Context, Trim,
  Save/Load Latent pair, Chain, Seam Probe. No extra pip deps.

**Ep29 workflow** (`E:\minimax_workflow\Ep29 MiniMaxH3_Continuation_Workflow.json`,
UI format) — consistent-audio continuation for small English stories. Already
installed deps: KJNodes, Pixaroma, rgthree. **Verify after restart (install pack
if red):** `MiniMaxH3SigmaShift` + `MiniMaxH3DualClockSamplerT8` (H3 sampler
pack), `H3SLAAttention` + `MiniMaxH3MemoryEfficientSageAttentionPatch` +
`SolAttnPatch` (SLA attention), `JWFloatToInteger` + `VRAMCleanup`/`RAMCleanup`
(utility nodes).

**Status:** staged, NOT yet registered (needs ComfyUI restart). **NEXT:** restart
→ open Ep29 → confirm no red nodes → test D→E continuation with audio continuity.

---

## 2026-09-20 — Shot D SeedVR2 pipeline wired (upscale + last-frame 2K)

Shot D v3 (aggressive non-speaking) = GOOD (user confirmed). Wired the SeedVR2
pipeline for take `jaisal_intro_D_reverse_00006_.mp4` via
`utilities/wire_seedvr2_shot_D.py` (both validate clean 0 errors 0 warnings):

- **`seedvr2_video_upscale.json`**: LoadVideo (node 21) =
  `jaisal_intro_D_reverse_00006_.mp4` (staged to `input\`); SaveVideo (node 23)
  prefix = `intor_selected_Upscale/upscaled_D` →
  `output\intor_selected_Upscale\upscaled_D_00001_.mp4` (1920×1080 2K, SeedVR2
  7B Sharp FP16, batch 33, lab color, offload cpu).
- **`seedvr2_lastframe_2k.json`**: LoadVideo (node 21) =
  `jaisal_intro_D_reverse_00006_.mp4` (the ORIGINAL take — the workflow's
  internal upscaler re-upscales the last frame to 2K, so NO manual copy of the
  upscaled video is needed); GetImageRangeFromBatch (node 30) = `[-1, 1]` (last
  frame); SaveImage (node 31) prefix = `lastframe_2k` →
  `output\lastframe_2k_00001_.png` (shot D's 2K last frame).
- Both SeedVR2 models confirmed present (`seedvr2_ema_7b_sharp_fp16.safetensors`
  16.48 GB + `ema_vae_fp16.safetensors` 0.50 GB in `models\SEEDVR2\`).

**Run order (user, stop Qwen first):** `seedvr2_video_upscale.json` →
`seedvr2_lastframe_2k.json` → copy `lastframe_2k_00001_.png` to `Jaisal-intro\` +
stage `input\shot_D_lastframe.png` → prep Shot E (Jaisal SPEAKING, plants grow)
with `ref_image_0` = `shot_D_lastframe.png`.

---

## 2026-09-15 — seedvr2_video_upscale.json (new) — SeedVR2 2K Video Upscaler

### Workflow

`seedvr2_video_upscale.json` (UI format, validated `valid: true` 0 errors 0 warnings, 7 nodes) built by `utilities/build_seedvr2_video_upscale.py` — cloned from the OFFICIAL `custom_nodes/seedvr2_videoupscaler/example_workflows/SeedVR2_HD_video_upscale.json` so all native widget shapes are preserved.

**Chain:** `LoadVideo` (node 21, `widgets_values=[filename, "image"]`, default = `jaisal_intro_A_walkin_00005_.mp4`) → `GetVideoComponents` (node 22) → `JoinImageWithAlpha` (node 17, alpha input left None) → `SeedVR2VideoUpscaler` (node 10, `widgets_values=[42, 'fixed', 1080, 0, 33, True, 'lab', 3, 0, 0, 0, 'cpu', False]` — seed 42, resolution **1080 shortest-edge** (1376×768 → **1920×1080**), batch_size 33, uniform_batch True, color_correction lab, temporal_overlap 3, offload cpu) ← `SeedVR2LoadDiTModel` (node 14, `['seedvr2_ema_7b_sharp_fp16.safetensors', 'cuda:0', 0, False, 'cpu', False, 'sdpa']` — **7B Sharp FP16 = max quality**, 15.35 GB, confirmed in `E:\ComfyUI_windows_portable\ComfyUI\models\SEEDVR2\`) + `SeedVR2LoadVAEModel` (node 13, `['ema_vae_fp16.safetensors', 'cuda:0', True, 1024, 128, True, 768, 128, 'false', 'cpu', False]` — tiled encode/decode) → `CreateVideo` (node 24, fps from source) → `SaveVideo` (node 23, prefix `intor_selected_Upscale/upscaled`).

**Purpose:** upscale the 3 selected intro shots (A/B/C, all 1376×768 @ 24fps) to 1920×1080. **Run 3×** — swap the LoadVideo filename each time (A is default; then `jaisal_intro_B_setup_00003_.mp4`, then `jaisal_intro_C_starting_2ref_00006_.mp4`). All 3 staged into `input\`. Outputs: `output\intor_selected_Upscale\upscaled_00001_.mp4` (A), `_00002_` (B), `_00003_` (C) in run order — rename after.

**Status:** Built + validated, NOT yet run (user runs — stop Qwen first). **NEXT:** after upscaling, take the LAST FRAME of the upscaled C video → feed it to shot D's workflow as the start ref (avoids the stitching glitch).

---

## 2026-09-14 — krea2_object_refs.json (new) — Shot-7 Object Reference Generator (t2i)

### Workflow

`krea2_object_refs.json` (UI format, validated `valid: true` 0 errors 0 warnings,
21 nodes) built by `utilities/build_krea2_object_refs.py`. **3 parallel Krea2 t2i
branches** sharing UNET/CLIP/VAE loaders, each: `CLIPTextEncode`(pos) +
`CLIPTextEncode`(neg) + `EmptySD3LatentImage [1024,1024,1]` +
`KSampler [42,'randomize',10,1,'euler','simple',1]` + `VAEDecode` + `SaveImage`.

### Objective

Generate the 3 Shot-7 object references (soccer ball, cricket bat, paper-with-smiley)
on a pure black background so MiniMax H3 can extract them as clean object refs for
the "Jaisal explodes into ideas" effect. **NO identity LoRA** (objects, not the
character).

### Configuration

- UNET `krea2_turbo_bf16.safetensors`, CLIP `qwen3vl_4b_fp8_scaled.safetensors`
  (type `krea2`), VAE `qwen_image_vae.safetensors`.
- KSampler `10 steps / cfg 1 / euler / simple`, 1024×1024.
- **UNSEEN top light (D066):** positives say "Lit from directly above by a single
  UNSEEN light source — the light itself is NOT visible in the frame, only its light
  and hard shadow"; negatives add `light bulb, bare bulb, lamp, visible light
  source, ceiling, cord, wire, hanging bulb, bulb in frame`.
- Save prefixes: `jaisal_cut/obj_{soccer_ball,cricket_bat,paper_smiley}`.

### Models used

Krea2 turbo (bf16) + Qwen3VL 4B (krea2 type) + Qwen image VAE. All confirmed live in
the running install (`E:\comfyUi_latest\...`).

### Important parameters

- Native `widgets_values` shapes copied from `krea2_identity_edit.json` (KSampler 7
  values w/ hidden `randomize`; CLIPTextEncode `[text]`; EmptySD3LatentImage
  `[w,h,batch]`; VAEDecode `[]`; SaveImage `[prefix]`).
- Link integrity verified: 27 links, 0 orphan/mismatched.

### Known issues

- **First seed (`_00001_`) rendered a VISIBLE bulb** in all 3 (Krea2 is a general
  model — "unseen light" is a hint, not a guarantee). **Re-roll (`_00002_`) came out
  clean.** Always visually verify the bulb is gone.

### Last successful result

`_00002_` set (1:44 AM) = clean: round soccer ball, vertical cricket bat, paper with
handwriting + smile line, all on pure black, no bulb. Copied to
`D:\models\vsCodeMcp\Jaisal-intro\obj_refs\` (6 PNGs: 2 takes × 3 objects).

### Next improvement

Feed the 3 clean `_00002_` PNGs into the H3 R2V Shot-7 workflow (5-ref plan:
ref0=empty scene, ref1=paper, ref2=bat, ref3=ball, ref4=end anchor).

---

## 2026-09-06 — jaisal_continuity_character.json (new) — Character Consistency (Continuity H3)

### Workflow

`jaisal_continuity_character.json` — a SINGLE `MiniMaxH3Creator` node (ComfyUI-Continuity, roadmaus/ComfyUI-Continuity). Continuity is an all-in-one node (NO sockets, it's an output node) — the cast, references, prompt and model selection all live in its `creator_data` JSON blob, managed by the Continuity frontend (`Ctrl+Shift+M` fullscreen editor). A "workflow" is just this one node.

### Objective

Character consistency WITHOUT a LoRA for the Jaisal Cut intro (natural face, close-up + medium shot). Cast-based: add the character to the cast, hang reference stills on them, write the shot with `@`-references. Fully local, supports MiniMax H3.

### Configuration

- All 5 H3 model slots pre-wired to files we ALREADY have (NO new downloads): FL2VA `minimax_h3_fl2va_pruned_int8_convrot.safetensors`, Ref2VA `minimax_h3_ref2va_pruned_int8_convrot.safetensors`, text encoder `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, video VAE `minimax_h3_video_vae_fp16.safetensors`, audio VAE `minimax_h3_audio_vae_fp32.safetensors`.
- Widget order (15 values): `creator_data, seed, steps, cfg, sampler_name, scheduler, shift_video, shift_audio, block_cache, spectrum, spectrum_blend, sage, attention, chunk_ffn, fp16_accumulation`. Defaults: seed 0, steps 20, cfg 1.0, sampler `res_multistep`, scheduler `simple`, shift_video 12.0, shift_audio 3.0, block_cache `off`, spectrum false, spectrum_blend 0.5, sage false, attention `default`, chunk_ffn false, fp16_accumulation false.
- `creator_data` blob: `models` = dict keyed by slot name → filename; `segments` = list of `{prompt, assets, loras, duration_s, checkpoint}`; references attached with `@` in the prompt (UI).
- Output lands in `output/continuity/`.
- Validates `valid: true`, 0 errors, 0 warnings.

### Status

BUILT + validated. **NOT YET TESTED** (user will test after some time). The prompt is a Jaisal placeholder — replace in the UI. See D046.

---

## 2026-09-06 — jaisal_single_shot_semantic.json (new) — SLA i2v + Semantic Bridge

### Workflow

`jaisal_single_shot_semantic.json` — a copy of the working `jaisal_single_shot.json` (SLA i2v, 14 s / 1344×768 / turbo 4-step) with the **MiniMax H3 Semantic Bridge** added on the conditioning path.

### Objective

Improve prompt adherence on the i2v (FL2VA) workflow using the Semantic Bridge conditioning-space adapter (`speach1sdef178/MiniMax-H3-Semantic-Bridge`).

### Changes

- Copied from the clean `jaisal_single_shot.json` (backup `workflow_backups\jaisal_single_shot.pre_semantic_bridge.json`).
- Inserted **`SenseNovaH3DistilledBridge`** node (id 300) INSIDE the subgraph on the conditioning path: `node 104 (i2v positive) → [link 187] → node 300 (bridge) → [link 301] → node 16 (BasicGuider)`.
- Bridge widgets: `distilled_adapter = MiniMaxH3_SemanticBridge_v1.safetensors`, **`alpha = 0.10`** (recommended start; 0.15 = stronger), `magnitude_match = per_token`.
- SLA node (150), turbo LoRA (121), models, prompt, 1344×768/345 frames all UNCHANGED.
- Validates `valid: true`, 0 errors (2 pre-existing harmless warnings on nodes 119/120).

### Configuration

- Pack: `custom_nodes\MiniMax_H3_Semantic_Bridge` (nodes `MiniMaxH3DistilledImageToVideo`, `SenseNovaH3DistilledBridge`, `SenseNovaH3ClearDistilledCache`).
- Adapter: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\semantic_bridge\MiniMaxH3_SemanticBridge_v1.safetensors` (~11 MB).
- **SCOPE: i2v/FL2VA (text-conditioned) ONLY — does NOT work for Ref2VA/R2V workflows.**
- **Tuning:** barely any change → raise `alpha` to 0.15; output looks off → lower to 0.05. `Clear Semantic Bridge Cache` node if swapping adapters mid-session.
- **GOTCHA:** the running ComfyUI is the `comfyUi_latest` instance — the adapter MUST be in `E:\comfyUi_latest\...\models\semantic_bridge\` (not the main `E:\ComfyUI_windows_portable\...` path) or the node shows "Missing Models".

### Status

Built + validated. NOT yet run. The working `jaisal_single_shot.json` was RESTORED clean (no bridge). See D046.

---

## 2026-08-31 — krea2_jaisal_sketch.json (new)

### Workflow

krea2_jaisal_sketch.json — Krea2 2D vector / line-art t2i generator for the Jaisal Cut title animation (stick figure).

### Objective

Generate the 2D line-art reference images for the title animation (a stick figure that walks the bridge, throws a paper plane, jumps into the river). The first image is the WALKING medium shot — the anchor we feed to MiniMax H3 so it animates the walk + head-turn + whistle + jump.

### Changes

- Cloned from the native `krea2_jaisal_refs.json` (preserves all native widget shapes / pos / size / inputs / outputs — no machine-built widget bug).
- LoRA node (15) → `krea2_lineart_v1_fp16.safetensors` @ 1.0 (the Civitai "Krea2 Line Art Style" LoRA, downloaded 2026-08-31).
- Positive prompt (node 6) → the WALKING stick-figure medium-shot prompt (2D vector line art, stick figure, line-art bridge + wavy line river, full body visible, medium shot).
- Negative prompt (node 13) → the sketch negative (excludes 3D / shading / color fill / cartoon / wide shot / close-up / special effects).
- SaveImage (29) → `jaisal_cut/sketch`.
- KSampler (3): 8 steps, cfg 1.0, euler/simple, denoise 1.0 (t2i). EmptyLatentImage (5): [2048, 1152, 1].

### Configuration

- Chain: UNET `krea2_turbo_fp8_scaled` → LoRA `krea2_lineart_v1_fp16` @1.0 → KSampler → VAEDecode → SaveImage.
- CLIP `qwen3vl_4b_fp8_scaled` (krea2), VAE `qwen_image_vae`.
- 2048×1152, 8 steps, cfg 1.0, euler/simple, denoise 1.0.
- Build script: `d:\models\vsCodeMcp\utilities\build_krea2_sketch.py`.

### Result

RAN (22.7s) → `output\jaisal_cut\sketch_00001_.png` (2048×1152). Pending user review in ComfyUI (vision unavailable in agent).

### Decision

Pending user review — confirm the line-art stick figure is clean (lines only, no shading/color fill, single character, medium shot). If good, this is the MiniMax anchor.

### Reason

User wants a 2D vector / line-art title animation (a stick figure, lines only, no cartoon/3D). The line-art LoRA carries the look. See D027.

---

## 2026-08-27 — krea2_jaisal_title_moody.json (new)

### Workflow

krea2_jaisal_title_moody.json — i2i fix for the FINAL/title shot: add ONLY moody climate, keep structure + boy position.

### Objective

- The final (aerial/title) shot was "messed up". Rather than recreate it, take the existing `storysheet_09_cut_title_scene_00001_.png` (staged as `jaisal_title_scene.png`) and add **only moody climate** — the bridge structure, river, banks, and the boy's position (MIDDLE of the bridge) stay EXACTLY the same.
- The camera ANGLE is handled separately by the user via their Qwen multi-angle workflow — this i2i does NOT change the angle.

### Changes

- Source image: `jaisal_title_scene.png` (from `output\jaisal_cut\storysheet_09_cut_title_scene_00001_.png`).
- Positive prompt: same scene/composition as reference (wide aerial stone bridge, boy in middle), keep structure/river/banks/position EXACTLY, ONLY change climate to MOODY (heavy dark overcast storm clouds, dim cold grey light, low mist, light rain, wet glistening stones, muted desaturated colors, dramatic moody lighting). Style prefix + single-character guard.
- KSampler: seed 424242, 8 steps, cfg 1.0, euler/simple, **denoise 0.4** (atmosphere-only, structure preserved).
- SaveImage prefix `jaisal_cut/title_moody`.
- Negative: carried over from krea2_jaisal_medium.json (identity/structure guard).

### Configuration

- Locked Krea2 chain: UNET `krea2_turbo_fp8_scaled` + LoRA `Krea2_Cinematic_Artstyle` @1.0 + CLIP `qwen3vl_4b_fp8_scaled` (krea2) + VAE `qwen_image_vae`.
- 2048×1152, 8 steps, cfg 1.0, euler/simple, denoise 0.4.
- Built from krea2_jaisal_medium.json template (UI format). Validated via MCP (valid, 0 errors).

### Result

Built + validated, NOT yet run. Pending user run + review in ComfyUI.

**2026-08-27 FIX (root cause):** machine-built `widgets_values` arrays were built from the API `/object_info` order, which is MISSING hidden widgets → arrays too short → positional shift → KSampler `cfg='euler'`/`sampler_name='simple'`/`scheduler=0.4` validation errors + LoadImage not showing. **Native UI-saved files use a DIFFERENT shape:** KSampler = **7** values `[seed, control_after_generate, steps, cfg, sampler_name, scheduler, denoise]` (hidden `control_after_generate` = randomize/fix/+1/-1 dropdown next to seed), LoadImage = **2** values `[filename, "image"]`, and native files have **NO `widgets_values_named` key**. Fixed with `fix_native_shape.py` (KSampler=`[424242, 'randomize', 8, 1.0, 'euler', 'simple', 0.4]`, LoadImage=`['jaisal_title_scene.png', 'image']`, all `widgets_values_named` removed). Verified against native files + MCP validation (`valid: true`, 0 errors). **Open in a FRESH tab (not the stale `#converted-` view).** NOTE: this bug affects ALL machine-built workflows (the 08-27 converted batch + `jaisal_drone_optimized.json` + `krea2_jaisal_medium.json`) — fix them the same way before running.

### Decision

Pending user review — confirm the moody climate is added while the bridge structure and the boy's middle-of-bridge position are preserved.

**2026-08-27 POSE-DRIFT FIX:** user reported the boy's HEAD POSITION was changing between the reference and the i2i output. Root causes: (1) denoise 0.4 regenerates enough of the figure to re-derive the head angle; (2) the prompt re-described the pose as a fresh action ("looking at the sky above") instead of anchoring it to the reference, so the model re-posed it; (3) the negative's "different head position, different look" was too vague to push against. Fix applied via `fix_title_moody_prompts.py`:
- **Denoise 0.4 → 0.3** (biggest lever — preserves pose far better for a climate-only edit).
- **Positive:** anchor pose to reference — "EXACTLY matching the reference pose and head angle", "Keep ... body pose, and head angle EXACTLY the same as the reference", and describe the pose as a static state ("head tilted back with face and gaze turned upward toward the sky") rather than a new action.
- **Negative:** replaced the vague "different head position, different look" with concrete pose-locking terms: "changed pose, different pose, different body position, head facing forward, head turned to the side, looking down, looking at camera, turned away, different head angle, different body angle, shifted position, moved position".
- Validated: `valid: true`, 0 errors.
- **If head still drifts at 0.3:** try denoise 0.25, or use an inpaint/mask workflow (mask = sky + background only, exclude the boy) so the figure is never regenerated.

### Reason

User: "lets not recreate, lets add the moody climate alone for this storysheet_09_cut_title_scene_00001_ image in i2i, then i will get the angle from qwen multiple character angle workflow."

---

## 2026-08-26 — krea2_jaisal_aerial_v5.json (new)

### Workflow

krea2_jaisal_aerial_v5.json — drenchiness + face-continuity fixes for beats 08, 09

### Objective

- Beat 08 (v4) had the right pose/scene but was missing the DRENCHED/wet look from the previous shot.
- Beat 09 (v4) had a changed face (new kid) + a double-character problem.

### Changes

- **Beat 08 v5** (storysheet_08_cut_aerial_wide_v5): i2i from jaisal_ss08v4.png (the v4 08), SAME pose/scene, added DRENCHED/WET look (soaked hair/uniform, dripping, water droplets, wet glistening bridge), denoise 0.55.
- **Beat 09 v5** (storysheet_09_cut_aerial_title_v5): i2i from the NEW 08 v5 (chained, so the face stays consistent), boy = tiny dot far away, SINGLE character, DRENCHED, strong duplicate + "different face/new kid" negative.
- Negative strengthened: different character, different face, different boy, new kid, changed face, duplicate character, 2 kids, two kids, second kid, multiple people, extra person, double, twin, two figures, two boys, two people, reflection, mirror image.

### Configuration

- Same locked style chain + prefix
- 2048×1152, 8 steps, cfg 1.0, euler/simple
- Denoise: 0.55 (beat 8 — keep pose, add drench), 0.6 (beat 9 — zoom to tiny dot)
- Beats 8→9 chained for face continuity

### Result

All 2 frames generated, 2048×1152.

### Decision

Pending user review — confirm 08 v5 (drenched + same pose) and 09 v5 (same face, single character, tiny dot).

### Reason

The aerial section must keep the drenched look and the SAME kid's face across 08→09. Chaining 09 from the new 08 preserves the face; the drench prompt restores the wet look.

---

## 2026-08-26 — krea2_jaisal_aerial_v4.json (new)

### Workflow

krea2_jaisal_aerial_v4.json — corrected aerial sequence (beats 07, 08, 09)

### Objective

Fix the aerial "cut" section: beat 07 had a tilted camera; beat 09 had a double-character problem.

### Changes

- **Beat 07** (storysheet_07_cut_aerial_start_v4): NO camera tilt, boy centered (horizontally + vertically), bridge runs VERTICALLY through the frame (road/bridge surface behind the boy visible), boy looking up at the camera, close/medium. i2i from jaisal_medium_mid2.png.
- **Beat 08** (storysheet_08_cut_aerial_wide_v4): camera risen higher + pulled away (drone zoom-out), boy smaller + centered, more bridge + water revealed. i2i from beat 07 (chained).
- **Beat 09** (storysheet_09_cut_aerial_title_v4): max wide, boy = tiny dot, sky dominates upper frame (negative space for title), SINGLE character. i2i from beat 08 (chained).
- **Negative prompt strengthened** against duplicates: duplicate character, 2 kids, duplicated kids, two kids, second kid, multiple people, extra person, double, twin, two figures, two boys, two people, reflection, mirror image.

### Configuration

- Same locked style chain + prefix
- 2048×1152, 8 steps, cfg 1.0, euler/simple
- Denoise: 0.7 (beat 7), 0.6 (beats 8, 9)
- Beats 7→8→9 chained for a continuous drone ascent

### Result

All 3 frames generated, 2048×1152.

### Decision

Pending user review — confirm 07 no-tilt centered vertical-bridge, 08 zoom-out, 09 single-character max-wide.

### Reason

The aerial section must read as one continuous no-tilt drone ascent ending on a single-character wide shot for the title.

---

## 2026-08-26 — krea2_jaisal_fix05_inpaint.json (new)

### Workflow

krea2_jaisal_fix05_inpaint.json — inpaint the collar/tie region of beat 05 to remove the tie

### Objective

Remove the tie from storysheet_05 (rain close-up gust) that a low-denoise i2i (v3, v4) failed to remove. Inpainting regenerates ONLY the masked collar/tie region; the face, bag, and environment stay locked.

### Pipeline

- LoadImage (jaisal_ss05v4.png) → VAEEncode → SetLatentNoiseMask (mask) → KSampler (denoise 1.0, seed 545) → VAEDecode
- Mask: jaisal_ss05_tie_mask.png (grayscale ellipse over the collar/tie region) → ImageToMask (red channel) → GrowMask (expand 20, tapered_corners false)
- Prompt: "the shirt collar is open and untied, NO tie, no necktie, no bow tie"; negative: tie, necktie, bow tie, knotted tie, tied collar

### Result

storysheet_05_rain_closeup_gust_inpaint_00001_.png (2048×1152).

### Decision

Pending user review — confirm tie gone, face/bag intact. Adjust the mask ellipse if it missed the tie or bled into the face.

### Reason

A high-contrast element (tie) survives low-denoise i2i. Inpainting isolates the change to the masked region.

---

## 2026-08-26 — krea2_jaisal_continuity.json (new)

### Workflow

krea2_jaisal_continuity.json — visual-continuity fixes for the Jaisal Cut story sheet

### Objective

Fix continuity problems between shots WITHOUT independently redesigning scenes. i2i from the frame that already has the correct look, change only the specific problem.

### Fixes

- **Beat 3** (storysheet_03_run_medium_rain_v3): i2i from jaisal_ss04v2.png (04's preferred environment) + medium running prompt → transfers 04's background into 03's composition. Fixes the 03→04 background mismatch.
- **Beat 5** (storysheet_05_rain_closeup_gust_v3): i2i from jaisal_ss05v2.png + "NO tie, no necktie, open collar", denoise 0.5 → removes ONLY the tie, preserves bag color/environment/composition.
- **Beat 6** (storysheet_06_rain_closeup_clearing_v3): i2i from jaisal_ss06v2.png + "red school bag with BOTH shoulder straps visible", denoise 0.5 → fixes the missing strap, preserves everything else.
- **Beats 7→8→9** (chained aerial ascent): 07 from medium anchor (close/medium, kid centered, looks up at camera, bridge+water below) → 08 from 07 (risen higher, kid smaller, full bridge + more water) → 09 from 08 (max wide, kid = tiny dot, sky dominates, negative space for title). One continuous drone shot.

### Configuration

- Same locked style chain + prefix
- 2048×1152, 8 steps, cfg 1.0, euler/simple
- Denoise: 0.7 (beat 3, 7), 0.5 (beats 5, 6 — single-element fixes), 0.6 (beats 8, 9 — camera changes)
- Shared negative prompt node (includes tie, necktie, blue bag, duplicate character)

### Result

All 6 frames generated, 2048×1152.

### Decision

Pending user review — confirm 03↔04 background match, 05 tie removed, 06 both straps, 07→08→09 continuous aerial ascent.

### Reason

Visual continuity is the top priority for MiniMax to blend the frames into a coherent video. Targeted i2i from the good frame preserves identity/environment while fixing only the problem.

---

## 2026-08-26 — krea2_jaisal_storysheet.json (new)

### Workflow

krea2_jaisal_storysheet.json — the 9-image story sheet for "The Jaisal Cut"

### Objective

Generate all 9 story beats in one batch, each i2i from its anchor, so the face stays identical within each framing group.

### Anchors

- Beats 1, 2, 8, 9 (wide): jaisal_base_final.png (Anchor A)
- Beats 3, 7 (medium): jaisal_medium_mid2.png (medium anchor, kid at middle of bridge)
- Beats 4, 5, 6 (close-up): jaisal_face_v4_A.png (Anchor B)

### Beats (temporal order)

1. storysheet_01_run_wide — kid at start of bridge, calm sky, rain clouds on horizon
2. storysheet_02_run_mid_rain — kid mid-bridge running, first rain streaks, sky darkening, wind
3. storysheet_03_run_medium_rain — kid running, rain falling, dynamic, water splashing
4. storysheet_04_rain_closeup_start — kid's face, rain starting, looking ahead
5. storysheet_05_rain_closeup_gust — gust of rain sweeping across, droplets in frame, moody, wind-blown
6. storysheet_06_rain_closeup_clearing — rain gone, kid stopped, looking up, droplets on face
7. storysheet_07_cut_medium_pan — kid looking up, camera beginning to pan, sky clearing
8. storysheet_08_cut_wide_clearing — full scene, kid small figure, sky clearing, light breaking through
9. storysheet_09_cut_title_scene — title moment scene (kid looking up, sky clearing) WITHOUT text (title composited in post)

### Configuration

- Same locked style chain + prefix as base/face/medium
- 2048×1152, 8 steps, cfg 1.0, euler/simple, denoise 0.7
- Seeds: 101, 202, 303, 404, 505, 606, 707, 808, 909
- Shared negative prompt node (NEG) on all 9
- Beat 9 prompt explicitly excludes text/letters/words/title

### Result

All 9 frames generated, 2048×1152, ~3 min total on RTX 5090.

### Decision

Pending user review — flag weak frames for re-roll, then wire best 6-9 into MiniMax H3 video.

### Reason

9-image story sheet is the input for the MiniMax H3 ref-image-to-video (15s). Temporal order matters (MiniMax reads refs left-to-right as a storyboard).

---

## 2026-08-26 — krea2_jaisal_medium.json (new)

### Workflow

krea2_jaisal_medium.json — medium shot anchor for "The Jaisal Cut"

### Objective

Create a medium shot (head + upper body on the bridge) — wider than the face close-up (Anchor B) but tighter than the wide base (Anchor A). i2i from the face anchor to lock the kid's identity.

### Previous Version

krea2_jaisal_face_v3.json (face close-up, Anchor B)

### Changes

- i2i from jaisal_face_v4_A.png (latest face anchor)
- Prompt: medium shot, head + upper body, stone bridge handrails, paddy fields + coconut palms + open sky, no houses
- Same locked style chain + prefix as base/face
- denoise 0.7, 8 steps, cfg 1.0, euler/simple, 2048×1152
- Seeds: 343, 454, 777

### Result

krea2_medium_00001_.png (343), krea2_medium_00002_.png (454), krea2_medium_00003_.png (777) — all 2048×1152, ~16-20s each on RTX 5090.

### Performance

~16-20s per 2K image.

### Decision

User picked **00003 (seed 777)** as the base. Refined v2 (i2i from 00003): plain square handrail posts (no rounded/decorative), zoomed out a bit more (medium half shot), left hand holding the red school bag for support after running. krea2_medium_v2_00001_.png (555), krea2_medium_v2_00002_.png (888).

### Reason

Medium shot is the bridge between the wide base and the face close-up; needed for the story sheet's medium framing beats.

### Refinement notes (v2)

- Anchor changed from jaisal_face_v4_A.png → jaisal_medium_00003.png (keep approved composition, apply targeted fixes)
- Prompt: "medium half shot", "a little more of the bridge around him", "plain simple square stone handrail posts and a plain flat stone railing", "no rounded shapes, no decorative or exotic railing details", "his left hand holding the strap of a red school bag for support after running"
- Negative prompt added: rounded handrail, rounded railing, decorative railing, exotic railing, ornate railing, curved railing, fancy railing
- Output prefix → jaisal_cut/krea2_medium_v2

### Refinement notes (mid — middle of bridge)

- User preferred v2_00001 but the framing showed the kid at the START of the bridge with close trees/paddy fields
- Anchor changed → jaisal_medium_mid.png (the preferred v2_00001)
- Prompt: "standing at the middle of the stone bridge, the bridge stretching away on both sides", "the lush paddy fields and tall coconut palms are far in the background, distant and small"
- Negative prompt added: close trees, close paddy fields, foreground trees
- Output prefix → jaisal_cut/krea2_medium_mid
- Result: krea2_medium_mid_00001..2.png (seeds 666/999). **jaisal_medium_mid2.png (mid_00001) staged as the medium anchor** for the story sheet.

---

## 2026-08-26 — Baseline inventory (no changes)

### Workflow

All existing saved workflows in E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows

### Objective

Record the known-good baseline before any modifications begin.

### Previous Version

None — initial inventory.

### Changes

None. Inventory only.

Image:

- jaisal_shot1_t2i.json
- jaisal_shot2_i2i.json
- jaisal_shot3_i2i.json
- jaisal_sketch_shot1_i2i.json
- jaisal_sketch_shot2_i2i.json
- jaisal_sketch_shot3_i2i.json
- krea2_jaisal_base.json
- krea2_jaisal_face.json
- krea2_jaisal_face_v2.json
- krea2_jaisal_face_v3.json
- kerala_kid_2d_ref.json
- _ref_krea2_t2i_int8.json
- oneNode-Flux.json

Video:

- video_minimax_h3_t2v.json
- mini-max-refrance-to-video-1.json
- MiniMaxH3_NativeAudio_MusicVideo_TEMPLATE.json
- RIFE_WAN_Method_Interpolation_TEMPLATE.json

Chained series (each with a GGUF variant):

- 05_Chained.json / 05_GGUF_Chained.json
- 06_Chained_AudioLock.json / 06_GGUF_Chained_AudioLock.json
- 07_Chained_RefImage.json / 07_GGUF_Chained_RefImage.json
- 08_Chained_RefImage_AudioLock.json / 08_GGUF_Chained_RefImage_AudioLock.json

### Result

Baseline recorded.

### Performance

Not benchmarked yet.

### Decision

Keep all as-is until individually changed.

### Reason

Preserve known-good workflows; compare every new version against this inventory.

---


---

## jaisal_drone_optimized.json (MiniMax H3 optimized drone ascent)

Date: 2026-08-27
Status: Built + validated, NOT yet run

### Purpose

Fast 15s drone-ascent shot for "The Jaisal Cut" (kid on bridge -> tiny dot). First-last-frame interpolation via fl2va model, optimized for RTX 5090 speed.

### Location

E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\jaisal_drone_optimized.json

### Models

- UNET: minimax_h3_fl2va_pruned_int8_convrot.safetensors (first-last-frame)
- LoRA: minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors (turbo 4-step, strength 1.0)
- CLIP: qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors (type minimax)
- VAE: minimax_h3_video_vae_fp16.safetensors + minimax_h3_audio_vae_fp32.safetensors

### Key custom nodes

- MiniMaxH3ActivationChunkStar7 (Star7 pack) - attention_backend=comfy_kitchen_int8, chunk_tokens=8192, mlp=8192, qkv=4096
- RTXVideoSuperResolution (comfyui_nvidia_rtx_nodes) - 2x ULTRA upscale
- MiniMaxH3ReferenceToVideo (core) - ref_image_0=jaisal_mm_start.png, ref_image_1=jaisal_mm_final.png

### Resolution / params

- 864x480 (0.4MP 16:9), 362 frames (15s @24fps), BasicScheduler simple/8/1, KSamplerSelect res_multistep
- Save prefix: video/Jaisal_Drone

### Chain

UNETLoader -> LoraLoaderModelOnly -> MiniMaxH3ActivationChunkStar7 -> BasicScheduler + BasicGuider -> SamplerCustomAdvanced -> VAEDecode -> RTXVideoSuperResolution -> CreateVideo(24fps) -> SaveVideo

### Known issues

- NOT yet run. First run should be timed (target <15-20 min for 2K; this is 0.4MP so faster).
- Star7 pack must be loaded (ComfyUI restarted after clone).
- widgets_values_named were stale from the turbo template and FIXED (all 7 modified nodes consistent).

### Next improvement

- Run at 0.4MP, time it, review quality. Then bump to 2K (1344x768 or higher) and re-time.
- If CK INT8 quality is too approximate, try attention_backend=existing (native pytorch cross-attention) or Spectrum.

## jaisalproduction1.json + jaisalproduction2.json (MiniMax H3 R2V, 2-pipeline — CURRENT)

Date: 2026-08-30
Status: Built + validated (`valid: true`, 22 nodes each), NOT yet run

### Purpose

The full ~26s title sequence split into **two separate MiniMax R2V generations** (shorter clips = less style drift, cleaner 3-ref mapping, the jump is a natural splice point). Shot 3 (running medium) removed.

- **`jaisalproduction1.json`** — run-up, **15s**, save `video/Jaisal_Production_1` (prompt v10 + REFERENCE VIDEO + 1MP, 2026-08-30):
  - ref_image_0 = jaisal_1_longshot.png → [Shot 1] **WIDE ANGLE** establishing shot (camera positioned FAR AWAY, boy a small figure with full landscape/sky/river visible, NOT a medium/close-up, camera fixed), ONLY ONE boy (standing on the LEFT side of the bridge, NO extra characters) WALKS and SLOWLY RUNS (natural gait, feet lift+land separately, NOT a slide), MAIN PURPOSE = ESTABLISH THE CLIMATE AND MOOD (sky clear→moody, RAIN BEGINS TO FALL and builds, landscape shifting) **~4s** (00:00.000)
  - ref_image_1 = jaisal_2_closeup.png → [Shot 2] close-up, boy RUNS, then SLOWS + STOPS + TURNS toward HIS RIGHT = the VIEWER'S LEFT (toward the river), the turn is clear and deliberate (body rotates fully) **~6s** (00:04.000 → 00:10.000) (UNCHANGED — stable)
  - ref_image_2 = jaisal_4_middle.png → [Shot 3] SIDE view from the VIEWER'S LEFT (boy on viewer's left, facing the handrail) → the boy is **NOT a static frame** - he is **SLOWLY LIFTING HIS LEG and CLIMBING over the handrail, then JUMPING** (NO hand gestures/head shake - that confused the model), he is not repeating the movement, he breathes in after the run → then **LEAPS over the handrail SLOWLY fully airborne** (the bridge is TALL - a real leap from height over the wide river, NOT a shallow pool) → camera ANCHORED on viewer's left + TRACKS him (NOT a left-to-right sweep) → camera swings to his BACK side, ENDS at his back mid-air **BEFORE he reaches the water** (the cut happens here so the next clip picks up the jump) **~5s** (00:10.000)
  - **ORIENTATION block:** "The boy's RIGHT side is the VIEWER'S LEFT side of the frame. When the boy turns toward his right, he turns toward the VIEWER'S LEFT. [Shot 3] is a side view from the VIEWER'S LEFT side, and the boy is on the VIEWER'S LEFT of the frame." + "All left/right references use the VIEWER's perspective".
  - **RAIN enforced in EVERY shot (v7):** detailed_description global line "RAIN is present in EVERY shot - rain is falling in [Shot 1], [Shot 2], and [Shot 3]" + overall_soundscape "RAIN THROUGHOUT the whole video (light rain building in [Shot 1], heavier rain in [Shot 2] and [Shot 3])". Shot 1 = rain BEGINS and builds; Shot 2 = rain streaks visible; Shot 3 = HEAVY RAIN.
  - **Sound (v10):** "Clear footsteps on the stone bridge, RAIN THROUGHOUT the whole video (light rain building in [Shot 1], heavier rain in [Shot 2] and [Shot 3]), a building thunderstorm with distant thunder rumbles, splashing water on the bridge stones, then a rising tension as the boy climbs and leaps."
  - **overall_landscape (v10, NEW):** "We should see VISIBLE RAINFALL throughout the sequence after the first picture - rain is clearly falling and visible in [Shot 2] and [Shot 3]."
  - **REFERENCE VIDEO (motion anchor, 2026-08-30):** a `MiniMaxH3ReferenceVideoLoadStar7` node (id 149) loads `input\jaisal_prod1_ref.mp4` (= the good output `Jaisal_Production_1_00011_.mp4`) → wired to `ref_videos.ref_video_0` (link 303) + `ref_video_audios.ref_video_audio_0` (link 304) so the new render FOLLOWS THE SAME ACTION. The 3 reference images stay as visual anchors.
  - **Resolution (2026-08-30):** `ResolutionSelector` (node 115) set to `['16:9 (Widescreen)', 1.0, 32]` → **1344×768 (MiniMax H3 NATIVE canvas)**. The 2K (2.4 MP) render VRAM-thrashed (stuck at 0/8 steps in "Model Initializing" for 10+ min on the 32 GB card) so it was dropped. 1MP fits VRAM, ~25–40 min. For 2K, render at 1MP then UPGRADE with an upscaler (Topaz/RTX/Hunyuan, all installed). Render-time baseline from the user's own outputs: ~10–15 min per 0.4 MP, so 1MP ≈ 25–40 min.
  - **CRITICAL (v3→v4):** MiniMax DROPPED Shot 3 entirely in the v2 run → prompt hard-emphasizes "ALL THREE shots must appear in this order, each getting its full time - do not skip, compress, or drop any shot, especially [Shot 3]" (in summary + detailed_description). **v4:** the wide shot is ALSO a hard demand — "[Shot 1] MUST be a LONG WIDE establishing shot (a hard requirement - it must NOT be cut short, NOT turned into a close-up, NOT skipped)" + slow running + the shot's MAIN PURPOSE is to ESTABLISH THE CLIMATE CHANGE. **v5:** orientation fix (boy's right = viewer's left, all left/right from viewer's perspective), shot 3 camera anchored on viewer's left + tracks (NOT a left-to-right sweep), sound = running footsteps + thunderstorm rumbles, sliding fix (real gait, feet lift+land separately). **v6:** CHARACTER COUNT block HARD-DEMANDS ONLY ONE character / no duplicates (v5's shot 1 came out with 2 boys), shot 3 JUMP made explicit + sped up (crouch → plant → LEAP over handrail → DIVE into river fully airborne, "NOT just climbing/standing/walking"), sound adds a big SPLASH as he jumps. **v7:** SIMPLIFIED (removed the heavy CHARACTER COUNT block + over-stuffed negative constraints that "didn't apply well"), shot 1 focuses on CLIMATE + MOOD (boy WALKS / SLOWLY RUNS), shot 3 ENDS mid-air BEFORE the water (bridge is TALL, NOT a shallow pool, cut at the apex so the next clip picks up the jump), RAIN enforced in EVERY shot (detailed_description global line + overall_soundscape). **v8:** timing split 4/6/5 (shot 1 = 4s, shot 2 = 6s 00:04.000→00:10.000 with a clear deliberate turn, shot 3 = 5s 00:10.000), shot 3 STARTS IN MOTION ("the boy is ALREADY RUNNING and IN MOTION at the start - he is NOT standing still" + <Picture 3> definition = "already running toward the handrail") because v7's shot 3 starting frame came out standing still. **v9:** shot 3 camera moves RESTORED to v5 (anchored on viewer's left + tracks, swings to back), shot 3 is NOT a static frame - the boy PREPARES while the camera moves (shakes head, hand gestures, gets ready) then LEAPS (replaces v8's over-constrained "already running at the start"), <Picture 3> definition = "preparing to jump over the handrail", CLEAN RULE = state WHERE he is + WHAT he is doing in ONE direction (no running back and forth). **v10:** shot 1 = **WIDE ANGLE** establishing shot (camera positioned FAR AWAY, boy a small figure with full landscape/sky/river visible, NOT a medium/close-up) + ONLY ONE boy on the LEFT side of the bridge (NO extra characters), shot 3 = **SLOWLY LIFTING HIS LEG and CLIMBING over the handrail, then JUMPING** (removed the v9 hand gestures/head shake that confused the model), he is not repeating the movement, he breathes in after the run, LEAPS SLOWLY, new **overall_landscape** section (VISIBLE RAINFALL throughout after the first picture).
- **`jaisalproduction2.json`** — leap + title, **11s**, save `video/Jaisal_Production_2`:
  - ref_image_0 = jaisal_5_jump.png → [Shot 1] SHORT natural leap CLOSE to bridge (NOT a long throw) ~2s
  - ref_image_1 = jaisal_6_underwater.png → [Shot 2] underwater, sinks completely down, rising bubbles ~4.5s
  - ref_image_2 = jaisal_7_title.png → [Shot 3] title card, bubbles foam up, 'The Jaisal Cut' slowly becomes visible, color grade matches shot 2 ~4s

Both prompts lock a consistent color grade (same dark moody palette / dim grey light / water color). **Splice:** pipeline 1 ends mid-launch, pipeline 2 starts in-air → hard cut + color-match the splice frame in post. Build script: `build_production_pipelines.py`.

### Location

E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\jaisalproduction1.json
E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\jaisalproduction2.json

---

## jaisal_lowangle.json (MiniMax H3 R2V, 7-image — SUPERSEDED by the 2-pipeline split)

Date: 2026-08-30 (rebuilt from the 2-image version)
Status: Built + validated (`valid: true`, 0 errors, 26 nodes), NOT yet run

### Purpose

Cinematic 7-shot R2V sequence for "The Jaisal Cut" (production-quality intro). Uses **7 reference images** as frame anchors, one per shot:
- `jaisal_1_longshot.png` → `ref_image_0` → `<Picture 1>` → [Shot 1] long shot (boy runs, sky darkens, wind + rain begins)
- `jaisal_2_closeup.png` → `ref_image_1` → `<Picture 2>` → [Shot 2] close-up (camera push-in + wind)
- `jaisal_3_running.png` → `ref_image_2` → `<Picture 3>` → [Shot 3] running (camera tracks alongside, wind + rain)
- `jaisal_4_middle.png` → `ref_image_3` → `<Picture 4>` → [Shot 4] middle full figure (ADD heavy rain)
- `jaisal_5_jump.png` → `ref_image_4` → `<Picture 5>` → [Shot 5] wide low-angle jump (camera completes motion into river)
- `jaisal_6_underwater.png` → `ref_image_5` → `<Picture 6>` → [Shot 6] underwater (boy sinks completely down)
- `jaisal_7_title.png` → `ref_image_6` → `<Picture 7>` → [Shot 7] title card (bubble-formed 'The Jaisal Cut')

All transitions smooth and organic. **CRITICAL:** `<Picture N>` maps 1-to-1 to `ref_image_N` in connection order (each reference = its shot's first frame). Bag color = BLACK school bag. Title shown in Shot 7 (not a text overlay).

### 2026-08-30 rebuild (2-image → 7-image)

Rebuilt with `build_minimax_7shot.py`: copied the 7 output images to `input\` (clean names), added 5 LoadImage nodes (147-151), grew node 136 to 7 `ref_image` slots (3-9), shifted downstream link slots (prompt→13/width→14/height→15/length→16), added links 289-294, wrote the 7-shot prompt (node 138). **Note:** this is a deliberate departure from the earlier "keep R2V to 2-3 refs" lesson — the user has a full 7-image set and wants a 7-shot cinematic sequence, so each reference is a clean per-shot anchor (not a confused 5-anchor storyboard).

### Purpose (2-image, 2026-08-28 — SUPERSEDED)

15s two-shot R2V sequence. Uses **2 reference images** as frame anchors: `1.png` (boy at START of bridge) → [Shot 1], `2.png` (boy in MIDDLE of bridge) → [Shot 2]. The boy walks → weather turns → runs through the rain. Title composited in post.

### 2026-08-28 rebuild (5-image → 2-image)

The 5-image version came out bad (style drift, kid not running, model confused by 5 `<Picture N>` tags + a 500-word prompt). Rebuilt with `build_2ref.py`: deleted LoadImage nodes 143/LA4/LA5 (3.png/4.png/5.png) + links 285/289/290, cleared `ref_image_2/3/4` link fields, wrote a SIMPLE prompt with only 2 `<Picture N>` tags (each explicitly "the first frame of [Shot N]"). **Lesson: keep R2V to 2-3 reference images max with a simple prompt — the model maps refs to shots far better with fewer, clearer anchors.**

### Purpose (original 5-image, 2026-08-27 — SUPERSEDED)

15s five-shot R2V sequence for "The Jaisal Cut" low-angle ending. Uses 5 reference images (1.png–5.png) as frame anchors for 5 shots, ending on a low-angle long shot with negative space for the title (composited in post).

### Location

E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\jaisal_lowangle.json

### Models

- UNET: minimax_h3_ref2va_pruned_int8_convrot.safetensors (ref2va — reference-to-video)
- LoRA: minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors (turbo 4-step, strength 1.0)
- CLIP: qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors (type minimax)
- VAE: minimax_h3_video_vae_fp16.safetensors + minimax_h3_audio_vae_fp32.safetensors

### Key custom nodes (CURRENT 7-image)

- MiniMaxH3ReferenceToVideo (core, node 136) — 7 ref images wired (slots 3-9):
  - ref_image_0 = jaisal_1_longshot.png → `<Picture 1>` → [Shot 1]
  - ref_image_1 = jaisal_2_closeup.png → `<Picture 2>` → [Shot 2]
  - ref_image_2 = jaisal_3_running.png → `<Picture 3>` → [Shot 3]
  - ref_image_3 = jaisal_4_middle.png → `<Picture 4>` → [Shot 4]
  - ref_image_4 = jaisal_5_jump.png → `<Picture 5>` → [Shot 5]
  - ref_image_5 = jaisal_6_underwater.png → `<Picture 6>` → [Shot 6]
  - ref_image_6 = jaisal_7_title.png → `<Picture 7>` → [Shot 7]
- LoadImage nodes: 137 (1), 139 (2), 147 (3), 148 (4), 149 (5), 150 (6), 151 (7)
- ref_image_size: match

### Resolution / params

- 1344x768 (2K 16:9), 15s, BasicScheduler simple/8/1, KSamplerSelect res_multistep
- Save prefix: video/Jaisal_2Ref_1_2 (update to e.g. video/Jaisal_7Shot for the 7-shot run)

### Prompt style (CURRENT 2-image — SIMPLE)

Official MiniMax H3 R2V style but SIMPLIFIED (see `d:\models\vsCodeMcp\docs\MINIMAX_H3_R2V_PROMPTING_GUIDE.md`):
- Only `<Picture 1>` + `<Picture 2>` tags, each explicitly "the first frame of [Shot N]"
- `<Subject 1>` = the boy (both pics), `<Subject 2>` = the stone bridge (both pics)
- 6-section structure kept but SHORT (no 500-word bloat)
- 2 shots: [Shot 1] boy at start of bridge, walks, sky darkens, wind, rain, starts running; [Shot 2] At 00:07.000 boy in middle of bridge, running through heavy rain, drenched
- Title composited in post (NOT rendered by the model)

### Shot plan (15s, 2 shots)

- Shot 1 (0-7s): boy at start of bridge (from 1.png), walks forward, sky darkens, wind picks up, rain begins, boy starts running
- Shot 2 (7-15s): boy in middle of bridge (from 2.png), running through heavy rain, fully drenched, water splashing on stones, camera follows

### Known issues

- 5-image wiring bug FIXED (2026-08-27): `ref_image_3`/`ref_image_4` had `link=None` despite links existing. Fixed by setting `link` by slot index (6/7), not name number (3/4). See `fix_lowangle_wiring_and_prompt.py`.
- 5-image version came out bad (style drift, no running) → rebuilt as 2-image (2026-08-28).
- NOT yet run. Confirm ComfyUI running with Star7 pack before running.

### Next improvement

- Run the 2-image version, review quality in ComfyUI.
- If 2-image works, this is the template for all future R2V shots (2-3 refs max, simple prompt).
- If the boy still doesn't run, try adding a 3rd reference (a running pose) or a stronger motion verb in the prompt.

## krea2_identity_edit.json (Krea2 Identity Edit v1.2 — face consistency)

Date: 2026-08-29
Status: Validated (`valid: true`, 1 expected warning), ready to use

### Purpose

Lock the SAME face across the Jaisal Cut reference set (D023). "Use an image like a LoRA": load a reference (character sheet / clean close-up), write a plain-English instruction, regenerate the scene keeping the same face/identity. Fixes the "different guy every time" problem from t2i.

### Location

E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\krea2_identity_edit.json

### Models / nodes

- UNET: krea2_turbo_fp8_scaled.safetensors
- LoRA: krea2_identity_edit_v1_2.safetensors @ 1.0 (INSTALLED, 1.83 GB)
- CLIP: qwen3vl_4b_fp8_scaled.safetensors (type krea2)
- VAE: qwen_image_vae.safetensors
- Krea2EditModelPatch (ref_boost=4, ref_boost_a=1, fit_mode=fit) — from `comfyui-krea2edit` node pack (INSTALLED)
- Krea2EditGroundedEncode (instruction + grounding_px=768)
- KSampler: 10 steps, cfg 1, euler/simple (turbo)
- ResolutionSelector: 1:1 1MP (1024×1024) — the 1MP sweet spot

### Key params

- `ref_boost` (fidelity dial) = 4.0 recommended (strong face+body likeness; >10 over-copies, <1 suppresses the ref)
- `grounding_px` 384-768 (lower if compositions double/split)
- 2nd-image group (person-into-scene) ships BYPASSED — enable by right-clicking the group title → toggle Bypass off

### Usage for Jaisal Cut

1. Load a clean character reference (character sheet or close-up) in the LoadImage node (node 72)
2. Write the instruction in node 84 (e.g. "the same boy running on the stone bridge in heavy rain, square stone handrails, moody overcast")
3. Queue → same face, new scene

### Known issues

- 1 expected warning: node 79 `source_latent_b` edge_type_mismatch (the optional 2nd-image group ships bypassed — harmless).

## krea2_jaisal_refs.json (Krea2 reference-image generator)

Date: 2026-08-28
Status: Built + validated (`valid: true`, 0 errors), ready to run

### Purpose

Generate the Krea2-styled REFERENCE SET for the Jaisal Cut (D021): character sheet (faceless), abstract, bridge, medium, close-up, water, running. Feed 2-3 of these to MiniMax H3 R2V so it holds the angular brush-stroke style across the WHOLE video (not just the first 2-3s).

### Location

E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\krea2_jaisal_refs.json

### Models (locked Krea2 chain)

- UNET: krea2_turbo_fp8_scaled.safetensors
- LoRA: Krea2_Cinematic_Artstyle.safetensors @ 1.0
- CLIP: qwen3vl_4b_fp8_scaled.safetensors (type krea2)
- VAE: qwen_image_vae.safetensors

### Params

- KSampler: 8 steps, cfg 1.0, euler/simple, denoise 1.0 (t2i)
- 2048×1152 (2K 16:9)
- Save prefix: jaisal_cut/refs
- Default positive prompt = faceless character sheet (front/side/back turnaround)

### Character (D022)

Normal young schoolboy with short dark hair (face OK — Krea2 can't do faceless). Costume: rose-pink collared shirt, full-length black trousers, black school bag. ALWAYS "ONLY ONE character, no duplicates". Bridge prompt pins the boy ON THE BRIDGE DECK (left side), NOT in the water.

### Prompts

`d:\models\vsCodeMcp\prompts\jaisal_ref_prompts.txt` — 7 ready-to-paste prompts (character sheet, abstract, bridge, medium, close-up, water, running) + shared negative + how-to-use.

### Next improvement

- Run each prompt, save as refs_*.png, stage the best 2-3 into input\, feed to MiniMax R2V.
- Update the MiniMax prompt (v2) to "black school bag" + faceless when re-running.

## jaisal_single_shot.json (MiniMax H3 i2v single-shot, 1 image)

Date: 2026-08-28
Status: Built + validated (`valid: true`, 0 errors), NOT yet run

### Purpose

PIVOT from the 5-image R2V (which came out bad — style drift, no running, no intro). ONE continuous shot from `1.png` (wide base): boy walks the bridge → sky darkens, wind, rain → boy runs → boy jumps into the river midway → camera dips underwater with bubbles (title composited in post over the bubbles).

### Location

E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\jaisal_single_shot.json

### Built from

`video_minimax_h3_i2v` template (Image to Video). Built via `build_single_shot.py` + `fix_single_shot.py` + inline subgraph LoRA fix.

### Models

- UNET: minimax_h3_fl2va_pruned_int8_convrot.safetensors (first/last-frame)
- LoRA: minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors (turbo 4-step, strength 1.0) — on INTERNAL subgraph node 121
- CLIP: qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors (type minimax)
- VAE: minimax_h3_video_vae_fp16.safetensors + minimax_h3_audio_vae_fp32.safetensors

### Key custom nodes

- MiniMaxH3ImageToVideo (SUBGRAPH, type UUID `4c314f31-ecda-4b08-ae98-faaba1bf613f`, instance id=105) — first_frame = 1.png, last_frame = none
- ResolutionSelector: 16:9 (Widescreen), 0.98MP → 1344×768
- Save prefix: video/Jaisal_SingleShot

### Prompt

Simple single-shot (NOT the 500-word R2V structure): opens exactly on `<Picture 1>` (boy at start of bridge) → walks → sky darkens/wind/rain → runs → jumps into river midway → camera dips underwater with bubbles. Title composited in post (NOT rendered). Audio: wind building, rain, splash, muffled underwater.

### Gotchas

- The i2v template's main node is a SUBGRAPH — widget values (prompt, duration, turbo, LoRA) must be set on the INTERNAL nodes (`definitions.subgraphs[0].nodes`), not just the instance. LoRA on internal node 121.
- Template default LoRA (`fl2v_turbo_8step`) not installed → swapped to 4-step 768p.
- `ResolutionSelector` aspect enum is `16:9 (Widescreen)` (template's `Widescreeen` spelling fails validation).
- Instance node's `widgets_values_named` dict is preferred over `widgets_values` by the converter — update both.

### Next improvement

- Run, review in ComfyUI. If the jump-to-river is too much for one shot, split into two i2v runs (walk→run→jump, then underwater) and stitch in post, or drop the jump and end on the run.

## krea2_1click_dataset.json (2026-10-08)
**Purpose:** one-Run 20-image Krea 2 character dataset (same boy, 20 scenes).
**Status:** BUILT + validates clean; awaiting user's manual run.
**Location:** `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\krea2_1click_dataset.json`
**Models:** krea2_turbo_fp8_scaled (UNET), qwen3vl_4b_fp8_scaled (CLIP, type krea2),
qwen_image_vae, krea2_identity_edit_v1_2 @1.0, RawGirlV3 @1.2.
**Custom nodes:** Krea2EditModelPatch + Krea2EditGroundedEncode (comfyui-krea2edit),
PixaromaPromptEach (ComfyUI-Pixaroma).
**Resolution:** 2048×1152 (16:9).
**Key params:** ref_boost 4.0, fit, grounding_px 768, 10 steps, cfg 1, euler/simple,
denoise 1. Ref image `krea2_test_ref.png`.
**Known issues:** none (validates clean). Second-ref group + Typnosis LoRA bypassed.
**Builder:** `d:\models\vsCodeMcp\utilities\build_krea2_1click_dataset.py`.
**Next improvement:** after the 20-image run, pick the best master image and build
the character sheet from it.

## krea2_t2i_character.json (2026-10-08)
**Purpose:** generate the character FROM SCRATCH with Krea 2 t2i → 6 face
candidates in one Run; pick the best face as the MASTER reference.
**Status:** BUILT + validates clean; awaiting user's manual run.
**Location:** `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\krea2_t2i_character.json`
**Models:** krea2_turbo_fp8_scaled (UNET), qwen3vl_4b_fp8_scaled (CLIP, type
krea2), qwen_image_vae, RawGirlV3 @1.0. NO reference image, NO identity LoRA.
**Resolution:** 1152×2048 portrait.
**Key params:** 10 steps, cfg 1, euler/simple, denoise 1.
**Builder:** `d:\models\vsCodeMcp\utilities\build_krea2_t2i_character.py`.
**Next improvement:** after picking the best face, use it as ref in
`krea2_1click_dataset.json` (node 72).

## krea2_t2i_char1.json + krea2_t2i_char2.json (2026-10-08)
**Purpose:** generate TWO distinct 26yo Kerala male characters FROM SCRATCH
with Krea 2 t2i — 6 candid-environmental face candidates each; pick the best
face per character as the MASTER reference.
**Status:** BUILT + BOTH VALIDATE CLEAN (13 nodes, 0 errors); awaiting user's
manual run. FameGridColorFinish node 302 confirmed registered (false-alarm
blocker resolved 2026-10-08).
**Location:** `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\krea2_t2i_char1.json` / `krea2_t2i_char2.json`
**Models:** krea2_turbo_fp8_scaled (UNET), qwen3vl_4b_fp8_scaled (CLIP, type
krea2), qwen_image_vae. LoRA chain: Krea2-realism-V2 @1.0 (node 96) ->
famegrid_spicy_3167060 @0.7 (node 97). NO reference image, NO identity LoRA.
**Resolution:** 1152×2048 portrait.
**Key params:** 10 steps, cfg 1, euler/simple, denoise 1.
**Node 302:** FameGridColorFinish (color_strength 1.0, sharpen_strength 0.6)
wired VAEDecode(54) -> 302 -> SaveImage(29), links 10 & 13.
**Char 1:** ROUND soft face, MEDIUM WAVY hair (loose, messy), FULL unkempt
beard, dark t-shirt. Prefix `krea2_char1_face`.
**Char 2:** ANGULAR face + jawline, LONG hair tied-up man-bun (Gareth Bale
2018), SHORT patchy beard, white t-shirt. Prefix `krea2_char2_face`.
**Framing:** CANDID ENVIRONMENTAL phone-shots in real Kerala settings (backwater
path, houseboat, monsoon rain, college campus, temple wall, auto-rickshaw).
NO lens specs, NO posed headshots. Negative kills the stock-photo look.
**Builder:** `d:\models\vsCodeMcp\utilities\build_krea2_t2i_characters.py`.
**Next improvement:** after picking the best face per character, use it as ref
in `krea2_1click_dataset.json` (node 72) for the 20-image dataset.

## Library_VFX_Lip Sync and Localization_MiniMax H3 - Translate and Lip Sync (2026-11-26, cross-checked; author download)
- **Source:** comfy.org learning "Same Take, Any Language" (Doug Hogan, Partner-Node version) — author downloaded to `E:\minimax_workflow\production_experiments\Library_VFX_Lip Sync and Localization_MiniMax H3 - Translate and Lip Sync.json` (198 nodes, 151 links, version 0.4).
- **Purpose:** dub an existing shot into another language — voice/timing extraction, translation, TTS, then H3 audio-driven mouth-region regeneration, 1080p output.
- **Chain:** `LoadVideo` -> `GetVideoComponents` (frames/audio/fps) -> **PAID audio side (5 nodes):** `ElevenLabsAudioIsolation` -> `ElevenLabsInstantVoiceClone` -> `ElevenLabsSpeechToText` (scribe_v2, word timings) -> `OpenRouterLLMNode` (anthropic/claude-opus-5, dubbing translation) -> `ElevenLabsTextToSpeech` (eleven_v4) -> **LOCAL timing block** (word-timing math, `EmptyAudio`+`AudioConcat` silence-pad) -> 1MP size math -> **MediaPipe mouth mask** (`LoadMediaPipeFaceLandmarker` `mediapipe_face_fp32.safetensors` -> `MediaPipeFaceLandmarker` both-faces -> `MediaPipeFaceMask` x2 face+mouth -> `GrowMaskWithBlur` -> `MaskComposite` multiply) -> R2V instruction prompt (node 141: "speaks in sync with the soundtrack... lips rest gently whenever quiet") -> **H3 core:** `VAEEncode` frames + `SetLatentNoiseMask` mouth + `VAEEncodeAudio` dub + `LTXVConcatAVLatent` -> `MiniMaxH3ReferenceToVideo` (1344x768, res_multistep, simple 20 steps) -> `VAEDecode` -> `ImageScale` 1920x1080 -> masked composite -> `SaveVideo` prefix `video/H3_Translate_LipSync`.
- **Local status:** video side 100% local (H3 int8 + MediaPipe core `comfy_extras\nodes_mediapipe.py` + math/concat nodes — all node classes verified installed). All 5 paid nodes are the AUDIO side.
- **Our integration map (D275-era, author cross-check 2026-11-26):** isolation -> SKIP (H3 shots carry clean generated audio); voice-clone + TTS -> **appvoiceStudio** (author's open-source ElevenLabs clone; swappable TTS backend incl. omni-voice); STT word-timings -> **local Whisper** (TT-WhisperTranscription); translation -> **SKIP — we own the script** (Malayalam lines come from our script).
- **Missing piece:** `mediapipe_face_fp32.safetensors` — loader reads `models\detection\` (dir had only the sam_3d model at check time). One-time drop-in.
- **Next improvement:** build local version `h3_lipsync_malayalam_test.json` — keep nodes 59-198 core as-is, replace the 5 paid audio nodes with `LoadAudio` (appvoiceStudio Malayalam WAV) + optional Whisper word-timing; author queues (D192). Architectural win: TTS backend = ONE WAV input, swappable without touching the video pipeline.

## Pika H3 Flex vs C (FastH3 OmniRef) speed re-test — 3 new files (2026-12-04, D362)
- **`ABCD_test_E_PikaFlex_Ref2VA.json`** (workflows root) — ref mode. Built from the official `video_pika_h3_flex_ref2va` gallery template (MCP-fetched 12-04): UNET `ref2va_pruned_int8_convrot` → `LoraLoaderModelOnly pika_h3_flex\pika_h3_flex_ref2va_v1_bf16 @1.0` (subfolder-qualified slot) → `MiniMaxH3ReferenceToVideo` (1344×768, 362 frames via math chain, `<Picture 1>` = `char1_sheet.png` + `<Video 1>` = `distracted_guide.mp4` + its audio on `ref_video_audio_0`) → `lcm` + **ManualSigmas `1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0`** (the 6-NFE pika contract) + `RandomNoise` seed 363275252574302 fixed → VAEDecode(A) → SaveVideo `E_PikaFlex_Ref2VA`. CLIP `nvfp4_awq` · VAE `video_vae_int8` + `audio_vae_fp32`. 2nd image ref (template's station ref) removed; video-ref pair (VHS_LoadVideo + ImageResizeKJv2 1376×768 pad) cloned from the C template and wired.
- **`ABCD_test_E_PikaFlex_T2V.json`** — t2v, zero refs. Official `video_pika_h3_flex_t2v` template (subgraph "Image to Video (Pika H3 Flex)"): UNET `fl2va_pruned_int8_convrot` + `pika_h3_flex\pika_h3_flex_fl2va_v1_bf16 @1.0` (official t2v = fl2va base + fl2va adapter) · `lcm` + same ManualSigmas · same seed · 362 frames · Jaisal t2v prompt (all 4 prompt-carrying nodes replaced). SaveVideo `E_PikaFlex_T2V`.
- **`special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_t2v.json`** — C zero-ref t2v (built from the 10-30 `_novideo` graph: image-ref node + link removed, `<Picture 1>` clause dropped from the prompt). C's ref run = the existing `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE.json` (euler/simple/8, `MiniMaxH3SigmaShift` 12/3, VSA sparse attention, 362 frames, same seed).
- **Fair A/B spec:** 15 s / 362 f @ 24 fps · 1344×768 (1 MP) · seed 363275252574302 fixed · identical prompt body (D041 no-music) · same refs in ref mode; per-route native sampler/sigmas/attention kept (each route's community construction). All 3 validated 0/0 (converted 22/22/21, no pruning), version 0.4 NUMERIC, inputs `char1_sheet.png` + `distracted_guide.mp4` verified in live `input\`, models mirrored into the live tree (fasth3 UNET 20.69 GB + fl2va_pruned 19.53 GB + video_vae_int8 2.62 GB + pika LoRA 1.82 GB; audio_vae_fp32 / nvfp4_awq / ref2va_pruned already live). Author queues (D192); records wall time + quality per run; fastest at equal quality = workhorse. Protocol: `docs\H3_PIKA_VS_C_SPEED_TEST.md`.

## Pika E-test v2 — OPTIMIZED ROUTE (12-04, D362-v2)
- **Root cause of v1 slowness:** official pika templates carry NO attention-backend node → default dense attention (author measured 180–263 s/it at 1 MP/362 f; C's kitchen+VSA route ≈ 71 s/it). The D205 kitchen graph (`movies\motion\pika_h3_flex_ref2va_kitchen_LOCAL.json`) is the proven optimized local route: `UNETLoader → LoraLoader → H3MemoryOptimization (auto/auto/4096) → H3SparseAttention (video_budget 0.15, denser_early_late_steps true) → BasicGuider` — `H3SparseAttention` = the base-model sparse route (Kitchen INT8 → Sparse Sage → Triton → FlexAttention → dense auto-prefers; text/ref/audio stay dense; win grows with sequence length). `H3VSAAttention` = FastH3-only — never pika. Experimental: `H3SLAAttention`, `SolAttnMiniMax`.
- **`ABCD_test_E_PikaFlex_Ref2VA.json` (v2)** — rebuilt ON the kitchen graph: char1_sheet ref + video-ref pair (`VHS_LoadVideo distracted_guide.mp4` + `ImageResizeKJv2` 1376×768 → `ref_video_0` slot 15 + `ref_video_audio_0` slot 16 on the 17-input conditioning node) + 15 s/362 f + seed 363275252574302 fixed + C's ref prompt + prefix `E_PikaFlex_Ref2VA`. 25 nodes / 29 links, validated 0/0.
- **`ABCD_test_E_PikaFlex_T2V.json` (v2)** — lora slot → bare flat `pika_h3_flex_fl2va_v1_bf16.safetensors` (**flat fl2va LoRA mirrored to live `loras\`, 1.82 GB, size-verified** — the official template's own convention; the v1 subfolder-qualified name had no matching live flat file = the "doesn't even run" lora issue) + H3MemoryOptimization + H3SparseAttention spliced into the subgraph model chain (new internal nodes 151/152, object-form links 263/264: 134→151, 151→152, retargeted 256: 152→BasicGuider 126). Validated 0/0.
- 480p production variant (not part of the fair A/B): `movies\motion\pika_h3_flex_ref2va_kitchen_480p_LOCAL.json` (864×480, D205 notes ~75–90 s for 15 s, then upscale).

## Test matrix v4 — i2v + ref2v (12-04, D362-v4)
- **Matrix re-scoped by author:** ref2v = one image (`char1_sheet.png`) + one video (`distracted_guide.mp4` + audio) · i2v = image-only (no video ref). Zero-ref t2v dropped from the matrix (files kept on disk).
- **`ABCD_test_F_PikaFlex_I2V.json`** (NEW) — built from the E ref2va kitchen graph minus the video-ref pair: nodes 200 (VHS_LoadVideo) + 201 (ImageResizeKJv2) removed, links 303/304/305 removed, the two ADDED 136 inputs (`ref_videos.ref_video_0`/`ref_video_audios.ref_video_audio_0` carrying links 304/305) removed — the template's own autogrow placeholders stay unlinked (standard state). Image-only prompt taken **verbatim from the C `_novideo` graph** (`special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_novideo.json` — verified 15 s/362 f, seed 363275252574302 fixed, char1_sheet on `ref_image_0`, Jaisal image-only prompt). Prefix `F_PikaFlex_I2V`. 23 nodes / 26 links, validated 0/0, version 0.4 float, repo-mirrored.
- **4-run matrix:** C ref2v = `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE.json` · C i2v = `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_novideo.json` · pika ref2v = `ABCD_test_E_PikaFlex_Ref2VA.json` (v2) · pika i2v = `ABCD_test_F_PikaFlex_I2V.json`.

## HEAVYWEIGHT PRODUCTION WORKFLOWS — RUN TRACKER (2026-12-05, author: "capture the workflows in the md files … keep a line for these heavyweight items" — D380)
**STANDING RULE (D380, author order 2026-12-05):** this section is the single run-tracker for the heavyweight movie-pipeline workflows. **EVERY change to any file listed here (agent or author) → update its line the SAME turn (state + what changed + validation result), then `commit_md.ps1`.** "State" = READY / BLOCKED (reason) / RUN-OK (last run date + verdict).

**RUN QUEUE (author runs, D192 — fresh tab each; order = author's stated goal: character sheets → video pipeline try-run → armory "all in one go"):**

| # | Workflow file (path) | Purpose | State 2026-12-05 | Must wire / copy before run | Check after run |
|---|---|---|---|---|---|
| 1 | `E:\minimax_workflow\production_experiments\MiniMax-H3-Character-Sheets.json` (19 nodes) | Character sheets (Jaisal/Zidhan) | **READY** — valid 0/0, all 19 classes live | none | face + kit consistency; sheet usable as the H3 ref |
| 1a | `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\special\H3_jaisal_v3_sheet_2stage.json` (69 nodes, built from `2BZ_H3_character_sheet_2stage - jaisal.json`) | **Jaisal v3 character sheet** (the face/pan/logo MERGE workflow — 2BZ 2-stage H3: face ref 16 + action/panel + kit-ref 21 → 3-panel sheet + stage-2 final) | **READY** — valid 0 errors (39 warnings = template mode-switch branches, by design), 60/69 converted | face ref 16 = `jaisal_face_lock_00001_.png` (v3, staged from `output\refset_v7\`) · kit ref 21 = `neutral_placeholder.png` (outfit from prompt — author spec: beach shirt with floral print + trouser, no team logo) · SaveImage 106 = `charsheet/H3_JAISAL_v3_3VIEW` + subgraph stage-2 prefixes `H3_JAISAL_v3_STAGE2_3PLUS1` / `H3_JAISAL_v3_SHEET_FINAL` | v3 face identity held across all 3 views + stage-2 final; floral shirt + trouser consistent across views |
| 2 | `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\test_h3_race3_S1_fresh.json` → `S2_carry` → `S3_carry` (62 nodes each) | 3-shot 8 s race chain (withers-rig pattern, ctx39/audio39, kitchen, sigma 12/3, seed 1234) | **READY** — 0/0 ×3, 62/62 | between shots: stage each shot's output audio into `output\prepped_audio\race3\` (S1→`02_…wav`, S2→`03_…wav`) | identity/kit held across all 3 shots; seam quality; start→sprint→finish narrative |
| 3 | `…\movies\motion\test_h3_race_15s_olympic.json` (25 nodes, pika-flex + NKD race arc) | 15 s identity-drift test, route pika | **READY** — 0/0, 25/25 | stage `QWEN21_JAISAL_sheet.png` (`utilities\stage_09j_sheet.py`) | identity held 15 s; he finishes FIRST; sprint where NKD curve is high |
| 4 | `…\movies\motion\test_C_race_15s_olympic.json` (25 nodes, route C FastH3 OmniRef) | same 15 s test, route C (A/B vs #3) | **READY** — 0/0, 25/25 | same staging | same checks; then A/B route verdict (speed + quality) |
| 4a | `…\movies\motion\test_h3_race_15s_olympic_v3_floral.json` (25 nodes, pika flex) + `test_C_race_15s_olympic_v3_floral.json` (25 nodes, route C) | **Jaisal v3 FLORAL variant** (author turn-871: v3 face + beach shirt with floral print + trouser, fun test) | **READY** — 0/0 ×2, 25/25 each | refs already staged (`input\jaisal_face_lock_00001_.png` + `jaisal_portrait_00001_.png`, from `output\refset_v7\`); save prefixes `test_h3_race_15s_v3_floral` / `test_C_race_15s_v3_floral`; optional: after the v3 sheet runs, swap ref slot 149/137 to the staged sheet output for wardrobe fidelity | same checks + floral shirt held 15 s (wardrobe drift test) |
| 5 | `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\h3_face_refine_pose_test.json` (21 nodes) | Face-refine pass on the race clip (YOLO face-track → per-frame resynth with face ref → stitch back, audio-locked) | **READY** — 0/0 | run AFTER #3/#4: `python utilities\stage_h3_clip.py [prefix]` → node 8 audio combo = pick `test_h3_race_15s.mp4` | face identity improved vs raw clip; audio stays locked |
| 6 | `E:\minimax_workflow\production_experiments\continuous_static_video_without_quality_loss_compat.json` (106 nodes after rewire) | Author's continuous static video pipeline (Get/Set statically rewired — **run THIS, not the original**) | **BLOCKED (author assets)** — all classes live; 8 errors = author-side | copy to `input\`: `a69d7538-…png` (123), `c8ad2283-…png` (1549), `mm_20261004_190129_00001-audio.mp4` (308) + `FluxModels\2000s_Analog_Core_v2.safetensors` (LoRA 699:695); wire open inputs 393/391/368/339/1456 + subgraph `model` 22:7 | output video quality vs original author-machine runs |
| 7 | `E:\minimax_workflow\production_experiments\foxydits_sucks_at_making_workflows_v7.2_compat.json` (140 nodes after rewire) | Author's foxydits production pipeline (rewired) | **BLOCKED (author assets)** — classes live; 3 errors | copy `CLOTHING.png` (151) + `CHARACTER.png` (123) + `VID.mp4` (250); same LoRA 699:695; wire 22:7 `model` | as #6 |
| 8 | `E:\minimax_workflow\production_experiments\Library_VFX_Lip Sync and Localization_MiniMax H3 - Translate and Lip Sync_compat.json` (83 nodes after rewire) | Dub shot to another language (H3 lip-sync core) | **BLOCKED (model + partner flag)** — 1 error | `mediapipe_face_fp32.safetensors` → `models\detection\` (node 124); **ElevenLabs + OpenRouter nodes SPEND CREDITS** — confirm before queue (or swap the 5 paid audio nodes per the local integration map above) | lips in sync with dubbed audio; 1080p output |
| 9 | `E:\minimax_workflow\production_experiments\FoxFurEssence H3 Seed Hunter v3.json` (168 nodes) | Seed hunting for H3 (easy seed + pruned-scheduler subgraph; 6 in-file subgraphs; media_state JSON → 20-slot splitter → `MiniMaxH3ReferenceToVideo`) | **READY (wire open inputs)** — all classes live via `ComfyUI-ArmoryCompat` shim; 8 errors = author's open inputs | wire VAEDecode 180/176 `vae` + subgraph sampler/sigmas (143:139, 133:129, 125:12); optional `media_state` = `[{"type":"image","path":"…"}]` (default `[]` = no media; video/audio items → None + warning) | best seed for the target shot; identity stability across seeds |
| 10 | `E:\minimax_workflow\production_experiments\261127_MICKMUMPITZ_H3-VFX_1-3.json` (174 converted) + `261127_MICKMUMPITZ_H3-VFX-PREPROCESS_1-3.json` (110 converted) | H3 VFX family (Mickmumpitz) — CoTracker now a shimmed images passthrough (tracking NOT implemented — preprocess tracking results will be identity, flagged) | **BLOCKED (models not on disk)** | copy `minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors` + `depth_anything_3_mono_large.safetensors`; CustomCombo choices (Draft preset / Plate sound / Off / Green / Edges / Tracking-dots) = author's runtime picks | VFX result per node; preprocess = library-template design (output chain deliberately open — wire at runtime) |
| 11 | `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\special\withers_has_big_nattys_LOCAL.json` (65 converted) | withers vlog rig = the proven Phase-A continuity pattern (source of the race3 chain) | **READY** — the 9 validator errors on `LoadImageCrop (obvpm)` 123/152/5427 are PROVEN FALSE POSITIVES (comfy-cli converter maps the suffixed class into the FearnWorks 7-widget list; server dry-run accepts the correct 4-value inputs) — **do NOT "fix" the file; it runs in the UI as-is** | none | per-shot vlog quality; context carry |

**Shim caveat (all `ComfyUI-ArmoryCompat` items):** `Fast Groups Bypasser/Muter` = no-op (bypassed groups WILL run) · `CoTrackerNode` = images passthrough only · runtime Get/Set (originals, un-rewired) = best-effort blackboard — **prefer the `_compat` static-rewired files** (24/24 + 26/27 + 40/40 properties rewired, zero conflicts; originals untouched).

**Change log (D380 — newest first):**
- **2026-12-10 (D432):** `pp_upscale\pp_dp_upscale.json` (repo master + UI dir `user\default\workflows\pp_upscale\`, byte-equal verified; validate 0/0, 5/5 converted) — deterministic PP upscale chain: LoadImage(`pp_dp_final.png`, staged in live input dir) → UpscaleModelLoader(`4x-UltraSharp.pth`; `RealESRGAN_x4plus_anime_6B.pth` also in `models/upscale_models`, dropdown-visible post-restart) → ImageUpscaleWithModel → ImageScale lanczos → SaveImage(`pp_dp_final_up2048`). Author ran post-restart (D192): `00001_` = 2048², `00002_` = 4096² = accepted final. **GOTCHA:** upscale-model scan folders = live `models/upscale_models` + old tree's same folder via `extra_model_paths.yaml` — NOT `models/upscale`.
- **2026-12-05 (turn-871, D381):** **Jaisal v3 character set + v3 LoRAs** (author: `output\refset_v7` = our characters — `jaialV3.png`/`zidaneV3.png` masters + face_lock/portrait/sheet/t2i_base pipeline outputs; the 4 trained Krea2 LoRAs = `krea2jaisal_{v2,v3}` + `krea2zidhan_{v2,v3}` (+ `krea2zidane_v3` dup spelling) in `E:\ComfyUI_windows_portable\ComfyUI\models\loras\` — **v3 = current for the main characters, v2 = saved for future**). Built 3 files (all validated): (1) `special\H3_jaisal_v3_sheet_2stage.json` — the face/pan/logo merge workflow (2BZ 2-stage H3) adapted: face 16 → `jaisal_face_lock_00001_.png` (staged), kit 21 → placeholder (outfit = prompt, author spec floral beach shirt + trouser), v3 output prefixes — 0 errors (39 template-branch warnings), 60/69; (2)+(3) `movies\motion\test_{h3_race,C_race}_15s_olympic_v3_floral.json` — v3 face + portrait refs (both staged from refset_v7) + floral shirt prompt + `..._v3_floral` save prefixes — 0/0 ×2, 25/25 each. NOTE: the Krea2 v3 LoRAs do NOT load into H3 UNETs (different model family) — H3 sheets/videos get v3 identity from the v3 FACE REF; the `krea2*_v3` LoRAs are for Krea2-based character work. **Sheet run queue:** author queues `H3_jaisal_v3_sheet_2stage` fresh tab → outputs `charsheet\H3_JAISAL_v3_*` → (optional) stage best output to `input\` + swap the v3-floral olympic refs to it for wardrobe fidelity.
- **2026-12-05 (D379):** tracker created. All armory files class-level loadable after the `ComfyUI-ArmoryCompat` shim install (10 classes) + `_compat` static rewires (continuous_static 169→106 nodes, foxydits 221→140, LipSync 198→83) + porting fixes (node 401 UNET → `minimax_h3_ref2va_pruned_int8_convrot.safetensors` both `_compat` files; 4 FearnWorks `LoadImageCrop` remapped to the live 7-widget shape). Core update SKIPPED (v0.47.3 source-scanned: adds none of the missing classes; core stays v0.46.4). Regression after shim + restart: race3 ×3 = 0/0 62/62, olympic ×2 = 0/0 25/25, character sheets 0/0 — clean. RAG evening run clean (17:30:02→18:10:30).

## h3_r2v_blender_camref_test (2026-12-11)
- Purpose: Blender camera-reference video + character sheet + environment ref -> MiniMax H3 R2V (5s square; male October spec verbatim).
- Status: BUILT + refs STAGED + T949; validate + author run PENDING (ComfyUI was down at build time).
- Location: workflows\minimax_h3_r2v_blender\h3_r2v_blender_camref_test.json (+ UI copy).
- Base: author's clean rig (E:\minimax_workflow\blender+minimax\video_minimax_h3_r2v-workflow.json); models: minimax_h3_ref2va_pruned_int8_convrot + qwen3vl_32b_minimax_h3_nvfp4_awq (minimax type) + minimax_h3_video_vae_fp16 + minimax_h3_audio_vae_fp32; 20 steps / simple / res_multistep; 1:1 square; 124 frames (5s).
- Next: author run verdict; then H3 acceleration option (on-disk 4-step turbo / PTD Ref2VA / CodecOPSD) per D367.

## image_ideogram_4_6_image_edit_fusion (2026-12-11)
- Purpose: Ideogram 4.6 image EDIT with siraxe FUSION_ideogram_4.6 LoRA (object-blend / lighting edits; author: "demo looks cool ... really high quality").
- Status: BUILT + T949; validate + author run PENDING.
- Location: workflows\ideogram46_pp\image_ideogram_4_6_image_edit_fusion.json (+ UI copy).
- Base: image_ideogram_4_6_image_edit.json (author's working rig); +node100 LoraLoader FUSION model-side (magic-prompt CLIP chain untouched); SaveImage prefix ideogram_4_6_fusion_edit.
- Next: author picks input + edit instruction in UI; run.

## EXO2EGO � third-person clip ? first-person POV (2026-12-12)
- **Purpose:** POV shots from third-person footage � movie climax (football shots) per author ($nextD).
- **Status:** SETUP IN PROGRESS (repo cloned + open weights queued + WSL venv) � TEST AT CLIMAX (author's trigger).
- **Location:** `D:\models\exo2ego\casual_exo2ego` (repo `ShihMengLi/casual_exo2ego`, MIT; paper arXiv 2612.16424).
- **Models:** MiniMax H3 ref2va bf16-pruned + ego_adapter (895 MB, `MLShih/casual_exo2ego`) + DMD 8-step turbo (drbaph) + body stack (SAM 3, SAM 3D Body DINOv3, SMPL-X, MoGe-2 ViT-L, Pi3X) � all per `assets.json` (bytes + sha256).
- **Run (WSL Ubuntu-22.04):** `./run.sh run --video clip.mp4 --person-id 1 --frames 56` ? `outputs/<clip>/generated.mp4` � or `bash demo/launch.sh --port 7860` � `--cpu-offload` for tighter VRAM.
- **Pending:** author's HF Meta access (sam3 + sam-3d-body) + SMPL-X registration ? gated ~6.4 GB via their `download_huggingface.py` / `download_smplx.py`.

## 12-12 07:5x � bbox region-edit fix
- `image_ideogram_4_6_image_edit_bbox.json` (repo + UI): boxes enlarged + fill-specified descriptions (D439). Validate: valid=true, 0 errors, 2 expected OFF-path warnings (MagicPrompt/LoRA on the switch-FALSE path), 24/24 converted.
- Test queue handed to author: bbox(fixed) ? FUSION ? Olympic v3_floral ? long_chain keystone pair ? blender camref. Audio + environment after.

## 2026-12-12 — Fusion 2-image edit workflows (W1 Ideogram 4.6 / W2 H3 image)

### W1: image_ideogram_4_6_image_edit_fusion (ideogram46_pp/)
- Purpose: 2-image FUSION on Ideogram 4.6 (add 2nd image on top of 1st, blend perfectly).
- LoRA: IG46_FUSION_v0.1.safetensors (81.3 MB, siraxe/FUSION_ideogram_4.6, owner: use 0.7-1.4)
  @ node 100 LoraLoader [model 1.0, clip 1.0] -> BasicGuider.
- 2-image wiring: LoadImage x2 -> BOTH Ideogram46MagicPrompt.images (slot1=edited) AND
  ReferenceMultiLatent.images; Snapback reference = image 1 only (template node 88 rule).
- Prompt: plain-English edit request (MagicPrompt LLM writes the caption, sees both images)
  OR switch OFF = direct text. Switch node 8 = true.
- 12-step turbo [12,1024,1024,1.25,2.25,0.25], euler, Snapback [15,8,60,true].
- validate 0/0 (25 nodes). 2026-12-12.

### W2: h3i_fusion_2image_test (minimax_h3_fusion/)
- Purpose: same fusion on MiniMax H3 IMAGE (owner's "better" route, "no pixel/color shift").
- LoRAs: h3i_fusion_v0.1 @1.0-1.4 (default) | v0.2/v0.3 @0.4-0.8 (stronger) |
  h3i_fusion_lineart_v0.1 | h3i_test_selfie_1112_ep7_0.3383 — all downloaded 12-12, sha-verified.
- LoRA @ node 2 LoraLoaderModelOnly [h3i_fusion_v0.1, 1.0] (dropdown swaps versions).
- Prompt weight: KJ MiniMaxH3PromptWeight (mode=edit, 2 images autogrow, (word:1.5) syntax,
  [a|b] option blend, strength multiplier 1.0, start 0.0/end 1.0).
- UNET minimax_h3_image_pruned_int8_convrot · CLIP qwen3vl_32b_minimax_h3_nvfp4_awq (minimax)
  · VAE minimax_h3_image_vae_fp16 · SamplerLCM [1.1,0.9,0] · BasicScheduler [simple,6,1].
- validate 0/0 (14 nodes). 2026-12-12.
- KJ nested-socket gotcha: option inputs serialize as "mode.<name>" in UI files.

## 2026-12-11 — bbox edit fix (D439): enlarged boxes + fill-specified descs, run 00053 pixel-identical
## proof -> zero-changes diagnosis; commit 7ba6146.

## 2026-12-15 â€” D459 SOLRICKS 1MP upscale lane + drift90 single-click 90s (BUILT + VALIDATED 0/0 + T949)

### W-h3-upscale-1mp-v01: video__h3__upscale_1mp__v01.json (movies/motion/)
- Purpose: SOLRICKS MiniMax-H3-Upscaler lane (D458a GO) â€” sharpen/refine a finished H3 clip at 1MP, audio through.
- Chain: LoadVideo -> GetVideoComponents -> VAEEncode[pixels] (video VAE int8 convrot) + VAEEncodeAudio (audio VAE fp32) -> VRGDG_MiniMaxH3LatentUpscaleModelLoader [minimax_h3_latent_upscaler_3d_conv_v1_fp16, cuda, bf16] + VRGDG_MiniMaxH3LearnedLatentUpscale [scale 1.0 = native 1344x768] -> LTXVConcatAVLatent -> UNETLoader FL2VA pruned int8 convrot + ChunkFF[4,2048] + LowVRAM[4] + SageAtt + LoraLoaderModelOnly [h3_upscale_refiner_int8 @1.0] + MiniMaxH3ImageConditioning [1344x768, sharpen prompt, NO-music D041 line] -> er_sde + beta + 4 steps + denoise 0.25 -> SamplerCustomAdvanced -> VAEDecode + VAEDecodeAudio -> VHS_VideoCombine [h3_upscale_1mp_olympic, 24fps, crf 16, audio slot 6].
- Models: refiner int8 1.755 GB (loras) + fp16 upscaler 658.6 MB (latent_upscale_models) â€” BOTH SHA256-verified vs HF (D459b).
- Dials: denoise 0.25->0.4->0.63 (SOLRICKS tested) Â· scale 1.0->1.5 Â· bf16<->fp16.
- validate 0/0 (25 nodes). 2026-12-15 18:4x.

### W-drift90-v02: video__keystone__drift90__v02_singleclick.json (movies/motion/)
- Purpose: AUTHOR'S 18:13 REQUIREMENT â€” one click = 90s film (6x15s beats, zero drift between beats).
- Architecture: shared chain (ref2va UNET + turbo 8step LoRA + patch chain + SigmaShift[12,3] -> 6 schedulers + 6 LateLocks) + 6 blocks (R2V 480x864x362f + per-clip prompt from keystone paste file + Clown continuity block [Context 39/17 + ShotCounter N + Keyframe keystone/capstone + LateLock step4] + er_sde/beta/8/1 + per-clip seeds + GeiruSaveLatent evidence chain) + in-memory continuity (N's sampler -> N+1's Context previous_shot) + T8 native timeline concat (6 segments, grid-aligned) -> one VAEDecode + VAEDecodeAudio -> VHS [h3_drift90_90s, 2172f = 90.5s @24fps].
- validate 0/0 (71 nodes, 137 links). 2026-12-15 18:4x. Replaces the 6-run paste flow (v01 stays as fallback).

### W-upsface-v02: video__h3__upscale_1mp__face__v02.json (movies/motion/)
- Purpose: TASK 1 (D460) — SOLRICKS 1MP refine + one-click face repair (author: "face is not recognizable at all").
- Architecture: validated v01 lane UNCHANGED (LoadVideo h3_upscale_source_olympic_15s → GetVideoComponents → VAEEncode(pixels)+VAEEncodeAudio → VRGDG upscale scale1.0 → LTXVConcatAVLatent → [ref2va pruned int8 convrot + ChunkFF[4,2048]+LowVRAM[4]+SageAtt + h3_upscale_refiner_int8@1.0 + SigmaShift[12,3]] → MiniMaxH3ImageConditioning(sharpen prompt + D041, 1344x768) → er_sde/beta/4/denoise0.25 → SamplerCustomAdvanced) + Star7 tail: Sampler → FaceRefineLatentStar7 [真人保真, 主人物, count4, steps4, seed7331 fixed, preserve] ← refine_context ← MaterialPromptStar7 [same sharpen prompt, 1344x768x362, T2VA, Lock Source, Max refq] (model/clip/vae from the shared chain) → ChunkedDecodeStar7 → VHS [h3_upscale_1mp_olympic, 24fps, crf16].
- Dials for author (labeled recs, D367): preset 真人保真 (real-person fidelity) vs 自动平衡 (default) · face_count 1 (main only) ↔ 4 (all runners) · refine_steps 4 (default) ↔ 6-8 (more work) · face_lora 继承一采 (none) — 85 installed options incl Krea2-realism-V2, IG46_FUSION_v0.1, H3电影感V2.0 (his call) · face_attention 继承一采 (inherit upstream) default.
- validate 0/0 (26 nodes, 34 links, 26/26 converted). T949 ✓. 2026-12-15 23:3x.

### W-drift90-v03: video__keystone__drift90__v03_seamless.json (movies/motion/)
- Purpose: TASK 2 (D460) — 90s single-click, seamless (no hard cuts) + furniture lock + face repair.
- Architecture: validated v02 lane UNCHANGED (shared ref2va chain + 6x R2V beats 480x864x362 + Clown continuity + T8 timeline concat) + 3 changes: (1) scene_lock furniture line appended to ALL 6 beat prompts (exactly the furniture in <Picture 2>, no extras/duplicates) + paste file 6/6 synced; (2) T8 JoinMatch EXPT between concat and decode (enabled, keep_pin_T8_exp, context_length 22, no extra NFE, audio/metadata preserved — the "hard cut" fixer); (3) Star7 face tail (MaterialPromptStar7 Ref2VA context [refs = <Picture 1> subject + <Picture 2> background, 480x864x2172, Lock Source, Max refq] → FaceRefineLatentStar7 [same dials as v02] → ChunkedDecodeStar7 → VHS [h3_drift90_90s]).
- validate 0/0 (73 nodes, 145 links, 73/73 converted). T949 ✓. 2026-12-15 23:3x.

## video__keystone__drift90__v04_seam (12-16) — BUILT + VALIDATED 0/0 (72/72 converted) + T949 OK — author run pending
- Purpose: drift90 90s SEAM + FURNITURE verification WITHOUT face pass (memory-safe: proven 90s plain decode).
- Structure: v02_singleclick + `MiniMaxH3MCJoinMatchEXPT8` node 310 inserted between concat 114 and VAEDecode 115/VAEDecodeAudio 116 (widgets: true, 1.0, 22, keep_pin_T8_exp, auto, 1.5, true, 1.5, true, 1.5).
- Output: `h3_drift90_90s*.mp4`. Est. ~11 min (12-15 baseline 629 s + JoinMatch, no extra NFE).
- Verdict target: hard cut gone (seam) + furniture count holds (scene_lock in author's paste).

## video__keystone__drift90__v04_face (12-16) — BUILT + VALIDATED 0/0 (91/91 converted) + T949 OK — author run pending
- Purpose: drift90 90s WITH face lane, memory-safe (per-beat Star7 @15s proven scale) - D461 fix for the v03 hard-kill.
- Structure: v02_singleclick - {concat 114, VAEDecode 115/116, VHS 117} + per beat (6x): `MiniMaxH3MaterialPromptStar7` (T2VA, 480x864, 362f, Lock Source, 0.35, Max, furniture-lock prompt) -> `MiniMaxH3FaceRefineLatentStar7` (beat latent in; 真人保真/主人物/canvas auto/seed 7331 - v02 Olympic proven dials) -> `MiniMaxH3ChunkedDecodeStar7` -> VHS save `h3_drift90_v04/beat0N` (24 fps, h264 crf16, audio per beat).
- Final: 6 beat mp4s -> **ffmpeg concat one-liner** (provided in reply; no audio-concat node installed). Est. ~20-25 min (6x ~2-3 min face passes + beats).
- Pre-run: stop RVN LM :8108 (free 12-16 GB).
- Seam note: per-beat RGB concat = v01-level cuts (JoinMatch is latent-level, needs the v04a path) - author verdict call.

## video__h3__upscale_2mp__face__v03 (12-16) — BUILT + VALIDATED 0/0 (26/26 converted) + T949 OK — author run pending
- Purpose: Olympic 15s at H3 RESOLUTION CEILING (2MP class) - answer to "is 768p the highest quality?" (it is not: 2MP stage-2 = Claire-proven ceiling).
- Structure: v02 face lane (26 nodes) with node 113 VRGDG scale 1.0 -> **1.5** (= 2016x1152, 2.3 MP, clean 16-multiple grid, no aspect distortion) + node 117 conditioning W/H -> 2016/1152 + node 126 MatStar7 ctx -> 2016/1152/362 + VHS prefix `h3_upscale_2mp_olympic`.
- Alternative (1 widget): scale 1.4 -> 1888x1072 (2.0 MP, closer to Claire's 1952x1088).
- 2K/4K tier if 2MP insufficient: LTX-2.5 2x (Claire's 16GB workflow; our LTX25UltimateUpscale node; F:\ltx2.5 kit) - overnight tier (1yguu47: 45 min/3 s on 5060 Ti).
- Optional polish: DLSS5 1x DLAA i80 (pack + runtime install pending author call).

## first_movie_test_photo_krea2_jaisal_zidhan_v3_T1_rawbase (12-18) — BUILT + VALIDATED 0/0 (20/20 converted) + T949 OK — QUEUED (author run)
- Purpose: v3 photo artifact root-cause test 1/2 (12-18 "pastel/damaged" outputs; clean control ff8144a1_000.png = same lane without char LoRA, so delta = v3 char LoRA; training data clean 41-80 author-verified; triggers MATCH jaiv3/zidv3 per executed config.yaml).
- Structure: v3-v01 lane with UNET = krea2_raw_bf16 (the v3 LoRAs training base) + turbo LoRA 950/951 REMOVED (links 3/4/15/16 replaced by 991/992 UNET to realism direct) + KSampler 28 steps/cfg 3.5/euler-normal. char v3 @1.0 (972/973), realism @0.8, NegPiP, seeds 820/821 fixed, 1440x2560, prompts jaiv3/zidv3. 21 nodes/26 links, last_link_id 992.
- Verdict target: CLEAN = raw to turbo transfer is ROOT CAUSE = retrain v3 on krea2_turbo_bf16 (25 GB on disk, main tree) or adopt raw lane. STILL BAD = run T2 (content/strength cause).
- Registry A36. Doc box node 974 (D480 full).

## first_movie_test_photo_krea2_jaisal_zidhan_v3_T2_char060 (12-18) — BUILT + VALIDATED 0/0 (22/22 converted) + T949 OK — QUEUED (author run)
- Purpose: v3 photo artifact root-cause test 2/2 — v3-v01 byte-identical EXCEPT char LoRA strength 1.0 to 0.6 (nodes 972/973) + T2 save prefixes.
- Verdict target: improved = strength amplification confirmed = 0.6-0.7 working band (zero retrain). SAME = strength ruled out = T1 is the answer.
- Registry A37. Doc box node 974 (D480 full).

## first_movie_test_photo_krea2_jaisal_zidhan_v3_T3_rawrecipe (12-18) — BUILT + VALIDATED 0/0 (24/24 converted) + T949 OK — QUEUED (author run)
- Purpose: v3 photo artifact root-cause test 3/3 — after author verdict T1 = good structure but GLOBAL FINE NOISE + T2 = bad (blocky smearing) = "configuration only... def not a lora issue... trained this lora with the setup given by one user or a reddit post, lets get the proper details".
- TRACE (D291 evidence): the session's own RAW recipe = `workflows\movies\image\krea2_raw_recipe.json` — OP-faithful from r/StableDiffusion "I've trained 100+ Krea 2 character LoRAs" (4 threads parsed 11-01, session_tmp\reddit_krea2\). Proven branch (A/B/C agree): raw bf16 + char @1.0 + [turbo @0.45] + **ModelSamplingAuraFlow [5.0, 'flow']** + **16 steps / cfg 2.5 / euler / bong_tangent** (branch C = beta57) + **wan_2.1_vae** + **832x1216** + anti-plastic negative (node 301: plastic, waxy skin, airbrushed... clean-shaven, perfectly groomed beard). T1 was MISSING: AuraFlow, cfg 2.5 (had 3.5), 16 steps (had 28), bong_tangent (had normal), wan VAE (had qwen_image_vae), turbo @0.45 (had none).
- Live-verified BEFORE build (127.0.0.1:8188): ModelSamplingAuraFlow = CORE pack node (shift FLOAT default 1.73, sampling flow/img_to_img_velocity) · bong_tangent + beta57 both IN live KSampler scheduler enum (Krea2T-Enhancer pack) · wan_2.1_vae.pth IN live /models/vae list (19 files).
- Structure: v3-v01 lane + proven recipe: 55 raw bf16 -> 950/951 turbo @0.45 -> 960/961 realism @0.8 -> 972/973 char v3 @1.0 -> 970/971 NegPiP -> **995/996 ModelSamplingAuraFlow [5.0, flow]** -> 530/531 KSampler [820/821 fixed, 16, 2.5, euler, bong_tangent, 1] -> 540/541 VAEDecode (57 wan_2.1_vae) -> 290/291 SaveImage 20261218_T3_rawrecipe_photo_{jaisal,zidhan}. 832x1216. 25 nodes/30 links, last_node_id 996, last_link_id 994.
- BUILD BUG FOUND + FIXED (D291): first build left KSampler 530/531 inputs[0].link = 6/18 (old links) after inserting AuraFlow -> converter bypassed AuraFlow -> "node 995/996 feeds no output — pruned" warning x2 (still valid:true = SILENT FAILURE). Fix: retarget 530/531 inputs[0].link -> 993/994 (new AuraFlow->KSampler links). Re-validate = 0/0 + 0 warn + 24/24. RULE: whenever a new model node is inserted mid-chain, retarget the DOWNSTREAM node's inputs[].link to the new link id — validate warnings about pruning are the detection mechanism, never ignore them.
- Verdict target: CLEAN = settings were the root cause (AuraFlow flow schedule + cfg 2.5 + 16 steps + bong_tangent + wan VAE). Still noisy = next tier from ref file: ConditioningKrea2Rebalance [2.5, "1.0,...,2.5,5.0,1.1,4.0,1.0"] on positive / anti-plastic negative (301) / beta57.
- Registry A38.

## first_movie_test_photo_krea2_jaisal_zidhan_v3_T5_rawrecipe1440 (12-18) — BUILT + VALIDATED 0/0 (24/24 converted) + T949 OK — QUEUED (after A38 clean)
- T3 recipe at PRODUCTION size 1440x2560 (author photo size; v3-v01 clean control ran at this size, so expected to hold). Only latent size (82), save prefixes, doc box, file id differ from T3.
- Registry A39.

## v3 photo SETTINGS SWEEP T6-T10 (12-18 ~14:4x) — BUILT + VALIDATED 0/0 x5 + T949 OK — QUEUED (author run)
- Trigger: author T3 verdict = "still the same but some improvement... we can do something better if we really checked on it and now that we have the workflow from the post also, we can try achieve the best quality by doing adjustment on the settings" -> systematic single-variable sweep (each lane = T3 + exactly ONE change, so each run isolates one lever).
- LADDER (registry A40-A44, run order = my labeled recommendation):
  - T6 (A40) anti-plastic NEGATIVE (reference node 301 texture lines: plastic, waxy skin, airbrushed, smooth skin, AI look, rendered, CGI, 3d render, cartoon, illustration, duplicate character, multiple people, watermark, logo, deformed face, bad eyes, extra fingers; character-shape lines left to positives — Zidhan spec = muscular). T3 had EMPTY negative (ZeroOut 90 removed, 85 -> KSampler neg direct). 24 nodes/29 links, 23/23 converted.
  - T7 (A41) char v3 @1.0 -> 0.7 (raw lane never below 1.0 before; T2 tested 0.6 on dead turbo lane).
  - T8 (A42) ConditioningKrea2Rebalance [2.5, "1.0,1.0,1.0,1.0,1.0,1.0,1.0,2.5,5.0,1.1,4.0,1.0"] on positive (reference branch A; 840->997->530 slot1, 841->998->531 slot1; KSampler inputs[1].link retargeted 9/21 -> 995/996). 27 nodes/32 links, 26/26 converted.
  - T9 (A43) steps 16 -> 30 (training config's own sample block: sample_steps 30).
  - T10 (A44) scheduler bong_tangent -> beta57 (reference branch C; live-verified in enum).
- BUILD BUGS (fixed, D291): (1) T7/T9/T10 lane() calls missing closing paren (SyntaxError — fixed); (2) T8 retargeted links 9/21 to Rebalance but kept to_slot=1 (KSampler slot) while Rebalance has 1 input slot -> to_slot out of range; fix = to_slot 0 on retarget. RULE extended: a retargeted link must update BOTH target node AND target slot to the new node's input layout.
- VERDICT LOG: T6 = ____ T7 = ____ T8 = ____ T9 = ____ T10 = ____ (author fills on run; D493 window open till 18:00)
- If a lane is CLEAN: that lever = the missing setting -> production photo lane = T3 + that lever (at 1440x2560 = T5 shape) -> photo pick -> M1.
- If ALL 5 fail: char-LoRA interaction on raw base is the standing suspect (every noisy run has the v3 char LoRA; the only clean run has none) -> next = strength grid @0.4-0.8 on T6 base, or retrain on the exact recipe, author's call (D367).

## v3 photo SWEEP VERDICT (12-18 15:0x) — T6 = WINNER LANE + PUSH LANES T11-T13 built
- AUTHOR (14:5x): ran the ladder in the specified order; "the first option did came out good" = **T6 (anti-plastic negative)** — clean pair = output 00002 (14:40). Options 2-5 (T9/T7/T8/T10, mapped by timestamps 00003-00006) = grainy; 00007 (14:48) = author's double-run ("i think somewhere i ran twice") — grainy.
- **BUILD GAP (mine, fixed same turn):** T6-T10 all inherited T3's SaveImage prefix (290/291 = "20261218_T3_rawrecipe_photo_*") — that is why every sweep output is named T3 in the output folder and the number→lane map is INFERRED from timestamps + run order, not file names. Fixed: unique prefixes per lane, 8/8 re-validated 0/0 + 0 warn, T949 sha256 OK. RULE: every lane builder must set its own SaveImage prefix (add to checklist).
- **WINNER RECIPE (LOCKED-pending production size):** krea2_raw_bf16 → turbo @0.45 → Krea2-realism-V2 @0.8 → char v3 @1.0 (jaiv3,/zidv3,) → NegPiP → ModelSamplingAuraFlow [5.0, flow] → KSampler [16, 2.5, euler, bong_tangent, 1] → wan_2.1_vae → SAVE, with **anti-plastic negative on 85 direct to KSampler** (plastic, waxy skin, airbrushed, smooth skin, AI look, rendered, CGI, 3d render, cartoon, illustration, duplicate character, multiple people, watermark, logo, deformed face, bad eyes, extra fingers).
- **PUSH LANES (1440×2560, post winner):** A45 T11 = winner @1440 (production size — v3-v01 clean control proved size) · A46 T12 = T11 + white-balance negative (yellow-cast question) · A47 T13 = T11 + krea2RealVae_v10 (Krea2-specific realism VAE, live-verified). All 0/0 + 0 warn + T949 ✓.
- **NON-DETERMINISM (standing finding):** same file + fixed seed 820/821 → 1 clean / 6 grainy across 7 T3 runs (14:11-14:48). Grain = run-state dependent. Evidence for VRAM contention: GPU at 31,637/32,607 MiB with 4 live GPU processes (ComfyUI 25 GB model + Qwen Brain llama-server + 2× Brave). Standing advice: free VRAM before photo runs (Qwen Brain stop/CPU-only during window) + re-queue until clean. Author's call on the Brain (D367/D500).
- NEXT: author runs T11 → (if yellow persists) T12 → (if still wants more) T13 → photo pick → M1 video.

## 2026-12-18 15:1x — LENOVO LORA FOUND + STAGED (M0L UNBLOCKED) + T14 BUILT
- AUTHOR (15:0x): "why u said lenovo lora is not available, search in both the lora section, not only in the comfyui latest (working directory) check the existing (legacy) one too ... i remember ive downloaded it somewhere, and realism lora is what we need actually."
- **FOUND (evidence):** `F:\models_bkp\loras\lenovo.safetensors` — 45 MB, 2026-04-24 (the LORA_LOOKUP "F-BKP 47 MB" line = this file). NOT in either live/legacy loras folder (that's why D513 blocked M0L — the search hit the model trees, not the F: backup).
- **STAGED:** copied to `E:\comfyUi_latest\...\models\loras\lenovo_krea2.safetensors` (name = what the M0L lane + author's Krea2_jaisal_v2_test lane expect) — sha256 identical A988CEEB9558E4B5… both sides; live-verified on the server (search_models "lenovo" = 1 hit).
- **M0L LANE (`first_movie_test_photo_krea2_jaisal_zidhan_lenovo_v01`): UNBLOCKED — re-validated 0/0 (24/24 converted, 0 warn).** Registry row updated BLOCKED → QUEUED.
- **T14 (A48) = WINNER lane (T6) + lenovo_krea2 @1.0** — inserted after Krea2-realism-V2 @0.8, before char v3 @1.0 (nodes 997/998, links 995/996, char model inputs retargeted — the proven retarget rule). @1.0 = author's ON convention from his PowerLora stack. 26 nodes/31 links, strict consistency PASS, validated 0/0 (25/25, 0 warn), T949 sha256 ✓, doc box D480, registry A48, LORA_LOOKUP card D479.
- RUN SET (all in Workflows tab → movietest): T11 winner@1440 (A45) · T12 white-balance (A46) · T13 krea2RealVae_v10 (A47) · **T14 lenovo (A48 — the realism LoRA he asked for)** · M0L lenovo-on-M0K (unblocked).
- NEXT: author runs the push set → photo pick → M1 video lane (ready) → M2 ReCa / M3 SeedVR2.

## 2026-12-18 15:5x — T14 LENOVO DIAGNOSIS (GHOST LoRA) + T15/T16 SKIN FIX LANES
- AUTHOR RAN the push set (T14 → T11 → T12 → T13). T14 log = 56× ERROR `lora diffusion_model.blocks.N.attn.wq/wo.weight shape '[6144, 6144]' is invalid for input of size 9437184` (blocks 0-27, both characters) — run completed (50.63s, outputs saved).
- ROOT CAUSE (evidence, D291): parsed lenovo_krea2.safetensors header — **lenovo is a FLUX-architecture LoRA**: keys `transformer.transformer_blocks.N.attn.to_q/to_k/to_v/to_out.N.lora.{down,up}` (480 tensors = 240 targets × A/B), shapes `down [16, 3072]` / `up [3072, 16]` = rank 16, hidden **3072**, **60 blocks**. krea2_raw_bf16 = `diffusion_model.blocks.N.attn.wq` (28 blocks, wq = 6144×**1536** per the server's own error arithmetic 9437184/6144). Server remap: to_q→wq, to_out→wo = the 56 failed pairs (3072 ≠ 1536); to_k/to_v = no compatible base = dropped. **Net: lenovo contributed NOTHING to T14** — T14's clean output = the plain winner recipe (the "270 patches attached" line = turbo + realism-V2 + 2× char only).
- CONCLUSION: lenovo_krea2 = FLUX-family (hidden 3072) — usable on a Flux/Flux-2 base (e.g. flux2_klein_9b lanes), NOT on Krea2. M0L + T14 demoted: lenovo is a ghost there. Lenovo card in LORA_LOOKUP.md needs the base fix (Flux-family, not "Krea2 per author") — author call if he wants it on a Flux lane.
- AUTHOR VERDICT (15:4x): lane 1 (T14 @832×1216): NO skin issue, Zidhan proportions CORRECT, Jaisal face "not long" (too round/short). Lanes 2,3,4 (T11/T12/T13 @1440×2560 9:16): Jaisal GOOD, Zidhan **GIANT FOREHEAD** ("double forehead"), **SKIN TEXTURE ISSUE** on all three (T11 = plain wan VAE → not VAE-specific). "LETS FIX THAT ONE ALONE [skin] AND MOVE ONTO THE VIDEO / UPSCALER PART. BUT THIS IS FINAL STAGE OF REFINEMENT."
- HYPOTHESIS (evidence-backed): 2,3,4 share 1440×2560 (9:16, narrower + more pixels); skin mottle = the in-prompt grain-permission line ("soft even natural light, **natural film grain**, photorealistic skin...") has more pixels to render at 1440; giant forehead = narrower-aspect framing pushes the head larger. Lane 1 (0.684 aspect) = both clean.
- BUILT T15 (A49) = WINNER + skin fix @832×1216 (the clean geometry) · T16 (A50) = WINNER + skin fix @1216×1792 (2:3 = same 0.684 framing, production-class 2.18MP). Fix = ONE change: 840/841 "natural film grain" → "clean even skin" (D462 texture + matte lines intact). Both 0/0 (23/23, 0 warn), T949 sha256 ✓.
- NEXT: author runs T15/T16 → skin verdict → **photo pick** (per-character best face — Jaisal from 2-4, Zidhan from lane-1-class framing) → M1 video lane (wire the picked photo) → M2 ReCa / M3 SeedVR2.

## 2026-12-18 16:1x — LENOVO MYSTERY SOLVED (HASH EVIDENCE) + REAL KREA2 LENOVO LIVE + T17 BUILT
- AUTHOR (15:5x): "OOPS WE DONT HAVE LENOVO LORA FOR FLUX? STRANGE, CHECK IN INTERNET WHETHER WE HAVE LENOVO OR IPHONE LORA IN KREA2"
- INTERNET FIND (mcp__websearch): **"Lenovo UltraReal" by Danrisi — Civitai model 1662740** (244,961 downloads, 6,197 likes, created 2026-04-23 — ONE DAY before our local file's 2026-04-24 = the author downloaded from exactly this page). Multi-base family, each v1.0: **Krea2** (ver 3075606, pub 2026-06-27, 48,944 dl) · Qwen (ver 3075602, file `lenovo.safetensors` 46,142 KB, sha256 A988CEEB9558…, trigger l3n0v0) · Qwen2.1 · Flux · Flux2 · Flux.Klein 9b · Ideogram4/4.6 · Anima0.5/1.0 · Wan · Z-Image Turbo/Base · Chroma · Moss.
- AUTHOR'S OWN KREA2 RECIPE (from the model page --Krea2 section): "For best quality i use raw with cfg4, for fast result i use raw, but with cfg1 and turbo lora (it really gives better quality than kreo2 turbo model). U can use with other loras freely … **recommended weight 0.8 for raw and 1.2-2 for turbo**".
- MYSTERY SOLVED WITH HASHES (D291 gold standard): local `F:\models_bkp\loras\lenovo.safetensors` (45 MB, A988CEEB…) = the family's **QWEN variant** (hash = Civitai's Qwen-version published hash) — that's why it ghosted on Krea2 (Qwen-Image architecture: transformer_blocks ×60, hidden 3072). The KREA2 variant (file `lenovo_krea2.safetensors`, 111,645 KB, sha256 6967840059E5…) was never on disk.
- DOWNLOADED + VERIFIED: `lenovo_krea2.safetensors` from `https://civitai.com/api/download/models/3075606?fileId=2954661` → 114,324,736 B (exact sizeKB match) → **sha256 = 6967840059E5… = Civitai's published hash ✓** → header parse = **Krea2-NATIVE**: `diffusion_model.blocks.N.{attn.wq,wk,wv,wo,attn.gate,mlp.gate,up,down}` × **28 blocks** (wq/wo square **6144**, k/v **1536**, ffn **16384**) + `txtfusion.layerwise_blocks` ×2 + `txtfusion.refiner_blocks` ×2 (hidden 2560, ffn 6912) — 512 tensors = 256 LoRA pairs (rank 16), ALL matching krea2_raw_bf16. Krea2 raw architecture confirmed: **28 blocks, hidden 6144, ffn 16384, q/wo square** (the 12-18 15:5x "hidden 1536" reading was the inverted error parse — 9437184 was the QWEN lenovo's 3072×3072 to_q product, not the base; base wq = 6144×6144).
- LIVE STATE: `lenovo_krea2.safetensors` (109 MB, REAL) + `lenovo_qwen.safetensors` (45 MB, honest name) in live loras — both server-listed. T14 (A48) + M0L lanes now load the REAL LoRA (re-validated 0/0). **T17 (A51) = WINNER + real Lenovo @0.8 + cfg 4.0** (author's own recipe) — 26 nodes/31 links, 0/0 (25/25, 0 warn), T949 sha256 ✓, registry A51, LORA_LOOKUP 2-card D479 update, commit pending.
- IPHONE-STYLE KREA2 OPTIONS (author asked; data for his call): RawGirl v3.0 [Krea2] (Civitai 2762732, "raw straight-off-an-iPhone look — deep focus, everything sharp, no fake bokeh") · Raw Smartphone Aesthetic (iPhone Snapshot style) V1 (Civitai 3033566) · Famegrid (Moss/Krea 2/Z-Image) (Civitai 2088956) · desi-realism v1.0 [Krea 2] (Civitai 2830986, "Candid Smartphone Look: iPhone/Android lighting, realistic background blur, subtle digital noise") · Selfora Krea 2 realistic amateur checkpoint (Civitai 2775773).
- NEXT: author runs T17 (the REAL Lenovo lane) + T15/T16 (skin fix) → verdict → photo pick → M1 video → M2/M3 upscalers.

## 2026-12-18 16:5x — T15 VERDICT (AUTHOR + IMAGE INSPECTION) + T18 FINAL HI-RES BUILT
- AUTHOR (16:4x, after running T15 twice — 00001 + 00002 at 16:23/16:25): "still something off ... THE LEFT SIDE OF THE FACE HAS SOME ISSUE ... STILL DOESN'T LOOK NATURAL OVERALL ... CAN WE INCREASE THE MEGA PIXEL OF THE IMAGE TO SEE THE BEARD AND ALL ... FEELS LIKE WE DRAW SOMETHING ON THAT AREA INSTEAD OF ACTUAL BEARD OR HAIR FOLLICLES".
- IMAGE INSPECTION 16:4x (read_image on both 00002 outputs, evidence per D291):
  - JAISAL 00002: strong likeness (wavy eyebrow-length hair, tan, clean-shaven + faint chin stubble, slim oval face, floral shirt, green bokeh BG). Skin = faint speckles on cheeks (mild). Stubble = slightly patchy/drawn but acceptable. Overall: the better of the pair.
  - ZIDHAN 00002: round face, short neat hair, full trimmed beard, floral shirt — BUT the beard is a FLAT PAINTED dark mass with painted speckle texture, NO hair-folicle resolution; his right cheek (image-left) carries a smudged painted beard-shadow = the author's "left side of the face" issue CONFIRMED visually. Forehead proportions OK in the 2:3 framing (no giant forehead).
- DIAGNOSIS: at 832x1216 (~1.0 MP) the face is ~250-350 px wide — the beard region is ~100 px of texture — BELOW the resolution where Krea2 renders individual strands; it paints a beard-like region instead (texture-prior limit at low res, not a LoRA failure per se).
- T18 (A52) BUILT: T17 stack (winner + REAL lenovo_krea2 @0.8 + cfg 4.0) + SKIN FIX (grain line removed) @ **1600x2336 = 3.74 MP** (2:3 = 0.684 clean framing; 3.69 MP @1440x2560 already ran perfectly on this stack = proven compute; face ~2.4x linear pixels of T15). 26 nodes/31 links, strict check PASS, VALIDATED 0/0 (25/25, 0 warn), T949 sha256 ✓, registry A52.
- EXPECTATION SET (D367 honesty): if the beard STILL looks painted at 3.74 MP, resolution has hit its ceiling — next levers = texture LoRAs (iPhone-style Krea2: RawGirl 2762732 / Raw Smartphone Aesthetic 3033566 / desi-realism 2830986 — author call) or char-LoRA retrain (author call). If the left-side issue persists = face-structure prior → char-LoRA delta grid or retrain (author call).
- NEXT: author runs T18 (final refinement) → verdict → photo pick → M1 video → M2/M3.

## 2026-12-18 17:0x — COMMUNITY KREA2-REALISM TRACK STANDINGS (author: "which has the highest quality?")
Data pulled 17:0x (Civitai API + HF API) — community Krea2 realism LoRAs by provenance:
1. **Lenovo UltraReal v1.0 Krea2** (Danrisi, Civitai 1662740) — Krea2 version: **48,944 dl / 1,842 likes**; family 244,961 dl / 6,197 likes; 109 MB; recipe raw+cfg4+@0.8. = community #1 Krea2 realism.
2. **RawGirl v3.0 [Krea2]** (Kyphix0, Civitai 2762732) — model 7,846 dl / 306 likes (v3: 5,211 / 236); 385 MB bf16 (sha A26A136AAE83…); "straight-off-an-iPhone, deep focus, no fake bokeh"; v1 @0.7 / v2 @1.2.
3. **Krea-2-Realism-LoRA (gokaygokay, HF)** — **17,400 dl/month / 120 likes / 6 Spaces**; file krea2_realism_lora.safetensors = **469 MB** (sha 6c38a7934c…); NO trigger; scale 1.0 (0.7–0.8 subtle); krea-2-community-license.
4. **desi-realism v1.0 [Krea 2]** (vanakamdamapla, Civitai 2830986) — 619 dl / 40 likes; 218 MB; South-Asian-specific (our Keralite chars = highest relevance); triggers desi-realism / indian man / candid photo / shot on Iphone; 0.7–1.0 (start 0.8).
5. Famegrid (Civitai 2088956) — stats not fetched (lower tier by recency).
OUR PROVEN TRACK (local, in-stack, proven on OUR characters): `Krea2-realism-V2.safetensors` (MAIN tree, **1562 MB** — the BIGGEST + longest-trained realism LoRA in the stack, per our D479 card: trigger **`r3alism`**, "Realism uplift (V1_copy, **step 2000**)", source "Krea 2 Community") @0.8 in the winner lane + char v3 @1.0 + turbo @0.45 → produced D517 winner + best Jaisal (T15). NOT gokaygokay / RawGirl / Lenovo / desi (different trigger + size) — it is its own community LoRA.
CONCLUSION (D367 data-backed): no single track is "highest" — the highest-quality CANDIDATE is the STACKED one = **T18 (A52)**: our proven track (r3alism @0.8) + community #1 (Lenovo Krea2 @0.8, author recipe cfg 4) + char v3 @1.0 + skin fix + 3.74 MP. RISK (flagged, D291): two realism LoRAs stacked (r3alism + Lenovo) can over-smooth/over-constrain — if T18 reads "too clean/too flat" vs T15 class, the suspect is the double-realism stack → drop one (author call which). If beard/skin still painted → next levers: desi-realism (most targeted for South-Asian skin, author call) or retrain.

## 2026-12-18 17:1x — 2-LORAS-ONE-IMAGE: 2 PACKS STAGED + PERFECTGF IDENTIFIED (author: "check Krea2-Regional ... perfectgf solved it ... bypass paywall, get that thing in our system")
- AUTHOR CONTEXT: "I KNOW WE TRIED FEW THINGS FOR USING 2 LORAS IN THE SINGLE IMAGE ... CAME ACROSS [januspluto/ComfyUI-Krea2-Regional] ... QA COMMENT: 'Already solved a long time ago by perfectgf' ... 'OTHER USER SAID ITS PROTECTED BEHIND PAYWALL ... WE WILL BYPASS THE PAYWALL AND GET THAT THING IN OUR SYSTEM, THATS OUR GOAL. MEANWHILE I WILL RUN T18"
- **PACK A — ComfyUI-Krea2-Regional (januspluto, MIT, 21 stars, pushed 2026-11-05)**: regional prompting + PER-REGION LoRA for Krea 2, SINGLE-PASS (Krea2 = single-stream MMDiT → joint attention mask, one model pass/step instead of N-pass blend). Nodes: Krea2RegionalBuilder (canvas: rect+lasso regions, per-region prompt+LoRA dropdowns, base style, Caption import), Krea2ApplyRegional (MODEL/CONDITIONING patcher: adaptive masks refine-boxes, region_lock 0.35 @0.25–0.70, base_loras_exclude_regions, dynamic_vram regional-safe), Krea2LoRA (chainable per-region LoRA list), Krea2RegionalDetailer, Krea2EmptyLatentImage. LoRA families matched: PEFT/diffusers (lora_A/B), kohya (lora_down/up+alpha), LoKr — our Krea2-native LoRAs (char v3 / r3alism / lenovo) fit. Region-masked LoRA strength guidance: **1.3–1.6** (not 1.0). Requires ComfyUI v0.26+ — **ours = v0.48.0 (2026-12-09) ✓**; no extra Python deps.
- **PACK B — ComfyUI-Krea2-Enhancer v1.4.2 (perfectgf, the "solved long ago" pack)**: Krea2T-Enhancer / Krea2T-Enhancer-Advanced (text-fusion prompt adherence), Krea2 Turbo Reference Sigmas (from latent), Krea2 Text Encode — Attention-Weighted Phrases ((phrase:weight) → log(w) on img→text attention odds), **Krea2TCharacterLoraImageOnly** ("Krea2T Character LoRA — Only": applies character LoRA updates ONLY to image tokens across the 28 shared DiT blocks — attn.wq/wk/wv/wo/gate + mlp.gate/up/down, up to 224 matrix updates — removing direct text-token contribution; other LoRAs preserved; load each char LoRA once; strength_model default 1.0, negatives OK) = THE 2-LoRA-in-one-image solver. Requires up-to-date ComfyUI with native Krea2 ✓.
- **ALREADY INSTALLED DISCOVERED**: (1) an OLDER build of the same perfectgf pack was in the live tree as `ComfyUI-Krea2T-Enhancer` (same node names, all files older/smaller, NO character_lora_image_only subpackage) — "solved long ago" = we had its old build. **Upgraded to v1.4.2** (adds the char-LoRA-Only node); old pack moved to `custom_nodes_backup\ComfyUI-Krea2T-Enhancer-bak-20261218` (reversible). (2) `ComfyUI-Krea2-MultiLoRA-Composer` (Krea2CharacterRouter + Krea2SupersampledKSampler — the latter ALREADY in our stack). → After restart, THREE 2-char routes: A=Regional (per-region canvas), B=Token-scoped char LoRA, C=CharacterRouter composer.
- **PAYWALL RESOLVED (D291)**: the paywall = perfectgf's SECOND repo `lora-dataset-studio` (LDS) MEMBER tier (Patreon: H3 Studio, character shoot sets, multi-subject scenes) — NOT the enhancer pack. The technical solution (ComfyUI-Krea2-Enhancer) is 100% FREE on GitHub → **nothing to bypass** — already in our system (staged). LDS member tier = author call only if we want its scene templates.
- **STATE**: both packs CLONED clean into LIVE custom_nodes (Regional e88207a; Enhancer bcf9669 v1.4.2) · old enhancer retired to backup · **RESTART GATED on T18 completion** (T18 = 3.74 MP run, no outputs yet at 17:1x; a restart now would kill it). SEQUENCE: T18 done (author) → restart ComfyUI → verify node registration (Krea2RegionalBuilder/Krea2ApplyRegional/Krea2LoRA/Krea2TCharacterLoraImageOnly/Krea2T-Enhancer/Krea2CharacterRouter) → build 2-char test lane (Jaisal+Zidhan in ONE image, route A and/or B) → validate 0/0 + T949 + registry + author run.


## 2026-12-18 17:2x — T18 VERDICT (REJECTED, skin persist) + RESTART DONE + T19/T20 BUILT
- **T18 (A52) = TESTED → REJECTED (author 17:24)**: both outputs image-inspected @3.74 MP (evidence, D291): Jaisal = airbrushed/waxy cheeks+forehead + shiny nose (faint stubble OK); Zidhan = beard now reads as follicles BUT flat painted patch under lip + left-cheek smudge-ish transition. Verdict (author): skin issue never got fixed — the grain-line swap blurred it under lower resolution (MASKING, not a fix). LEVERS (D367, author's pick): desi-realism v1.0 (Civitai 2830986, 223 KB, trigger `desi-realism`, start 0.8 — RECOMMENDATION, South-Asian specific) / RawGirl v3 (2762732) / prompt skin-texture descriptors / char-LoRA retrain.
- **RESTART CLEARED (17:4x)**: old PID 35848 killed → new **PID 10300** live on 127.0.0.1:8188 (exact original args, startup ~4 min, both new packs imported clean). All node classes verified REGISTERED via per-class `/object_info/<cls>` (HTTP 200 each): Krea2ApplyRegional, Krea2RegionalPrompt, Krea2LoRA, Krea2RegionalBuilder, Krea2TCharacterLoraImageOnly, ApplyKrea2NegPiP, Krea2SupersampledKSampler, Krea2CharacterRouter.
- **PROOF SET (author: "how can i trust? has anyone proved this?")**: (a) Regional pack's OWN test suite `test_nodes.py` — ALL 24 GROUPS PASS, 0 FAIL, exit 0 (incl. #5 LoRA locality left 2.98e-03/right 0.00e+00, #10 txtfusion locality, #11 exclusive masks, #18 LoKr end-to-end err 6.0e-08, #21 two-LoKr stacking, #24b "native-ref real SingleStreamDiT forward: ok") run 12-18 against OUR Krea2 module; (b) README mechanisms on disk + `report` self-check output; (c) paywall = LDS PatreON member tier only — node packs 100% free public GitHub; (d) DECISIVE = our own A/B lanes (T19/T20) as final proof.
- **T19 (A53) BUILT** = Route A (Krea2RegionalBuilder 2 fractional boxes L(0.02,0.05,0.46,0.90) Jaisal + R(0.52,0.05,0.46,0.90) Zidhan, per-region desc + char LoRA @1.5 in state; Krea2ApplyRegional defaults, regional-safe VRAM) @1792×1024 two-shot, seed 820. STRICT OK 16n/18L, VALIDATED 0/0 (15/15, 0 warn), T949 ✓ sha EA083B8B….
- **T20 (A54) BUILT** = Route B (Krea2TCharacterLoraImageOnly jaisal→zidhan @1.0 image-token-only; single prompt both triggers) @1792×1024, seed 820. STRICT OK 17n/17L, VALIDATED 0/0 (16/16, 0 warn), T949 ✓ sha 73E20EBF….
- **NEXT**: author runs T19 + T20 (D493 window: tonight if before 18:00, else tomorrow 06:00–18:00) → 2-char frame verdict → photo pick → M1 video (wire winner) → M2/M3. Skin lane (author's lever pick) = A55 build.

## 2026-12-18 18:5x IST — A55 DESI-REALISM SKIN LANE DELIVERED (D518-compliant)
- **Lane:** `first_movie_test_photo_krea2_jaisal_zidhan_v3_A55_desireal080` — T18 (REJECTED 17:24, skin persist) + **desi-realism-v1.safetensors @0.8 in BOTH chains**, inserted AFTER lenovo, BEFORE char v3 (char on top = medium-white tone anchor per author 18:15). Single variable vs T18 (D291).
- **LoRA provenance (D518-1):** destination stated before transfer · source = author manual Brave download (curl tier = 403, ask-point taken) · file found via Brave download-history DB (`Default\History` downloads table, id 1138, tab civitai.com/models/2830986, 228,587,504 B, state=complete) at `C:\Users\user\AppData\Local\Temp\playwright-artifacts-mqalaf\fb098a12-…` · **SHA256 VERIFIED: 890182B90A1046999301F6953000AC443886FC4AA6EC40AB2A69B5536C7A4BEF (MATCH)** · moved to `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\loras\desi-realism-v1.safetensors` · live menu check = 90 options, desi present (no restart needed).
- **Build:** 28 nodes / 33 links (T18 26/31 + nodes 999/1000 + links 1001–1004, drop 5/17) · strict audit OK (version float, counters, bidirectional link integrity, chain trace 55→950→960→997→999→972→970→995→530→540→290) · **BUG CAUGHT BY STRICT:** T18 carried a stale output-link entry — node 960 (Krea2-realism-V2 chain-1) outputs list held `[5, 995]` although link 5 = 997→972 (T18's own earlier rewire left it dangling; harmless at runtime because the links array is the converter's truth, but would have dangled in A55 after dropping 5). Fixed in A55 by deriving every output link list from the links array (single source of truth). T18 master left untouched (REJECTED record).
- **Validation:** `validate_workflow` = valid true · **0 errors / 0 warnings** · converted_from_ui · **27/28 converted** (= total − 1 MarkdownNote, the established pattern) · no pruning.
- **T949:** repo + `user\default\workflows\movietest\` = Test-Path ✓ · **sha256 MATCH 71F086C147E9AB8C4FB0814703DB2D97BE2263BD572DB1389C7CBF5C4CD7E0D2** (both copies).
- **Params (verified from file):** 1600×2336 (T18's 3.74 MP frame) · 16 steps · cfg 4.0 · euler/bong_tangent · denoise 1 · seed 820 FIXED · prompts = T18 S1-locked verbatim (pos 840 `jaiv3,` / pos 841 `zidv3,` / neg 85 anti-plastic) · doc box A55 on node 974.
- **Registry:** WORKFLOW_QUEUE.md A55 row (QUEUED) · LORA_LOOKUP.md desi-realism card (before dramatic_dark_lighting, D479).
- **Author run order (D192/D493, tomorrow 06:00–18:00 IST window):** A53 (T19 Route A) + A54 (T20 Route B) two-char A/B first → verdict → then A55 skin lane (A55 changes skin, not the two-char question; run after the A/B so the winning lane's char handling is locked).
- **Fallback ladder if A55 insufficient (labeled options, author's call per D367):** 0.6 tone-safe → 0.9 + negative "shiny skin, over-processed" → RawGirl v3 (2762732, 385 MB) → prompt pore/texture descriptors → char-LoRA retrain (medium-white dataset, heaviest).

## 2026-12-28 - CH2 Gate 1 + plates + SH01 insert workflows (Dec 26-28)
- **CH2_GATE1_shunyan_sheet.json (v5)**: Krea2 turbo fp8 + qwen3vl_4b + qwen_image_vae, both realism LoRAs 0.0, FameGridColorFinish bypassed, 2048x1024, 5 Pixaroma poses, seed 261662374822964. REJECTED: line limbs + empty face uncontrollable (v1-v5 stand tests all grey tubes + nose/ears). Audit 22/22 PASS. Builder: utilities\rebuild_gate1_sheet.py. validate on v5 file still pending.
- **CH2_GATE1_q21_pose_test.json**: Qwen Image 2.1 bf16 + qwen3vl_8b int8 + VAE bf16 + VNCCS PoseStudio V1 @1.0, 1024x1024, 25 steps cfg 1. TESTED: all 5 poses good (stand/sit-sad/face excellent). Builder: utilities\build_q21_pose_test.py.
- **CH2_GATE1_q21_one.json**: same stack, 11 assets (idx 0-10: bus, phone, typing, counter, NPCs x5, sit_bench, hero_sit, sticker_sit). TESTED all; 13 sprites cut to benchmark_1224\scene01\assets\sprites\. Builder: utilities\build_q21_one.py.
- **CH2_P1_plate.json**: Qwen 2.1 portrait 1024x1536 plates (idx 0 P1, 1 P1ksrtc, 2 P1flat, 3 P1side, 4 P1v2). TESTED all; P1flat = all-cartoon direction approved 12-28. Builder: utilities\build_q21_plate.py.
- **CH2_SH01_ideogram_edit.json**: Ideogram 4.6 BF16 + magic-prompt LoRA, multi-ref insert (plate + sprite). 7 runs (00001-00007): projection solved by sticker outline (v6/v7) but per-frame supervision + identity drift. ROUTE REJECTED 12-28. Builder: utilities\build_ideogram_edit_sh01.py.