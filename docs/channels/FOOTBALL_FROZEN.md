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
| 1 | **ComfyUI RESTART** — 1st DONE 06:50:35 (CodecOPSD 5/5 classes live-verified); **2nd RESTART PENDING** — loads ComfyUI-piFlow + comfyui-SelfLift (installed 12-13 ~07:0x, import-tested OK) | author's bat | ⚠️ author's timing (D192) |
| 2 | **CodecOPSD flex6 ⭐ first target** | `codecopsd\CodecOPSD_anime_karate_flex6.json` | ✅ media + refs wired |
| 3 | CodecOPSD extra_acceleration | `codecopsd\CodecOPSD_anime_karate_extra_acceleration.json` | ✅ same media |
| 4 | CodecOPSD turbo4 | `codecopsd\CodecOPSD_anime_karate_turbo4.json` | ✅ same media |
| 5 | CodecOPSD extreme | `codecopsd\CodecOPSD_anime_karate_extreme.json` | ✅ same media · ⚠️ piFlow nodes → 2nd restart |
| 5a | CodecOPSD pi_h3_dwd (pack sample) | `codecopsd\CodecOPSD_Pi_h3_dwd.json` | ✅ media → mbappe (swap 12-13 07:0x) · ⚠️ piFlow → 2nd restart |
| 5b | CodecOPSD singularity_pika_flex (pack sample) | `codecopsd\CodecOPSD_singularity_pika_flex.json` | ✅ media → mbappe (swap 12-13 07:0x) · ⚠️ SelfLift → 2nd restart |
| 6 | desk_setup edit ×2 (standard + extra_acceleration) | `codecopsd\CodecOPSD_desk_setup_edit_image_*.json` | ✅ desk_setup_1..6.jpg staged from CodecOPSD repo (byte-exact) · ⚠️ sol_vae int8_convrot model gap |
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

## SESSION PROTOCOL (when unfrozen, Jan 2027)
1. Restart check (item 1) → CodecOPSD nodes live? → **run flex6 first**.
2. One workflow per session · D447 audit gate before anything is called "ready".
3. Match cycle: pick → data → script → PIL board → 40–60 s short (EN, D254) → author gates.

## Pointers
- Master spec + CURRENT STATE 12-06: `docs/CHANNELS_PLAN.md` §Channel 3
- Open items: `docs/OPEN_ITEMS.md` §3
- Shared rules/tools: `docs/channels/SESSION_PROTOCOL.md`
