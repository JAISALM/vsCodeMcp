# STORAGE ANALYSIS — E: drive, H3 model inventory, workflow link map (2026-12-03 23:30 IST)

**Author directive (23:2x): "analyze the storage… we dont need qwen 2511 or 2509 or 2512, all we have to keep is qwen 2.1, rest are shelved, permanent cleanup if necessary… focus on our items: which H3 models do we have, any duplicates, thorough in-depth detail, what can be improved, how those models link to the movie project and other ComfyUI work."**

## 1. Drive state

| Drive | Free | Total | Note |
|---|---|---|---|
| C: | 213.1 GB | 494.7 GB | system |
| D: | 101.4 GB | 383.6 GB | models/shorts/remotion |
| **E:** | **4.5 GB** | **983.6 GB** | **both ComfyUI trees — CRITICAL** |
| F: | 2530.8 GB | 3726 GB | archive (`F:\models_bkp` 678 GB model backup + SeedVR2-TensorRT + Writing GGUFs) |

E: went 64.7 → 4.5 GB on 12-03 after the D358 model-unblock copy batch (34 GB old→live).

## 2. Two-tree reality (D281) — the core of everything

- **LIVE tree** = `E:\comfyUi_latest\ComfyUI_windows_portable` — the **only** tree the running `:8188` server resolves models from. **~160 GB** of models.
- **OLD tree** = `E:\ComfyUI_windows_portable` — staging/legacy install. **~650 GB** of models. **The live server CANNOT see any of it.** Any workflow chain that references an old-tree-only model **fails at queue** (proven: the Krea2/H3-image profile lanes, D358).
- So "do we have model X" = only true if X is in the LIVE tree.

## 3. LIVE tree inventory (what the running server actually has, ~160 GB)

**H3 stack (film video + profile image):**
| File | GB | Role |
|---|---|---|
| `minimax_h3_image_pruned_int8_convrot` | 19.54 | H3 IMAGE UNET (profile LANE E, image plates) |
| `minimax_h3_ref2va_pruned_int8_convrot` | 19.53 | H3 VIDEO UNET (film R2V) |
| `qwen3vl_32b_minimax_h3_nvfp4_awq` (text_enc) | 14.61 | H3 CLIP (both) |
| `minimax_h3_t1_image_vae_step1597` | 4.85 | H3 image VAE |
| `minimax_h3_image_vae_fp16` | 1.09 | H3 image VAE (fp16) |
| `minimax_h3_ref2v_turbo_4step_v0.1` (loras) | 1.82 | H3 video speed distillation |
| `Style_transfer_v1.1_AIToolkit_step1600` (loras) | 0.04 | H3 style-transfer (plasm0-find, trigger `Styl3_transf3r`) |

**Krea2 stack (film character faces + profile lane B):** `krea2_turbo_fp8_scaled` 12.24 · `krea2_lineart_v1_fp16` 0.05 · `Typnosis_Krea2` 0.43 · `Krea2_Cinematic_Artstyle` 0.11 · `ig_tiktok_aesthetic_h3` 0.29.

**Qwen Image 2.1 stack (profile lanes A/D + chain C's successor) — the ONLY Qwen image gen we keep per author:** `qwen_image_2.1_bf16` 13.25 · `qwen3vl_8b_int8_convrot` 8.71 (CLIP) · `qwen_image_2.1_vae_bf16` 0.63 · `qwen3.5_9b_qwen_image_2.1_pe_i2i.int8_convrot` 8.82 (PE) · `Qwen-Image-2.1-PE-I2I.Q4_K_M.gguf` 5.24 + `mmproj-bf16` 0.86.

**Support (film pipeline, all live):** ControlFoley SFX `controlfoley.pth` 10.52 · Qwen3-TTS-12Hz-1.7B-CustomVoice 3.57 (D345 voice A/B) · SeedVR2 upscaler 7b-sharp 15.35 + 3b 3.16 + VAEs (18.97 total) · SDPose `sdpose_wholebody_fp16` 1.79 · Gemma4 CLIP 6.42 (writer) · `qwen_2.5_vl_7b_fp8` 8.74 · `qwen3vl_4b_fp8` 4.88 · `qwen_image_vae` 0.24.

## 4. OLD tree inventory (~650 GB) — classified

### 4a. PURE DUPLICATES of live files (identical name+size; live copies verified by the 12-03 copy batches) — **~150 GB, zero risk to delete**

h3 image 19.54 · h3 ref2va 19.53 · nvfp4_awq 14.61 · h3 image vae 1.09 · ref2v turbo 4step 1.82 · krea2 turbo fp8 12.24 · krea2 lineart 0.05 · Typnosis 0.43 · Cinematic 0.11 · ig_tiktok 0.29 · qwen 2.1 UNET 13.25 · qwen3vl_8b_int8 8.71 (×2: clip copy AND text_enc copy) · qwen3.5_9b PE 8.82 · qwen_2.5_vl_7b 8.74 · qwen3vl_4b 4.88 · gemma4 6.42 · seedvr2 7b 15.35 + 3b 3.16 + ema_vae 0.47 (the whole old SEEDVR2 folder 15.81 is duplicated) · sdpose 1.79 · qwen_image_vae 0.24 · krea2RealVae 0.47 · `sam_3d_body_dinov3_bf16 (1)` 2.64 (duplicate of its own sibling in `checkpoints\`).

### 4b. QWEN OLD-GEN (AUTHOR: shelved, keep only 2.1) — **39.1 GB → permanent cleanup authorized**

| File | GB | Referenced by |
|---|---|---|
| `diffusion_models\qwen_image_edit_2511_bf16` | 38.05 | `malabar_baller_profile_design.json` chain C + `malabar_baller_profile_restyle_qwen.json` (both superseded by the 2.1 lanes) |
| `loras\Qwen-Image-Edit-2511-Lightning-4steps-V1.0` | 0.79 | — (none) |
| `loras\qwen-image-edit-2511-multiple-angles-lora` | 0.27 | — (none) |

**No 2509/2512 UNETs exist in either E: tree.** The 2512/2509 files (`qwen_image_2512` bf16 38 + fp8 19 · `Qwen-Image-Edit-2509-Q8` GGUF 20 · 2512 Lightning/Wuli/360 LoRAs ≈ 77 GB total) live in `F:\models_bkp` — F: has 2.53 TB free, so they're already "shelved" with zero pressure; optional future cleanup, not urgent.

### 4c. H3 model family — the full picture (author's specific question)

**What we have across both trees:**

| Model | GB | Tree | Status |
|---|---|---|---|
| `minimax_h3_image_pruned_int8` | 19.54 | BOTH | duplicate |
| `minimax_h3_ref2va_pruned_int8` | 19.53 | BOTH | duplicate (film video UNET) |
| `minimax_h3_fl2va_pruned_int8` | 19.53 | OLD | **referenced by 6 film workflows** (behavior jaisal/zidhan, face_refine, doodle ×3, fly_camera ×2) |
| `minimax_h3_fl2va_int8` (full, unpruned) | 31.7 | OLD | not referenced — superseded by the pruned version |
| `minimax_h3_ref2va_pruned_fp8_scaled` | 19.52 | OLD | not referenced — fp8 quant of the live UNET |
| `viggle_remake_swap_pruned_int8` | 19.53 | OLD | **KEEP — author: "i know we need viggle"** (character swap/remake) |
| `viggle_remake_edit_pruned_int8` | 19.53 | OLD | **KEEP — same** |
| `Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8` (+ `v2_int8`) | 19.53 + ? | OLD | referenced by `h3_facefix_pose_test` + `PixelAI_H3_FaceFix` |
| `fasth3_omniref_8step_pruned_int8` | 20.69 | OLD | referenced by 2 doodle workflows |
| `fastvideo_fasth3_8step_v2_pruned_int8` | 20.61 | OLD | not referenced |
| `fasth3_omniref_qad_nvfp4_comfy` | 12.83 | OLD | not referenced |
| hyperflow ×2 (`ref2va`/`fl2va` 14b-int8) | 30.21 | OLD | not referenced |
| hyperflow 8step LoRA | 2.6 | OLD | not referenced |
| `pika_h3_flex_{ref2va_v1, turbo_8step_hd}` | ~3.64 | OLD | referenced by `h3_facefix` + `PixelAI_H3_FaceFix` |
| ditto ×3 (`global`, `global_style`, `sim2real`) | 17.04 | OLD | not referenced |
| h3 turbo/speed LoRAs ×5 (ref2v/fl2v 4-step/8-step/768p) | 9.1 | OLD | not referenced (only the 4step ref2v is live) |
| `fl2v_lightx2v_turbo_4step_v0.1` | ? | OLD | referenced by 3 behavior/face workflows |
| character-swap LoRAs (v1.0/v1.1/pro4500/1.5) + Person-Remover + facial-realism + art_is_explosion | ~1.9 | OLD | not referenced |
| `taomate_3step_lora` + `lms_v1.0_r64` | 2.31 | OLD | taomate referenced by fly_camera ×2 |
| `minimax_h3_fun_controlnet_union_pruned` | 2.14 | OLD | not referenced |
| `minimax_h3_video_vae_fp16` / `_int8_convrot` | 4.85 / 2.62 | OLD | **referenced by 10 film H3 workflows — THE FILM VIDEO VAE** |
| `minimax_h3_audio_vae_fp32` | 0.56 | BOTH | duplicate |
| `fast_h3_vae_noncausal_24l` | 6.03 | OLD | not referenced |
| `qwen3vl_32b_minimax_h3_int8_convrot` (CLIP int8) | 25.28 | OLD | **superseded** — poster_ab re-pointed to live `nvfp4_awq` (D358) |
| `Qwen3-VL-32B-Instruct-MiniMax-H3-L0-49` Q4 gguf + mmproj | 16.13 | OLD | not referenced (live CLIP = nvfp4_awq) |
| `minimax\Background Replace v3` | 1.78 | OLD | not referenced |

**Krea2 family (OLD-only unless marked):** `krea2_raw_bf16` 24.48 (**referenced by `krea2_i2i_ref_plate` — film i2i ref plates**) · `krea2_turbo_bf16` 24.48 (not referenced; fp8 is live) · `Krea2Realism_V1` 12.24 (not referenced) · `Krea2-realism-V2` 1.46 (**referenced by 8 workflows: film i2i_ref_plate, t2i_char1_kit, t2i_face_34, t2i_env_cine, t2i_env_pilot5, t2i_flat + 2 profile files**) · `krea2_identity_edit_v1_2` 1.7 (**film face-lock, D023 — used in unsaved UI graphs**) · character LoRAs `krea2jaisal_{v2,v3}` + `krea2zidhan_{v2,v3}` + `krea2zidane_{v2,v3}` 1.46 ×6 = 8.76 (**film characters D137 — unsaved UI graphs**) · `famegrid_spicy` 1.46 (2 film t2i workflows) · `krea2_turbo_lora_rank_64` 0.44 (`krea2_i2i_ref_plate`) · darkbrush 0.44 · opencast 0.21 · snofs 0.04 · krea2fp_v2 0.22 · RawGirlV3 0.38 · gemma-3-12b LoRA 0.59 · flux-klein LoRAs 0.93 · Iyo-Sumiv 0.04.

**flux-2-klein-9b** 16.91 + `kv-fp8` 9.14 (OLD) — **referenced by NO saved workflow** — unused in our work.

**Other (OLD):** `qwen3.5_9b_int8_convrot` + `qwen3.5_9b_w4a8_gptq` (CLIP, `rea_breakdown` ×2 + `h3image_t2i_env_pilot_vyrekai`) · `qwen_3_8b_fp8mixed` 8.07 (unused) · `qwen3vl_8b_fp8_scaled` 9.86 (unused) · `sam3.1_multiplex_fp16` 1.63 (2 film facefix workflows) · `sam_3d_body_dinov3` 2.64 (unused in saved) · `depth_anything_3` 1.24 + `moge_2` 0.62 (unused) · `Florence-2-PromptGen-v2` 3.07 (unused) · `linear_branch` 2.15 · `turbo\adapter_model` 0.79 · `rt_detr` detection 0.35.

## 5. The movie-project link map (what runs what)

| Film/pipeline stage | Models | Tree | Runnable on live `:8188`? |
|---|---|---|---|
| H3 video shots (behavior/face/fly/doodle — 14 saved workflows) | `fl2va_pruned` UNET · `video_vae_fp16/int8` · `fl2v_lightx2v` LoRA · `fasth3_omniref` · `Singularity` · `pika_flex` · `sam3.1` · `taomate` | **ALL OLD-ONLY** | **NO — every chain fails at queue** |
| Krea2 character faces / ref plates (5 saved workflows) | `krea2_raw_bf16` · `Krea2-realism-V2` · `famegrid` · `turbo_lora_rank64` · `wan_2.1_vae` | **OLD-ONLY** | **NO** |
| REA breakdown (`rea_breakdown` ×2) | `qwen3.5_9b_int8` · `qwen3.5_9b_w4a8` CLIPs | OLD-ONLY | **NO** |
| H3 image plates (profile, future film stills) | h3 image UNET + nvfp4_awq CLIP + t1 image VAE + turbo 4step | LIVE ✓ | YES |
| Krea2 new t2i character gen | `krea2_turbo_fp8` + lineart/Typnosis/cinematic LoRAs | LIVE ✓ | YES |
| Qwen 2.1 image gen (profile lanes A/D) | 2.1 UNET/CLIP/VAE/PE/GGUF | LIVE ✓ | YES |
| SFX (ControlFoley) · TTS voice · SDPose · SeedVR2 upscaling · style-transfer LoRA | all live | LIVE ✓ | YES |

**THE GAP (biggest "what can be improved"): the film's VIDEO + Krea2-face pipeline is not runnable on the live server at all** — all its models sit in the old tree the server never reads. The 14 film H3-video workflows + 5 Krea2-face workflows + 2 REA workflows are effectively dead on `:8188` until their models are mirrored live. (They presumably ran on the old server pre-11-28.)

## 6. Improvement plan (in execution order)

**Phase 1 — delete pure duplicates from the old tree: ~150 GB freed, zero risk** (live holds identical verified copies; the old copies are the ones we copied FROM).
**Phase 2 — delete Qwen old-gen (author-authorized): 39.1 GB** (the 38.05 GB 2511 edit UNET + 0.79 Lightning + 0.27 multiple-angles LoRAs). Design chain C + restyle_qwen become permanently dead — correct per author (2.1 lanes supersede them).
→ After Phases 1–2: **E: free ≈ 194 GB.**

**Phase 3 — MIRROR the film-critical set OLD→LIVE (the real fix for the film gap):** `video_vae_fp16` 4.85 + `video_vae_int8` 2.62 + `fl2va_pruned` 19.53 + `Krea2-realism-V2` 1.46 + `krea2_identity_edit_v1_2` 1.7 + character LoRAs ×6 8.76 + `krea2_raw_bf16` 24.48 (referenced by `krea2_i2i_ref_plate`) ≈ **63.4 GB** → the film's saved workflows become runnable on `:8188`. (Cheaper alt: mirror only video_vae + fl2va + Krea2-realism-V2 + identity = 28.3 GB and leave raw_bf16/character-LoRAs on old-tree until needed.)

**Phase 4 — author-call H3 variant cleanup (each re-downloadable from HF):**
- **KEEP (author): `viggle_remake_{swap,edit}` = 39.06 GB.**
- Not-referenced, safe to delete: `fl2va_int8` full 31.7 · `ref2va_fp8` 19.52 · `fastvideo_fasth3` 20.61 · `fasth3_omniref_qad_nvfp4` 12.83 · hyperflow 30.21+2.6 · ditto 17.04 · int8 CLIP 25.28 (superseded) · Qwen3-VL-32B gguf 16.13 · turbo-LoRA pack 9.1 · character-swap LoRAs 1.9 · `fast_h3_vae` 6.03 · fun-controlnet 2.14 · lms 1.15 · Background-Replace 1.78 ≈ **207 GB**
- Referenced-by-dead-workflows (delete = those experiments die unless re-downloaded): `fasth3_omniref` 20.69 · `Singularity` ×2 ~39 · `pika_flex` 3.64 · `sam3.1` 1.63 · `taomate` 1.16 · `fl2v_lightx2v` ? ≈ **66 GB**
- Krea2 unused: `krea2_turbo_bf16` 24.48 · `Krea2Realism_V1` 12.24 · darkbrush 0.44 · opencast 0.21 · flux-2-klein pair 26.05 · misc LoRAs ~2.9 ≈ **66 GB**

**Phase 5 (optional, later): F: archive cleanup** — `F:\models_bkp` 2512/2509/2511 set ≈ 77 GB + Wan2.2 310 GB + LTX 97 GB (parked per D357) — F: has 2.5 TB free, so only if it ever fills.

**Totals:** Phases 1+2 = ~189 GB (E: → ~194 GB) · + Phase 4-unused = ~460 GB (E: → ~465 GB) · Phase 3 mirror then consumes ~63 GB (E: → ~400 GB worst case). **No phase touches F:, D:, or the live tree.**

## 7. Standing rules honored

- No deletions executed yet — **author confirms each phase's destination before any removal** (D358 standing rule; Phase 2 is pre-authorized "permanent cleanup if necessary", Phases 1/3/4 await GO).
- `viggle` = KEEP (author). Qwen 2.1 stack = the only Qwen image-gen kept.
- Identity of duplicate copies verified by the 12-03 copy-batch records (size-exact + successful copy); a hash spot-check of the top-3 duplicates (h3 image/ref2va/nvfp4_awq) can be run before Phase 1 if wanted (~2 min).
