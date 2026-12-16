# PRODUCTION ROUTE MATRIX — scenario → lane, locked (2026-12-16, D484 + D485 + D487)

**D487 (12-16 15:5x, author: "i actually think pika h3 can do better than omniref with only image being passed
as reference" + "we shouldnt compromise on quality at all"):** CONFIRMED from records — image-only refs →
**pika-class** (flex6 "good one" 12-13 · crisp control 12-15 15:42 · rank-1 speed class 11-30 table); omniref's
proven wins are **video/audio refs** (D200 omni-ref favourite · 569.8 s with-video fastest). **Quality is the
primary axis; speed only ranks within a quality-verified class.** CINE style verdict order = **A1 → A2 → A3
(pika-class first)**; the A18-A20 fast twins = speed class of the WINNING style (drafts), not the verdict path.

**Why this file exists:** author 12-16: "we need this clarity before starting our production work —
we should not spend this much time on generation and upscaling… think about making a 10 min film in
one day". Every production build picks its lane FROM THIS MATRIX. No re-testing a route with a verdict
in the records.

**D485 (12-16 15:1x correction — author: "i do remember pika h3 was faster than omniref at some test"):
CONFIRMED from records.** The 11-30 consolidated table (PROJECT_STATE, single source of truth) carries
**Pika H3 Flex + Kitchen INT8 = RANK 1 MEASURED (fastest per-iteration: 4.98 s/it, 5 s @ 1 MP = 66.86 s)**
— pika was faster than C in the short-clip class. C wins at 15 s and with-video (both measured).
The crossover is real and length-dependent — both are in the matrix.

## Evidence base (records, not opinion)

| Record | Finding |
|---|---|
| **PROJECT_STATE speed table (consolidated 2026-11-30, single source of truth)** | **Rank 1 (measured): Pika H3 Flex + Kitchen INT8** — `minimax_h3_fl2va_pruned_int8_convrot` + 2 bf16 LoRAs @1.0, 6 steps — **4.98 s/it; 5 s @1 MP = 66.86 s** (dense = 114.4 s = 2.65× faster). Rank 2 (DEFAULT): **C FastH3 OmniRef** — 16.2 s/it no-video · **569.8 s with-video = fastest overall** · **author favourite (10-30)**. Rank 3: D i2v 22.2 s/it. Rank 4: B HyperFlow 631 s. Rank 5: A NVFP4 653 s (follows video ref hard) |
| **Kitchen run record (2026-10-30, EXPERIMENTS + WORKFLOW_HISTORY + CURRENT_TASK prev)** | `pika_h3_flex_ref2va_kitchen_LOCAL.json` 5 s 1 MP = `6/6 [00:29, 4.98 s/it]`, **Prompt executed 66.86 s** (dense 114.40 s) — Kitchen INT8 kernel fired, beat community 8 s/step 5090 claim. **15 s extrapolation ≈ ~230 s (~3.8 min)** (superlinear ~6.6× per-step, NOT measured). 480p variant built same night (15 s ≈ 75-90 s) |
| **D200 ABCD speed test (10-25/30)** | C = 166.1 s controlled (15 s @ 1 MP, first pass ~131 s) · with-video 569.8 s = fastest of A/B/C/D · author favourite quality |
| **D362 (12-04)** | pika DENSE class 15 s = 87.3 s/it (v1, before kitchen chain) — this is the number behind the old "pika = 11 min" perception; the KITCHEN chain is what rank 1 runs on |
| **CodecOPSD ladder (12-13, author ran + judged, outputs 13:04-14:17)** | **flex6 (6 steps, pika-flex comfy LoRA, VAE fp16, no SparseAttention) = 57.59 s @ 124 f — author: "good one" ⭐** · extra_acceleration = 30.60 s @ 124 f — "good" · turbo4 (4 steps) = 47.38 s — "quality is bad" · extreme (2 steps) = 20.72 s — "low quality" · **h3_r2v_blender_camref_test = "works well"** (0/0 ✓ 22/22, 12-16) |
| **Olympic root cause (12-13 18:4x, EXPERIMENTS)** | olympic-bad vs flex6-good diff = VAE int8→**fp16** (`minimax_h3_sol_vae_fp16`) + H3SparseAttention 0.15 on→**off** + LoRA v1 build→**comfy build** (`pika_h3_flex_ref2va_comfy_bf16`) — the same root-cause family as D482 gray |
| **D482 (12-16)** | Short-step lanes on pruned-int8 UNETs need family-matched turbo-class LoRA or gray. C-route UNET = turbo architecture → N/A there |
| **D483 (12-16, measured)** | CINE style LoRAs bind 100% on both C-route and pika-class UNETs (50/50 blocks × 4 modules, header-verified) |

## THE MATRIX (workhorse per scenario — D485 corrected)

| # | Scenario | WORKHORSE (label) | File (UI `user\default\workflows\`) | Measured | Quality record | FALLBACK |
|---|---|---|---|---|---|---|
| 0 | **Short clips ≤5 s / drafts / fast iteration / live-class speed** | **Pika H3 Flex + Kitchen INT8 — RANK 1 MEASURED** | `movies\motion\pika_h3_flex_ref2va_kitchen_LOCAL.json` (0/0 ✓ 22/22, 12-16) + `_480p` | **5 s @ 1 MP = 66.86 s (4.98 s/it)** · 15 s ≈ 230 s (extrap, unmeasured) · 480p 15 s ≈ 75-90 s | character/face-focused fine-tune (rank-1 verdict, 11-30) | flex6 pack lane (row Q below) |
| 1 | **i2v — reference image → video** | **C i2v** | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_novideo.json` (0/0 ✓ 22/22) | **~131-166 s (16.2 s/it × 8)** | D200 winner + author favourite | **F pika i2v** `ABCD_test_F_PikaFlex_I2V.json` (0/0 ✓) — motion-class pick |
| 2a | **ref2v — IMAGE refs only (D487: pika-class confirmed for this class)** | **CINE pika-class A1-A3** (style verdict A1→A2→A3) | `movies\motion\CINE_{A,B,C}__olympic__v01.json` (0/0 ✓, VAE fp16 + turbo LoRA — crisp recipe) | **~11 min/15 s** (87.3 s/it × 6 NFE, D362 + 13:52 run) | flex6 "good one" (12-13) · crisp control (12-15 15:42) · rank-1 speed class (11-30) | E pika ref2va (no style) |
| 2b | **ref2v — with VIDEO/AUDIO ref** | **C ref2v (omniref)** | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE.json` (0/0 ✓ 24/24) | **569.8 s = D200 fastest with-video** | D200 omni-ref winner (image+video+audio), author favourite | **E pika ref2va** (0/0 ✓) |
| 3 | **CINE style verdict (D487: quality-first order)** | **A1 → A2 → A3 (pika-class)** — then A18→A19→A20 (fast twins) = speed class of the WINNING style (drafts) | `movies\motion\CINE_{A,B,C}__olympic__v01.json` (0/0 ✓) · fast twins `CINE_Croute_{A,B,C}` (0/0 ✓ 26/26, VAE fp16 D486) | pika ~11 min · fast twins ~3 min | pending CINE style verdict (D483 fit proven both routes) | — |
| 4 | **t2v — zero refs** | **C t2v** | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_t2v.json` (0/0 ✓ 21/21) | C-class per-step (total unmeasured — flag) | untested total | **E pika t2v** `ABCD_test_E_PikaFlex_T2V.json` |
| 5 | **Upscale / final grade** | **2MP DIRECT** | `movies\motion\video__h3__upscale_2mp__face__v03.json` (0/0 ✓ 27/27) | **UNMEASURED — one run locks it** | 12-15 15:42 crisp frame from this class | two-pass (A15) |
| 6 | **Drafts / probe** | CINE_A_QUICK (5 s / 0.4 MP) | `movies\motion\CINE_A_QUICK__olympic__v01.json` (0/0 ✓) | **~2 min** | D482 recipe-proof | — |
| Q | **Quality baseline lane (author's "good one", 12-13)** | **flex6 recipe** | `codecopsd\CodecOPSD_anime_karate_flex6.json` (0/0 ✓ 19/19, 12-16) · S1 `movies\motion\test_h3_race3_S1_pika_flex.json` (0/0 ✓ 39/39) | **57.59 s @ 124 f** (extra_acceleration 30.60 s) | **flex6 = author's "good one" — the quality bar** | — |

## Pika vs omniref — the crossover (measured, this is the answer to "pika was faster")

| Class | Winner (measured) | Numbers |
|---|---|---|
| **5 s @ 1 MP** | **PIKA (kitchen)** | **66.86 s** (rank 1) vs C ≈ 130 s+ (16.2 s/it × 8 + overhead) |
| **15 s @ 1 MP, no video** | **C** | **166.1 s** (D200 controlled) vs pika-kitchen ≈ 230 s (10-30 extrapolation, unmeasured) |
| **15 s with video (ref2v)** | **C** | **569.8 s** = D200 fastest overall; pika with-video never cleanly measured (v1 dense 180-263 s/it, cancelled) |
| **~5 s with refs (pack class)** | **PIKA (flex6/extra)** | **57.59 s / 30.60 s** @ 124 f — both author-judged "good" |

Why: per-step cost scales superlinearly with clip length (10-30 note: ~6.6× from 5 s → 15 s).
Pika's 6 cheap steps win the short class; C's 8 native-turbo steps win the long class. **Both are right —
at their lengths.**

## Quality baseline recipe (D485, from the 12-13 flex6 "good one" + olympic root cause)

Any pika-class lane built for finals must carry the **flex6 recipe** or the deviation is flagged with
the quality risk:
1. **VAE = fp16** — `minimax_h3_sol_vae_fp16.safetensors` (int8 VAE = olympic-bad side of the diff)
2. **No sparse-attention node** in the chain (H3SparseAttention 0.15 on = olympic-bad side; "no
   percentage is lossless" — pack's own note)
3. **pika-flex COMFY build** LoRA — `pika_h3_flex_ref2va_comfy_bf16` (v1 build = olympic-bad side)
4. **6 NFE** — 4 steps (turbo4) and 2 steps (extreme) are author-ruled bad/low quality (12-13)

## 10-min film in one day — corrected math (author's bar)

600 s = **40 clips × 15 s**. Mixed plan with the corrected lanes:

| Batch | Clips | GPU time |
|---|---|---|
| Drafts (kitchen 480p / QUICK, ~1-2 min) | ~80 × 2 min | ~2.7 h |
| i2v finals 15 s (row 1, C) | 28 × 3 min | 1.4 h |
| ref2v finals (row 2, C) | 8 × 9.5 min | 1.3 h |
| t2v (row 4, C) | 4 × 3 min | 0.2 h |
| 2MP heroes (row 5, est. 6 min) | 6 × 6 min | 0.6 h |
| **Total GPU** | | **~6.2 h** — fits 06:00-18:00 with drafts gating finals + overnight batch |

Short-clip scenes (≤5 s beats, the "1 minute = 4-6 beats concatenated" pattern) run on **row 0
(kitchen, 66.86 s/clip measured)** — a 6-beat sequence = ~7 min GPU, not an hour.

## What flips rows to LOCKED (author queues — D192, D487 order)

1. **D488/D489 EQUIVALENCE TEST — 3-WAY CRISP SET (author 12-16 16:0x "same lora in both workflows = same quality as CINE A?" + 16:30: "we need 3 workflows, i will decide whether we need to run CINE B/C after comparing the CINE A result with other paths … no gray or noisy output")** — run set (all 0/0 + T949 16:3x, **seed 261662374822964 FIXED in all three** = identical noise start, only variables = UNET/attention/schedule):
   - **A1 `CINE_A`** — crisp reference (the 15:42 recipe: fp16 VAE + pika turbo @1.0 + style @1.0 + trigger, 6 NFE dense, ~11 min) — **run 1st**
   - **A32 `CINE_A_kitchen`** — pika workflow + same LoRAs, ONLY delta = H3SparseAttention 0.15 (~3-6 min) — **run 2nd**
   - **A18 `CINE_Croute_A`** — omniref workflow + same style LoRA, prompt+refs aligned byte-identical (~3 min) — **run 3rd**
   Author compares all 3 (+ crisp **00018 on disk** `output\video\MiniMax_H3_00018_.mp4`): **if A32/A18 match A1 → that fast lane + 2 refinement passes (A7 face → B5/B6 whole) = production path (11 min retired)**; if not → A1 is the ceiling. **CINE B/C verdicts ONLY AFTER this set** (author's call).
2. **A7 2MP measured run** (one 15 s hero @ 2688×1536): locks row 5.
3. *(optional, closes the last unmeasured cell)* **pika-kitchen 15 s @ 1 MP** (row 0 file, set 15 s):
   replaces the ~230 s extrapolation with a measured number — then rows 0/1 are both measured.

## Standing rules attached

- **D482:** new short-step lane on pruned-int8 UNET → family-matched turbo-class LoRA (gray rule); C-route exempt.
- **D485 recipe (above):** pika-class finals carry the flex6 recipe or the deviation is flagged.
- **D470:** Krea 2 / MiniMax H3 / LTX-2.x / Wan — free production routes (licences verified).
- **D041:** NO music, verbatim, every prompt. **D462:** realism levers stated per delivery (6-section
  bodies carry the 4 pitfalls + negative list). **D480:** every lane file carries its MarkdownNote box.
- **D478:** every new lane gets a WORKFLOW_QUEUE row the same turn.
- **PROJECT_STATE path fix (D485):** rank-1 file now lives at `movies\motion\pika_h3_flex_ref2va_kitchen_LOCAL.json`
  (stale `special\` path in the 11-30 table corrected 12-16).
