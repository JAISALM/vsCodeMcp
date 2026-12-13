# CH3 — thejaisalcut (film lane — THE one being restructured)

> SEPARATED BOARD — 2026-12-13 (D448). One channel = one file = one session type.
> Session type: **one remake / one item per session**.
> **NEXT SESSION = D449 RESTRUCTURE (author, 2026-12-13: "we will continue working on the architecture and restructing of of channels 3, because the result im getting whenever i ask something to u is garbage nowdays … we will work on this tomorrow and get a betetr working items").**

## Identity
- Handle: thejaisalcut — "where as artist i perform" (author)
- Positioning (D258): **CINEMA channel** — art + film festival, slow-burn, its own timeline; NOT in the daily 3-channel target
- Characters (D137): char1 **Jaisal** (~26, wavy black hair, slim, black t-shirt) · char2 **Zidhan** (loose top bun, white t-shirt) — face refs `krea2_char{1,2}_face_{a,b,c}_*.png` (D022/D023)
- Pipeline: Krea2 ref set → MiniMax H3 R2V (2–3 refs max, D020/D021) → 1–2 cinematic hero beats max · build standard = `docs/WORKFLOW_BUILD_STANDARD.md` (plan → build → handoff, 10-item bar)

## QUALITY SIGNAL (author) — the restructure driver
- 12-13 00:3x: "the result im getting whenever i ask something to u is **garbage nowdays** … get a **better working items**"
- 12-12: whole test sweep rated **1/10** ("im gonna snap") → root cause = template leftovers in prompts/refs, no audit gate → **D447 created**
- 12-07: S1 run — "this pathetic, we are way behind our target" (outfit drift + beep)
- Pattern (what keeps failing): (a) template leftovers in prompts/refs · (b) prompts not written to the in-house 15s standard (ref0 binding + event curve — turn 915) · (c) no pre-run audit (→ D447) · (d) results judged per-clip with no shot-level pass/fail.

## State (2026-12-13)
| Piece | Status |
|---|---|
| Quality contract DRAFT v1 (D437): pre-handoff gate + script/video rules + ONE-ROUND contract + fix→rule loop | ✅ `docs/JAISAL_CUT_QUALITY_RULES.md` — **awaiting author approval** |
| 15s in-house prompt standard (ref0 binding + event curve) | ✅ measured 12-07 (turn 915) |
| Build standard (10-item bar) | ✅ `docs/WORKFLOW_BUILD_STANDARD.md` (T924/T925) |
| Audit gate | ✅ **D447** (12-12) |
| Reframe layer editor (SAM 3.1, timeline, masks) | ✅ `E:\reframe` + test workflow (synthetic media, validate 0/0) |
| LayerGen (layer canvas, 73e6f26) + LayerForge (in-ComfyUI) | ✅ installed |
| EXO2EGO 3rd→1st person (WSL, 5-button kit) | ✅ 100% ready — `docs/EXO2EGO_KIT.md` |

## AUTHOR GATES (each separate — D367)
1. **Contract v1 approval** (D437) — approve/amend `docs/JAISAL_CUT_QUALITY_RULES.md`.
2. **First remake pick** — AYKO vs Ponman (author's call).
3. **Language call** for the remake.
4. **His top-2 fixes** from the last outputs (author's ranking, not the agent's).

## ITEMS (each separate — work ONE per session, author sets the order)
| # | Item | Where | State |
|---|------|-------|-------|
| 1 | **D449 RESTRUCTURE** — define what a "working item" is per shot/pipeline step (runnable + D447-audited + prompt-in-file + refs verified + shot-level pass/fail) → rebuild the remake pipeline to it | board + contract | **TOMORROW — before any run** |
| 2 | W2 h3i fusion v0.3 @ 0.8 (jaisal + hibiscus + tattoo) | `minimax_h3_fusion\h3i_fusion_2image_test.json` | ✅ ready (in-UI state intact) |
| 3 | W1 IG46 fusion | `ideogram46_pp\image_ideogram_4_6_image_edit_fusion.json` | ✅ ready |
| 4 | Olympic v3_floral 10 s — **12-13 05:3x re-audit: n138 positional+named = jaisal 2157c, NO spacecraft/helmet; media = jaisal face-lock + portrait** | `movies\motion\test_h3_race_15s_olympic_v3_floral.json` | ✅ validate 0/0 |
| 5 | Keystone 1-min — **12-13 05:3x: H3PromptIDE n2031 (link 48 → R2V prompt input) was OVERRIDING the fixed jaisal widget with template clown 2714c → synced to jaisal 977c; refs = jaisal + ep1_env ✓** (1 min = H3ClownChain segments, 7×8 s — H3 = 5–15 s per generation, D447-4) | `motion_continuity\long_chain_keystone_and_late_lock.json` | ✅ validate 0/0 |
| 6 | Blender camref — **12-13 05:3x: named widget still carried template female prompt 2673c (UI prefers named!) → synced to positional agnostic 832c** | `minimax_h3_r2v_blender\h3_r2v_blender_camref_test.json` | ✅ validate 0/0 |
| 7 | Reframe inpaint (SAM 3.1 layers, rough-cut + grey-128 mask) | `reframe\reframe_h3_inpaint_test.json` | ✅ synthetic media ready · validate 0/0 |
| 8 | S1 pika_flex 10 s (royal-blue race, prompt to 15s standard) | `movies\motion\test_h3_race3_S1_pika_flex.json` | ✅ delivered 12-11 — author run (D192) · 12-13 07:3x: LoRA path fixed → **validate 0/0** |
| 9 | **INPUTS + NOTE SWEEP** (author 12-13 07:3x: fill all test inputs + "add note explaining what that workflow is doing in each workflows") | ALL 25 test workflows (this board ×8 + codecopsd ×8 + ABCD ×3 + behavior ×2 + doodle ×2 + PixelAI + Ashmo + reframe official) | ✅ DONE — **25/25 validate 0 errors + 25/25 plug-and-play (08:4x final)**: 2nd restart (07:44:42) cleared the 3 pack-class files · codecopsd ×8 = **pack's own samples restored 08:1x** (author 0.2/10 verdict) · **Ashmo n138 named-prompt leftover FIXED 08:2x** (0/0 30/30) · **08:4x NAMED-MEDIA sweep (author: "plug and play … default working workflow"): 8 stale named media slots fixed in 7 files** (camref ×3 `character-ref-2.png`/`environment_reference.png`/`camera…(1).mp4` → the present files · reframe test `mask….png` → `.mp4` · S1 `ref_pilot_profile.png` → `QWEN21_JAISAL_00007.png` · behavior ×2 `queen-face_.png`+`second_reference.png` → face refs · ABCD E+F `ref_pilot_profile.png` → `char1_sheet.png`) — the UI prefers NAMED → these rendered as missing images · 7/7 re-validate 0/0 · S1 + olympic repo masters created (were missing) |

**12-13 07:3x INPUTS + NOTE SWEEP (author's active ask — closed same turn):** (a) missing inputs filled: reframe test n16 `first_frame_ref.png` → `jaisal_face_frontal.png` · reframe official example 4/4 (rough_cut/mask/jaisal/guide → staged media) · S1 n145 + ABCD_T2V (internal 134) LoRA flat names → the `pika_h3_flex\` subfolder copies (both exist) · PixelAI `Minimax-h3_Singularity_…` UNET → `minimax_h3_ref2va_pruned_int8_convrot` (closest available; author may name the real one) + clip → `qwen3vl_32b_minimax_h3_nvfp4_awq` · Ashmo `style_01..09.png` → first 9 of the 12-10 `pradhaana_pp_h3style_00001..00009_.png` (STAGED output→input, byte-exact; author: name any other 9, one-turn re-wire). (b) **Note node added to ALL 25** (native shape from author-saved note, top-left) — each says WHAT the workflow does, lane, every input + role, expected output, checks, run caveats. (c) D447 re-validation: **22/25 = 0/0 green (final 07:5x)** · 3 remaining = pack classes only (extreme + pi_h3_dwd: piFlow ×3 · singularity: SelfLiftH3Sampler — all live on the pending 2nd restart) · desk_setup ×2: clip fixed + `codecopsd_minimax_h3_image.safetensors` **2,620,463,888 B DOWNLOADED 07:5x** (HikariDawn/CodecOPSD-H3-Image) → both validate 0/0 live. (d) EXCLUDED = author's use-case inputs kept intact: h3i + IG46 fusion (notes added only).

**12-13 05:3x D447 full re-audit** (all 7 test workflows + media + models + pack — `session_tmp\verify_all_wf.py`): olympic = clean · keystone = IDE fix · camref = named fix (both validate 0/0) · codecopsd ×4 = mbappe clip + 2 refs wired, pack in live tree, 6/6 models on disk (sol_vae fp16 ✓; int8 = desk_setup only) · reframe = official example workflow downloaded (`ReFrameVideo_H3_example_workflow_api.json` — flow: LoadVideo → **ImageToMask → ReframeH3InpaintMask** → R2V; their editor `E:\reframe` :8765 = the timeline/layer UI) + our synthetic test ready · EXO2EGO = bats CRLF + `echo.` + venv PATH fixed (demo + run_clip + run_sample; venv = Linux layout `bin/python` ✓, all weights ✓).

## SESSION PROTOCOL (one remake / one item per session)
1. Open with the board's top item (author may reorder — his priority, D367).
2. **D447 audit gate** on ANY workflow before it is called ready (dump prompts + refs → ours? → media staged → duration stated).
3. Build to the 10-item bar (`docs/WORKFLOW_BUILD_STANDARD.md`) — missing item = draft, said explicitly.
4. One-round fix contract (D437): author's fix → agent applies → rule recorded in the D437 doc → next item.
5. Close with the board updated (item state changed) + memory + per-channel commit.

## Pointers
- Quality contract: `docs/JAISAL_CUT_QUALITY_RULES.md` (D437)
- Build standard: `docs/WORKFLOW_BUILD_STANDARD.md`
- Prompt standard: `docs/MINIMAX_H3_R2V_PROMPTING_GUIDE.md`
- Master spec: `docs/CHANNELS_PLAN.md` §Channel 4
- Shared tools/actions: `docs/channels/SESSION_PROTOCOL.md`
