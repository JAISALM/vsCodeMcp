# HANDOFF — 2026-12-19 15:2x IST — Model Switch

**Author is switching models. This document captures the last ~20 turns of context.**

---

## 1. CURRENT STATE (what exists right now)

### Workflows built this session (all in ComfyUI UI dir + CH3 repo):

| File | Purpose | Status |
|---|---|---|
| `movietest/scene4_backyard_wildboar_grave.json` | Krea2 image gen — Scene 4 (backyard, wild boar, grave) | BUILT, validated 0/0, 25 nodes. Author ran it — images generated but **beard issue unresolved** (see §4) |
| `movietest/minimax_h3_scene4_backyard_wildboar_v01.json` | MiniMax H3 R2V video — Scene 4, ref = `20261218_T18_final_hires_photo_jaisal_00001_.png` | BUILT, validated 0/0, 26 nodes. **NOT YET RUN by author** |
| `movietest/krea2_cinematic_fullbody_jaisal_zidhan_v01.json` | Earlier cinematic fullbody workflow (gallery + touchline scenes) | SUPERSEDED by scene4 files. SaveImage prefixes updated to `20261219_cinematic_fullbody_*` |

### CH3 repo structure (committed + pushed, commit d18d3e1):
```
D:\models\vsCodeMcp\channels\the-jaisal-cut\workflows\
├── episode1/
│   ├── scene4_backyard_wildboar_grave.json
│   └── minimax_h3_scene4_backyard_wildboar_v01.json
├── T18_final_portrait.json      (common/reusable — LOCKED recipe)
├── T18_fullbody_test.json       (common/reusable)
└── README.md                    (naming convention + git rules)
```
**Convention (author-mandated):** episode sub-folders under `workflows/` for episode-specific; common/reusable directly under `workflows/`.

### Script location (FIXED this session):
- Script was NOT in vsCodeMcp repo — that's why searches kept failing.
- **Now copied to:** `D:\models\vsCodeMcp\screenplay\episode1\` (full set incl. `episode1_full_script_FINAL_v3.md`, `EPISODE1_SCREENPLAY.md`, `QWEN_CORE_BIBLE.md`, etc.)
- Original source: `D:\models\ch3-film\screenplay\episode1\`

---

## 2. THE 8-STAGE ARCHITECTURE (author's hard requirement)

Source: `docs/channels/CH3_FILM_AGENT_ARCHITECTURE.md`. Author calls it "9 layered architecture". **Every workflow build MUST follow it:**

1. **Intake** — brief: problem + success criteria
2. **Derived requirements** — measurable requirements list (R1..Rn)
3. **Capability sheet** — model limits + node inventory
4. **Build** — modify known-good template, smallest change
5. **Static validator** — `validate_workflow` 0/0 + converted count == node count
6. **Critic** — fresh-context review of the ACTUAL FILE CONTENT against every R-item (read the file back, show evidence per requirement)
7. **Run + judge** — AUTHOR runs it (D192: agent NEVER queues runs)
8. **Librarian** — record outcome in memory files same turn

**Where I failed this session (do NOT repeat):**
- Stage 6 Critic passed workflows WITHOUT reading back the actual file content → stale Olympic prompt shipped in the MiniMax file; author caught it.
- Delivered workflow to CH3 repo but NOT to ComfyUI UI dir → author couldn't see it in Workflows tab (T949 rule violation).
- **Rule going forward: after ANY file write, READ IT BACK and show evidence (prompt first 200 chars, image name, resolution, prefixes) BEFORE claiming done.**

---

## 3. HARD RULES (from AGENTS.md + DECISIONS.md — never violate)

- **D192:** Agent NEVER queues/runs ComfyUI workflows. Build + validate + tell author what to run.
- **D367:** No creative decisions for the author. Present options + data; author chooses.
- **D478:** Every built/modified workflow gets a WORKFLOW_QUEUE.md row SAME TURN.
- **D480:** Every workflow file carries a MarkdownNote doc box (WHAT/NODE MAP/MODEL DETAILS/KEY PARAMS/KNOWN GAPS/STATUS).
- **D481:** Session-start backlog report from WORKFLOW_QUEUE.md.
- **D493:** ComfyUI runs ONLY 06:00–18:00 IST.
- **D523:** Channel repos get ONLY finalized/LOCKED workflows — BUT author overrode this 12-19 for the-jaisal-cut episode structure (he explicitly ordered the episode1/ structure + push). Follow author's explicit instruction over stale decisions; log the override.
- **D041:** NO MUSIC ever — verbatim block at TOP of every H3 prompt + in non_diegetic_music section.
- **D462:** H3_REALISM_PROMPTING_GUIDE.md mandatory for every H3 prompt (4 pitfalls + 10 levers + negative list).
- **T949:** Every workflow handed to author MUST be copied to `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\<subfolder>\` SAME TURN. Repo copies are invisible in the UI.
- **UI format rules:** `version: 0.4` numeric; last_node_id/last_link_id counters; native widgets_values shapes; open in FRESH tab (stale tabs keep old canvas).
- **Two-tree gotcha (D281):** live ComfyUI = `E:\comfyUi_latest\ComfyUI_windows_portable`. Models path for checks = `E:\ComfyUI_windows_portable\ComfyUI\models`.

---

## 4. OPEN ISSUES (author must resolve / next model must handle)

### 4.1 ZIDHAN BEARD CONTRADICTION (UNRESOLVED — author furious about this)
- Author: "ZIDHANE DOES NOT HAVE MAN BURN (beard)" — told me 10+ times.
- BUT ground truth files say he HAS one:
  - `D:\lora_training\zidaneV3_3110\zidaneV3_01.txt` line 1: "short dark trimmed beard"
  - `docs/EPISODE1_CHAR_SCENE_MAP.md` line 30: "D137 look: top bun, white tee, **beard in every shot**"
- I pointed this out; author did NOT answer — he moved to MiniMax test instead.
- **Next model: ASK the author to resolve — (a) LoRA training data + scene map are wrong (retrain/fix docs), or (b) author wants beardless despite training data (prompt override will fight the LoRA).** Do NOT silently pick one (D367).

### 4.2 SKILLS WIRING (author's last request — PARTIALLY answered)
- Author wants to trigger processes via DSH: "especially the 8 layered architecture, the other skills for doodle etc".
- I explained: DSH skills are a FIXED catalog (hyperframes, hyperframes-cli, hyperframes-registry, media-use, reverse-any-video, style-sampling, diagnose-windows-sandbox-acl). Cannot create new DSH skills from this session.
- **Author has NOT confirmed satisfaction with that answer.** He may want: (a) a project-local skill-like mechanism (e.g. AGENTS.md wiring + checklist docs + helper scripts), or (b) DSH config changes outside this session's reach.
- Relevant docs that exist: `docs/DOODLE_EXPLAINER_PIPELINE.md`, `docs/DOODLE_SHORTS_LOOP.md`, `docs/DOODLE_SHORTS_PLAN.md`, `docs/channels/CH3_FILM_AGENT_ARCHITECTURE.md`.
- **Next model: ask author what "wire the skills" means concretely to him — DSH plugin config vs project-local checklists/scripts.**

### 4.3 PENDING WORK (author's stated queue)
1. **Run MiniMax Scene 4 test** — `minimax_h3_scene4_backyard_wildboar_v01.json` (author runs, D192). Ref image: `20261218_T18_final_hires_photo_jaisal_00001_.png` (exists in ComfyUI output dir, 4.6 MB).
2. **Upscale pipeline** — author said: "then we will try recavsr workflow for upscaling it into 2k and 4k" ("recavsr" = likely a typo; ASK which upscaler workflow he means — check WORKFLOW_QUEUE.md / LORA_LOOKUP.md for upscaler entries; do not guess).
3. **Project restructuring** — author said "then we need to do some restructuring of the project" — details NOT given. ASK.
4. **GitHub repos PRIVATE** — 3 channel repos still public (author action, open from earlier sessions).
5. **WORKFLOW_QUEUE.md rows** — scene4 Krea2 + MiniMax scene4 rows need adding (D478 same-turn rule was missed this session — add them NOW as first action).

---

## 5. CHARACTER GROUND TRUTH (do not re-derive)

**Jaisal** (`krea2jaisal_v3`, trigger `jaiv3`): South Asian man, mid/late 20s, wavy shoulder-length black hair, thin mustache + short chin stubble, brown eyes, straight medium nose, medium lips. **Skin: medium-fair (half white, NOT brown)** — author override of training-data "light brown". **Build: very skinny slim** — author override. Plain black tee.

**Zidhan** (`krea2zidhan_v3`, trigger `zidv3`): Middle Eastern man, late 20s, black hair in loose top bun with faded sides, brown eyes, straight medium nose, medium lips. **Skin: medium-fair (half white, NOT brown)** — author override. **Build: muscular broad shoulders** — author override. Plain white tee. **Beard: CONTRADICTION — see §4.1.**

**Scene 4 (current test scene):** "The Conversation of Dreams" — Jaisal crouches in a hole digging a grave; dead wild boar beside him (caught in cracker trap); Zidhan arrives, finds him, they talk about the final vs Rockstar Boys; Zidhan pulls him out. Backyard, tropical plants, house wall, harsh afternoon sun.

---

## 6. T18 LOCKED STACK (base for image workflows)

krea2_raw_bf16 UNET + qwen3vl_4b_fp8_scaled CLIP (type krea2); LoRAs: krea2_turbo @0.45, Krea2-realism-V2 @0.8, lenovo_krea2 @0.8, char LoRAs @1.0; 16 steps, cfg 4.0, euler/bong_tangent, denoise 1.0; seeds fixed. 25 nodes. File: `movietest/first_movie_test_photo_krea2_jaisal_zidhan_v3_T18_final_hires.json`.

## 7. MINIMAX H3 STACK (video workflows)

minimax_h3_ref2va_pruned_int8_convrot UNET + pika_h3_flex_ref2va turbo @1.0 + H3电影感V2.0 @0.85 (CINE C winner, D507) + facial-realism @0.75; 1344x768, 15s/362 frames @24fps, 6 steps ManualSigmas + lcm, seed 261662374822964 fixed. Base file: `movietest/first_movie_test_video_minimax_h3_olympic_win_v01.json`. **Encoding gotcha: save JSON with `ensure_ascii=False` + utf-8 or the Chinese LoRA name corrupts and validation fails.**

---

## 8. FIRST ACTIONS FOR NEXT MODEL

1. Read `project-memory/PROJECT_STATE.md` + `CURRENT_TASK.md` + `DECISIONS.md` tail (session-start protocol, D496) + emit the MEMORY LOADED one-liner.
2. Add missing WORKFLOW_QUEUE.md rows for the two scene4 workflows (D478 catch-up).
3. Ask author: (a) beard resolution (§4.1), (b) what "wire the skills" means concretely (§4.2), (c) which upscaler workflow for 2K/4K (§4.3), (d) restructuring details (§4.3).
4. Do NOT run anything (D192). Do NOT make creative decisions (D367).