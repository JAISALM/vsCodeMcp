# STRICT ENFORCEMENT — Delivery Gates for Every Workflow

**Origin (author, 2026-12-16 ~17:50):** "we should not only fix that, i want to enforce strict rule that
these kind of silly mistake wont happen again / i want more and more stricter rules for each and every
instruction i gave. You think i spend a whole day designing this architecture for you to skip my
instructions and deviate from the plan??"

This file is the enforcement surface. **Every rule below is a DELIVERY GATE — a workflow that fails any
gate is NOT delivered, and the failure is reported with the exact evidence.** Rules are ordered by the
failure they prevent.

---

## S1 — Prompt-chain integrity (root cause of the 12-16 Run-3 wrong prompt, A18)

The Run-3 failure: A18's `n138` held the correct 2175-char canonical prompt in `widgets_values[0]`,
but its `widgets_values_named` dict still carried a STALE entry
(`{'value': 1324, 'text': 373}`). The UI→API converter **prefers `widgets_values_named`** — so the
run executed the 1324-char text, not the canonical prompt. The alignment script that missed it
filtered named entries by `len > 1500`, so both stale entries (1324/373) survived.

**Gate (mechanical, every build/edit touching any text node):**
1. After ANY prompt edit in ANY lane: trace the conditioning input's `link` → source node → read the
   source's text from `widgets_values` AND from EVERY `widgets_values_named` entry.
   All text-bearing keys (length > 500) must equal the canonical prompt
   (length 2175 + trigger `ASTROCINEMAV01K2T` + `NO music` + `<Picture 1>` anchor).
2. NO length heuristic when syncing text — update EVERY named text key and the positional array.
   ("Update both `widgets_values` and `widgets_values_named`" is ABSOLUTE, not "the ones that look
   relevant".)
3. Content checks on assumed node IDs are INSUFFICIENT — the wiring trace (slot → link → source) is
   mandatory, because a correct node at the wrong slot is invisible to a content check.

**Verify:** `session_tmp/strict_audit.py` §4 (ran 12-16: all 3 lanes PASS).

## S2 — Refinement chain mandatory (author 12-16: "there is no face refinement node linked to any of
the workflow … no refinement node which will make overall video better without taking much time on
upscaling … both are missing")

Every delivered generation lane = **generation → PASS 1 FACE → PASS 2 OVERALL → save**:
- PASS 1 (face): decode → `CreateVideo` → `GetVideoComponents` → `VAEEncode`(+Audio) →
  `LearnedLatentUpscale 1.0` → `LTXVConcatAVLatent` → 4-step `er_sde` / `beta`/4/0.25 refine pass
  (model chain + `h3_upscale_refiner_int8 @1.0` + `MiniMaxH3SigmaShift 12/3` + 209-char material
  prompt) → **`MiniMaxH3FaceRefineLatentStar7`** (face_yolov8m · 真人保真 · 主人物 · 4 steps ·
  canvas 自动 · blend 0.9 · feather 20 · preserve_repair_detail True) ←
  `MiniMaxH3MaterialPromptStar7` **output [4] = refine_context** (NOT output 0) →
  `MiniMaxH3ChunkedDecodeStar7`.
- PASS 2 (overall, "not a major upscaling"): same encode → refine pass (no face node) →
  `VAEDecode`(+Audio) → `CreateVideo` → `SaveVideo`.

**Hard-wired shapes (validator-caught, do not regress):**
- **D498 (12-17 00022 ghosting, frame-verified):** a refine/upscale pass is a MODEL-CLASS operation — it must run the proven v02 recipe on its OWN model chain: `UNETLoader minimax_h3_fl2va_pruned_int8_convrot` → `LoraLoaderModelOnly minimax_h3_fl2v_turbo_8step @1.0` → `h3_upscale_refiner_int8 @1.0` → `MiniMaxH3SigmaShift 12/3`. NEVER on the generation lane's stack (ref2va + pika turbo + CINE/style LoRAs — a style LoRA in the refine pass visibly dissolves the subject: 12-17 06:57 run, 00022). **AUDITED mechanically:** `strict_audit.py` D498 gate checks the refiner's model chain for the fl2va base + fl2v turbo and for the absence of ref2va/Cinema/pika — a lane that fails this gate is not delivered.
- `BasicScheduler` (core) HAS a `model` link input — feed it the sigma-shifted model (v02 n111→n121).
  A scheduler without its model input = `required_input_missing`.
- `GetVideoComponents` input `video` expects **VIDEO** type — `VAEDecode`/`ChunkedDecodeStar7`
  produce **IMAGE**. Insert `CreateVideo` (24fps/sRGB) between them (the A1 family's own
  IMAGE→VIDEO converter).
- `FaceRefineStar7` widget tail (UI order): `[...custom_feather(20), seed, control_after_generate,
  preserve_repair_detail]` — 17 values: seed=INT, control=STRING ('fixed'), preserve=BOOL (True).
  The hidden control widget between seed and preserve is the one that mis-mapped in Run-1 of the
  graft ("preserve_repair_detail: expected BOOLEAN, got int" = seed landed on preserve).

**Verify:** `strict_audit.py` §6 (face node + chunk decode + material prompt + 3 samplers) +
`validate_workflow` 0/0 + reverse-BFS reachability of EVERY grafted node from the save node
(`strict_audit.py` §3 — "all 27 grafted nodes reachable" ×3 lanes, 12-16).

## S3 — Seed determinism (D489)

Comparison lanes share ONE pinned seed — **261662374822964 fixed** — in EVERY `RandomNoise` AND in
the FaceRefineStar7 internal seed. `randomize` = no reproducible comparison, no re-run.

**Verify:** `strict_audit.py` §5.

## S4 — No gray (D482)

pika-class UNETs REQUIRE the pika turbo LoRA @1.0 in the model chain (the 12-16 13:52 gray root
cause = stripped turbo LoRA). Native-turbo UNETs (omniref) = N/A. VAEs fp16 (D486). Verified FROM
THE FILE before delivery, never assumed.

**Verify:** crisp audit (registry rows A1/A32/A18, 12-16 16:3x) + `strict_audit.py` §1 header checks.

## S5 — 3-min workhorse default (author 12-16 17:2x: "i dont see any quality difference between
11 min and 3 min worklos, i prefer 3 min one")

A32-class (pika + kitchen sparse, 20.9 s/it ≈ 3 min) is the DEFAULT production lane. 11-min dense
(A1) only on explicit author request.

## S6 — Same-turn hygiene (D478/D479/D480/D481, existing — now gates, not to-dos)

Registry row SAME TURN · LoRA card SAME TURN · doc box IN EVERY FILE (the refine-tail section was
appended to all 3 doc boxes 12-16) · backlog report at session start.

## S7 — Standing author rules (unchanged, non-negotiable)

D192 author runs every workflow (agent never queues) · D367 no creative decisions · D041 NO music
verbatim in every prompt · D462 realism guide per prompt · D291 strict failure reporting (name what
failed + what was fixed + next tier) · T949 repo + UI copy SAME TURN, verified by byte-identical
compare (`strict_audit.py` §2).

## S8 — RAG cadence (D291 + D492 pause + D494)

**ONE RAG CALL PER DAY, 08:00 IST (D494, author 12-16):** processing beats fetching — no extra
passes if there is no time to deep-dive every item. `VsCodeMcp-RagDaily` = daily 08:00 (verified) ·
`VsCodeMcp-RagEvening` REMOVED (verified) · reminders aligned (morning check 08:00, evening deleted).
audit.log + scheduled.log + skips.log are the evidence surfaces, not LastTaskResult.
**D497 PAUSE (author 12-17 05:09, supersedes the D492 resume plan):** ALL RAG OFF 12-17 → 12-24
(low internet speed — no fetching without time to deep-dive). RagDaily stays **Disabled** through
the pause (verified 12-17; no RAG processes running) · **first resumed slot = 12-25 08:00**
(re-enable RagDaily before it — one-shot reminder 12-25 07:45) · the 8 DEEP-DIVE candidates from
`digest_2026-12-16.md` carry in memory and get presented at the first post-pause session.

---

## Enforcement procedure (every delivery, in order)

1. Build/edit (smallest change, shapes copied from known-working files).
2. `strict_audit.py` — header + T949 byte-identity + reachability + prompt chain + seeds + refine
   chain. ALL PASS.
3. `validate_workflow` — 0/0 + no pruning warnings × every lane.
4. Registry row + doc box updated SAME TURN.
5. Memory (DECISIONS/CURRENT_TASK) + commit SAME TURN.
6. Reply names: what was verified, what the author must run, what to check.

A gate failing at ANY step = stop, root-cause with evidence (D291), fix, re-run gates 2-5.
Never "probably fine" as a final answer.
