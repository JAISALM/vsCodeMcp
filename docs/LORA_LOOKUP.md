# LoRA Lookup — single source of quick reference (STANDARD, D471)

**Built:** 2026-12-16 12:40 — reverse-check of ALL local LoRAs (138 files across 4 locations) against each file's own safetensors `__metadata__` (base, trigger, training steps — the authoritative record), merged with the author's `LoRA_INVENTORY.md` + `LoRA_DOWNLOADS_2026-12-15.md` + verified licences (D470).
**The standard (author 12-16 12:35):** every LoRA we touch carries a card here — name · base · trigger word · strength · purpose · licence · status · location. New LoRA lands = card added SAME TURN. No invented triggers — `UNKNOWN` means "verify from source card before use" (D291).

**How to use (3 seconds):** search the filename (Ctrl-F) → read the row. Trigger column = the EXACT phrase to put in the prompt (or `NONE`).

**Locations:** `RUN` = `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\loras` (live server, 15) · `MAIN` = `E:\ComfyUI_windows_portable\ComfyUI\models\loras` (main tree, 70 — both trees read here via extra_model_paths) · `F-LTX` = `F:\ltx2.5\loras` (22) · `F-BKP` = `F:\models_bkp\loras` (31).

**Base = which model it plugs into** (from file metadata, not filename). A LoRA only works on its own base — Krea2 LoRAs do not run on H3 and vice versa.

---

## A. Verified trigger words (the "never feel lost" table)

| LoRA | Base | TRIGGER (exact phrase) | Strength (known) | Source |
|---|---|---|---|---|
| `Krea2-realism-V2` | krea2 | `r3alism` | 1.0 | file metadata (ss_tag_frequency) |
| `Flux2-Klein-9B-consistency-V2` | flux2_klein_9b | `consistency` | 0.7–1.0 | file metadata |
| `mvmt_h3_lora_v1_500` | minimax_h3 | `mvmt` | 0.7–1.0 | file metadata |
| `ig_tiktok_aesthetic_h3_lora_v1_500` | minimax_h3 | `relim` | 0.7–1.0 | file metadata |
| `famegrid_spicy_3167060` | krea2 | `famegrid` | 0.7–1.0 | file metadata |
| `krea2fp_v2_ep64` | krea2 | `jeskvman, dlorman` | 0.7–1.0 | file metadata (modelspec.trigger_phrase) |
| `minimax-h3-facial-realism-closeup-cp2000` | minimax_h3 | `Facial Realism` | 0.7–1.0 | file metadata (trigger_word) |
| `Cinema-MH3-V02_000010000` | minimax_h3 | `ASTROCINEMAV01K2T` (description start) | 1.0 | author 12-15 file (Civitai 2849726) |
| `qwen-cinema` | qwen_image | `in elusarca style, a movie still, cinematic` | 0.7–1.0 | file metadata |
| `flux-2-klein-9B-360-erp-outpaint-lora_V1` | flux2_klein_9b | training phrase: `Fill the green spaces according to the image. Outpaint as a seamless 360 equirectangular panorama (2:1). Keep the horizon level. Match left and right edges.` | 1.0 | file metadata |
| `Iyo-Sumiv_10` | krea2 | 14 style phrases (sumi-e ink wash, Nihonga, pop-art — see `Iyo-Sumiv_10_trigger_words.txt`) | 0.7–1.0 | on-disk trigger txt (author) |
| `H3电影感V2.0` / TuTu Official V1.0 ×2 | minimax_h3(_ref2va) | **NONE** (the `DY` trigger of the earlier V1 is dead — verified) | 0.85 / 0.7 (0.5 high-motion) | author 12-15 file (Civitai 2937713/2937734) |
| `Krea2_Cinematic_Artstyle`, `krea2_cinematic_photography`, `dramatic_dark_lighting_krea2`, `Typnosis_Krea2`, `krea2_identity_edit_v1_2`, `krea2jaisal_v3`, `krea2zidhan_v3` | krea2 | **NONE** (triggerless / instruction-based) | per lane | file metadata + D023/D025 |
| `pixel_art_style_z_image_turbo` | zimage | `Pixel art style.` | 0.7–1.0 | file metadata |

---

## B. Master table — all 138 files

| File | Loc | MB | Base (metadata) | Trigger | Strength | Purpose / notes | Licence | Status |
|---|---|---|---|---|---|---|---|---|
| `Krea2_Anything2RealCharacters-V3.safetensors` | RUN | 229 | krea2 | NONE | — |  |  |  |
| `MyRoom_Experiment_Refmod.safetensors` | RUN | 0 | refmod latent (NOT a LoRA) | n/a | n/a | Room-consistency refmod ("moj pokoj") | — | EXPERIMENT |
| `ReFrameVideo-H3-LoRA-v1.safetensors` | RUN | 596 | minimax_h3 | UNKNOWN | — | Video reframe (600 T) | MiniMax H3 Community | UNVERIFIED |
| `chibirama_h3image_ep26.safetensors` | RUN | 149 | minimax_h3_image | UNKNOWN (author training) | 1.0 | AUTHOR H3-Image subject training (fizgig, rank 16, ep26, 12-01) | — | CANDIDATE (author subject) |
| `h3_upscale_refiner_int8.safetensors` | RUN | 1884 | minimax_h3 (SOLRICKS) | NONE | 1.0 | H3 upscale refiner (int8, SOLRICKS) | MiniMax H3 Community | IN-USE (upscale A1/A2) |
| `hold_h3image_ep26.safetensors` | RUN | 149 | minimax_h3_image | UNKNOWN (author training) | 1.0 | AUTHOR H3-Image subject training (rank 16, ep26, 12-01) | — | CANDIDATE (author subject) |
| `isofi_h3image_ep14.safetensors` | RUN | 149 | minimax_h3_image | UNKNOWN (author training) | 1.0 | AUTHOR H3-Image subject training (rank 16, ep14, 12-02) | — | CANDIDATE (author subject) |
| `ltx-2.3-22b-ic-lora-relight-1.0.safetensors` | RUN | 327 | LTX-2.3 22B | NONE | 1.0 | 2.3 relight (RUN + F-LTX copies) | LTX-2.x Community | LTX LANE (relight) |
| `ltx-2.5-22b-ic-lora-clean-plate-1.0.safetensors` | RUN | 327 | LTX-2.5 22B | NONE | 1.0 | 2.5 clean-plate (RUN + F: copies) | LTX-2.x Community | LTX LANE (plate) |
| `ltx-2.5-22b-ic-lora-day-to-night-0.9.safetensors` | RUN | 327 | LTX-2.5 22B | NONE | 1.0 | 2.5 day-to-night (RUN + F: copies) | LTX-2.x Community | LTX LANE (time-of-day) |
| `ltx-2.5-22b-ic-lora-refine-details-1.0.safetensors` | RUN | 1309 | LTX-2.5 22B | NONE | 1.0 | 2.5 REFINE-DETAILS — B5 LANE (author's #1 upscale; author manual download) | LTX-2.x Community | IN-USE (B5 lane, run-ready) |
| `ltx-2.5-22b-ic-lora-sdr-to-hdr-1.0.safetensors` | RUN | 1309 | LTX-2.5 22B | NONE | 1.0 | 2.5 SDR-to-HDR (RUN + F: copies) | LTX-2.x Community | LTX LANE (grade) |
| `ltx-2.5-22b-ic-lora-sdr-to-hdr-scene-emb.safetensors` | RUN | 13 | LTX-2.5 22B | NONE | n/a | 2.5 SDR-to-HDR scene embedding (12.6 MB) | LTX-2.x Community | LTX LANE (grade) |
| `qwen-cinema.safetensors` | RUN | 590 | qwen_image | in elusarca style, a movie still, cinematic | 0.7–1.0 | Cinematic movie-still style (step 3000; RUN + F-BKP = identical copies) | Qwen Research (dev) | CANDIDATE (QI2.1 style) |
| `splashpasto_h3image_ep14.safetensors` | RUN | 149 | minimax_h3_image | UNKNOWN (author training) | 1.0 | AUTHOR H3-Image subject training (rank 16, ep14, 12-03) | — | CANDIDATE (author subject) |
| `Cinema-MH3-V02_000010000.safetensors` | MAIN | 155 | minimax_h3 | ASTROCINEMAV01K2T (description start) | 1.0 | ASTRO CINEMA V2 — cinematography style + composition (Astroburner, step 10000) | MiniMax H3 Community (credit line) | IN-USE (bench) — author's "cinematic v2" · **VERDICT 12-17 (author, A/B/C close-up test): COMPETING FOR TOP TIER — bright, motion lacks quality, useful in some cases** (A lane, video 00026) |
| `CinematicMH3-V01.safetensors` | MAIN | 155 | minimax_h3 | UNKNOWN (verify card) | 1.0 | Cinematic style V01 (step 3000) | MiniMax H3 Community | IN-USE (bench) · **VERDICT 12-17 (author): 3rd — not top tier** (B lane, video 00027) |
| `Flux2-Klein-9B-consistency-V2.safetensors` | MAIN | 331 | flux2_klein_9b | consistency | 0.7–1.0 | Consistency style (step 12000, ep77) | FLUX Non-Commercial (dev) | CANDIDATE (360 base companion) |
| `H3-Person-Remover-V1.safetensors` | MAIN | 155 | minimax_h3_ref2va | UNKNOWN | — | Person remover (h3_mixed_B, step 2000) | MiniMax H3 Community | UTIL (person removal) |
| `H3电影感V2.0.safetensors` | MAIN | 155 | minimax_h3_ref2va | NONE (DY trigger dead — verified 12-15 file) | 0.85 (author card) | TuTu quality/stability V2.0 (H3一致性, step 4500) — limbs, continuity, anti-plastic | MiniMax H3 Community | IN-USE (bench) → **VERDICT 12-17 (author): TOP TIER — LOCKED as style LoRA for the next phase** (realistic motion, slightly undertone color · C lane, video 00028 = winner, source for upscaler trio A8/A9/A10) |
| `IG46_FUSION_v0.1.safetensors` | MAIN | 85 | UNKNOWN (Ideogram 4.6?) | UNKNOWN | — | IG4.6 fusion v0.1 | Ideogram (dev) | UNVERIFIED |
| `Krea2-realism-V2.safetensors` | MAIN | 1562 | krea2 | r3alism | 1.0 (profilepic lane) | Realism uplift (V1_copy, step 2000) | Krea 2 Community | IN-USE (env lane) |
| `Krea2_Cinematic_Artstyle.safetensors` | MAIN | 114 | krea2 | NONE (verified triggerless) | 0.7 (D025; tune 0.5–1.0) | Moody cinematic look — wired in identity + env lanes | Krea 2 Community | IN-USE (style) @0.7 |
| `PornMaster_Low_Resolution_Slider_Krea2_V1.safetensors` | MAIN | 29 | krea2 | NONE | slider | Low-res dial (step 100) | Krea 2 Community | UTIL |
| `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors` | MAIN | 850 | qwen_image_2511 | NONE | 1.0, 4 steps | QI-2511 Lightning 4-step | Qwen Research (dev) | SPEED |
| `RawGirlV3.safetensors` | MAIN | 404 | krea2 | NONE | — | Realism style (merge of RawGirlV2 + KreaGpt) | Krea 2 Community | CANDIDATE |
| `Style_transfer_DS_step1080.safetensors` | MAIN | 155 | UNKNOWN (416 T) | UNKNOWN | — | Style transfer (step 1080) | — | UNVERIFIED |
| `Style_transfer_v1.1_AIToolkit_step1600.safetensors` | MAIN | 39 | minimax_h3_ref2va | UNKNOWN | — | Style transfer v1.1 (step 1600) | MiniMax H3 Community | CANDIDATE |
| `Typnosis_Krea2.safetensors` | MAIN | 457 | krea2 | NONE (triggerless v2) | 0.5–1.0 | Typography (channel compositing) | Krea 2 Community | UTIL (typography) |
| `bfs_head_v1_flux-klein_9b_step3500_rank128.safetensors` | MAIN | 663 | flux2_klein_9b | UNKNOWN | — | Head swap (rank 128, step 3500) | FLUX Non-Commercial (dev) | CANDIDATE (face swap) |
| `codecopsd_minimax_h3_image.safetensors` | MAIN | 2620 | minimax_h3_image | UNKNOWN | — | H3-image codec/quality (alpha 128, 2.6 GB) | MiniMax H3 Community | CANDIDATE (image quality) |
| `codecopsd_minimax_h3_ref2va.safetensors` | MAIN | 2620 | minimax_h3_ref2va | UNKNOWN | — | ref2va codec/quality (alpha 128, 2.6 GB) | MiniMax H3 Community | CANDIDATE (quality) |
| `dr0nesh0t_aerial_flyover_000000500_H3.safetensors` | MAIN | 155 | minimax_h3 | UNKNOWN | — | Aerial flyover camera move (step 500) | MiniMax H3 Community | CANDIDATE (camera) |
| `desi-realism-v1.safetensors` | MAIN | 218 | krea2 | desi-realism / indian man / indian woman / candid photo / shot on Iphone | 0.7–1.0 (start 0.8) | Natural South-Asian skin texture — candid smartphone look (texture prior, author's skin-fix lever 12-18: "desi-realism, but not normal desi brown skin — char v3 on top = medium-white anchor") | Krea 2 Community (vanakamdamapla, Civitai 2830986 v3194454) | IN-USE (A55 skin lane, QUEUED) — sha256 `890182B90A1046999301F6953000AC443886FC4AA6EC40AB2A69B5536C7A4BEF` VERIFIED 12-18 (author manual download, 228,587,504 B) |
| `dramatic_dark_lighting_krea2.safetensors` | MAIN | 229 | krea2 | NONE (empty tag) | 0.5–1.0 | Dramatic dark lighting (50 imgs, step 2160) | Krea 2 Community | CANDIDATE |
| `famegrid_spicy_3167060.safetensors` | MAIN | 1562 | krea2 | famegrid | 0.7–1.0 | NSFW style set (discord, step 4200) | Krea 2 Community | CANDIDATE |
| `gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors` | MAIN | 628 | gemma-3-12b (LLM — NOT diffusion) | n/a | n/a | Gemma-3 LLM LoRA (rank 64) — different domain | — | LLM (not video LoRA) |
| `h3_character_swap_pro4500_1000.safetensors` | MAIN | 155 | minimax_h3_ref2va | UNKNOWN |  |  |  |  |
| `h3_character_swap_v1.5.safetensors` | MAIN | 155 | minimax_h3_ref2va | UNKNOWN | — | Character swap v2 (train 2026-10-13) | MiniMax H3 Community | CANDIDATE (swap) |
| `h3i_fusion_lineart_v0.1.safetensors` | MAIN | 155 | minimax_h3_image (name) | UNKNOWN | — | H3-image fusion lineart | MiniMax H3 Community | CANDIDATE (lineart) |
| `h3i_fusion_v0.1.safetensors` | MAIN | 155 | minimax_h3_image (name) | UNKNOWN | — | H3-image fusion v0.1 | MiniMax H3 Community | CANDIDATE (fusion) |
| `h3i_fusion_v0.2.safetensors` | MAIN | 155 | minimax_h3_image (name) | UNKNOWN | — | H3-image fusion v0.2 | MiniMax H3 Community | CANDIDATE (fusion) |
| `h3i_fusion_v0.3.safetensors` | MAIN | 155 | minimax_h3_image (name) | UNKNOWN | — | H3-image fusion v0.3 | MiniMax H3 Community | CANDIDATE (fusion) |
| `h3i_test_selfie_1112_ep7_0.3383.safetensors` | MAIN | 310 | minimax_h3_image (name) | UNKNOWN | — | Selfie test (ep7) | MiniMax H3 Community | UNVERIFIED (test) |
| `ig_tiktok_aesthetic_h3_lora_v1_500.safetensors` | MAIN | 310 | minimax_h3 | relim | 0.7–1.0 | TikTok aesthetic (relim_h3, step 500) | MiniMax H3 Community | CANDIDATE (social) |
| `krea2_cinematic_photography.safetensors` | MAIN | 229 | krea2 | NONE | — |  |  |  |
| `krea2_darkbrush.safetensors` | MAIN | 469 | krea2 | NONE | 0.7 | Angular brush-stroke look (ch1 work) | Krea 2 Community | IN-USE (ch1 style) |
| `krea2_identity_edit_v1_2.safetensors` | MAIN | 1828 | krea2 | instruction-based | ref_boost 4.0 | Face-lock across reference set (D023) — i2i identity edit | Krea 2 Community | IN-USE (identity pipeline) |
| `krea2_lineart_v1_fp16.safetensors` | MAIN | 59 | krea2 | NONE | 0.7 | Line art (profilepic doodle default) | Krea 2 Community | UTIL (profilepic) |
| `krea2_opencast_v1.safetensors` | MAIN | 229 | krea2 | NONE | — | OpenCast look (Krea-official, licence baked in file) | Krea 2 Community | CANDIDATE |
| `krea2_turbo_3step_rank_64_lora_comfyui.safetensors` | MAIN | 438 | krea2 | NONE | 1.0, 3 steps, guidance 0.0 | 3-step turbo distillation (rank 64, full training card in file) | Krea 2 Community | SPEED lane |
| `krea2_turbo_lora_rank_64_bf16.safetensors` | MAIN | 469 | krea2 | NONE | 1.0 | turbo rank-64 bf16 (8-step) | Krea 2 Community | SPEED lane |
| `krea2fp_v2_ep64.safetensors` | MAIN | 235 | krea2 | jeskvman, dlorman | 0.7–1.0 | Face/fine-pair v2 (ep64) | Krea 2 Community | CANDIDATE |
| `krea2jaisal_v2.safetensors` | MAIN | 1562 | krea2 | NONE | — | Jaisal v1 training (superseded by v3) | Krea 2 Community | SUPERSEDED |
| `krea2jaisal_v3.safetensors` | MAIN | 1562 | krea2 | NONE (identity LoRA) | 1.0 (char lock) | JAISAL (char1) — CANONICAL v3 (2nd training) | Krea 2 Community | IN-USE (character lock) |
| `krea2zidane_v3.safetensors` | MAIN | 1562 | krea2 | NONE (identity LoRA) | — | DUPLICATE of krea2zidhan_v3 (same sshs hash c165e033 — config copy-paste) | Krea 2 Community | DUPLICATE |
| `krea2zidhan_v2.safetensors` | MAIN | 1562 | krea2 | NONE | — | Zidhan v1 training (superseded by v3) | Krea 2 Community | SUPERSEDED |
| `krea2zidhan_v3.safetensors` | MAIN | 1562 | krea2 | NONE (identity LoRA) | 1.0 (char lock) | ZIDHAN (char2) — CANONICAL v3 (2nd training) | Krea 2 Community | IN-USE (character lock) |
| `minimax-h3-facial-realism-closeup-cp2000.safetensors` | MAIN | 75 | minimax_h3 | Facial Realism | 0.7–1.0 | Facial realism close-up (prithivsakthi, rank 16, 2000 steps) | MiniMax H3 Community | CANDIDATE (face quality) |
| `minimax_h3_character_swap_v1.0_ref2va_r64_gl.safetensors` | MAIN | 620 | minimax_h3_ref2va | UNKNOWN | — | Character swap r64 guide-latent (step 2000) | MiniMax H3 Community | CANDIDATE (swap) |
| `minimax_h3_character_swap_v1.1_ref2va_fro.safetensors` | MAIN | 81 | minimax_h3_ref2va | UNKNOWN | — | Character swap v1.1 (no metadata) | MiniMax H3 Community | CANDIDATE (swap) |
| `minimax_h3_cinematic_V1.0_official_full.safetensors` | MAIN | 620 | minimax_h3 | NONE (verified 12-15) | 0.7 std / 0.5 high-motion | TuTu Official V1.0 — quality+stability merge (80/20 电影质感) | MiniMax H3 Community | IN-USE (bench) |
| `minimax_h3_cinematic_V1.0_official_no_tensor_errors.safetensors` | MAIN | 310 | minimax_h3 | NONE (verified 12-15) | 0.7 std / 0.5 high-motion | TuTu Official V1.0 — same recipe, pruned-adaln removed (100 tensors) | MiniMax H3 Community | IN-USE (bench) |
| `minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors` | MAIN | 1956 | minimax_h3 (fl2va) | NONE | 1.0, 4 steps | 4-step fl2v turbo 768p | MiniMax H3 Community | SPEED |
| `minimax_h3_fl2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors` | MAIN | 1956 | minimax_h3 (fl2va) | NONE | 1.0, 8 steps | 8-step fl2v turbo 768p | MiniMax H3 Community | SPEED |
| `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` | MAIN | 1956 | minimax_h3 (fl2va) | NONE | 1.0, 8 steps | 8-step fl2v turbo (non-768p) — **the author-proven rig v13's exact LoRA** | MiniMax H3 Community | **IN-USE (12-16 gray-fix)** — wired in 2MP + both 1MP H3 refine lanes after UNET (gray root cause 12-16: short-step refine on the non-distilled fl2va UNET needs a turbo-class LoRA) |
| `minimax_h3_hyperflow_8step_v1.0.safetensors` | MAIN | 2795 | minimax_h3 | NONE | 1.0, 8 steps (sigmas in file) | HyperFlow 8-step (rank-256, licence baked in) | MiniMax H3 Community | SPEED |
| `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors` | MAIN | 1956 | minimax_h3 (ref2va) | NONE | 1.0, 4 steps | 4-step ref2v turbo v0.1 | MiniMax H3 Community | SPEED |
| `minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors` | MAIN | 1956 | minimax_h3 (ref2va) | NONE | 1.0, 8 steps | 8-step ref2v turbo 768p | MiniMax H3 Community | SPEED |
| `minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors` | MAIN | 1956 | minimax_h3 (ref2va) | NONE | 1.0, 8 steps | 8-step ref2v turbo v1.1 768p | MiniMax H3 Community | SPEED |
| `minimax_h3_turbo_v4_step600_ema_pruned_comfyui.safetensors` | MAIN | 620 | minimax_h3 (pruned-curve) | NONE | 1.0 | turbo v4 pruned (WARN in file: adaln removed — 4-step may degrade) | MiniMax H3 Community | SPEED (caution) |
| `mvmt_h3_lora_v1_500.safetensors` | MAIN | 310 | minimax_h3 | mvmt | 0.7–1.0 | Motion style (step 500) | MiniMax H3 Community | CANDIDATE (motion) |
| `pi_h3_2step_dwd_adapter_int8_convrot.safetensors` | MAIN | 2192 | minimax_h3 | NONE | 1.0, 2 steps | pi-H3 2-step DWD (int8 convrot) | MiniMax H3 Community | SPEED |
| `pika_h3_flex_ref2va_comfy_bf16.safetensors` | MAIN | 1956 | minimax_h3 (ref2va) | NONE | 1.0 | Pika Flex ref2v — **the proven functional LoRA for the ref2va Olympic lane** (12-15 15:42 run WITH it = crisp colored; 12-16 13:52 run WITHOUT it = gray decode) | MiniMax H3 Community | **IN-USE (12-16 gray-fix)** — restored into CINE A/B/C model chain (n164) before the style LoRA + base v3_floral (already carried it) |
| `pika_h3_flex_turbo_4step_ref2va.safetensors` | MAIN | 3912 | minimax_h3 (ref2va) | NONE | 1.0, 4 steps | Pika Flex turbo 4-step | MiniMax H3 Community | SPEED |
| `qwen-image-edit-2511-multiple-angles-lora.safetensors` | MAIN | 295 | qwen_image_2511 | UNKNOWN | — | Multiple-angles editing (295 MB) | Qwen Research (dev) | CANDIDATE (angles/Gate B) |
| `qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors` | MAIN | 1680 | qwen3vl-8b (VLM) | n/a (prompt LoRA) | n/a | Ideogram 4.6 MAGIC PROMPT LoRA (VLM prompt loop) | — | UTIL (IG4.6 prompting) |
| `snofs_krea_v1_nostrip.safetensors` | MAIN | 43 | krea2 | NONE | — | txtfusion-layout variant (step 17500) | Krea 2 Community | CANDIDATE |
| `minimax_h3_pdmd_4step_lora_avg_rank_57_bf16.safetensors` | MAIN | 559 | minimax_h3 | NONE | 1.0, 4 steps | PDMD 4-step (dynamic rank 57) | MiniMax H3 Community | SPEED |
| `minimax_h3_taomate_3step_lora_avg_rank_19_bf16.safetensors` | MAIN | 1240 | minimax_h3 | NONE | 1.0, 3 steps | taomate 3-step (rank 19) | MiniMax H3 Community | SPEED |
| `minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_resized_avg_rank_64_bf16.safetensors` | MAIN | 978 | minimax_h3 (ref2va) | NONE | 1.0 | turbo 8-step resized rank-64 (SVD compact) | MiniMax H3 Community | SPEED |
| `pika_h3_flex_fl2va_v1_bf16.safetensors` | MAIN | 1956 | minimax_h3 (fl2va) | NONE | 1.0 | Pika Flex fl2v (Mellis, H3 Community licence baked in) | MiniMax H3 Community | SPEED/STYLE |
| `pika_h3_flex_ref2va_v1_bf16.safetensors` | MAIN | 1956 | minimax_h3 (ref2va) | NONE | 1.0 | Pika Flex ref2v v1 | MiniMax H3 Community | SPEED/STYLE |
| `VNCCS_QI2_PoseStudioV1.1.safetensors` | MAIN | 159 | qwen_image_2 | UNKNOWN | — | Pose studio V1.1 (step 1500) | Qwen Research (dev) | CANDIDATE (pose) |
| `VNCCS_QI2_PoseStudioV1.safetensors` | MAIN | 159 | qwen_image_2 | UNKNOWN | — | Pose studio V1 (step 852) | Qwen Research (dev) | CANDIDATE (pose) |
| `VNCCS_QI2_PoseStudioV2.safetensors` | MAIN | 159 | qwen_image_2 | UNKNOWN | — | Pose studio V2.2 (step 1900) | Qwen Research (dev) | CANDIDATE (pose) |
| `LTX23_audio_vae_bf16.safetensors` | F-LTX | 365 | LTX-2.3 (VAE, not LoRA) | n/a | n/a | LTX-2.3 AUDIO VAE (16 kHz stereo) | LTX-2.x Community | LTX LANE (audio) |
| `ltx-2-19b-distilled-lora-384.safetensors` | F-LTX | 7675 | LTX-2.1 19B | NONE | 1.0 | 19B distilled rank-384 | LTX-2.x Community | SPEED (LTX2.1) |
| `ltx-2-19b-ic-lora-detailer.safetensors` | F-LTX | 2617 | LTX-2.1 19B | NONE | 1.0 | 19B detailer | LTX-2.x Community | LTX LANE (detail) |
| `ltx-2-19b-lora-camera-control-dolly-left.safetensors` | F-LTX | 327 | LTX-2.1 19B | NONE | 1.0 | Camera control dolly-left | LTX-2.x Community | LTX LANE (camera) |
| `ltx-2-spatial-upscaler-x2-1.0.safetensors` | F-LTX | 996 | LTX-2 (upsampler, not LoRA) | n/a | n/a | LTX spatial upscaler x2 (LatentUpsampler) | LTX-2.x Community | LTX LANE (upscale) |
| `ltx-2.3-22b-distilled-lora-384-1.1.safetensors` | F-LTX | 7606 | LTX-2.3 22B | NONE | 1.0 | 2.3 distilled 384 v1.1 | LTX-2.x Community | SPEED (LTX2.3) |
| `ltx-2.3-22b-distilled-lora-384.safetensors` | F-LTX | 7606 | LTX-2.3 22B | NONE | 1.0 | 2.3 distilled 384 | LTX-2.x Community | SPEED (LTX2.3) |
| `ltx-2.3-22b-ic-lora-outpaint.safetensors` | F-LTX | 1309 | LTX-2.3 22B | NONE | 1.0 | 2.3 outpaint | LTX-2.x Community | LTX LANE (outpaint) |
| `ltx-2.3-22b-ic-lora-relight-1.0.safetensors` (COPY of RUN) | F-LTX | 327 | LTX-2.3 22B | NONE | 1.0 | 2.3 relight (RUN + F-LTX copies) | LTX-2.x Community | LTX LANE (relight) |
| `ltx-2.3-22b-ic-lora-union-control-ref0.5.safetensors` | F-LTX | 654 | LTX-2.3 22B | NONE | 1.0 | 2.3 union control ref 0.5 | LTX-2.x Community | LTX LANE (control) |
| `ltx-2.3-id-lora-celebvhq-3k.safetensors` | F-LTX | 1158 | LTX-2.3 (name) | UNKNOWN | — | Celebrity face id (3k steps) | LTX-2.x Community | CANDIDATE (face) |
| `ltx-2.3-id-lora-talkvid-3k.safetensors` | F-LTX | 1158 | LTX-2.3 (name) | UNKNOWN | — | Talking-face id (3k steps) | LTX-2.x Community | CANDIDATE (talk) |
| `ltx-2.5-22b-ic-lora-alpha-gen-0.9.safetensors` | F-LTX | 1309 | LTX-2.5 22B | NONE | 1.0 | 2.5 alpha-gen (F: only) | LTX-2.x Community | LTX LANE |
| `ltx-2.5-22b-ic-lora-clean-plate-1.0.safetensors` (COPY of RUN) | F-LTX | 327 | LTX-2.5 22B | NONE | 1.0 | 2.5 clean-plate (RUN + F: copies) | LTX-2.x Community | LTX LANE (plate) |
| `ltx-2.5-22b-ic-lora-day-to-night-0.9.safetensors` (COPY of RUN) | F-LTX | 327 | LTX-2.5 22B | NONE | 1.0 | 2.5 day-to-night (RUN + F: copies) | LTX-2.x Community | LTX LANE (time-of-day) |
| `ltx-2.5-22b-ic-lora-ingredients-0.9.safetensors` | F-LTX | 1309 | LTX-2.5 22B | NONE | 1.0 | 2.5 ingredients (F: only) | LTX-2.x Community | LTX LANE |
| `ltx-2.5-22b-ic-lora-layout-to-render-1.0.safetensors` | F-LTX | 1309 | LTX-2.5 22B | NONE | 1.0 | 2.5 layout-to-render (F: only) | LTX-2.x Community | LTX LANE |
| `ltx-2.5-22b-ic-lora-sdr-to-hdr-1.0.safetensors` (COPY of RUN) | F-LTX | 1309 | LTX-2.5 22B | NONE | 1.0 | 2.5 SDR-to-HDR (RUN + F: copies) | LTX-2.x Community | LTX LANE (grade) |
| `ltx-2.5-22b-ic-lora-sdr-to-hdr-scene-emb.safetensors` (COPY of RUN) | F-LTX | 13 | LTX-2.5 22B | NONE | n/a | 2.5 SDR-to-HDR scene embedding (12.6 MB) | LTX-2.x Community | LTX LANE (grade) |
| `ltx-2.5-22b-ic-lora-water-simulation-0.9.safetensors` | F-LTX | 906 | LTX-2.5 22B | NONE | 1.0 | 2.5 water simulation (F: only) | LTX-2.x Community | LTX LANE (fx) |
| `ltx2.3-transition.safetensors` | F-LTX | 390 | LTX-2.3 (name) | UNKNOWN | — | 2.3 transition (no metadata) | LTX-2.x Community | CANDIDATE (transition) |
| `ltx_2.3_22b_distilled_1.1_lora_dynamic_fro09_avg_rank_111_bf16.safetensors` | F-LTX | 2741 | LTX-2.3 22B | NONE | 1.0 | 2.3 distilled 1.1 dynamic rank-111 | LTX-2.x Community | SPEED (LTX2.3) |
| `GrandlineLSIv1.0Krea.safetensors` | F-BKP | 229 | krea2 (name) | UNKNOWN | — | One-piece/Grandline style (name-based) | Krea 2 Community | UNVERIFIED |
| `HighResolution9B.safetensors` | F-BKP | 83 | flux2_klein_9b | NONE (Clear_9B) | — | Clear/high-res (step 6900) | FLUX Non-Commercial (dev) | CANDIDATE (sharpen) |
| `Iyo-Sumiv_10.safetensors` | F-BKP | 229 | krea2 | 14 style phrases (on-disk txt: sumi-e ink, Nihonga, pop-art…) | 0.7–1.0 | Ink-wash / sumi-e style (108 imgs, step 1800) | Krea 2 Community | CANDIDATE (style) |
| `Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors` | F-BKP | — | qwen_image_2511 | NONE | 1.0, 4 steps | QI-2511 Lightning 4-step (fp32) | Qwen Research (dev) | SPEED |
| `Qwen-Image-Lightning-4steps-V1.0-bf16.safetensors` | F-BKP | — | qwen_image (orig) | NONE | 1.0, 4 steps | Qwen-Image Lightning 4-step bf16 | Qwen (verify) | SPEED |
| `Qwen-Image-Lightning-4steps-V1.0.safetensors` | F-BKP | — | qwen_image (orig) | NONE | 1.0, 4 steps | Qwen-Image Lightning 4-step | Qwen (verify) | SPEED |
| `Qwen-Image-Lightning-8steps-V1.0.safetensors` | F-BKP | — | qwen_image (orig) | NONE | 1.0, 8 steps | Qwen-Image Lightning 8-step | Qwen (verify) | SPEED |
| `Technically_Color_Z_Image_Turbo_v1_renderartist_2000.safetensors` | F-BKP | 255 | zimage | UNKNOWN | — | Technically color render (step 2000) | Z-Image (verify) | CANDIDATE |
| `Wan21_CausVid_14B_T2V_lora_rank32.safetensors` | F-BKP | 319 | wan2.1 14B | NONE | 1.0 | CausVid step distill | Wan Apache 2.0 | SPEED (Wan) |
| `Wan21_CausVid_14B_T2V_lora_rank32_v2.safetensors` | F-BKP | 205 | wan2.1 14B | NONE | 1.0 | CausVid v2 | Wan Apache 2.0 | SPEED (Wan) |
| `Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32.safetensors` | F-BKP | 91 | wan2.1 1.3B | NONE | 1.0 | CausVid bidirect 1.3B | Wan Apache 2.0 | SPEED (Wan) |
| `WanAnimate_relight_lora_fp16.safetensors` | F-BKP | 1437 | wan2.1 (animate) | UNKNOWN | — | WanAnimate relight | Wan Apache 2.0 | CANDIDATE (relight) |
| `Wan_2_1_I2V_14B_ChronoEdit_distill_lora_rank32.safetensors` | F-BKP | 376 | wan2.1 14B | UNKNOWN | — | ChronoEdit distill (edit) | Wan Apache 2.0 | CANDIDATE (edit) |
| `Wuli-Qwen-Image-2512-Turbo-LoRA-2steps-V1.0-bf16.safetensors` | F-BKP | 2360 | qwen_image_2511 | NONE | 1.0, 2 steps | Wuli 2-step turbo | Qwen Research (dev) | SPEED |
| `adonis_base.safetensors` | F-BKP | 1036 | flux2_klein_9b | UNKNOWN | — | Adonis style base (realtime-lora refined) | FLUX Non-Commercial (dev) | UNVERIFIED |
| `adonis_refine.safetensors` | F-BKP | 1036 | flux2_klein_9b | UNKNOWN | — | Adonis refine (realtime-lora refined) | FLUX Non-Commercial (dev) | UNVERIFIED |
| `flux-2-klein-9B-360-erp-outpaint-lora_V1.safetensors` | F-BKP | 83 | flux2_klein_9b | TRAINING PHRASE (in file): "Fill the green spaces according to the image. Outpaint as a seamless 360 equirectangular panorama (2:1). Keep the horizon level. Match left and right edges." | 1.0 | 360 ERP OUTPAINT (nomadoor V2.1 copy; i2i from still — GATE B lane) | flux-non-commercial-v2.1 (dev) | GATE B (360) — primary |
| `lenovo_krea2.safetensors` (Lenovo UltraReal v1.0 **Krea2**, by Danrisi — Civitai 1662740) | live loras (downloaded from Civitai 12-18 16:0x) | 109 | Krea2 (krea/Krea-2-Raw/Turbo) | none listed on the Krea2 version (sibling versions use `l3n0v0`) | **@0.8 raw / 1.2–2.0 turbo** (author Danrisi's own --Krea2 note: "for best quality i use raw with cfg4, … recommended weight 0.8 for raw") | Krea2 realism — candid true-to-life photography, no style keywords needed | Danrisi (Civitai, 244,961 total downloads) | **VERIFIED 12-18 16:1x** — sha256 `6967840059E54D0CA6771AE00ACDC5979266F761175A8C9380F23F1A3723E9A2` = Civitai's published hash; header = Krea2-NATIVE (28 blocks, hidden 6144, wq/wo square 6144, ffn 16384, txtfusion layerwise+refiner blocks — all 256 LoRA pairs compatible); T14/M0L/T17 (A51) all 0/0 |
| `lenovo_qwen.safetensors` (Lenovo UltraReal v1.0 **Qwen**, by Danrisi — Civitai 1662740) | live loras (source `F:\models_bkp\loras\lenovo.safetensors`, 2026-04-24) | 45 | Qwen-Image (transformer_blocks × 60, hidden 3072, rank 16) | `l3n0v0` (listed on the version) | 0.8–0.9 (Danrisi's Qwen note: 3–4 cfg, beta scheduler, res_2m) | Qwen-Image realism | Danrisi (Civitai 1662740) | **IDENTIFIED 12-18 16:0x** — sha256 `A988CEEB9558…` = Civitai's Qwen-version hash → this is the file that GHOSTED on Krea2 in the first T14 run (56 wq/wo remap errors). Renamed from `lenovo_krea2.safetensors` to its true base. |
| `lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors` | F-BKP | 738 | wan2.1 14B | NONE | 1.0 | lightx2v I2V 480p distill | Wan Apache 2.0 | SPEED (Wan) |
| `lightx2v_T2V_14B_cfg_step_distill_v2_lora_rank256_bf16.safetensors` | F-BKP | 2498 | wan2.1 14B | NONE | 1.0 | lightx2v T2V distill v2 | Wan Apache 2.0 | SPEED (Wan) |
| `nicegirls_qwen2512.safetensors` | F-BKP | 590 | qwen_image | nicegirls (in name) | 0.7–1.0 | Character style (step 8000) | Qwen Research (dev) | CANDIDATE |
| `pixel_art_style_z_image_turbo.safetensors` | F-BKP | 170 | zimage | Pixel art style. | 0.7–1.0 | Pixel art (step 2000) | Z-Image (verify) | CANDIDATE (retro) |
| `qwen-360-diffusion-2512-int8-bf16-v2.safetensors` | F-BKP | — | qwen_image_2512 | NONE (t2i 360) | 1.0 | 360 T2I v2 (ProGamerGov, int8-bf16 — GATE B alternative) | MIT (LoRA) / Qwen Research (base) | GATE B (360) — alternative |
| `qwen-cinema.safetensors` (COPY of RUN) | F-BKP | 590 | qwen_image | in elusarca style, a movie still, cinematic | 0.7–1.0 | Cinematic movie-still style (step 3000; RUN + F-BKP = identical copies) | Qwen Research (dev) | CANDIDATE (QI2.1 style) |
| `refcontrol_v2_poses.safetensors` | F-BKP | 166 | flux2_klein_9b | UNKNOWN | — | Reference-control poses (step 300) | FLUX Non-Commercial (dev) | CANDIDATE (pose) |
| `vh5tape-comfyui.safetensors` | F-BKP | 131 | minimax_h3 (fl2va) | UNKNOWN (style LoRA — card) | 1.0 (0.7–1.2; 0.4–0.6 under turbo) | VHS-tape style (fal trainer, rank 32, step 5000; needs non-pruned base) | MiniMax H3 Community | CANDIDATE (retro style) |
| `wan2.1_SCAIL_2_DPO_lora_bf16.safetensors` | F-BKP | 1227 | wan2.1 | UNKNOWN | — | SCAIL-2 DPO (motion) | Wan Apache 2.0 | CANDIDATE (motion) |
| `wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors` | F-BKP | 1227 | wan2.2 14B | NONE | 1.0 | wan2.2 I2V 4-step hi-noise | Wan Apache 2.0 | SPEED (Wan2.2) |
| `wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors` | F-BKP | 1227 | wan2.2 14B | NONE | 1.0 | wan2.2 I2V 4-step lo-noise | Wan Apache 2.0 | SPEED (Wan2.2) |
| `wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors` | F-BKP | 1227 | wan2.2 14B | NONE | 1.0 | wan2.2 T2V 4-step v1.1 hi-noise | Wan Apache 2.0 | SPEED (Wan2.2) |
| `wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors` | F-BKP | 1227 | wan2.2 14B | NONE | 1.0 | wan2.2 T2V 4-step v1.1 lo-noise | Wan Apache 2.0 | SPEED (Wan2.2) |
| `minimax_h3_dmd_ref2va_8step_turbo_pruned.safetensors` | RUN (hardlinked ← handoff kit) | 2180 | minimax_h3_ref2va | NONE | 1.0, **8 steps** | DMD 8-step turbo (distillation) — the 4090 handoff recipe's sampler LoRA (siraxe Exo2Ego stack) | siraxe Exo2Ego handoff (measured 78-min 4090 run) | **IN-USE (A56/A57, QUEUED)** — wired after CodecOPSD+ego, before sage attention |
| `ego_adapter_comfy.safetensors` | RUN (CONVERTED ← handoff kit `ego_adapter.safetensors`, `convert_ego_adapter.py` run ✓) | ~1800 (MB) | minimax_h3_ref2va (token-bank LoRA, 1800 tensors, key shape `blocks.N.(attn.qkv_proj\|attn.out_proj\|mlp.fc1\|mlp.fc2).(default\|body\|lattice)_(down\|up\|scale)` verified) | NONE (token-routed, not prompt-triggered) | 1.0 | Ego-view adapter — per-body-part token banks applied via the pack's `_token_lora_apply` (pack core patch, `*.bak_pre_exo2ego` backups) | siraxe Exo2Ego handoff | **IN-USE (A56/A57, QUEUED)** — via Exo2EgoCodecOPSDLoRA `ego_lora` slot |
| `codecopsd_minimax_h3_ref2va.safetensors` (see also row above) | MAIN (hardlinked into RUN loras too) | 2620 | minimax_h3_ref2va | NONE | 1.0 | CodecOPSD codec-pruning LoRA (alpha 128) — with `Exo2EgoCodecOPSD drop_rate 66` = the 4090 recipe's compression stage (was CANDIDATE) | siraxe Exo2Ego handoff | **IN-USE (A56/A57, QUEUED)** |
| EXO2EGO PACK WEIGHTS (not LoRAs — pack `models/exo2ego/` resolvers) | `models\exo2ego\h3\` (RUN tree) | base 19999 · VAE 2681 · qwen3vl 14960 · sam3 3290 · sam3d-body 2011+664 · moge 1262 · pi3x 5188 MB | — | — | — | siraxe pack geometry/VLM stack (hardlinked zero-copy from the handoff kit + MAIN tree, all 14/14 links verified) | siraxe Exo2Ego handoff | **STAGED (A56/A57)** |

| `H3_Anim2D_Motion_V1_768.safetensors` | RUN (models\loras, HF-LFS-oid sha MATCH) | 90.3 | minimax_h3_fl2va (attn-only r=12, 50 blocks, 768p) | `Anim2D, ` (leading, trailing comma+space) | 1.0 (start_sigma 1.0 → end_sigma 0.75–0.82; 0.82 = cleanest photoreal) | Classic 2D-animation motion — smears, squash-and-stretch, snappy arcs, whip — on H3 photoreal/illustrated (kentskooking, 12-19, 3-phase disentangled recipe, EMA 0.99) | MIT (LoRA) + MiniMax H3 Community (base) | **RUN-READY** (pack `comfyui-minimaxh3-experiments` v0.4.0 installed 12-23 15:4x, 58 nodes live; E4 workflow validated 0/0, 20/20 nodes) |
| `H3_AnimateDiff_V2_768.safetensors` | RUN (models\loras, HF-LFS-oid sha MATCH) | 90.3 | minimax_h3_fl2va (attn-only r=12, 50 blocks, 768p) | `AnimateDiff, ` (leading) | 0.75–0.80 I2V / 1.0–1.5 T2V (start_sigma 1.0 → end_sigma 0.60) | Surreal AnimateDiff morph motion without waxy drift (kentskooking V2, byte-identical to original repo release) | MIT (LoRA) + MiniMax H3 Community (base) | **RUN-READY** (pack v0.4.0 installed 12-23; E5 workflow validated 0/0; E1/E3 slot = subgraph node 31 — 4 Multi-Image-Flow files carry G1 refiner name, bypassed) |
| `H3_i2v_General_AnimateDiff_FLF_768.safetensors` | RUN (models\loras, downloaded 12-23, rc=0) | 295.8 | minimax_h3_fl2va (attn-only, 768p, V1 family) | `animatediff` / `pinkmorph` (OPTIONAL per card) | 1.0 -> 2.0 with first+last frame (card: no sigma guidance — G5) | General first-last-frame motion (kentskooking AnimateDiff V1) | MIT (LoRA) + MiniMax H3 Community (base) | **RUN-READY** (pack installed 12-23; awaiting first author run) |
| `H3_i2v_Single_AnimateDiff_Loop_768.safetensors` | RUN (models\loras, downloaded 12-23, rc=0) | 295.8 | minimax_h3_fl2va (attn-only, 768p, V1 family) | `animatediff` / `pinkmorph` (OPTIONAL per card) | 1.0, single image, "leave prompt empty" (card) | Seamless loop from one image (kentskooking AnimateDiff V1) | MIT (LoRA) + MiniMax H3 Community (base) | **RUN-READY** (pack installed 12-23; awaiting first author run) |
| `Stylized-people_yearbook_000002000…000004500.safetensors` (10 files: 2000/2250/2500/2750/3250/3500/3750/4000/4250/4500) | RUN (models\loras, downloaded 12-23, all rc=0) | 201.9 ea | ideogram-ai/Ideogram-4.6-dev (on disk: `ideogram_4.6_bf16.safetensors` 17,703.4 MB) | card verbatim phrase: `yearbookphotO style, A raw photograph of an exaggerated portrait…` (frontmatter instance_prompt: `yarn art style`) | UNKNOWN (card names no recommended strength — D291; highest-step ckpt = 000004500) | Hyper-realistic exaggerated "weird-people" yearbook portraits (a3xrfgb, trained on `a3xrfgb/MidJourney`) | **ideogram-4-6-non-commercial** — "Commercial use is not permitted" (ads EXCLUDED) | **QUEUED** — Ideogram-4.6 image lane (base on disk); NC use only |
> **No-card files (UNVERIFIED — verify from source before use, D291):** `Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors`, `Qwen-Image-Lightning-4steps-V1.0-bf16.safetensors`, `Qwen-Image-Lightning-4steps-V1.0.safetensors`, `Qwen-Image-Lightning-8steps-V1.0.safetensors`, `qwen-360-diffusion-2512-int8-bf16-v2.safetensors`

---

## C. Production status (as of 12-16)

- **Characters (LOCKED, author 12-16):** `krea2jaisal_v3` (Jaisal) + `krea2zidhan_v3` (Zidhan) — the SECOND-trained set is the canonical one; v2 = superseded. `krea2zidane_v3` = byte-identical copy of zidhan_v3 (same training hash). Face-lock = `krea2_identity_edit_v1_2` (ref_boost 4.0, D023) + `Krea2_Cinematic_Artstyle` @0.7 (D025).
- **H3 cinematic bench (author's 12-15 batch + existing):** Astroburner `Cinema-MH3-V02` (trigger `ASTROCINEMAV01K2T`) = the "cinematic v2"; quality layer = TuTu `H3电影感V2.0` @0.85 + TuTu Official V1.0 (no trigger, 0.7/0.5). Complementary, not competing (style vs stability). **VERDICT 12-17 (A/B/C test, author 16:0x): C = H3电影感V2.0 @0.85 TOP TIER (realistic motion, slightly undertone) · A = Cinema-MH3-V02 @1.0 COMPETING (bright, motion lacks quality, useful in some cases) · B = CinematicMH3-V01 @1.0 = 3rd. Common finding: all 3 outputs slow-mo (15 s canvas + low action density + L6 "slow" wording — H3 R2V node has NO motion parameter, verified object_info) + C-lane plastic look partly inherited from the AI-rendered refs (jaisal_face_lock / jaisal_portrait, beautified-skin aesthetic). NEXT: upscaler trio A8/A9/A10 on 00028.**
- **Upscale lanes (9, all run-ready, testing ON HOLD per author):** B5 = LTX-2.5 `refine-details` (author's #1, all files landed) · B6 = ReCaVSR 2x (0/0 valid) · A1/A2 = `h3_upscale_refiner_int8` · B3/B3b/B4 = pixel-SR (not LoRAs) · B1/B2 = SeedVR2 (parked). Workflows: `workflows/upscale/UPSCALE_*` (9/9, T949 done).
- **Gate B (360):** primary = `flux-2-klein-9B-360-erp-outpaint-lora_V1` (F-BKP, still→360 outpaint, nomadoor) · alternative = `qwen-360-diffusion-2512-int8-bf16-v2` (F-BKP, t2i-360, ProGamerGov, MIT). Both bases local (flux-klein 18.2 GB / qwen_image_2.1 14.2 GB). Copy from F: pending author OK.
- **Licences (verified 12-16, D470):** Krea 2 Community = commercial-friendly ✓ · LTX-2.x Community = commercial+production ✓ (baked into every LTX file) · MiniMax H3 Community = free < $20M + "Powered by MiniMax H3" credit ✓ · Wan = Apache 2.0 ✓ · **dev-only:** Ideogram 4 open weights · Qwen (research) · FLUX.2 klein (non-commercial) → monetised finals via API/licensed route or Krea2/LTX/H3/Wan spine.

## D. Cross-references

- `docs/LoRA_INVENTORY.md` (author, 12-15) — deep per-file analysis of the main tree (62 files).
- `docs/LoRA_DOWNLOADS_2026-12-15.md` (author, 12-16) — the 3-file H3 cinematic batch, Civitai-verified (triggers, strengths, SHA-256).
- Raw reverse-check data: `session_tmp/lora_reverse_check2.json` + `session_tmp/lora_metadata_dump.txt` (this session).

## Qwen4-35B-A3B-Ear.basalt (Streaming Ear adapter pack)
- Location: D:\models\qwen\qwen4\Qwen4-35B-A3B-Ear.basalt
- Size: 4,758,446,288 B (4.43 GiB) - BYTE-EXACT PASS via utilities\smart_download.ps1 (resumed from byte 142802944), downloaded 2026-12-24
- Base: Qwen4-35B-A3B (Qwen3-Omni-30B-A3B-Instruct audio encoder + first 5 thinker layers + trained adapter); HF babybirdprd/Qwen4-35B-A3B-Streaming-Ear, Apache-2.0
- Purpose: makes Qwen4 HEAR audio (audio-text-to-text, transcribe/Q&A) via basalt fork branch qwen4-lora-speech, flag --audio; ~5 GB VRAM, dynamic load/unload. NOT speech generation.
- Trigger/strength: n/a (engine adapter pack, not a LoRA)
- Licence: Apache-2.0
- Status: DOWNLOADED 2026-12-24 (D578). NOT YET TESTED - needs fork build in D:\basalt-audio on port 8113; Malayalam hearing UNMEASURED (docs: English-trained). Gate: transcribe test_S01_L01_clone_0539.wav.

## VNCCS_QI2_PoseStudioV1.safetensors
- Location: E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\loras\QI2.1\VNCCS\VNCCS_QI2_PoseStudioV1.safetensors (copied byte-exact sha256-verified from E:\ComfyUI_windows_portable 12-28; also V1.1/V2 on disk)
- Size: 159,436,408 B (152 MB) - sha256 7273dfd6fe1d41b0...
- Base: Qwen Image 2.1 (bf16 UNET); trigger: pose/character sheet generation; strength 1.0 (used in CH2_GATE1_q21_pose_test / _one / CH2_P1_plate)
- Purpose: CH2 character + plate generation; VNCCS_PoseStudio_QI2.1_REFERENCE.json is pose-transfer i2i (LoadImage ref + pose, 25 steps cfg 1)
- Licence: as published by VNCCS (check repo before redistribution)
- Status: TESTED 12-28 - all 5 poses + 9 assets + 5 plates good

## Watch list — not yet landed (2026-12-31, D603)

- **kentskooking audio-locked lip-sync LoRA — UNRELEASED.** X post 2138320995257643134 (30 Dec 2026): LoRA trained on people singing/speaking with audio locked; arbitrary audio syncs lip movement/facial expression of any gen. Author: "Will release it soon." No file, base, trigger or strength yet — do not use, watch for release. Distinct from the released Motion-Pure V5 AnimateDiff V2 (rows above). If it lands: check base (MiniMax H3?), loader (Bypass?), Malayalam speech fit before any movie use.
- **Ideogram Deforum (node pack, not a LoRA)** — PurzBeats `ComfyUI-Ideogram_Deforum` wrapping SyntaxDiffusion `ideogram-deforum` on Ideogram 4.6. QUEUE row **A63** (PENDING-BUILD, D603). No LoRA file; the "motion" comes from the Deforum flight loop itself. Dreamy/flashback flights only.

## qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors
- Location: E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\loras\ (copied byte-exact sha256-verified from E:\ComfyUI_windows_portable 12-28)
- Size: 1.6 GB - sha256 8F2C818030415C91556623EC55762F31DE6D1B7DD6EEE73B65D1E008FE2C68B9
- Base: Ideogram 4.6 (ideogram_4.6_bf16.safetensors 17.29 GB, sha256 33EFA1039530CD9E1545FD8D169E11C2D68DCAC6988F447B2F4BE53CF7B30D29)
- Purpose: Ideogram46MagicPrompt node for multi-reference image edit (CH2_SH01_ideogram_edit)
- Licence: as published (check repo before redistribution)
- Status: TESTED 12-28 - insert route REJECTED (D585), stack kept for occasional use only