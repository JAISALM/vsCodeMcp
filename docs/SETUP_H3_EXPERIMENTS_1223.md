# SETUP — H3 Experiments + Ideogram-4.6 Lane (2026-12-23)

**Author dispatch 12-23 14:2x:** "start downloading this lora ... and download the workflows and setup md file along with all the details" — this file is that setup doc.
**Full research evidence (serial agents, D554-compliant):**
- `session_tmp/zuanfilm_emulsion_research_1223.md` (slot 1, 14/14 fetches, 0 failures)
- `session_tmp/kentskooking_h3_research_1223.md` (slot 2, 12/12 fetches, 0 failures)

---

## 1. WHAT LANDED TODAY (all verified on disk, D291)

**LoRAs → `E:\ComfyUI_windows_portable\ComfyUI\models\loras\`** (download log `session_tmp/downloads_1223_1430.log`, every file rc=0):

| File | Size | Verify |
|---|---|---|
| `H3_i2v_General_AnimateDiff_FLF_768.safetensors` | 295.8 MB | rc=0, header `{"__metadata__":{"training_info"...` ✓ |
| `H3_i2v_Single_AnimateDiff_Loop_768.safetensors` | 295.8 MB | rc=0 ✓ |
| `Stylized-people_yearbook_000002000 … 000004500.safetensors` (10 files) | 201.9 MB ea | all rc=0 ✓ |

**Workflows → `D:\models\vsCodeMcp\workflows\third_party\` + T949 UI copy 7/7 Test-Path True:**
- `kentskooking_motion\` — `H3_Multi_Image_Flow.json` (20n) · `H3_Multi_Image_Flow_Audio_Reactive.json` (25n) · `H3_Multi_Image_Flow_Auto_Prompt.json` (22n) · `H3_Anim2D_Lora_Basic_Workflow.json` (16n)
- `kentskooking_animatediff\` — `H3_Multi_Image_Flow.json` (18n, older copy — no StyleAnchor) · `H3_Multi_Image_Flow_Auto_Prompt.json` (20n) · `example_workflow_h3_animatediff_lora.json` (17n)
- All 7 JSON-parse clean (node counts above).

**Already on disk from 12-19/12-20 (no re-download):** `H3_AnimateDiff_V2_768.safetensors` + `H3_Anim2D_Motion_V1_768.safetensors` (90.3 MB ea, LORA_LOOKUP cards exist) + the 4 motion workflows (queue row A61).

---

## 2. MODEL STACK (from the 7 workflow files — ALL on disk except where noted)

| Role | File | On disk |
|---|---|---|
| UNET | `minimax_h3_fl2va_pruned_int8_convrot.safetensors` (19,998.9 MB) | ✓ |
| CLIP | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (type `minimax`) | ✓ |
| Video VAE | `minimax_h3_video_vae_int8_convrot.safetensors` | ✓ |
| Audio VAE | `minimax_h3_audio_vae_fp32.safetensors` | ✓ |
| Turbo LoRA (all 7 files) | `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` (1,865.6 MB) @1.0, σ 1→0 | ✓ |
| Kijai refiner (all 7 files, **bypass=True**) | `minimax_h3_open_regenerate_2k_refiner_rank_16_bf16.safetensors` @0.6, σ 0.78→0, blocks 25+ MLP | **MISSING** — no breakage (bypassed); optional polish |

`MiniMaxH3SigmaShift` video 12 / audio 2 (E5 file: 12/3) · `CreateVideo` 24 fps sRGB.

---

## 3. KENTSKOOKING EXPERIMENTS (pack `comfyui-minimaxh3-experiments`, MIT, 31★, pushed 12-21)

**LoRA loaders live SUBGRAPH-INTERNAL** (subgraph `daf6f575-…` "H3 Flow Continuation Sampler") — set them there, not on the instance (D019 rule).

| # | Technique | Workflow (local) | LoRA + slot | Params / seed |
|---|---|---|---|---|
| E1 | 8-image seamless continuous FLF flow loop (Diffusion-Forcing sampler, context_frames 22, loop_all) | `kentskooking_motion\H3_Multi_Image_Flow.json` | `H3_AnimateDiff_V2_768` @0.78, σ 1.0→0.60 (node **31**) | 8 keyframe images, `cycles=22`, trigger `AnimateDiff, ` |
| E2 | Audio-reactive beat-driven loop (envelope LoRA 1.0→2.5 on beats + audio CFG 2.5) | `kentskooking_motion\H3_Multi_Image_Flow_Audio_Reactive.json` | `H3_Anim2D_Motion_V1_768` @0.0 static (node 31) + `H3ExperimentsAudioEnvelopeLoRA` (node **397**) | 4 keyframes, `cycles=4` → "408-frame / 17s seamless loop" |
| E3 | Gemini auto-prompt per-transition (Gemini 3.8 Flash LOW via API credits, or FLFBatchAPI w/ own key) | `kentskooking_motion\H3_Multi_Image_Flow_Auto_Prompt.json` | same as E1 (node 31) | nodes 334/335 top-level, bypassed by default |
| E4 | Anim2D single-clip (squash-and-stretch, smears) | `kentskooking_motion\H3_Anim2D_Lora_Basic_Workflow.json` | `H3_Anim2D_Motion_V1_768` @1.0, σ 1.0→0.82 (node **15**) | 107f, 3:4 0.4MP, `I2V - Surreal (shift 7)` 8 steps, seed **447604160544858** |
| E5 | AnimateDiff V2 single-clip (surreal morph) | `kentskooking_animatediff\example_workflow_h3_animatediff_lora.json` | `H3_AnimateDiff_V2_768` @1.0 (top node **48**, 2-value widget form) + turbo @1.0 (top node **3**) | 21:9 992×416, 124f (5.17s), `T2V - Safest (shift 8, denoise 0.85)`, seed **907947809287202** |

**LoRA cards (4 kentskooking files on disk):**

| LoRA | Family | Trigger (exact) | Strength (card) | Does |
|---|---|---|---|---|
| `H3_AnimateDiff_V2_768` (90.3 MB) | V2 | `AnimateDiff, ` (leading) | 0.75–0.80 I2V / 1.0–1.5 T2V, σ 1.0→0.60 | surreal morph motion, no waxy drift |
| `H3_Anim2D_Motion_V1_768` (90.3 MB) | V1 | `Anim2D, ` (leading) | 1.0, σ 1.0→0.82 (0.82 = cleanest photoreal) | classic 2D smear/squash-and-stretch |
| `H3_i2v_General_AnimateDiff_FLF_768` (295.8 MB, NEW) | V1 | `animatediff`/`pinkmorph` **optional** (card) | 1.0→2.0 with first+last frame (no σ guidance — card silent) | general FLF motion |
| `H3_i2v_Single_AnimateDiff_Loop_768` (295.8 MB, NEW) | V1 | same optional | 1.0, single image, "leave prompt empty" (card) | seamless loop from one image |

**PACK STATUS: INSTALLED 12-23 15:4x (author GO 15:1x)** — `comfyui-minimaxh3-experiments` **v0.4.0** via ComfyUI Manager (running tree, D281), live server restarted (PID 31948), **58/58 `H3Experiments*` nodes live** in object_info (incl. `FlowContinuationSampler`, `BypassLoRA`, `CustomSigmas`, `StyleAnchor`, `AudioEnvelopeLoRA`, `GeminiFLFBatch`, `SelectiveLoRA`, `LoopOutputTrim`).
**VALIDATION (12-23 15:5x, live server):** E4 `H3_Anim2D_Lora_Basic_Workflow.json` = **0/0 (20/20 nodes)** · E5 `example_workflow_h3_animatediff_lora.json` = **0/0 (20/20)** · E1/E2/E3 + older Multi-Image-Flow copy = **1 known error each**: subgraph node 338 `SelectiveLoRA` references the missing G1 refiner `minimax_h3_open_regenerate_2k_refiner_rank_16_bf16.safetensors` (not in the 106 on-disk LoRAs) — the node is `bypass=True` (inert) but the combo name must exist → **fix = download the G1 refiner (pending author decision #4)** or repoint node 338 to an on-disk LoRA (author's pick, D367). E4/E5 are runnable right now.

**Repo extras (E6–E7, not local):** concentric canvas, omni blending, RF inversion, motion transfer, FLF restyle, fun-ControlNet restyle, FLF clip batch/seam chain, selective LoRA (208-target recipes), replay capture, modality LoRA, virtual head start, timeline offset — all documented in NODES.md (43 sections); pack v0.4.0+ beta nodes.

---

## 4. IDEOGRAM-4.6 "WEIRD PEOPLE" LORA (a3xrfgb)

- **Base:** `ideogram-ai/Ideogram-4.6-dev` — ON DISK: `E:\ComfyUI_windows_portable\ComfyUI\models\diffusion_models\ideogram_4.6_bf16.safetensors` (17,703.4 MB) + `ideogram4_nvfp4_mixed.safetensors` (34.7 MB).
- **Style:** hyper-realistic exaggerated/weird-people portraits ("dramatically warped facial proportions"); trained on `a3xrfgb/MidJourney` dataset.
- **Trigger (card, verbatim phrase):** `yearbookphotO style, A raw photograph of an exaggerated portrait…` (instance prompt `yarn art style` in frontmatter — use the card phrase).
- **Checkpoints:** 10 × 201.9 MB, steps 2000/2250/2500/2750/3250/3500/3750/4000/4250/4500 — card names NO recommended one (D291: `UNKNOWN`); highest = `000004500` (start there if testing).
- **LICENSE: `ideogram-4-6-non-commercial` — "Commercial use is not permitted" → ADS EXCLUDED.** Personal/NC content only.
- **Fit:** image lane (portraits/character refs), NOT the H3 video chain.

---

## 5. ZUANFILM EMULSION (research only — pack NOT downloaded)

- **What:** ComfyUI custom node pack (v1.0.0, released 2026-12-22, repo 1 day old, 19★) — grades **latent space during diffusion sampling**: 60 film-stock looks (Portra/Velvia/Vision3 500T…), 550 curated movie grades, Anti-AI / Soft Focus / Texture controls, calibrated per-VAE. **Still-image only.**
- **Fit:** direct for the **Krea2 still lane** + **H3 Image** keyframes/refs (baseline workflows include `krea2_turbo_fp8` + `MiniMax-H3-Image` with exact model trios named); does NOT grade H3 video/LTX multi-frame latents → no impact on the video chain. Complements (not conflicts with) face-refine tail.
- **License:** custom `APACHE2.0NC-1.0` — Apache-2.0 grant with an Anthropic-specific exclusion; **commercial/ad use unrestricted for us.**
- **Assets in repo (NOT downloaded):** 10 SHA-256-verified baseline workflow JSONs + 550 atlas preset JSONs + 60 film-stock preset JSONs + 48 KB node source + 65 KB calibration engine.
- **Decision needed (D367):** install the pack (clone into the running tree's `custom_nodes`, D281) + run a baseline? — author GO.

---

## 6. LICENSES (verified from cards/repo, 12-23)

| Asset | License | Commercial |
|---|---|---|
| kentskooking LoRAs (all 4) | MIT (LoRA) + MiniMax H3 Community (base: free <$20M revenue + "Powered by MiniMax H3" credit) | ✓ |
| Zuanfilm Emulsion | APACHE2.0NC-1.0 (Anthropic exclusion) | ✓ |
| a3xrfgb yearbook LoRAs | ideogram-4-6-non-commercial | ✗ (ads excluded) |
| **GAP G8:** MiniMax H3 BASE license text not fetched (budget) | confirm `MiniMaxAI/MiniMax-H3` LICENSE before shipping ad outputs | ⚠ |

---

## 7. PENDING AUTHOR DECISIONS (D367 — options + data, no defaults made)

**→ SINGLE SOURCE OF TRUTH: `docs/OPEN_ITEMS.md` section "H3 Experiments + Model Benchmark" (P.1–P.6, added 12-23 15:5x)** — full self-contained details there (what each item IS, where used, options, cost). Summary:

| # | One-liner | What it IS (short) |
|---|---|---|
| P.1 | G1 refiner: download / repoint / skip | Kijai rank-16 H3 **video** realism LoRA (late MLP blocks) — referenced OFF (bypassed) in E1/E2/E3 slot 338; skip = E4/E5 still run clean. NOT Krea2, NOT portraits |
| P.2 | Zuanfilm first baseline run | Film-stock/movie-grade stills pack — **installed 12-23, 10 nodes live**; run = author GO |
| P.3 | First kentskooking technique (E4/E5 ready now; seed policy) | 2D-motion / surreal-morph H3 video LoRAs (MIT) |
| P.4 | Ideogram yearbook test (NC only) | The 10 weird-character portrait LoRAs on disk (non-commercial) |
| P.5 | 3-model benchmark (Muse/NemoChonk/Qwen4) | Practical test kit ready — author fills STYLE/TOPIC/order, runs per model — gates the first 6–10 min episode |
| P.6 | H3 base license verify (G8) | Agent task — close before commercial H3 outputs |

1. **kentskooking pack install GO** — required for E1–E5 (nodes `H3ExperimentsBypassLoRA` / `CustomSigmas` / `StyleAnchor` / `FlowContinuationSampler` / `GeminiFLFBatch`). Third-party code (D518) → target `E:\comfyUi_latest\...\custom_nodes\` + restart.
2. **Zuanfilm Emulsion install GO** — optional image-lane grader (Krea2 + H3-Image stills only).
3. **First technique to run** — E1 (8-image loop) / E2 (audio-reactive) / E3 (Gemini auto-prompt) / E4 (Anim2D) / E5 (AnimateDiff V2) — with seed policy: repo fixed seeds (447604160544858 / 907947809287202) vs our pin **261662374822964** (D490 S3).
4. **Kijai refiner download** (optional realism polish, rank-16 2K, blocks 25+ MLP) — size must be stated first per D518.
5. **Ideogram yearbook test** — NC use only (ads excluded); start at `000004500` if testing.
6. **Model BENCHMARK GO** (author 12-23: "test all the models evenly", before 12-24 CH2 work) — protocol in `CURRENT_TASK.md` 15:2x section: Muse Glimmer :8105 vs NemoChonk :8110 vs Qwen4 :8112 (+ Qwen3.8/RVN :8108 coding probe per author's 14:4x observation "Muse Glimmer seems better than Qwen 3.8 27B in coding"), prompt set from CH2 skills/styles (CH2_PRADHANA.md + prompts pool), sequential VRAM order (stop :8108 → :8105 → :8110 → :8112 → restore), results → EXPERIMENTS.md.

---

## 8. AD-MARKETING ANGLE (author 12-23 14:2x: "use case not in film... in ad marketing area, we might be optiong to do that in near future")

- **kentskooking motion LoRAs (MIT)** = commercial-clean on the H3 base (credit clause) → usable for ad content once G8 (H3 base license text) is confirmed.
- **Zuanfilm Emulsion** = commercial OK → grade ad stills (Krea2/H3-Image) with film-stock looks.
- **Ideogram yearbook** = NC ONLY → character/persona portraits for internal/storyboard use, not client deliverables.
- **E2 audio-reactive** = the natural ad-lane technique (beat-driven product loops) — needs a NO-music audio bed per D041 (natural ambience only) or a licensed instrumental the author approves.

---

## 9. KNOWN GAPS (named, D291 — never "probably")

- **G1** Kijai refiner file missing (bypassed in all 7 — no breakage).
- **G8** H3 base license text unverified before commercial outputs.
- **G5** V1 FLF/Loop cards give no σ guidance; triggers optional — verify empirically on first run.
- **G7** E5 top-level LoRA node carries 2-value `widgets_values` vs 4-value elsewhere — verify against the live pack's `object_info` after install (do not assume).
- Zuanfilm = 1-day-old repo, self-reported host-testing — verify each baseline on first run.
