# All Items Inventory — 4 Channels (2026-12-28)

Searched: `D:\models\vsCodeMcp\` + `D:\models\jaisals_workbook\` (all file types).
Source of truth for channel map: `docs\CHANNELS_PLAN.md` (2026-12-07 re-scope).

## 1. CH1 — learnhadithAndQuranDaily (daily anchor)

- **Format**: 40s daily, EN + ML, narration only, NO recitation, NO music (D041).
- **Scripts on disk**:
  - `data\refanim\ubu_al_amal_script.md` — 60s, Bukhari 1, Template B. DONE (palette C).
  - `data\lesson\bakeoff\script.md` — 40s, Al-An'am 6:42, 3 builds (2D line-art / HyperFrames / Blender 3D).
- **Pipeline**: Template B engine + VoiceStudio + RAG news store feeds scenario beat.
- **Status**: BUILT FIRST per plan. No upload yet (0 across all channels, 12-07).
- **Next**: first daily upload; Amiri font still missing (D228) for Arabic text.

## 2. CH2 — pradhana_prashnam (Shunyan)

- **Scripts on disk**: all 4 — `D:\models\gemma_writing\channels\ch2_pradhaana\drafts\`
  (found 12-28, author pointed). EP1 draft 001 = same as handoff copy
  (134 lines, 7 scenes, verified).
  - `001_thiriyuna_vandi.md` — EP1 തിരിയുന്ന വണ്ടി, ThreeJS / 2D High Contrast
  - `002_vishwasam_athalle.md` — EP2 വിശ്വാസം അതല്ലേ, **Minimalist Doodle/Stickman, 20% visual | 80% narration**
  - `003_nishabda_shabdam.md` — EP3 നിശബ്ദതയുടെ ശബ്ദം, same doodle style
  - `004_murivetta_adayaalanagal.md` — EP4 മുറിവേറ്റ അടയാളങ്ങൾ, same doodle style
- **Style split matters**: EP1 = 3D world + Pen characters (cabin brief).
  EP2-4 = doodle/stickman + heavy narration — Pen engine fits natively
  (stick figures, minimal props). EP1 production does NOT block EP2-4.
- **Script defects found 12-28 (author to fix before production)**:
  EP2/EP3 name corrupted to `ശൂnoisyൻ` throughout (TTS artifact baked in);
  EP3 Scene 9 duplicated verbatim (lines 102-138); EP4 line 73
  `144 പ്രഖ്യാപിച്ചു` garbled.
- **EP2-4 asset needs** (all PROC/PEN/PSX — no new downloads):
  railway station (benches, platform, sign, sleeping grey shapes), bike
  (two wheels + frame), money (PSX `cash_*`), fake ID (PSX `id_mp_1` /
  `keycard_1`), ring light (torus, already planned EP1), police jeep
  (procedural), temple/church/mosque silhouettes (spire/steeple/minaret
  = cones + boxes), Christmas square crowd (PEN figures + Santa hat),
  biriyani plate (PSX `plate_mp_1` + `canned_food_*`), printer + fake
  certificates (PROC), bill close-ups (canvas texture).
- **EP1 assets**: inventoried 12-28 -> `docs\ASSET_INVENTORY_EP1_1228.md`.
  Sprites DONE (Qwen 2.1, 13), Pen character DONE, cabin brief DONE
  (`docs\THREEJS_CABIN_BRIEF_1228.md`), Kenney + PSX packs on disk.
- **Next**: city-kit zips (author) -> cabin still -> EP1 scenes 2-7 stills.
  EP2-4: narration-first; doodle stills can start in parallel with EP1
  (no GPU needed — code-drawn only).

## 3. CH3 — Football Talkies

- **Status**: SHELVED until ~Jan 2027 (CHANNELS_PLAN 12-07: manual effort >
  expected return). F2 Chelsea re-cut delivered/closed.
- **Scripts**: none active. Do not work this lane until Jan.

## 4. CH4 — Jaisal Cut (movie, EP1)

- **Script**: `screenplay\episode1\episode1_full_script_FINAL_v4.md` — 803 lines,
  header says FINAL DRAFT v3 (all review notes applied). Magical realism:
  2026 Kerala match -> 1950 World Cup mind-trip -> return. Characters: Jaisal,
  Zidhan, Abu Bakar, Adam, Akhil.
- **Production package** (same folder, 40+ files): cast bibles 2026/1950,
  locations, props/costumes, sound/dialogue, continuity map, QWEN_CORE_BIBLE
  (140 KB), assembled prompts (104 KB), face-feature matrix, location plates.
- **Status**: PAUSED until ~25 Dec 2026 per
  `jaisals_workbook\03-ch3-jaisal-cut\EP01_TRACKER.md` (12-20). Exception:
  one background/environment dry-run (NEXT-1).
- **Next**: resume after CH2 EP1 gate; H3 motion lane (D413 Qwen4).

## Bonus find (12-28)

- `D:\models\jaisals_workbook\05-skills-library\acquired\three-js\examples\`
  — a local copy of three.js examples already on disk (incl. models/ldraw).
  Cabin build can consult these locally before fetching anything.
