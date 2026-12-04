# H3 Speed Re-test — Pika H3 Flex vs ABCD-Winner C (FastH3 OmniRef)

**2026-12-04, D362.** Author: "we already did the ABC testing for minimax, find the winner,
compare against pika h3" + "i will manually run the workflows" (D192 re-confirmed —
agent builds/validates only, author queues).

## Winner of the ABCD test (10-25/30, documented in EXPERIMENTS.md D200)

**C — FastH3 OmniRef** (`fasth3_omniref_8step_pruned_int8_convrot`): 16.2 s/it no-video,
569.8 s with-video (fastest of A/B/C/D) + author's favorite quality.
B = 631 s, A = 653 s, D = 22.2 s/it i2v-only (not full ref2va).

## The 4 runs — v4 MATRIX (i2v + ref2v, all on live :8188, all validated 0/0)

**Author 12-04 v4 re-scope:** "ref 2 video can have one image and one video, i2v we will
check only image to video" — the zero-ref t2v drops OUT of the matrix (files kept on disk:
`ABCD_test_E_PikaFlex_T2V.json` + `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_t2v.json`).
i2v = cleaner than t2v for the comparison: both modes share `char1_sheet.png` (identity
hold), the only variable = video ref present or not.

| # | File | Route | Mode |
|---|------|-------|------|
| 1 | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE.json` (existing, 10-30) | C | **ref2v**: image (`char1_sheet.png`) + video (`distracted_guide.mp4` + audio) |
| 2 | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_novideo.json` (existing) | C | **i2v**: image (`char1_sheet.png`) only |
| 3 | `ABCD_test_E_PikaFlex_Ref2VA.json` (v2, kitchen chain) | pika | **ref2v**: image + video + its audio |
| 4 | `ABCD_test_F_PikaFlex_I2V.json` (NEW v4, kitchen chain) | pika | **i2v**: image only |

## Identical across all 4 (the fair part)

- 15 s = 362 frames @ 24 fps · 1344×768 (1 MP) · seed `363275252574302` fixed
- Same prompt body (Jaisal city-street walk, D041 no-music statement baked in) — the
  i2v pair use the image-only body **verbatim from the C `_novideo` graph** (no
  `<Video 1>` clause); the ref2v pair use the `<Picture 1>` + `<Video 1>` body
- ref2v mode = `char1_sheet.png` + `distracted_guide.mp4` (video + its audio wired to
  `ref_videos.ref_video_0` / `ref_video_audios.ref_video_audio_0`)
- i2v mode = `char1_sheet.png` on `ref_images.ref_image_0` only (both routes use the
  same `MiniMaxH3ReferenceToVideo` node → like-for-like)

## Native per-route stacks (do NOT touch — each route's community construction)

- **C**: UNET `fasth3_omniref_8step_pruned_int8_convrot` · `euler` · BasicScheduler
  `simple`/8 · `MiniMaxH3SigmaShift` 12/3 · **VSA sparse attention**
  (`BlockSparseAttention vsa` — ~2× faster than int8 backend at 1 MP/15 s)
- **pika ref2va**: UNET `ref2va_pruned_int8_convrot` + `LoraLoaderModelOnly
  pika_h3_flex_ref2va_v1_bf16 @1.0` (flat copy in live `loras\` — mirrored 12-04) ·
  **H3MemoryOptimization → H3SparseAttention (video_budget 0.15, denser_early_late_steps
  true) — the kitchen fast chain (D205)** · `lcm` · **ManualSigmas**
  `1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0` (6 NFE — the official pika
  contract; never hand-edit a generic 6-step sampler for pika)
- **pika t2v**: UNET `fl2va_pruned_int8_convrot` + `pika_h3_flex_fl2va_v1_bf16 @1.0`
  (flat copy in live `loras\` — mirrored 12-04) · **same H3MemoryOptimization →
  H3SparseAttention chain spliced into the subgraph model chain** · `lcm` · same
  ManualSigmas (the official t2v template is built on the fl2va base + fl2va adapter)

## The optimized pika route (v2, 12-04 — author: "we are missing something")

The v1 pika files used the **raw official templates = default dense attention** → author's
first run measured **180–263 s/it at 1 MP / 362 frames** (cancelled at ~8 min, 2/6
steps; "Comfy model compiler graph breaks: 0, rogues: 0"). Root cause: the official
template carries NO attention-backend node, while C's template runs the kitchen fast
path. The D205 kitchen graph (`movies\motion\pika_h3_flex_ref2va_kitchen_LOCAL.json`) is
the proven local optimized route:

- **Chain:** `UNETLoader → LoraLoader → H3MemoryOptimization (auto/auto/4096/…) →
  H3SparseAttention (0.15, denser_early) → BasicGuider`
- **H3SparseAttention** (H3-Optimizations pack, base-model route — "use H3 Sparse
  Attention for the base model"): fixed-density sparse attention; "backend auto prefers
  native Kitchen INT8, then Sparse Sage, BF16 Triton, FP8 FlexAttention, and finally
  dense". Text/ref/audio stay dense; only target-video tokens go sparse → the win grows
  with resolution + duration (15 s / 1 MP = exactly where it pays).
- **Do NOT** apply `H3VSAAttention` to pika — it is FastH3-only ("errors on checkpoints
  without VSA gate layers"). Experimental alternatives if more speed is ever needed:
  `H3SLAAttention` (PlagueKind block-sparse), `SolAttnMiniMax` (Sol-Attn, bf16+head_dim
  128 only, "below ~12k tokens dense is usually faster").
- Both v2 E-test files carry the chain (ref2va rebuilt ON the kitchen graph; t2v spliced
  into the subgraph model chain). Re-validated 0/0, version 0.4 float, repo-mirrored.
- **480p production variant** (not part of the fair A/B):
  `movies\motion\pika_h3_flex_ref2va_kitchen_480p_LOCAL.json` — 864×480 (0.41 MP),
  per D205 notes ~40–45 s for 5 s / ~75–90 s for 15 s, then an upscale pass
  (H3 latent upscaler or SeedVR2) for the final 2K.
- **t2v lora fix (v1 didn't run):** the official t2v template's lora slot = bare flat
  `pika_h3_flex_fl2va_v1_bf16.safetensors` — no flat copy existed in live `loras\`
  (only the `pika_h3_flex\` subfolder copy). Flat fl2va LoRA mirrored 12-04 (1.82 GB,
  size-verified); t2v slot set to the bare flat name.
- All: CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` · VAE pair `video_vae_int8_convrot` +
  `audio_vae_fp32`

## Model readiness (live tree, mirrored 12-04 — Phase 3 first pieces)

Mirrored old→live, size-verified: `fasth3_omniref_8step` 20.69 GB · `fl2va_pruned` 19.53 GB ·
`video_vae_int8_convrot` 2.62 GB · pika ref2va LoRA flat copy 1.82 GB · **pika fl2va LoRA
flat copy 1.82 GB (12-04 v2 — the t2v lora fix)**. Both pika LoRAs now have flat copies in
live `models\loras\` (the v2 files use the bare flat names); the `pika_h3_flex\` subfolder
copies remain live as well. Already live: `audio_vae_fp32`, `nvfp4_awq` CLIP,
`ref2va_pruned` UNET.
Inputs verified in live `input\`: `char1_sheet.png` (2.4 MB) + `distracted_guide.mp4` (1.2 MB).

## Run protocol (author queues — D192)

1. Queue the 4 runs one at a time (any order; suggest 1→4).
2. **Watch the first pika run's console**: the pika LoRA is trained on the native ref2va
   base; the official template itself runs the pruned int8 convrot base, so this is the
   template's own assumption — but a module-name mismatch would still surface in the log.
3. Record per run: **wall time** (queue→file appears in `output\`), output filename,
   any graph break / console error, and a quality note (motion realism · audio · identity hold).
4. Verdict rule (author): **fastest at equal quality = winner** → winner + its VAE pair =
   fixed workhorse; losers → `F:\models_bkp\` batch 3 (after author GO).
5. Save each run's output to a distinct name (the SaveVideo prefixes already differ:
   `ABCD_C_OmniRefTemplate` / `E_C_t2v` / `E_PikaFlex_Ref2VA` / `E_PikaFlex_T2V`).

## Files

- `ABCD_test_E_PikaFlex_Ref2VA.json` — built 12-04 from the official
  `video_pika_h3_flex_ref2va` template (fetched 12-04): 2nd image ref removed, video ref
  pair (VHS_LoadVideo `distracted_guide.mp4` + ImageResizeKJv2 1376×768 pad) wired to
  `ref_video_0`/`ref_video_audio_0`, char1_sheet ref, C's prompt/seed/duration/resolution,
  lora_name → `pika_h3_flex\` subfolder-qualified.
- `ABCD_test_E_PikaFlex_T2V.json` — official `video_pika_h3_flex_t2v` template (subgraph
  "Image to Video (Pika H3 Flex)"): cook-prompt → our Jaisal t2v prompt (all 4 carrying
  nodes), seed/duration set, fl2va LoRA slot → subfolder-qualified.
- `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_t2v.json` — C's `_novideo` graph with the
  image ref node removed (true zero-ref t2v), prompt `<Picture 1>` clause dropped.
  (OUT of the v4 matrix; kept on disk.)
- `ABCD_test_F_PikaFlex_I2V.json` (NEW v4) — the E ref2va kitchen graph minus the
  video-ref pair (nodes 200/201 + links 303/304/305 + the two added 136 inputs):
  `char1_sheet.png` image ref only, image-only prompt taken **verbatim from the C
  `_novideo` graph** (exact body parity), prefix `F_PikaFlex_I2V`. 23 nodes, validated
  0/0.
