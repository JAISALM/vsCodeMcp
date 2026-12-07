# RUN QUEUE — 5-batch ComfyUI test queue (2026-12-06, author queue)

Fresh tab per workflow (D192: author runs every workflow; agent only builds/validates/instructs).
Workflows dir = `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\`.

## Batch 1 — character sheets (fast, images) — ✅ RUN 2026-12-07 06:3x
| # | Workflow | Path | Check |
|---|----------|------|-------|
| 1 | `H3_jaisal_v3_sheet_2stage.json` | `special\` | v3 face held across all 3 views + floral shirt consistent. **VERDICT (author):** plastic feel, not realistic; "most items missing" — Stage 2 block BYPASSED (node 109 mode=2) + Gemma layers (77/78/79/124) unwired = only Stage 1 3-view ran. Output: `output\charsheet\H3_JAISAL_v3_3VIEW_00001_.png` |
| 2 | `MiniMax-H3-Character-Sheets.json` | `E:\minimax_workflow\production_experiments\` | 0/0, nothing to wire. **VERDICT (author):** plastic feel, only turnaround. Output: `output\ComfyUI_00025_.png` (root of output\, NOT charsheet\) |

**Batch 1 context (author memory):** earlier A/B/C/D sheet test — A & B (close-ups) felt most natural; B was good. **Qwen-Image-2.1 sheet (LEEBLAAB) = best: more angles + expressions** — outputs `output\charsheet\QWEN21_JAISAL_0000{1..7}.png` + `QWEN21_ZIDANE_00001.png`. **Author's pick (recorded, his choice): `QWEN21_JAISAL_00007.png` = the identity reference into the race3 S1 video pipeline.**

## Batch 2 — video pipeline try-run (today's goal) — IN FLIGHT 12-07
| # | Workflow | Path | Check |
|---|----------|------|-------|
| 3a | `test_h3_race3_S1_fresh` | `movies\motion\` | identity held (from QWEN21_JAISAL_00007) |
| 3b | prep S1's audio → `prepped_audio\race3\02_….wav` | | |
| 3c | `S2_carry` → prep S2's audio → `03_….wav` | | |
| 3d | `S3_carry` | | identity held across all 3 shots + seam quality |

**STALLED 12-07 07:14-07:25:** S1 prompt accepted 07:14:57, ran 11 min with no visible progress, `execution_interrupted` 07:25:56 (no node errors; server healthy — 3 image workflows succeeded after the 06:22 VHS-restart; 40 MP ref = heavy single-node phase). Next: re-queue at 5 MP refs, keep tab open, let it run to completion.

## Batch 3 — 15 s fun tests (A/B pairs)
| # | Workflow | Notes |
|---|----------|-------|
| 4 | `test_h3_race_15s_olympic_v3_floral.json` | pika flex, v3 + floral shirt |
| 5 | `test_C_race_15s_olympic_v3_floral.json` | route C, same — verdict: which route holds the floral shirt 15 s |
| 6a | `test_h3_race_15s_olympic.json` | 09j kit — original drift pair, comparison vs #4/#5 |
| 6b | `test_C_race_15s_olympic.json` | route C of the pair |

## Batch 4 — refine + seed
| # | Workflow | Wiring |
|---|----------|--------|
| 7 | `h3_face_refine_pose_test.json` | face-refine pass on the best clip from #3/#4: `python utilities\stage_h3_clip.py [prefix]` → node 8 audio combo → queue |
| 8 | `FoxFurEssence H3 Seed Hunter v3.json` | wire the open vae (180/176) + subgraph sampler/sigmas, or run defaults and wire per seed test |

## Batch 5 — armory "all in one go" (ONLY after author copies the 7 assets; asset list in WORKFLOW_HISTORY tracker)
| # | Workflow | Wiring |
|---|----------|--------|
| 9 | `continuous_static_video_without_quality_loss_COMPAT.json` | copy 2 PNGs + `mm_20261004…mp4` → `input\` + LoRA `2000s_Analog_Core_v2`; wire open inputs |
| 10 | `foxydits_sucks_at_making_workflows_v7.2_COMPAT.json` | copy `CLOTHING.png` / `CHARACTER.png` / `VID.mp4` + same LoRA |
| 11 | `…Lip Sync and Localization…_compat.json` | drop `mediapipe_face_fp32.safetensors` → `models\detection\`; ElevenLabs/OpenRouter nodes SPEND CREDITS — author confirms before queue |
| 12 | `withers_has_big_nattys_LOCAL.json` | as-is — the 9 validator errors are proven converter false-positives (do NOT fix) |
| 13 | `H3-VFX` + `PREPROCESS` (`production_experiments\`) | after copying `minimax_h3_fun_controlnet_union…` + `depth_anything_3_mono_large.safetensors` |

**Batches 1-4 = runnable right now, zero missing assets. Batch 5 waits on author's 7 asset copies.**
