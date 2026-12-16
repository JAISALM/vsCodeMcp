# PRODUCTION ROUTE MATRIX — scenario → lane, locked (2026-12-16, D484)

**Why this file exists:** author 12-16: "we need this clarity before starting our production work —
we should not spend this much time on generation and upscaling… think about making a 10 min film in
one day". Every production build from now on picks its lane FROM THIS MATRIX. No re-testing a route
that has a verdict in the records.

## Evidence base (records, not opinion)

| Record | Finding |
|---|---|
| **D200 ABCD speed test (10-25/30)** + PROJECT_STATE speed table | **C = FastH3 OmniRef WINNER**: 15 s @ 1 MP = **166.1 s controlled (first pass ~131 s)**, 16.2 s/it, 8 steps euler/simple + VSA sparse attention. With-video 569.8 s = fastest of A/B/C/D. **Author's favourite quality (10-30: "really liked the output of the 3rd one (C), with or without audio")** |
| Controls (same test) | B ref2va pruned 8-step = 631 s · A NVFP4 = 653 s · D i2v-only = 22.2 s/it |
| **D362 (12-04) apples-to-apples** | pika-flex-class route (ref2va pruned + 6 NFE + kitchen chain) = **87.3 s/it = 3.3× slower than C total**. Pika's value prop = **quality/motion at 6 NFE** (community: "the new king of turbos"), not raw speed |
| **D482 (12-16)** | Short-step lanes (≤8 NFE) on pruned-int8 UNETs need a family-matched turbo-class LoRA or output goes gray. **C-route UNET is a turbo architecture (8-step native) → rule N/A there** |
| **D483 (12-16, measured)** | CINE style LoRAs target exactly blocks 0..49 × {attn.qkv_proj, attn.out_proj, mlp.fc1, mlp.fc2}; both UNETs carry the identical 50-block surface → **style LoRAs bind 100% on C route AND pika-class route** |

## THE MATRIX (workhorse per scenario)

| # | Scenario (author's words) | WORKHORSE (label) | File (UI `user\default\workflows\`) | Measured, 15 s @ 1 MP | Quality record | FALLBACK (label) |
|---|---|---|---|---|---|---|
| 1 | **i2v — reference image → video** (author: "we generated video with reference image… ABCD_test_F_PikaFlex_I2V or something") | **C i2v** | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_novideo.json` (0/0 ✓ 22/22, 12-16 re-verified) | **~131–166 s (16.2 s/it × 8)** | D200 winner + author favourite | **F pika i2v** `ABCD_test_F_PikaFlex_I2V.json` (0/0 ✓ 22/22) — ~87.3 s/it × 6 ≈ 9-10 min; pick when pika's motion class is the priority |
| 2 | **ref2v — image(s) + video ref (+ audio)** (author: "multiple images and video we figured out") | **C ref2v** | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE.json` (0/0 ✓ 24/24, 12-16 re-verified) | **569.8 s = D200 fastest with-video** | D200 winner, author favourite | **E pika ref2va** `ABCD_test_E_PikaFlex_Ref2VA.json` (D362 0/0 ✓) — pika-class 87.3 s/it; carries CINE style LoRAs (A1-A3 proven config) |
| 3 | **multi-image ref (no video)** — style-locked character shots | **CINE twins on C route** (after verdict) | `movies\motion\CINE_Croute_{A,B,C}__olympic__v01.json` (0/0 ✓ 26/26) | ~131–300 s class (C-route UNET + VSA) | style = pending CINE verdict (D483) | CINE A/B/C original (pika-class, A1-A3) — the 12-15 15:42-proven config |
| 4 | **t2v — zero refs** (establishers, transitions) | **C t2v** | `special\ABCD_test_C_FastH3_OmniRef_TEMPLATE_t2v.json` (0/0 ✓ 21/21, 12-16 re-verified) | C-class per-step (t2v total unmeasured — flag) | untested total | **E pika t2v** `ABCD_test_E_PikaFlex_T2V.json` |
| 5 | **Upscale / final grade** | **2MP DIRECT** (one generation at 2688×1536, no second pass) | `movies\motion\video__h3__upscale_2mp__face__v03.json` (0/0 ✓ 27/27, turbo-fixed A7) | **UNMEASURED — one run locks it** (est. 2-4× 1MP time) | 12-15 15:42 crisp frame came from this class | 1MP → upscale two-pass (A15) — only if 2MP-direct is too slow |
| 6 | **Drafts / probe** (does the prompt work?) | **CINE_A_QUICK** (5 s / 0.4 MP) | `movies\motion\CINE_A_QUICK__olympic__v01.json` (0/0 ✓) | **~2 min** | D482 recipe-proof | — |

## Speed classes (measured, for the plan)

- **~2 min** = 5 s / 0.4 MP draft (row 6)
- **~2.5-3 min** = 15 s @ 1 MP on C route (rows 1-4 workhorses)
- **~9.5 min** = 15 s @ 1 MP ref2v with video (row 2 workhorse)
- **~9-11 min** = same scenes on pika-class (fallbacks + CINE originals)
- **2MP hero** = unmeasured (row 5) — the one number we still owe

## 10-min film in one day — the math (author's bar)

600 s = **40 clips × 15 s**. Realistic mix for Ch3: 28 i2v finals + 8 ref2v + 4 t2v + 6 heroes.

| Batch | Clips | GPU time |
|---|---|---|
| Drafts (0.4 MP, 2 per scene) | ~80 × 2 min | ~2.7 h |
| i2v finals (row 1) | 28 × 3 min | 1.4 h |
| ref2v finals (row 2) | 8 × 9.5 min | 1.3 h |
| t2v (row 4) | 4 × 3 min | 0.2 h |
| 2MP heroes (row 5, est. 6 min) | 6 × 6 min | 0.6 h |
| **Total GPU** | | **~6.2 h** |

**Fits the 06:00–18:00 window with prompts/writing included IF:** drafts gate finals (no 15 s reruns),
routes come from this matrix (no mid-day re-testing), finals batch overnight (LM :8108 stopped before
batches), heroes get 2MP-direct. 3 of 40 clips bad on first pass = +9 min, not +3 h.

## What flips rows to LOCKED (2 runs, author queues — D192)

1. **CINE verdict** — `CINE_Croute_A` (A18, ~4 min) → B → C: locks row 3 (style LoRA + which route
   class carries it). Fallback: A1 (11 min) if the fast route's style response is off.
2. **A7 2MP measured run** (one 15 s hero at 2688×1536): locks row 5 (2MP-direct vs two-pass).

After those two: every row above is LOCKED with a measured number and a verdict — production mode,
zero re-testing.

## Standing rules attached to this matrix

- **D482:** any NEW short-step lane built on a pruned-int8 UNET gets a family-matched turbo-class
  LoRA in the chain (gray rule) — C-route lanes exempt (turbo architecture).
- **D470:** Krea 2 Community / MiniMax H3 Community / LTX-2.x Community / Wan Apache 2.0 = free
  production routes (licences verified).
- **D041:** NO music, verbatim, in every prompt (D462 realism guide active on all lanes — the 6-section
  bodies carry the 4 pitfalls + negative list).
- **D462 per-delivery line:** state which realism levers are active whenever a prompt is edited.
- **D480:** every new lane file carries its MarkdownNote box.
- **D478:** every new lane gets a WORKFLOW_QUEUE row the same turn.
