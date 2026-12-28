# EP1 Asset Inventory — തിരിയുന്ന വണ്ടി (2026-12-28)

Source of truth: `benchmark_1224\claude_handoff_southtoons\02_what_we_have\story_ep1_full_draft.md`
(134 lines, 7 scenes, 8-10 min). Every asset below was checked against disk
12-28. Rule: verify on disk before rendering; never trust "it rendered".

Status key: **DONE** on disk · **PACK** in a pack already downloaded ·
**PROC** build procedurally (Parts helper, `THREEJS_CABIN_BRIEF_1228.md`) ·
**PEND** author download pending · **PEN** Pen billboard character.

## Global

| Asset | Status | Source / destination |
|---|---|---|
| Shunyan poses (sit window, stand, walk, face close-up) | DONE | `benchmark_1224\scene01\assets\sprites\` (Qwen 2.1, accepted) |
| Shunyan seat mode (bus chair) | DONE | `src\bridge\toon.ts` mode `"seat"`, stills GOOD |
| Shunyan phone / typing / counter poses | DONE | sprites (author: "believe these are good") |
| NPCs: pharmacist, parent, killer1, killer2, tourist | DONE | sprites |
| NPCs: driver, conductor, standing passengers | PEN | Pen billboards, new exprs needed |
| Caption cards (130 PNGs) | DONE | `benchmark_1224\assets\ml_text\` |
| Narration (author records all) | PEND | author recordings -> `scene01\audio\author_recordings\` |
| Ambience packs 14/14 CC0 | DONE | `scene01\audio\ambience\` |

## Scene 1 — Infinite Loop (bus)

| Asset | Status | Notes |
|---|---|---|
| Bus interior (cabin) | PROC | `cabin.ts` from brief; seat rows, straps, warm light |
| Bus exterior | PROC | shiomi-pier `bus.js` pattern (MIT) |
| Window seat / orbit camera | PROC | camera orbit + vibration |
| Tea shop exterior | PEND | Kenney city-kit-suburban (stall) or PSX modular |
| Coconut tree | PACK | Kenney `tree_palmTall` etc. in `public\bridge\kenney\` |
| Grey office desk | PACK | PSX `pc_monitor_mp_1` + `pc_keyboard_mp_1` + `table_large_*` |

## Scene 2 — Permit for Departure (medical shop)

| Asset | Status | Notes |
|---|---|---|
| Shop interior: counter + shelves | PACK | PSX `shelf_mp_*`, `display_cabinet_mp_*`, `table_large_*` |
| Medicine: pills, bottles, packets | PACK | PSX `pills_*`, `pills_bottle_*`, `pills_packet_1`, `syringe_mp_1` |
| Pharmacist | DONE | sprite (bowed at phone) |
| Shunyan asking at counter | DONE | sprite |
| Road + AI camera pole | PROC | rod + box + luminous red dot, blinking |
| Shunyan staring at lens | DONE | stand sprite, camera close-up |

## Scene 3 — Echo of Worthlessness (his room)

| Asset | Status | Notes |
|---|---|---|
| Room: bed, wardrobe, shelves, fan | PACK | PSX `bed_*`, `wardrobe_mp_1`, `shelf_mp_*`, `ceiling_fan_mp_1` |
| Phone (IVR calls) | PACK | PSX `cell_phone_3` / `smartphone_mp_1` |
| Shunyan calling / looking at watch | DONE + PROC | phone sprite DONE; watch = torus + plane |
| Split screen | PROC | two camera planes, one frame |

## Scene 4 — Noise of Visibility (cliff)

| Asset | Status | Notes |
|---|---|---|
| Cliff edge + rocks | PACK | Kenney `cliff_block*`, `cliff_corner*`, `rock_*` (extracted 12-28) |
| Sea / sky | PROC | gradient plane + fog |
| Ring lights, selfie sticks | PROC | torus + cylinder (Parts) |
| Tourist crowd posing | PEN | Pen billboards, 4-6 figures |
| Tourist pushing Shunyan | DONE | tourist sprite |

## Scene 5 — Digital Guardrail (room + kitchen)

| Asset | Status | Notes |
|---|---|---|
| Laptop + ChatGPT refusal screen | PROC | thin box + canvas-texture screen (blue light) |
| Shunyan typing | DONE | sprite |
| Kitchen pipes + vacuum assembly | PACK + PROC | PSX `pipe_1*` + valve; vacuum = Parts (cylinder + hose) |
| Parent at door | DONE | parent sprite |
| Forum "DIY Guide" screen | PROC | canvas texture on wall plane |

## Scene 6 — Premium Exit (tea shop)

| Asset | Status | Notes |
|---|---|---|
| Tea shop interior | PACK | PSX `table_large_*`, `chair_mp_*`, `glass_bottle_*`, `cash_*` |
| Killers + iron rod | DONE + PROC | killer sprites; rod = cylinder |
| Shunyan disgust | DONE | counter/stand sprite, expr change |

## Scene 7 — Final Loop (bus again)

| Asset | Status | Notes |
|---|---|---|
| Same bus, same window seat | PROC | reuse Scene 1 cabin |
| Face reflection close-up | DONE | face_closeup sprite + glass plane |
| Grey mist dissolve | PROC | `THREE.Fog` + fog planes, bus-only fade |
| Title card | DONE | caption system |

## What is NOT needed (searched 12-28, no download)

- Bus / cliff / kitchen / cafe GLB packs: GitHub searches returned nothing
  usable (transports-france unverified, cliff generator unnecessary,
  kitchen planner = app not assets, cafe = 0 results). All covered by
  Kenney + PSX + procedural.
- Quaternius Public Transport: NOT downloaded; shiomi-pier `bus.js`
  (procedural, MIT) covers the exterior. Revisit only if the procedural
  bus reads wrong in a still.
- Image->3D (Hunyuan3D/TripoSR/TRELLIS) and Gaussian splatting: parked,
  wrong grammar (photoreal) for flat characters.

## Remaining downloads (author)

1. Kenney **city-kit-roads** + **city-kit-suburban** ->
   `D:\models\shorts\remotion\kenney_zips\` (lantern / cart / stall for
   Scene 1 tea shop exterior + road dressing). `city-kit` slug = 404.
2. PSX Mega Pack extraction on demand -> `public\psx\` (601 GLBs; extract
   only the categories above per scene, verify names on disk).

## Build order (one gate at a time)

1. `cabin.ts` (Scene 1) -> still 150 -> approve. (Brief: THREEJS_CABIN_BRIEF_1228.md)
2. Cliff assembly (Scene 4) -> still.
3. Room (Scene 3) + kitchen (Scene 5) -> stills.
4. Medical shop (Scene 2) + tea shop (Scene 6) -> stills.
5. Office montage (Scene 1) -> still.
6. Animate per shot -> full render -> captions -> audio -> G0-G6 gates.
