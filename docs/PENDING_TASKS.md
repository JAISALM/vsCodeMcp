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
