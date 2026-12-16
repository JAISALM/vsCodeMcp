# Workflow Queue — every built workflow, its test status, and its verdict (STANDARD, D478)

**Built:** 2026-12-16 13:40 — author: "i am missing some workflows that i said i will test it out and then im moving on with other work, i dont want that to happen… accumulate all the workflows we havent tested / verified but i asked u to build, we should append the workflows as soon as we built one there and add its details and mark verified or tested and verdict."

**The standard (D478):** every workflow that is built or modified gets a row in this file **in the same turn it is built** (D131). The row's status advances only on evidence. A workflow is never "done" until the author has run it and a verdict is recorded.

**Status pipeline:** `PENDING-BUILD` → `BUILT` → `VALIDATED` (0/0 errors + converted count) → `T949` (UI copy Test-Path ✓) → `QUEUED` (author runs / next in his queue) → `TESTED` (result observed) → `VERDICT` (LOCKED / PARKED / REJECTED + reason + date).

**Session-start rule (D481):** first substantive turn of a session — report the QUEUED count from this file and the top-3 items, so nothing "moves on" untested.

---

## A. ACTIVE QUEUE — built + validated, awaiting author run (newest first)

| # | Workflow | Purpose / test question | Location (repo → UI `user\default\workflows\`) | Model stack | Key params | Built | Validated | T949 | Author status | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | `CINE_A__olympic__v01` | Cinematic A/B/C — **A** = `Cinema-MH3-V02` (Astroburner v2) @1.0 + trigger `ASTROCINEMAV01K2T`. One variable = the LoRA. **GRAY-FIX 12-16:** 13:52 run gray (root-caused: pika-flex functional LoRA was stripped from the lane → 6-step LCM under-sampled the non-distilled UNET). Fixed: `pika_h3_flex_ref2va` @1.0 restored into model chain (n164), sampling unchanged (the proven 12-15 15:42 combination). | `workflows\movies\motion\` → `movies\motion\` | H3 ref2va pruned-int8 + qwen3vl-32b + H3 video VAE + **pika flex ref2va @1.0 (proven)** + lane LoRA | 1344×768 · 15 s · seed 261662374822964 (fixed) · ManualSigmas-7 lcm | 12-16 | 0/0 (25/25) | ✓ | **RUN CINE_A_QUICK first** (A17, ~2 min proof) → then this (~11 min) | — |
| A2 | `CINE_B__olympic__v01` | **B** = `CinematicMH3-V01` @1.0 + same trigger. **GRAY-FIX 12-16** (same root cause, same fix as A1). | same | same (+ pika flex ref2va @1.0) | same | 12-16 | 0/0 (25/25) | ✓ | RUN after A1 verdict | — |
| A3 | `CINE_C__olympic__v01` | **C** = `H3电影感V2.0` (TuTu) @0.85, no trigger. **GRAY-FIX 12-16** (same root cause, same fix as A1). | same | same (+ pika flex ref2va @1.0) | same | 12-16 | 0/0 (25/25) | ✓ | RUN after A1 verdict → then **pick best** → upscale chain | — |
| A17 | `CINE_A_QUICK__olympic__v01` | **RECIPE PROOF** of the gray-fix — CINE A at 5 s / 0.4 MP (864×480), ~2 min. If it comes out colored + crisp, the recipe is proven and A1–A3 are cleared. | `workflows\movies\motion\` → `movies\motion\` | same as A1 | 864×480 · 5 s · seed fixed · 6-step lcm (proven combo) | 12-16 14:16 | 0/0 (25/25) | ✓ | **RUN FIRST** (protects the author's ~25 min from another gray) | — |
| A18 | `CINE_Croute_A__olympic__v01` | **CINE A style on the FAST route** — base = `test_C_race_15s_olympic_v3_floral` (C route FastH3 OmniRef: D200 winner, author favourite 10-30, **166.1 s for 15 s @ 1 MP** measured) + `Cinema-MH3-V02` @1.0 + trigger. **LoRA fit PROVEN on this UNET** (50/50 blocks, 4/4 target modules — tensor-name verified 12-16; D362 never tested style on C = the only new variable is the aesthetic response). | `workflows\movies\motion\` → `movies\motion\` | fasth3_omniref_8step (22.2 GB) + **Cinema-MH3-V02 @1.0** + nvfp4_awq + int8 VAE + VSA | 1344×768 · 362 f · **8 steps euler/simple** (turbo architecture — no turbo-LoRA needed, D482 N/A) · seed fixed | 12-16 14:4x | 0/0 (26/26 = base 25 + 1) | ✓ | QUEUED (fast-route CINE verdict — ~3-5 min vs 11 min on A1) | — |
| A19 | `CINE_Croute_B__olympic__v01` | **CINE B style on the FAST route** — same base + `CinematicMH3-V01` @1.0 + trigger (same fit proof as A18). | same | same + CinematicMH3-V01 @1.0 | same | 12-16 14:4x | 0/0 (26/26) | ✓ | QUEUED (fast-route CINE verdict) | — |
| A20 | `CINE_Croute_C__olympic__v01` | **CINE C style on the FAST route** — same base + `H3电影感V2.0` @0.85, no trigger (same fit proof as A18). | same | same + H3电影感V2.0 @0.85 | same | 12-16 14:4x | 0/0 (26/26) | ✓ | QUEUED (fast-route CINE verdict) | — |
| A21 | `ABCD_test_C_FastH3_OmniRef_TEMPLATE_novideo` (UI `special\`) | **MATRIX ROW 1 WORKHORSE — i2v (reference image → video).** C route i2v: 16.2 s/it class, ~131-166 s/15 s@1MP, D200 winner + author favourite. Matrix: `PRODUCTION_ROUTE_MATRIX.md` | `workflows\` → `special\` | fasth3_omniref_8step + nvfp4_awq + int8 VAE + VSA | 1344×768 · 362 f · 8 steps euler/simple | 12-04 build | 0/0 (22/22) re-verified 12-16 | ✓ | **LOCKED-CANDIDATE row 1** (D484) | — |
| A22 | `ABCD_test_C_FastH3_OmniRef_TEMPLATE` (UI `special\`) | **MATRIX ROW 2 WORKHORSE — ref2v (image + video + audio ref).** 569.8 s = D200 fastest with-video. Matrix: `PRODUCTION_ROUTE_MATRIX.md` | `workflows\` → `special\` | same as A21 | same | 12-04 build | 0/0 (24/24) re-verified 12-16 | ✓ | **LOCKED-CANDIDATE row 2** (D484) | — |
| A23 | `ABCD_test_C_FastH3_OmniRef_TEMPLATE_t2v` (UI `special\`) | **MATRIX ROW 4 WORKHORSE — t2v (zero refs).** C-class per-step (total unmeasured — flagged). Matrix: `PRODUCTION_ROUTE_MATRIX.md` | `workflows\` → `special\` | same as A21 | same | 12-04 build | 0/0 (21/21) re-verified 12-16 | ✓ | **LOCKED-CANDIDATE row 4** (D484) | — |
| A24 | `ABCD_test_E_PikaFlex_Ref2VA` (UI root) | **MATRIX ROW 2 FALLBACK — pika ref2va** (kitchen chain). 87.3 s/it class; carries CINE style LoRAs (A1-A3 proven config). Matrix: `PRODUCTION_ROUTE_MATRIX.md` | `workflows\` → root | ref2va_pruned_int8 + pika flex ref2va LoRA + H3MemoryOpt + H3SparseAttention | 1344×768 · 362 f · 6 NFE lcm ManualSigmas | 12-04 build | 0/0 (24/24) re-verified 12-16 | ✓ | **LOCKED-CANDIDATE row 2-fallback** (D484) | — |
| A25 | `ABCD_test_F_PikaFlex_I2V` (UI root) | **MATRIX ROW 1 FALLBACK — pika i2v** (the lane the author remembers for image→video). 87.3 s/it class. Matrix: `PRODUCTION_ROUTE_MATRIX.md` | `workflows\` → root | ref2va_pruned_int8 + pika flex ref2va LoRA + kitchen chain | same as A24 | 12-04 build | 0/0 (22/22) re-verified 12-16 | ✓ | **LOCKED-CANDIDATE row 1-fallback** (D484) | — |
| A26 | `pika_h3_flex_ref2va_kitchen_LOCAL` (UI `movies\motion\`) | **MATRIX ROW 0 = RANK 1 MEASURED (11-30 table + 10-30 run: 4.98 s/it, 5 s @ 1 MP = 66.86 s, kitchen INT8 kernel fired).** Short-clip/draft workhorse — the pika-faster-than-omniref record (D485). | `workflows\movies\motion\` | fl2va_pruned_int8 + pika flex LoRA ×2 @1.0 + H3MemoryOptimization + H3SparseAttention (Kitchen INT8) | 1344×768 · 5 s (124 f) · 6 NFE | 10-30 build | 0/0 (22/22) re-verified 12-16 | ✓ | **LOCKED-CANDIDATE row 0** (D485) | — |
| A27 | `pika_h3_flex_ref2va_kitchen_480p_LOCAL` (UI `movies\motion\`) | **Row 0 480p variant** (864×480 = 0.41 MP; 15 s ≈ 75-90 s per 10-30 note) — live-class iteration speed. | `workflows\movies\motion\` | same as A26 | 864×480 · 5-15 s · 6 NFE | 10-30 build | 0/0 (21/21) re-verified 12-16 | ✓ | **LOCKED-CANDIDATE row 0-480p** (D485) | — |
| A28 | `test_h3_race3_S1_pika_flex` (UI `movies\motion\`) | **S1 pika-flex race lane (12-13 known-good, 39/39)** — 3-shot continuity pattern (S1/S2/S3 carry family), NKD guide. Reference build for multi-shot pika-class. | `workflows\movies\motion\` (repo master) | fl2va_pruned_int8 + pika flex + NKD | 1344×768 · 8 s/shot · 6 NFE | 12-13 08:48 | 0/0 (39/39) re-verified 12-16 | ✓ | **REFERENCE (continuity pattern)** (D485) | — |
| A29 | `h3_r2v_blender_camref_test` (UI `minimax_h3_r2v_blender\`) | **Camera-reference ref2v lane — author 12-13: "works well"** (his pasted run log item 9). Camref + reframe pattern for camera-matched shots. | UI only (12-13 build) | H3 ref2va + camref video + mask reframe | 1344×768 · 5 s · 6 NFE | 12-13 | 0/0 (22/22) re-verified 12-16 | ✓ | **REFERENCE (camref pattern)** (D485) | — |
| A30 | `CodecOPSD_anime_karate_flex6` (UI `codecopsd\`) | **QUALITY BASELINE LANE (D485) — author 12-13 "good one" ⭐ (57.59 s @ 124 f).** Recipe = pika-flex comfy LoRA + VAE fp16 + no sparse + 6 NFE. turbo4 (47.38 s) = "quality is bad" · extreme (20.72 s) = "low quality" — 6 NFE is the floor. | `workflows\codecopsd\official\` | ref2va_pruned_int8 + pika flex **comfy** LoRA + VAE **fp16** + no SparseAttention | 1344×768 · 124 f · 6 NFE | pack sample (12-13 08:1x restored) | 0/0 (19/19) re-verified 12-16 | ✓ | **QUALITY BAR** (D485) | — |
| A4 | `video__keystone__drift90__v04_face` | **Continuity** (author: "i will test that out") — 90 s 6-clip drift test, face-refine tail | `workflows\movies\motion\` → `movies\motion\` | H3 ref2va + turbo-8step + Clown continuity + Star7 face tail | 480×864 ×362f/clip · 6 beats · 91 nodes | 12-16 07:29 | 0/0 (91/91) | ✓ | QUEUED (author 12-16 13:23) | — |
| A5 | `video__keystone__drift90__v04_seam` | **Continuity** — same flow, seam-fix variant (T8 JoinMatch) | same | same | same · 72 nodes | 12-16 07:29 | 0/0 (72/72) | ✓ | QUEUED (author 12-16 13:23) | — |
| A6 | `video__keystone__drift90__v02_singleclick` | **Continuity** — one-click 90.5 s (fallback if v04 fails) | same | same | 71 nodes · single output | 12-15 | 0/0 (71/71) | ✓ | FALLBACK | — |
| A7 | `video__h3__upscale_2mp__face__v03` | Olympic 2 MP (2016×1152) upscale + face refine. **GRAY-FIX 12-16:** 08:57 run flat-gray on a GOOD source (12-15 15:42, frame verified) — root-caused: fl2va UNET ran the 4-step refine with no turbo-class LoRA (refiner ≠ turbo). Fixed: `minimax_h3_fl2v_turbo_8step_v1.0` @1.0 (the proven-rig v13 LoRA) inserted after UNET (n129). | `workflows\movies\motion\` → `movies\motion\` | H3 fl2va lane + **fl2v turbo 8step @1.0 (proven)** + refiner + face refine | 2 MP · 27 nodes | 12-16 07:29 → fixed 14:15 | 0/0 (27/27) | ✓ | QUEUED after A1–A3 pick (pre-run: stop LM :8108) | — |
| A8 | `UPSCALE_ltx25__refine_2k__olympic__v01` | **Upscaler #1 (B5)** — LTX-2.5 refine-details on best CINE output (input: `h3_upscale_source_olympic_15s.mp4`) | `workflows\upscale\` → `upscale\` | LTX-2.5 22B int8 + refine-details LoRA + gemma4-12b | 2K · 97-frame windows | 12-16 | 0/0 | ✓ | AFTER A1–A3 pick | — |
| A9 | `UPSCALE_recavsr__2x__olympic__v01` | **Upscaler #2 (B6)** — ReCaVSR 2x | `workflows\upscale\` → `upscale\` | ReCaVSR int8 (5,976 MB) + e2b encoder | 2K | 12-16 | 0/0 | ✓ | AFTER A8 | — |
| A10 | `UPSCALE_h3__2k__face__v04` | **Upscaler #3 (A1)** — H3-native refiner, face-focused | `workflows\upscale\` → `upscale\` | H3 fl2va + qwen3vl-32b + h3_upscale_refiner_int8 | 2K | 12-16 | 0/0 | ✓ | AFTER A9 | — |
| A11 | `UPSCALE_h3__2k__fast__v05` | **Upscaler #3b (A2)** — H3 fast variant | same | same | 2K | 12-16 | 0/0 | ✓ | AFTER A10 | — |
| A12 | `UPSCALE_seedvr2__2k__olympic__v01` (+ `seedvr2__2k__3b`, `pixelsr` ×3, `h3__2k__face__v04`) | Pixel-SR / SeedVR2 bench lanes (ranking 4-5, parked tier) | `workflows\upscale\` → `upscale\` | RealESRGAN / UltraSharp / SeedVR2 | 2K | 12-16 | 0/0 ×9 | ✓ | BENCH (only if A8-A11 insufficient) | — |
| A13 | `PANO_qi21__360_t2i__v01` | 360 panorama — QI2.1 t2i + qwen-360 MIT LoRA (D474 alternative) | `workflows\background\` → `background\` | qwen_image_2.1 + qwen3vl-8b int8 + 360 LoRA @1.0 | 2048×1024 · 25 steps cfg 1.0 · seed 42 | 12-16 | **0/0** | ✓ | QUEUED (fill `[SCENE]` with approved plate description) | — |
| A14 | `PANO_fluxklein9b__360_outpaint__v01` | 360 panorama — flux-klein-9B + nomadoor ERP-outpaint (D474 primary) | `workflows\background\` → `background\` | flux-2-klein-9b + nomadoor 360 LoRA + ImagePad + InpaintCond | 2048×1024 · 8 steps cfg 1.0 · seed 42 | 12-16 | valid except **2 missing encoders** (named) | ✓ | **BLOCKED on author GO:** `t5xxl_fp8_e4m3fn` (~6.7 GB) + `clip_l` (~250 MB) | — |
| A15 | `video__h3__upscale_1mp__v01` / `__face__v02` | Olympic 1 MP SOLRICKS refine (older tier). **GRAY-FIX 12-16:** same fl2va turbo gap as A7 — `minimax_h3_fl2v_turbo_8step_v1.0` @1.0 inserted after UNET (both files). | `workflows\movies\motion\` → `movies\motion\` | SOLRICKS 1MP lane + fl2v turbo 8step @1.0 | 1 MP · scale 1.0 | 12-15 → fixed 12-16 | 0/0 (26/26 + 27/27) | ✓ | BENCH (only if A7 insufficient) | — |
| A16 | `video__keystone__drift90__v03_seamless` | Continuity v03 (superseded by v04 pair) | same | same | — | 12-15 | 0/0 | ✓ | SUPERSEDED (v04 is the test) | — |

## B. CARRYOVER — on the author's 12-12 test list, still untested

| # | Workflow / test | Status | Note |
|---|---|---|---|
| B1 | bbox fixed — LUDO title intact | QUEUED | from 12-12 list |
| B2 | `ideogram46_pp` FUSION edit | QUEUED | from 12-12 list |
| B3 | `minimax_h3_r2v_blender` camref test | QUEUED | from 12-12 list (repo: `workflows\minimax_h3_r2v_blender\`) |
| B4 | motion_continuity long_chain keystone pair (late_lock vs attention+context_noise) | QUEUED — **author picks which** | `workflows\production\motion_continuity\` (8 copies, 12-07) |
| B5 | Olympic `test_h3_race_15s_olympic_v3_floral` (12-12 list) | SUPERSEDED by A1–A3 (CINE set is the test of this scene) | — |

## C. PENDING-BUILD / blocked (not yet a file, or waiting on author input)

| # | Item | Blocked on |
|---|---|---|
| C1 | Gate A — 3 locations × (Krea2 / fasth3 / QI2.1) model lock | author's 3 location picks |
| C2 | `PANO_fluxklein9b` encoders (~7 GB) | author GO (A14) |
| C3 | Ideogram backgrounds lane (if Krea2 insufficient) | trigger = Krea2 verdict on Gate A |
| C4 | Junjun mimic (voice) | voice window |
| C5 | Voice emotion test (Jaisal records → Voice Studio) | author's 12-16 voice window |

## D. TEST LOG (results land here — same turn as the result, D131)

| Date | Workflow (row) | Result | Verdict |
|---|---|---|---|
| 12-16 13:52 | A1 CINE A (first run) | **GRAY** — wavy colored-noise decode, no character (frames extracted + verified 14:05). Root cause: pika-flex functional LoRA stripped from lane → 6-step LCM under-sampled the non-distilled H3 UNET. Proven-good control: 12-15 15:42 run of this exact lane WITH pika flex = crisp colored (used as the 2MP source, frame verified). | FIXED (n164 pika flex @1.0 restored) → re-run pending via A17 proof |
| 12-16 08:57 | A7 2MP (first run) | **GRAY** — flat gray-brown noise on a GOOD (crisp) 12-15 15:42 source. Root cause: fl2va UNET short-step refine with no turbo-class LoRA. | FIXED (n129 fl2v turbo 8step @1.0) → re-run pending |
| — | A1–A3 CINE set (fixed) | awaiting author run (A17 first) | → winner LOCKED as the H3 cinematic layer |
| — | A18–A20 C-route twins (NEW) | awaiting author run | → if the style reads well on the fast route, CINE verdict + all production moves to the ~166 s/15 s class route (D200 winner) — the 11-min pika-class route becomes the fallback reference |
| — | A8→A11 upscale chain | awaiting A1–A3 pick | → confirms locked ranking |
| — | A4/A5 drift90 v04 | awaiting author run | → continuity flow LOCKED or REJECTED |
| — | A13/A14 360 pair | awaiting (A14 blocked) | → 360 lane LOCKED |
