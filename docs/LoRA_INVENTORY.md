# LoRA Inventory — grouped

**Folder:** `E:\ComfyUI_windows_portable\ComfyUI\models\loras` (shared models path — both ComfyUI trees read from here; live server hot-lists new files, no restart)
**Count:** 62 LoRA files (53 classifiable + 2 unverified + 7 non-LoRA files)
**Built:** 2026-12-15 — from the folder listing + each file's own safetensors `__metadata__` (`ss_base_model_version` = the authoritative base, baked in at training; `ss_output_name` = author's training name). Sizes in MB (decimal, as shown in the ComfyUI dropdown).
**Live check:** all 62 were listed by `:8188` `LoraLoaderModelOnly` on 2026-12-15 (83 total incl. duplicates the server also serves).

> **How to read:** *base* = which model family the LoRA was trained for (from file metadata, not the filename). *T* = tensor count (architecture fingerprint). A LoRA only works on the base it was trained for — Krea2 LoRAs do not work on H3 and vice versa.

---

## 1. KREA2 — image model (base `krea2`)

### Style / aesthetic

| File | MB | trained | role / notes |
|---|---|---|---|
| `Krea2_Cinematic_Artstyle.safetensors` | 114 | step 1000 (Cinema_Artstyle) | **Wired in the identity pipeline @ 0.7 (D025)** — the moody cinematic look; tune 0.5–1.0 |
| `krea2_cinematic_photography.safetensors` | 228 | step 1200 | cinematic photography style |
| `krea2_darkbrush.safetensors` | 469 | — | dark brush-stroke style (the "angular brush" look from the ch1 work) |
| `dramatic_dark_lighting_krea2.safetensors` | 228 | step 2160 | dramatic dark lighting |
| `krea2_opencast_v1.safetensors` | 228 | — | OpenCast look (podcast/casual frame) |
| `krea2_lineart_v1_fp16.safetensors` | 58 | — | line art (default LoRA in the profilepic doodle workflow) |
| `Krea2-realism-V2.safetensors` | 1562 | step 2000 (V1_copy) | realism (profilepic KiArostami variant @ 1.0) |
| `RawGirlV3.safetensors` | 403 | — | realism style (krea2 layout, 768 T) |
| `famegrid_spicy_3167060.safetensors` | 1562 | step 4200, ep 42 (famegrid discord) | NSFW style set (krea2 layout) |
| `snofs_krea_v1_nostrip.safetensors` | 42 | step 17500 (snofs_krea) | txtfusion-layout krea2 variant (96 T — different arch slice) |
| `krea2fp_v2_ep64.safetensors` | 234 | — | krea2 layout, role unverified (name suggests face/fine-pair v2) |

### Character — author's cast (his own trainings, step 5000 / epoch 249)

| File | MB | trained | role |
|---|---|---|---|
| `krea2jaisal_v2.safetensors` | 1562 | step 5000 | **Jaisal** (char1 — wavy hair, black tee) |
| `krea2jaisal_v3.safetensors` | 1562 | step 5000 | **Jaisal** v3 |
| `krea2zidhan_v2.safetensors` | 1562 | step 5000 | **Zidhan** (char2 — top bun, white tee) |
| `krea2zidhan_v3.safetensors` | 1562 | step 5000 | **Zidhan** v3 (metadata says `krea2zidaneV3` — author's config copy-paste) |
| `krea2zidane_v3.safetensors` | 1562 | step 5000 | Zidane v3 (third character / spelling variant) |

### Identity / utility

| File | MB | trained | role / notes |
|---|---|---|---|
| `krea2_identity_edit_v1_2.safetensors` | 1828 | — | **Wired: identity pipeline v1.2 (D023)**, ref_boost 4.0 — locks the face across the reference set |
| `Typnosis_Krea2.safetensors` | 457 | step 4750 (v2) | typography (channel-name compositing, profile-pic work) |
| `PornMaster_Low_Resolution_Slider_Krea2_V1.safetensors` | 28 | step 100 | low-res slider (strength dial) |

### Speed (turbo)

| File | MB | role |
|---|---|---|
| `krea2_turbo_3step_rank_64_lora_comfyui.safetensors` | 438 | 3-step turbo distillation |
| `krea2_turbo_lora_rank_64_bf16.safetensors` | 469 | turbo rank-64 bf16 (+ `.rgthree-info.json` sidecar) |

---

## 2. MINIMAX H3 — video model (base `minimax_h3` / `minimax_h3_ref2va`)

### Cinematic / style

| File | MB | trained | role / notes |
|---|---|---|---|
| `Cinema-MH3-V02_000010000.safetensors` | 155 | **step 10000, ep 5** (Cinema-MH3-V02) | **Astroburner v2 — the paid one, landed free 12-15** (HF mirror `poopooness/H3-Loras`, SHA-size + metadata verified). Trigger `ASTROCINEMAV01K2T` at description start. 1,852-caption training + camera-position categories · **VERDICT 12-17 (author): COMPETING FOR TOP TIER — bright, motion lacks quality, useful in some cases** (A lane) |
| `CinematicMH3-V01.safetensors` | 155 | step 3000, ep 2 | **Astroburner v1** (free original, same trigger). v2 = expanded training of the same recipe · **VERDICT 12-17 (author): 3rd — not top tier** (B lane) |
| `H3电影感V2.0.safetensors` | 155 | step 4500 (H3一致性) | **TuTu_1018 Cinematic V2** — quality/stability LoRA (plastic-look, limb, auto-cut, long-take, streaking fixes). **No trigger, rec 0.85**. Most popular of the family (11.4k dl). SHA-verified = Civitai 2890588 · **VERDICT 12-17 (author): TOP TIER — LOCKED as style LoRA for next phase** (realistic motion, slightly undertone color) (C lane, video 00028) |
| `minimax_h3_cinematic_V1.0_official_no_tensor_errors.safetensors` | 310 | 电影质感融合 原融合80加22750占20 | **TuTu Official V1 — pruned+unpruned-compatible** (剪枝与非剪枝通用). No trigger, 0.7 std / 0.5 high-motion. SHA-verified 12-15 |
| `minimax_h3_cinematic_V1.0_official_full.safetensors` | 619 | same recipe, 516 T (+adaln) | **TuTu Official V1 — full file** (larger variant, same LoRA). SHA-verified 12-15 |
| `Style_transfer_DS_step1080.safetensors` | 155 | — | style transfer (H3 layout, `default.weight` variant) |
| `Style_transfer_v1.1_AIToolkit_step1600.safetensors` | 38 | step 1600 | style transfer v1.1 (ai-toolkit) |
| `ig_tiktok_aesthetic_h3_lora_v1_500.safetensors` | 310 | step 500 (relim_h3_lora_v1) | IG/TikTok social aesthetic |
| `dr0nesh0t_aerial_flyover_000000500_H3.safetensors` | 155 | step 500 | aerial / drone flyover shots |

### Character swap / fusion

| File | MB | trained | role |
|---|---|---|---|
| `minimax_h3_character_swap_v1.0_ref2va_r64_gl.safetensors` | 620 | step 2000 | character swap v1.0 (r64) |
| `minimax_h3_character_swap_v1.1_ref2va_fro.safetensors` | 80 | — | character swap v1.1 |
| `h3_character_swap_v1.5.safetensors` | 155 | step 1000 (v2_train_20261013_01) | character swap v1.5 (trained 2026-10-13) |
| `h3_character_swap_pro4500_1000.safetensors` | 155 | step 1000 | character swap pro (4500-step lineage) |
| `h3i_fusion_v0.1.safetensors` / `v0.2` / `v0.3` | 155 ea | — | H3i fusion v0.1–0.3 (progression series) |
| `h3i_fusion_lineart_v0.1.safetensors` | 155 | — | H3i fusion, lineart variant |
| `h3i_test_selfie_1112_ep7_0.3383.safetensors` | 310 | ep 7 (test 11-12) | selfie test fusion (ep7 checkpoint) |

### Quality / effects

| File | MB | trained | role |
|---|---|---|---|
| `minimax-h3-facial-realism-closeup-cp2000.safetensors` | 74 | — | facial realism, closeups (200 T pruned layout) |
| `H3-Person-Remover-V1.safetensors` | 155 | step 2000 (h3_mixed_B_resume1500_to2000) | person remover (crowd cleanup) |
| `mvmt_h3_lora_v1_500.safetensors` | 310 | step 500 (mvmt_h3_lora_v1) | **Better Human Motion** (AdaptiveVision, 22.6k dl) — motion quality |

### Speed (turbo / flow)

| File | MB | role |
|---|---|---|
| `minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors` | 1956 | FL2V turbo 4-step 768p |
| `minimax_h3_fl2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors` | 1956 | FL2V turbo 8-step 768p |
| `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` | 1956 | FL2V turbo 8-step (non-768p) |
| `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors` | 1956 | REF2V turbo 4-step v0.1 |
| `minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors` | 1956 | REF2V turbo 8-step v1.0 768p |
| `minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16.safetensors` | 1956 | REF2V turbo 8-step **v1.1** (newest of the ref2v set) |
| `minimax_h3_hyperflow_8step_v1.0.safetensors` | 2795 | HyperFlow 8-step (B-lane of the A/B tests — identity held, slower) |
| `minimax_h3_turbo_v4_step600_ema_pruned_comfyui.safetensors` | 620 | turbo v4 step600 EMA pruned |

### H3 image mode (full-model-size LoRAs)

| File | MB | role |
|---|---|---|
| `codecopsd_minimax_h3_image.safetensors` | 2620 | H3 **image** mode LoRA (codecopsd) |
| `codecopsd_minimax_h3_ref2va.safetensors` | 2620 | H3 ref2va mode LoRA (codecopsd) |

---

## 3. H3 ECOSYSTEM — other trainers, H3 architecture (bigger adapters)

| File | MB | source | role |
|---|---|---|---|
| `pi_h3_2step_dwd_adapter_int8_convrot.safetensors` | 2192 | Lakonik `pi-H3` (HF) | pi-H3 **2-step DWD adapter** (int8 convrot; weight_scale tensors) — the "pi" speed lane |
| `pika_h3_flex_ref2va_comfy_bf16.safetensors` | 1956 | Pika-Labs `Pika-H3-Flex` (HF) | Pika H3 Flex ref2va base |
| `pika_h3_flex_turbo_4step_ref2va.safetensors` | 3912 | Pika-Labs (HF) | Pika H3 Flex **turbo 4-step** (the big speed lane) |

---

## 4. FLUX2 KLEIN 9B — image model (base `flux2_klein_9b`)

| File | MB | trained | role |
|---|---|---|---|
| `bfs_head_v1_flux-klein_9b_step3500_rank128.safetensors` | 662 | step 3500 (head_swap) | **head swap** (bfs, rank 128) |
| `Flux2-Klein-9B-consistency-V2.safetensors` | 331 | step 12000, ep 77 | consistency V2 (identity/face consistency) |

---

## 5. QWEN-IMAGE — image model

| File | MB | role |
|---|---|---|
| `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors` | 849 | Qwen-Image-Edit-2511 Lightning **4-step** |
| `qwen-image-edit-2511-multiple-angles-lora.safetensors` | 295 | multiple-angles edit LoRA |

---

## 6. LLM LoRAs — text models, NOT image LoRAs (kept in the same folder)

| File | MB | base (inferred from layout) | role |
|---|---|---|---|
| `qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors` | 1680 | Qwen3-VL 8B (text_encoders layout) | "magic prompt" expansion LoRA (Ideogram 4.6 style prompts) |
| `gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors` | 628 | Gemma-3-12B (text_encoders layout) | abliterated (uncensored) rank-64 — general LLM fine-tune |

---

## 7. UNVERIFIED — base not provable from metadata (check before wiring)

| File | MB | evidence | note |
|---|---|---|---|
| `IG46_FUSION_v0.1.safetensors` | 85 | 340 T, `diffusion_model.layers.N.attention` layout | layout ≠ H3/Krea2/Flux/Qwen (Mochi-like) — **base unknown until used**; name suggests an IG-46 fusion |
| `krea2fp_v2_ep64.safetensors` | 234 | krea2 layout, 792 T | almost certainly Krea2 (layout matches) but role/trigger not recorded |

---

## 8. Non-LoRA files (leave or tidy as you like)

| File | note |
|---|---|
| `config.json` | 0 B — placeholder/junk |
| `put_loras_here` | 0 B — ComfyUI placeholder |
| `Iyo-Sumiv_10_trigger_words.txt` | trigger words for the **Iyo-Sumiv_10** LoRA — the LoRA itself is NOT on disk (only the notes file) |
| `krea2_identity_edit_v1_2.sha256` | hash sidecar of the identity-edit LoRA |
| `krea2_turbo_lora_rank_64_bf16.safetensors.rgthree-info.json` | rgthree info sidecar |
| `animatediff_motion_lora/` (empty dir) | legacy empty folder |
| `loras_backup/` (empty dir) | empty backup folder |

---

## Quick facts for the cinematic bench (current project)

- **Style/cinematography (needs trigger):** Astroburner `Cinema-MH3-V02` (paid, free-landed) + `CinematicMH3-V01` — trigger `ASTROCINEMAV01K2T` at description start · **VERDICT 12-17: V02 = COMPETING (bright, motion quality) · V01 = 3rd.**
- **Quality/stability (no trigger):** TuTu `H3电影感V2.0` @ 0.85 (most popular, newest) + the two Official V1 files @ 0.7 (0.5 in high motion) · **VERDICT 12-17: H3电影感V2.0 @0.85 = TOP TIER (author) — LOCKED as the style LoRA; winner output 00028 = source for the upscaler trio (A8/A9/A10).**
- **Speed lanes:** H3 turbo 4/8-step (fl2v + ref2v), HyperFlow 8-step, turbo_v4 pruned, pi-H3 2-step, Pika Flex turbo 4-step.
- **Character lock (Krea2 image lane):** `krea2jaisal_v3` / `krea2zidhan_v3` + `krea2_identity_edit_v1_2` (ref_boost 4.0) + `Krea2_Cinematic_Artstyle` @ 0.7 — the proven ch1/ch3 reference-image pipeline (D023/D025).
- **Size classes (H3):** ~155 MB = rank-64 recipe · ~310 MB = rank-128/fuller · ~620 MB = large/full · ~1.9 GB = turbo with extra params.
