# PENDING TASKS — run board (updated 2026-12-13 00:3x IST)

Source-of-truth run board. Keep in sync with `project-memory/CURRENT_TASK.md`.

## 🏁 THE FINAL LIST (Workflows tab → folder → file), in run order

| # | Test | Folder | File | State |
|---|------|--------|------|-------|
| 1 | **W2 h3i fusion** (v0.3 @ 0.8) | `minimax_h3_fusion` | `h3i_fusion_2image_test.json` | ✅ ready — in-UI state (face + hibiscus + tattoo prompt) intact |
| 2 | **W1 IG46 fusion** | `ideogram46_pp` | `image_ideogram_4_6_image_edit_fusion.json` | ✅ ready |
| 3 | **Olympic v3_floral** | `movies\motion` | `test_h3_race_15s_olympic_v3_floral.json` | ✅ ready — **prompt FIXED** (spacecraft leftover synced to jaisal 100m) |
| 4 | **Keystone 1-min** | `motion_continuity` | `long_chain_keystone_and_late_lock.json` | ✅ ready — **prompt FIXED** (clown-girl → jaisal + ep1 env); 2 images to re-pick |
| 5 | **Blender camref** | `minimax_h3_r2v_blender` | `h3_r2v_blender_camref_test.json` | ✅ ready — **prompt FIXED** (identity-agnostic) |
| 6 | **⚽ CodecOPSD flex6** ← first target | `codecopsd` | `CodecOPSD_anime_karate_flex6.json` | ✅ video = official Mbappé clip (10s 1080p); 2 refs = author's pick; **needs ComfyUI restart** |
| 7 | CodecOPSD extra_acceleration | `codecopsd` | `CodecOPSD_anime_karate_extra_acceleration.json` | ✅ same media; needs restart |
| 8 | CodecOPSD turbo4 | `codecopsd` | `CodecOPSD_anime_karate_turbo4.json` | ✅ same media; needs restart |
| 9 | CodecOPSD extreme | `codecopsd` | `CodecOPSD_anime_karate_extreme.json` | ✅ same media; needs restart |
| 10 | (optional) desk_setup ×2 | `codecopsd` | `CodecOPSD_desk_setup_edit_image_{standard,extra_acceleration}.json` | ⚠️ 2 models to trace + author's 6 images |
| 11 | **EXO2EGO** (not ComfyUI — WSL) | `E:\exo2ego` | `casual-exo2ego` CLI | ✅ 100% ready — see `docs/EXO2EGO_KIT.md` |

Also ready: `reframe/reframe_h3_inpaint_test.json` (synthetic rough-cut+mask made from mbappe, validates 0/0).

## 🔑 The two remaining actions
1. **Restart ComfyUI once** — loads the CodecOPSD pack (`comfy_entrypoint` nodes invisible to static scan) + new model files into dropdowns.
2. Pick the **2 reference images** for the Mbappé CodecOPSD run (Konsa-beating moment, 10s, already wired).

## Node / asset status (authoritative, checked 00:3x)
- ALL nodes live EXCEPT CodecOPSD set (`CodecOPSDLoRA/Ref2VAEncode/FastSaveVideo/ ImageLoRA/ ImageConditioning`, `DWD Decode`, `Load LakonLab Adapter`, `pi-Flow Scheduler`) — pack ON DISK, loads on restart.
- `sol_vae int8_convrot` MISSING (dwd archive only; have fp16). desk_setup jpgs + dwd community media missing (archive only).
- pika-flex + turbo LoRA PRESENT (subfolder paths).

## Prompt fixes applied (this session, all validate 0/0)
- Olympic: leftover spacecraft text was in node 138 `widgets_values_named[value]` (the UI-fed one) — synced to positional (jaisal).
- Keystone: R2V node 110 rewritten clown-girl → jaisal + ep1 env.
- Camref: node 138 rewritten identity-agnostic.

---

## 3-CHANNEL ARCHITECTURE BOARD (session-close state, 2026-12-13 00:4x IST)

Lane order (author T928): ① learnhadith FIRST → ② pradhana → ③ football FROZEN (Jan 2027) → ④ jaisalcot = film lane.

### Ch1 — learnhadithAndQuranDaily (daily automation anchor)
- BUILT: Template B engine (v8, 7 palettes, 1080x1920@60) re-run GREEN · lesson_ledger.py interval program (SELFTEST 8/8, D395) · Java API (D394, mvn 6/6, Tailscale-ready) · corpus.json 37 items (ALL author-review queue, D367) · 40s 4-beat spec (CHANNELS_PLAN.md) · Ubu launch piece shipped 11-25.
- BLOCKED ON AUTHOR: (a) pick 1 from the agent's best-5 (stage B — his words) · (b) ARABIC FONT GATE (D228 open: fetch Amiri vs stay romanized) · (c) audio mode (B ambient vs Voice Studio) · (d) upload + 8-account Gmail (his action).
- Channel idle since 11-26 — nothing agent-side missing.

### Ch2 — pradhaana_prashnam (revenue, ML, D254)
- BUILT: 3-layer news feed ran daily 11-22→12-01 (10 digests accumulated) · punchline-first formula D257 · ML locked.
- STATE 12-12 19:3x: CONFIRMED GOOD / LOCKED. Remaining = AUTHOR GATES ONLY: his script (D413) · listen verdict · cast sign-off at build.

### Ch3 — thejaisalcut (film lane, D258)
- BUILT: quality contract DRAFT v1 = docs/JAISAL_CUT_QUALITY_RULES.md (D437) — pre-handoff gate + script/video rules + ONE-ROUND contract + his-fix→rule loop.
- AWAITING AUTHOR: approval of contract v1 · first remake pick (AYKO vs Ponman) · language call · his top-2 fixes.

### Shared pending (from PENDING_ITEMS / OPEN_ITEMS)
- Workflow test board (items 1-11 above) = author's runs after ComfyUI restart.
- EXO2EGO 5-button kit = E:\exo2ego (see EXO2EGO_KIT.md).
- Voice lane: blocked on donor audio (D417). Basalt A/B = author's run.

## SESSION STRUCTURE from 12-13 (author: "sessions per day, per channel — fastest and easiest")
- DAILY (Ch1): check RAG digest → agent presents best-5 → author picks 1 → script approve → produce → package → upload. One channel, one day, closed.
- Ch2 session: author brings script → agent structures (D257) → audio → build → author gates.
- Ch3 session: ONE remake per session (D437 contract): pick → script → shot list → R2V prompts → package → one-round fixes → rule loop.
- THIS session closes after this board is accepted — no new items, no RAG/batch work from here.
