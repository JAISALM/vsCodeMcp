# SESSION HANDOFF — 2026-12-28 (READ THIS FIRST in a fresh session)
**Author is exhausted after a week (Dec 22–28) with no finished video. He wants this
document to be the single source of truth. Do not re-ask what is written here.
Full analysis: `D:\models\vsCodeMcp\WEEK_ANALYSIS_1228.md`.**

## Current state in one paragraph
CH2 "Pradhana" (Malayalam animated Shorts, 9:16) has 4 episodes scripted + 5th/6th
planned, a working audio chain, and a full sprite set — but **no approved frame and no
video**. The visual pipeline was never proven. The author approved **ALL-CARTOON**
(flat characters + flat backgrounds) on Dec 28 and identified **proportions** as the
biggest blocker. The Thames investigation (below) shows the fix direction: draw the
character in **code** (Pen API), not with a diffusion model.

## The Thames answer (investigated Dec 28 — this is the key finding)
Thames was built with **Remotion + Three.js** at `D:\models\shorts\remotion\` (src\thames,
src\bridge). Its characters are **code-drawn** by a 909-line Canvas2D engine
`D:\models\shorts\remotion\src\bridge\toon.ts` (Pen class, superellipse heads, bean
torsos, single-stroke limbs, builds adult/stout/kid, design space 600×1000, soles
y=975) and placed as camera-facing billboard planes (`src\thames\char.tsx`). **Proportions
are numbers set once — identical every frame, no diffusion model.** That is why Thames
looked right and why every image-model attempt this week drifted.
The CH2 rework (Option A, `docs\CH2_PRODUCTION_WORKFLOW.md`) was: rework toon.ts/cast.ts
toward South Toons humanoid kids (dot/oval eyes, flat-colour clothes) — **never done**.
Tests A/B failed on execution (missing Bridge.tsx, Kenney GLBs, plain Lambert interiors,
0-byte QA files), not on the approach. The HyperFrames skills (`reverse-any-video`,
`style-sampling`) are a **different, newer system** — not Thames.

## What is proven (do not redo)
- **Qwen Image 2.1** = image engine. 5 poses + 9 extra assets accepted; plates P1,
  P1v2, P1side, P1ksrtc, P1flat all good standalone. Stack in live tree
  `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\` (bf16 UNET 14.2 GB,
  qwen3vl_8b int8 10.1 GB, VAE bf16, VNCCS PoseStudio V1 LoRA @1.0). Seed 261662374822964.
  Builders: `D:\models\vsCodeMcp\utilities\build_q21_pose_test.py`, `build_q21_one.py`
  (idx 0–10: bus/phone/typing/counter/NPCs/sit_bench/hero_sit/sticker_sit), `build_q21_plate.py`
  (idx 0 P1, 1 P1ksrtc, 2 P1flat, 3 P1side, 4 P1v2).
- **Sprites (13, accepted):** `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\`
  — shunyan stand/sit/sit-sad/face/walk/phone/typing/counter, bus_side, NPCs ×5.
- **Audio chain:** VoiceStudio 0.6.3 MCP :3900, cloning only (D581, author records all
  characters, no RVC/design voices); Demucs clean ~1.2 dB; bed mix G5 PASS; 130 ml_text
  caption cards at `D:\models\vsCodeMcp\benchmark_1224\assets\ml_text`. D041 no music.
- **Compositor mechanics:** `D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py` +
  `shots.yaml` render 1080×1920/30fps clean (camera moves, fx, captions after fx).
  Mechanics proven; integration look was never approved.
- **All-flat test (Dec 28):** `golden_frame_sh01_flat.py` → `golden_sh01_flat.png`:
  first frame reading as ONE style (flat grey character on flat cartoon bench, plain
  paste, no AI). Remaining flaws = sprite quality (bean head, thin legs, feet at bench
  level) — the old sit_side sprite.

## What failed (do not repeat)
- **Krea2 v1–v5:** bean head/flat/dot eyes reliable; line limbs + empty face impossible
  at any prompt/scale (v3/v4/v5 stand tests all grey tube limbs + nose/ears). REJECTED.
- **Flat-on-photoreal compositor (demo + golden V1/V1b/P1v2/side):** floating sprite,
  no seat contact, too small. `cmd_build` used `spr.width * scale * 0.45` (21.7% of
  height) + eyeballed anchor. Flip approach rejected as a hack.
- **Ideogram 4.6 Edit insert route (7 attempts):** fixes one flaw, introduces another;
  sticker outline (v6/v7) made the character project but drifted from identity
  (ears, detailed hair, normal kid) and **every frame needed supervision**. REJECTED
  as not automatable. Workflow: `utilities\build_ideogram_edit_sh01.py`.
- **Pixaroma API:** converter passes the whole state blob as one text input → sheet,
  not a cycle. Agent-side workaround: `utilities\build_pose_test.py` (single pose).

## Open decision (the author must pick — do not decide for him, D367)
1. **Code-drawn Shunyan (Thames toon.ts rework):** draw kid proportions in code
   (head ~¼, dot eyes, flat grey, thick outline), billboard over flat Qwen plates or
   Remotion world. Proportions guaranteed; one design pass, then mechanical.
2. **Flat image-model sprites:** regenerate poses flat + chunky (sticker proportions,
   idx 10), cut, `compose.py` batch render. Faster to start; identity drifts per pose.
3. **Stop CH2** and return to CH1/CH3.

## Rules that bind every session
- D554 one brain at a time, agent never starts models · D041 no music · D192 no agent
  ComfyUI runs (waived Dec 26–28 by author for **sequential** runs while LLM up only) ·
  D367 no creative decisions without author choice · D493 ComfyUI 06:00–18:00 IST ·
  D518 state destination before downloads · full paths always · seed 261662374822964.
- Brain: Muse-Glimmer-1.5-30B-NVFP4 @ http://localhost:8105 (no `-np` flag).
  ComfyUI: http://127.0.0.1:8188, RTX 5090 34.2 GB, live tree
  `E:\comfyUi_latest\ComfyUI_windows_portable\` (D281 two-tree gotcha).
- Session-start protocol (D496): read PROJECT_STATE + CURRENT_TASK tail + DECISIONS tail
  + WORKFLOW_QUEUE, emit MEMORY LOADED line, then answer.

## Key files
- Scripts: `D:\models\vsCodeMcp\benchmark_1224\claude_handoff_southtoons\02_what_we_have\story_ep1_full_draft.md`
- Gate detail: `D:\models\vsCodeMcp\benchmark_1224\scene01\GATES_1_2_3_DETAIL.md`
- Production options: `D:\models\vsCodeMcp\docs\CH2_PRODUCTION_WORKFLOW.md` (12-28 addendum)
- Own-skill research: `D:\models\vsCodeMcp\docs\CH2_OWN_SKILL_RESEARCH_1226.md`
- Reference frames (23, South Toons): `D:\models\vsCodeMcp\benchmark_1224\scene01\references\southtoons_frames_hd\`
- Thames engine: `D:\models\shorts\remotion\src\bridge\toon.ts` + `src\thames\char.tsx`

---

## ADDENDUM 2026-12-28 18:5x — Benchmark complete, Nemochonk wins, renders start 12-29

- Section 1 (cabin geometry): Nemochonk 29/30, Qwen4 27/30 (self-scored; grammar scores invalid — characters never requested). Section 2 (occupants/rain/exterior): Nemochonk 27/30 pure model code; Qwen4 24/30 after author-authorized 1-char patch + composition gate rewrite (Qwen rebuilt the Pen engine; all passengers blue fallback). Combined 56/60 vs 51/60.
- Author decision: **go with Nemochonk**. Next: `D:\models\jaisals_workbook\02-ch2-pradhaana\board\WO-20261229-threejs3-nemochonk.md` — merge into `src\videos\shunyan\cabin.ts` (8 exports), fix strap/rain/trees, `BusCabin10s` + still f150 first, then 10 s video. Lane: `board\benchmark-threejs3\nemochonk\`.
- Animation answer (decided): occupants are static Pen billboards facing the camera (lookAt); life = camera push-in + strap swing + rain + exterior scroll + Shunyan vibration bob (position offset only). Limb animation / blink redraw = v2 stretch.
- DECISIONS → D589. Qwen patched file SHA-256 `3D421DCE...`; `cabin_test_nemochonk.ts` hash unchanged `45B4FBA6...` (frozen).