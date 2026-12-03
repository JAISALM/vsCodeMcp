# H3 Speed Re-test — Pika H3 Flex vs ABCD-Winner C (FastH3 OmniRef)

**2026-12-04, D362.** Author: "we already did the ABC testing for minimax, find the winner,
compare against pika h3" + "i will manually run the workflows" (D192 re-confirmed —
agent builds/validates only, author queues).

## Winner of the ABCD test (10-25/30, documented in EXPERIMENTS.md D200)

**C — FastH3 OmniRef** (`fasth3_omniref_8step_pruned_int8_convrot`): 16.2 s/it no-video,
569.8 s with-video (fastest of A/B/C/D) + author's favorite quality.
B = 631 s, A = 653 s, D = 22.2 s/it i2v-only (not full ref2va).

## The 4 runs (all on live :8188, all validated 0/0)

| # | File | Route | Mode |
|---|------|-------|------|
| 1 | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE.json` (existing, 10-30) | C | ref (char1_sheet + distracted_guide) |
| 2 | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_t2v.json` (NEW) | C | t2v (zero refs) |
| 3 | `ABCD_test_E_PikaFlex_Ref2VA.json` (NEW) | pika | ref (char1_sheet + distracted_guide + its audio) |
| 4 | `ABCD_test_E_PikaFlex_T2V.json` (NEW) | pika | t2v (zero refs) |

## Identical across all 4 (the fair part)

- 15 s = 362 frames @ 24 fps · 1344×768 (1 MP) · seed `363275252574302` fixed
- Same prompt body (Jaisal city-street walk, D041 no-music statement baked in)
- Ref mode = `char1_sheet.png` + `distracted_guide.mp4` (video + its audio wired to
  `ref_videos.ref_video_0` / `ref_video_audios.ref_video_audio_0`)

## Native per-route stacks (do NOT touch — each route's community construction)

- **C**: UNET `fasth3_omniref_8step_pruned_int8_convrot` · `euler` · BasicScheduler
  `simple`/8 · `MiniMaxH3SigmaShift` 12/3 · **VSA sparse attention**
  (`BlockSparseAttention vsa` — ~2× faster than int8 backend at 1 MP/15 s)
- **pika ref2va**: UNET `ref2va_pruned_int8_convrot` + `LoraLoaderModelOnly
  pika_h3_flex\pika_h3_flex_ref2va_v1_bf16 @1.0` · `lcm` · **ManualSigmas**
  `1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0` (6 NFE — the official pika
  contract; never hand-edit a generic 6-step sampler for pika)
- **pika t2v**: UNET `fl2va_pruned_int8_convrot` + `pika_h3_flex\pika_h3_flex_fl2va_v1_bf16
  @1.0` (the official t2v template is built on the fl2va base + fl2va adapter) · `lcm` ·
  same ManualSigmas
- All: CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq` · VAE pair `video_vae_int8_convrot` +
  `audio_vae_fp32`

## Model readiness (live tree, mirrored 12-04 — Phase 3 first pieces)

Mirrored old→live, size-verified: `fasth3_omniref_8step` 20.69 GB · `fl2va_pruned` 19.53 GB ·
`video_vae_int8_convrot` 2.62 GB · pika ref2va LoRA flat copy 1.82 GB. Already live:
`audio_vae_fp32`, `nvfp4_awq` CLIP, `ref2va_pruned` UNET, pika LoRAs under
`models\loras\pika_h3_flex\` subfolder (template lora_name slots point there).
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
