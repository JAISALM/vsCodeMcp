# FOOTBALL — Football Talkies (FROZEN lane)

> SEPARATED BOARD — 2026-12-13 (D448). Lane ③ in T928 order — **FROZEN until ~Jan 2027** (author: manual effort > expected; proper plan next month).
> Items separated and preserved so Jan 2027 starts clean — NOTHING dropped.

## Identity
- Purpose (author): revenue — tactical-lite explainers ("why Arda Güler is the modern No.10", "why Mbappé is not a traditional 9")
- Reference channel: "Football Made Simple" (animated, shallow)
- Language: **ENGLISH (final, D254 — "football must be in english, not in malayalam")**
- Cadence: per major match (Madrid/Barça/CL) · 40–60 s shorts first
- Data: XG + shot maps from understat/fbref (public) · paid tracking = skip (author)
- Standing rules: EN narration final (D254) · D041 no music · D316 verbatim captions · no watermarks · one review round per video

## Delivered & CLOSED (all ffprobe-verified, `F:\football_made_simple\`)
- Barça-Atlético FULL 2K (7:38.8) + SHORT v3.2 (90.0 s)
- Arsenal-ManCity FULL v3 + 90-s final
- **F2 Chelsea 3-0 Liverpool two-part essay re-cut 12-06** — `chelif_p1_2k_final.mp4` 78.0 s + `chelif_p2_2k_final.mp4` 77.87 s (1440×2560@30, voice-only; I −14.2 LUFS / TP −0.9) — author 12-06: **"f2 is fine" → CLOSED**
- House football grammar (pieceboard-not-highlights): `src/arsenal90` + `src/arsenalfull` family (D342–D347)
- Profile picture: hybrid-lanes spec (D355/D358/D366) — first-upload gate

## ITEMS (each separate — re-activate Jan 2027, in author's order)
| # | Item | Where | State |
|---|------|-------|-------|
| 1 | **ComfyUI RESTART** — 1st DONE 06:50:35 (CodecOPSD 5/5 classes live-verified); **2nd DONE 07:44:42 (pid 22520)** — piFlow + SelfLift LIVE-VERIFIED (extreme / pi_h3_dwd / singularity all validate 0/0 after, 08:1x) | author's bat | ✅ CLOSED (author did both restarts) |
| 2 | **CodecOPSD flex6 ⭐ first target** | `codecopsd\CodecOPSD_anime_karate_flex6.json` | ✅ **pack's own sample RESTORED 08:1x** (anime_karate video+2 pics + pack 2325c prompt) · **validate 0/0 (08:1x)** · Note updated |
| 3 | CodecOPSD extra_acceleration | `codecopsd\CodecOPSD_anime_karate_extra_acceleration.json` | ✅ **pack sample restored 08:1x** · **validate 0/0** · Note updated |
| 4 | CodecOPSD turbo4 | `codecopsd\CodecOPSD_anime_karate_turbo4.json` | ✅ **pack sample restored 08:1x** · **validate 0/0** · Note updated |
| 5 | CodecOPSD extreme | `codecopsd\CodecOPSD_anime_karate_extreme.json` | ✅ **pack sample restored 08:1x** · piFlow classes now RESOLVE (08:1x) · adapter = `pi_h3_2step_dwd_adapter_int8_convrot.safetensors` (on disk) · **validate 0/0** |
| 5a | CodecOPSD pi_h3_dwd (pack sample) | `codecopsd\CodecOPSD_Pi_h3_dwd.json` | ✅ **pack sample restored 08:1x** (2nd LoadImage added + wired ref_image_1 — the pack prompt's `<Picture 2>` now resolves) · **adapter fixed: corrupt double-path → `pi_h3_2step_dwd_adapter_int8_convrot.safetensors` (pack's own mapping, on disk)** · **validate 0/0 (1 benign: CreateVideo n11 unreachable — pack leftover, server prunes it)** |
| 5b | CodecOPSD singularity_pika_flex (pack sample) | `codecopsd\CodecOPSD_singularity_pika_flex.json` | ✅ **pack sample restored 08:1x** (2nd LoadImage added + wired) · SelfLiftH3Sampler RESOLVES (08:1x) · **validate 0/0 (2 benign unreachable: n7 RandomNoise, n24 MiniMaxH3SigmaShift — pack leftovers, pruned)** |
| 6 | desk_setup edit ×2 (standard + extra_acceleration) | `codecopsd\CodecOPSD_desk_setup_edit_image_*.json` | ✅ desk_setup_1..6.jpg (byte-exact) · **08:1x: n34 TextGenerateV2 prompt FILLED with the pack's own `desk_setup_edit_prompt.txt` (386c, was EMPTY)** · `codecopsd_minimax_h3_image.safetensors` 2,620,463,888 B on disk + server lists it · **BOTH validate 0/0** |
| 7 | **Mbappé 2 reference images — final author pick** (defaults wired from clip: ref1 sprint t=5 s + ref2 box t=7 s) | `input\` | author's call |
| 8 | Test media: official Mbappé clip (10 s 1080 p, Konsa moment) | `input\mbappe_2nd_goal_arsenal_konsa_official.mp4` | ✅ |
| 9 | First match pick + data fetch + PIL board renderer (OPEN_ITEMS 3.1–3.3) | — | frozen with the lane |

## Node/pack resolution (verified 12-13 07:1x — author "all workflows miss nodes + inputs" → closed)
- CodecOPSD 5/5 classes **LIVE on :8188** (after author's 06:50:35 restart): `CodecOPSDRef2VAEncode/CodecOPSDLoRA/FastSaveVideoCodecOPSD/CodecOPSDImageConditioning/CodecOPSDImageLoRA`.
- **`ComfyUI-piFlow` (Lakonik/ComfyUI-piFlow @ main) INSTALLED 12-13** — provides `DWD Decode`, `Load LakonLab Adapter`, `pi-Flow Scheduler` (+10 more; import-tested OK, zero pip deps) — loads on 2nd restart.
- **`comfyui-SelfLift` (facok/comfyui-SelfLift @ master) INSTALLED 12-13** — provides `SelfLiftH3Sampler` (+2; import-tested OK) — loads on 2nd restart.
- All 8 codecopsd workflows: ONLY those 4 classes were unresolved (verified against live object_info, 6360 classes) → 0 unresolved after 2nd restart.
- Media on server for all 8: anime-karate ×4 + pi_h3_dwd + singularity = mbappe clip + ref1 (+ref2) · desk_setup ×2 = `desk_setup_1..6.jpg` (staged from CodecOPSD repo `comfyui/assets/example_inputs`, byte-exact sizes).
- Remaining model gap: `sol_vae int8_convrot` **MISSING** (fp16 present) — desk_setup extra_acceleration lane only.
- pika-flex + turbo LoRA + `pi_h3_2step_dwd_adapter_int8_convrot` **PRESENT** (subfolder paths).

## 12-13 07:3x INPUTS + NOTE SWEEP (author: fill all test inputs + explain each workflow in a Note)
- **All 8 codecopsd workflows got a `Note` node** (top-left, native shape): what it does, inputs + roles, run caveats, run-order position, restart dependency — the author can read any canvas and know what it does (his words: "im not sure what we are really doing in workflows").
- Model gaps CLOSED mechanically (closest available of the SAME family, flagged in each Note): missing int8_convrot VAE → `minimax_h3_sol_vae_fp16` (present) · missing Singularity pruned UNET → `minimax_h3_ref2va_pruned_int8_convrot` (present, what flex6/turbo4 use) · missing turbo_8step_hd LoRA → `pika_h3_flex_ref2va_comfy_bf16` (present) · missing `qwen3vl_32b_minimax_h3_int8_convrot` CLIP → `qwen3vl_32b_minimax_h3_nvfp4_awq` (present).
- **DONE 07:5x:** `codecopsd_minimax_h3_image.safetensors` **2,620,463,888 B** downloaded (`HikariDawn/CodecOPSD-H3-Image`) → `E:\ComfyUI_windows_portable\ComfyUI\models\loras\` — desk_setup ×2 now **validate 0/0** (the live server saw the new LoRA without a restart).
- **SUPERSEDED 08:2x — lane state NOW: 8/8 codecopsd = 0 errors (see 08:2x section below).**

## 12-13 08:0x–08:2x IST — AUTHOR VERDICT 0.2/10 → PACK SAMPLES RESTORED (author away 1 h; all fixed before return)
- **Author (verbatim, 08:0x):** "flex6/extra/extreme/turbo4: input images are missing, find examples and keep input images as part of the workflow" · desk_setup: "Download a model, or open the node to replace it … working without LORA" · pi_h3_dwd: "missing this pi_h3_4step…/diffusion_pytorch_model.safetensors" · singularity: "prompt and references dont match" · **core question: "out of all the workflows, the prompt and references dont match … why cant we download the samples from where we downloaded the workflows … for understanding the workflow thats the best way and to judge as well"** · "i ahvent looked into other workflows, im expecting it will be going to the same for other 10 workflows u created, fix it properly im furious now".
- **ROOT CAUSE (confirmed by dump):** I had overwritten the pack's self-consistent sample media (anime-karate girl/dojo + their prompts) with the mbappe football set — prompts still referenced the anime subjects → prompt↔refs mismatch + "working without LORA" confusion.
- **FIX (all 8, 08:1x):**
  - **anime_karate ×4:** media = the pack's OWN `assets/example_inputs` set — `anime_karate_video_1.mp4` (n13) + `anime_karate_picture_1.jpg` + `anime_karate_picture_2.jpg` (n19/n20 or n20/n21), positional+named, native LoadImage shape (COMBO+upload); prompt = the pack's own 2325c 6-section anime-karate prompt (subject/scene/motion all resolve). The pack's OWN outputs staged as judging references: `pack_example_output_anime_karate_{flex6,turbo4}.mp4`.
  - **pi_h3_dwd + singularity:** same anime set; their swordswoman placeholder prompt had NO shipped image (pack ships only anime-karate + desk sets; piFlow samples use a placeholder `example.png`) → replaced with the pack's anime prompt; **added a 2nd LoadImage** (`anime_karate_picture_2.jpg`, native shape) wired to `ref_image_1` so `<Picture 2>` resolves (shape copied from flex6 — the pack's own 2-image sample).
  - **pi_h3_dwd adapter:** widget was corrupt `pi_h3_4step_dwd_adapter.safetensors/pi_h3_4step_dwd_adapter/diffusion_pytorch_model.safetensors` → set to `pi_h3_2step_dwd_adapter_int8_convrot.safetensors` (the pack's own mapping per `ComfyUI-CodecOPSD` `run.py` L91 + README; file ON DISK; extreme already used it). Optional A/B if author wants 4-step: `pi_h3_4step_dwd_adapter_int8_convrot.safetensors` (HF `Lakonik/pi-H3`, not on disk).
  - **desk_setup ×2:** n34 `TextGenerateV2` prompt was EMPTY (len 0) → filled with the pack's own `desk_setup_edit_prompt.txt` (386c, verbatim). "Unknown LoRA" in the author's tab = the 2.62 GB LoRA landed 07:50 (server lists it — validate 0/0 proves it); his tab predated that → **FRESH TAB / F5** (verified server-side, not a file problem).
- **VALIDATION 08:1x (post-2nd-restart, pid 22520 07:44:42): 8/8 = valid, 0 errors** (flex6 19/19 · extra 21/21 · turbo 20/20 · extreme 21/21 · pi_h3_dwd 24/24 +1 benign unreachable n11 CreateVideo · singularity 23/23 +2 benign unreachable n7/n24 — all pack leftovers the server prunes, no effect) · desk ×2 0/0. piFlow ×3 + SelfLiftH3Sampler now RESOLVE → 2nd restart confirmed live.
- **ANSWER TO HIS QUESTION:** YES — the samples ARE downloadable and now WIREd in: they ship inside the pack repo (`ComfyUI-CodecOPSD\assets\example_inputs\` + `example_outputs\`) — that is "where we downloaded the workflows" and it is exactly what all 6 sample-based files now carry. mbappe set kept in `input\` as the football-lane alternative (swappable, flagged in each Note).
- **OTHER 17 WORKFLOWS AUDITED (his "expecting the same") — 08:2x:** prompt↔refs dump of every file + media presence in `input\` (all present) → **all consistent EXCEPT ONE real bug:** **Ashmo `Ashmo_StyleTransfer_9style.json` n138** — `widgets_values_named[value]` carried the ABCD E-TEST template leftover (Jaisal walking "through the scene of <Video 1>" — no video wired in Ashmo) which OVERRIDES the positional 464c Styl3_transf3r lane prompt → **synced named=positional (464c, no dangling tags) + Note corrected** → **validate 0/0 (30/30)**. Remaining 5 positional-vs-named deltas = MarkdownNote documentation text only (harmless). Re-verified consistent: olympic/keystone/camref/reframe ×2/S1/behavior ×2/ABCD ×3 (video `distracted_guide.mp4` IS wired n201→n136 s15 + present)/PixelAI/doodle ×2/h3i+IG46 (author usecases).

## 12-13 17:5x IST — AUTHOR VERDICTS ON THE 4 SPEED LANES (recorded; expected trade confirmed)
- **flex6: "good one"** (57.59 s run · 6 steps) ✅ = quality baseline of the lane.
- **extra_acceleration: "good"** (30.60 s · 124 frames) ✅.
- **turbo4: "quality is bad"** (47.38 s · 4 steps) — recorded: 4-step distillation = expected speed/quality trade.
- **extreme: "low quality"** (20.72 s · 2 steps) — recorded: 2-step = floor of the trade.
- **Takeaway for Jan 2027 re-activation:** flex6 = quality lane · extra_acceleration = faster-acceptable option · turbo4/extreme = speed probes only. No workflow changes — all 8 remain 0/0 + pack samples intact.

## SESSION PROTOCOL (when unfrozen, Jan 2027)
1. Restart check (item 1 → DONE) → **run flex6 first** (judge against staged `pack_example_output_anime_karate_flex6.mp4`).
2. One workflow per session · D447 audit gate before anything is called "ready".
3. Match cycle: pick → data → script → PIL board → 40–60 s short (EN, D254) → author gates.

## Pointers
- Master spec + CURRENT STATE 12-06: `docs/CHANNELS_PLAN.md` §Channel 3
- Open items: `docs/OPEN_ITEMS.md` §3
- Shared rules/tools: `docs/channels/SESSION_PROTOCOL.md`
