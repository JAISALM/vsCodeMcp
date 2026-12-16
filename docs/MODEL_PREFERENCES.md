# Model Preferences — project model registry (STANDARD, D476)

**Built:** 2026-12-16 13:20 — author: "we should have another md file for models and preferences of our choice based on the result we are getting and community suggestion and verdict — so that we can easily pick the appropriate models for the project when we design workflows in future."

**The standard:** every model we consider for a task family gets a row — status · our evidence · community verdict · licence. **A test result lands = this file updated SAME TURN (D131).** No model enters a final without a licence check in the table.

**Status vocabulary:** `LOCKED` = in use, don't touch · `CANDIDATE` = on the bench, test pending · `PARKED` = kept, out of rotation · `REJECTED` = tested + failed (reason recorded) · `DEV-ONLY` = licence limits final use (route noted).

---

## 1. By task family (the pick table)

| Task | LOCKED / primary | Candidates (bench order) | Parked / rejected | Evidence + verdicts |
|---|---|---|---|---|
| Character still (Jaisal/Zidhan) | **Krea2** base + `krea2jaisal_v3` / `krea2zidhan_v3` (D472 lock) + `krea2_identity_edit_v1_2` @ref_boost 4.0 (D023) + `Krea2_Cinematic_Artstyle` @0.7 (D025) | — | — | Author-proven across all character work. Krea 2 Community licence = commercial-friendly (verified 12-16). |
| Environment / background t2i | **Gate A pending — 3 locations (author's pick) × candidates** | 1. Krea2 (cleared licence) · 2. **H3-image family (fasth3)** — `minimax_h3_image_pruned_int8_convrot` 20 GB + `fasth3_omniref_8step_pruned_int8_convrot` 21.2 GB + `qwen3vl_8b/4b` encoders + `minimax_h3_image_vae_fp16` — all on disk (12-16 check) · 3. QI2.1 (t2i) | — | Author 12-16: "we really have to test and lock one model." H3-image = community-top image family (the "fasth3" lane); A1/A2 upscale lanes already run on the H3 family (`minimax_h3_fl2va` UNET + `h3_upscale_refiner_int8` @1.0 + `qwen3vl_32b` encoder). |
| 360 panorama | **flux-2-klein-9B + nomadoor ERP-outpaint** (D474 rec — still→360 outpaint) | QI2.1 + `qwen-360` MIT LoRA (t2i-360) | — | nomadoor: HF 64 likes, cited in DomeGS paper (arXiv 2610.37172), ComfyUI-Panorama-Stickers pack, 4B+9B variants · qwen-360: HF 61 likes, 8.49k dl, MIT. Both bases + LoRAs on disk (LoRAs staged F:→E: 12-16). **Flux lane needs 2 encoders (T5XXL + CLIP-L, ~7 GB) — author GO pending.** |
| Video R2V (H3 lane) | **MiniMax H3** (`minimax_h3_ref2va_pruned_int8_convrot` + `qwen3vl_32b` encoder + H3 video VAE) | — | — | All Ch3 video work. Licence: free <$20M + "Powered by MiniMax H3" credit line (verified 12-16). |
| H3 cinematic style (A/B/C bench, 12-16) | test pending | **A** `Cinema-MH3-V02` @1.0 + `ASTROCINEMAV01K2T` · **B** `CinematicMH3-V01` @1.0 + same trigger · **C** `H3电影感V2.0` @0.85 no trigger | TuTu Official V1.0 ×2 (0.7/0.5 — keep as stack layer) | Author's 12-15 Civitai-verified cards. Result → this file + winner LOCKED. |
| Refine / upscale (ranking LOCKED 12-16 10:42) | **1. B5 LTX-2.5 refine-details** (author's #1) → **2. B6 ReCaVSR 2x** → **3. H3 refiner (A1/A2)** → 4. pixel SR (B3/B3b/B4) | — | SeedVR2 (parked, D468) | All 9 lanes validated 0/0, models on disk (ReCaVSR 5,976 MB · e2b encoder 9,772 MB · LTX LoRA 1,248 MB). Olympic scene pre-wired: `UPSCALE_*_olympic__v01` ×3 + input name `h3_upscale_source_olympic_15s.mp4`. |
| Video (non-H3) | LTX-2.5 22B (refine lane) · Wan2.2 (Apache 2.0, distill LoRAs on F:) | — | — | LTX-2.x Community licence = commercial+production (baked in every file, verified 12-16). |
| Backgrounds/environments ALTERNATIVE (if Krea2 insufficient) | — | **Ideogram 4** (open weights, non-commercial) — author 12-16: "we can try ideogram for background/environment setting" | — | Dev-only open weights (verified). Monetised finals: **IDEOGRAM API (commercial, their terms)** or a licence conversation with the team (author's instinct — correct for a Cannes-track film: clean attribution = 5 min now vs legal question later). If Ideogram ends up in finals → credit per their terms (no need to "say Krea2" — attribution is our obligation, not a detection issue). |
| Voice (Gate F) | Jaisal records (author's voice) → Voice Studio | — | — | D473: emotion-fidelity probe next; if it holds → finalize all voices. D041 no-music verbatim everywhere. |

## 2. Base-model licence table (verified 12-16, D470)

| Base | Licence | Commercial final? |
|---|---|---|
| Krea 2 | Krea Community License | ✓ cleared |
| LTX-2.x (2.3/2.5) | LTX-2.x Community License (baked in files) | ✓ cleared |
| MiniMax H3 / H3-Image | MiniMax H3 Community | ✓ free < $20M + "Powered by MiniMax H3" credit |
| Wan 2.1/2.2 | Apache 2.0 | ✓ cleared |
| Ideogram 4 (open) | non-commercial | finals via IDEOGRAM API or licence |
| Qwen-Image / QI2.1 | research | finals via commercial route |
| FLUX.2 klein | flux-non-commercial-v2.1 | finals via BFL commercial route |
| Z-Image | verify before final use | — |

## 3. Community verdicts logged (source + date)

- **360:** nomadoor flux-klein ERP-outpaint = strongest 360-specific validation (paper + pack + likes, 12-16 HF checks).
- **t2i base quality:** QI2.1 = "better for actual realism" (r/StableDiffusion, this week) — relevant to Gate A candidate 3.
- **H3-image (fasth3):** community top image family of the 12-15/16 cycle (author's own H3-Image trainings: chibirama/hold/isofi/splashpasto, 12-01→03 — the author is actively training on it).
- **Cinematic H3:** Astroburner V2 (paid 500 Buzz, free via HF mirror) = author's "cinematic v2" (12-15 file, Civitai-verified).

## 4. Test log (fills in as results land — same turn, D131)

| Date | Test | Result | Winner → status |
|---|---|---|---|
| 12-16 | A/B/C cinematic (Olympic, seed 261662374822964) | PENDING (author runs) | → §1 "H3 cinematic style" |
| 12-16 | Upscalers one-by-one (B5 → B6 → A1/A2 → pixel SR) | PENDING (author runs, after A/B/C pick) | → §1 refine row |
| 12-16 | Gate A: 3 locations × (Krea2 / fasth3 / QI2.1) | PENDING (author's 3 locations) | → §1 environment row |
| 12-16 | 360: PANO_qi21 (ready) vs PANO_flux (pending 2 encoders ~7 GB — author GO) | PENDING | → §1 360 row |
