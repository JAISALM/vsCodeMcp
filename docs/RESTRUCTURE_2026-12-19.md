# WORKSPACE RESTRUCTURE PLAN — 2026-12-19

**Goal (author):** "3 projects — Channel 1, 2, 3 — each owning its own project, plus a common place all three can access. Java-style: clear boundaries, ownership, guidelines. Outline first, then fix for final."

**Full inventory:** `session_tmp/INVENTORY_2026-12-19.md` (1,056 lines)

---

## 1. CLASSIFICATION — every item → owner

### COMMON (shared root — "shared library")
| Item | Where now | Size | Note |
|---|---|---|---|
| AGENTS.md | root | 77.6 KB | **SPLIT** → core rules stay root; channel rules move to channel repos |
| H3/MiniMax/Krea2/Ideogram prompting guides (12 files) | docs/ | ~200 KB | shared — all channels use H3 |
| WORKFLOW_BUILD_STANDARD, STRICT_ENFORCEMENT, WORKFLOW_QUEUE (69.5KB) | docs/ | ~90 KB | shared; QUEUE → split per channel (see §4) |
| LORA_LOOKUP (34.7KB), LoRA_INVENTORY, LoRA_DOWNLOADS, lora-tools/ (4) | docs/ | ~95 KB | shared — LoRAs are cross-channel assets |
| MODEL_INVENTORY, MODEL_ONBOARDING, MODEL_PREFERENCES, H3_ECOSYSTEM | docs/ + memory | ~45 KB | shared |
| CAMERA_SHOT_VOCABULARY, SHOT_LANGUAGE_CHEATSHEET, POSE_GALLERY, WORLD_CONSISTENCY, MOTION_CONTINUITY_TRACKER, DESIGN_STYLES, STYLE_PIPELINES | docs/ | ~80 KB | shared film language |
| EXO2EGO_*, INKLING_SETUP, LLAMA_SWAP_HOWTO, WEB_MCP_USAGE_GUIDE, HELPER_SCRIPTS (29.9KB) | docs/ | ~90 KB | shared tooling |
| COMMUNITY_WORKFLOW_LIBRARY, EXTERNAL_WORKFLOW_SOURCES, MINIMAX_WORKFLOW_INVENTORY | docs/ | ~30 KB | shared |
| research/ (5 deep-dives), research_watch/ (DAILY_WATCH 609KB + weeklies) | docs/ | ~800 KB | shared intel (RAG output) |
| captures/ (SESSION_CAPTURE 16KB) | docs/ | ~19 KB | shared session log |
| DECISIONS, EXPERIMENTS (430KB), WORKFLOW_HISTORY (346KB), CURRENT_TASK (698KB + prev 704KB dup), MODEL_ROUTING, H3_ECOSYSTEM, LORA_TRAINING_KIT, CAREER, LIFE_PLAN, JOB_PREP, PERSONAL_PLAN, MOVIE_RESUME, RAG_* (4), SESSIONS_SUMMARY, TOOLING_REFERENCE, X_REDDIT_* | project-memory/ | ~2.6 MB | shared state (personal files stay) |
| utilities/ (761 files) | root | 2.8 MB | shared scripts |
| prompts/ (26 files) | root | 0.6 MB | **SPLIT**: v91_dataset_prompts_jaisal_zidhan (191KB), KREA2_character_dataset → CH3; v91_kerala_* → CH3; rest shared |
| workflows/ (177 files), workflow_backups/ (69) | root | 10 MB | **SPLIT**: movietest/ → CH3; shared reusable stay root |
| rag/ (57K files), data/ (14.6K files), batch_logs/, services/, profile/, reference/ | root | 6.4 GB | shared infra (profile/ kerala maps → likely CH3, confirm) |
| repos/ (Henge, genobi, Imagination-Studio, h3-motion, H3-AudioRetake-studio, reshoot-4d) | root | 1.8 GB | vendored reference — DO NOT TOUCH |
| tools/ (blockout, remotion-skills, GoogleInputTools), vendor/ (hyperframes, shader-skills) | root | 460 MB | shared vendor — DO NOT TOUCH |
| research/ (geiru H3) | root | 148 MB | shared research |
| session_tmp/ (5,951 files) | root | 1.4 GB | scratch — prune after migration |
| Root clutter: ai-design-kit.pdf, finn-x-blender-mcp.md (969KB), h3-storyboard-skill.md, AI_MOVIE_AUDIO_SETUP_GUIDE(+FINAL), PIPELINE + pipeline_setup + _final_report + _progress (4 files!), Prompt.md, higgsfield_helper_no_comfyui.txt, zack-style-explainer-skill.zip, qwen35_4b_q6_server.bat, every, pin, account_credentials.txt, move_bkp_log | root | ~1.2 MB | **ORGANIZE**: dedupe pipeline docs; credentials out of repo; zips → reference/ or delete |

### CH1 — LEARNHADITH (channels/learnhadith — currently EMPTY SHELL)
| Item | Where now |
|---|---|
| ARCHITECTURE_CH1_LEARNHADITH.md (16.1KB) | docs/ |
| channels/CH1_LEARNHADITH.md (3.6KB) | docs/channels/ |
| LESSON_SHORTS_PIPELINE.md (8.2KB) | docs/ |
| services/lesson-api (39 files, 21.6MB) | root/services/ |
| CH1 workflow files (identify in workflows/) | workflows/ |
| CH1 prompts (identify) | prompts/ |
| **MISSING:** AGENTS.md, project-memory/ (no CH1 state files exist — gap) | — |

### CH2 — PRADHAANA (channels/pradhaana — currently EMPTY SHELL)
| Item | Where now |
|---|---|
| PRADHAANA_PRASHNAM.md (19.7KB) | docs/ |
| channels/CH2_PRADHANA.md (3KB) | docs/channels/ |
| channel2_references/ (boxman 36.6KB + southtoons 42.7KB + 20 transcripts) | docs/ |
| DOODLE_EXPLAINER_PIPELINE, DOODLE_SHORTS_LOOP, DOODLE_SHORTS_PLAN | docs/ |
| malayalam_reference_recording_script.md, MALAYALAM_TITLE_TYPOGRAPHY.md | docs/ |
| ASHMO_H3_STYLE_TRANSFER_CHANNEL_BRIEF.md (5.5KB) | docs/ |
| **MISSING:** AGENTS.md, workflows/, project-memory/ (no CH2 state — gap) | — |

### CH3 — THE-JAISAL-CUT (channels/the-jaisal-cut — has workflows/episode1)
| Item | Where now |
|---|---|
| channels/CH3_FILM_AGENT_ARCHITECTURE.md (19.9KB) ← **8-STAGE LOOP** | docs/channels/ |
| channels/CH3_JAISALCUT.md, channels/FOOTBALL_FROZEN.md (12.1KB) | docs/channels/ |
| EPISODE1_CAST_LOCATION_BIBLE, EPISODE1_CHAR_SCENE_MAP (16.5KB), EPISODE1_CRITIQUE, EPISODE1_FESTIVAL_REALISM_PLAN | docs/ |
| CHARACTERS.md (10.4KB), JAISAL_CUT_QUALITY_RULES.md | docs/ |
| INTRO_KEYFRAME_PLAN, INTRO_PIPELINE, INTRO_SCRIPT | docs/ |
| screenplay/ (40 files: v1-v4 scripts, prompts, plates, bibles) | root/ |
| Jaisal-intro/ (207 files, 181.7MB: keyframes, dubs, subs, frames) | root/ |
| challenge/ (40 files: consistent-short, story-short, HIGGSFIELD_RESULTS) | root/ |
| movies/motion (5 files) | root/ |
| prompts/v91_dataset_prompts_jaisal_zidhan (191KB), v91_kerala_* (204KB), KREA2_character_dataset | prompts/ |
| workflows/movietest/ (scene4, T18, minimax, krea2_cinematic) | workflows/ |
| project-memory/: CHARACTER_SHEET (44KB), HANDOFF_2026-12-19_model_switch, FOOTBALL_FROZEN, P9/P10/P11 batches, MEMORY_ARCHIVE, SESSIONS_SUMMARY | project-memory/ |
| the-jaisal-cut repo: workflows/episode1/ + T18 files (commit d18d3e1) | channels/ |

---

## 2. REDUNDANCIES (dedupe in migration)

1. **Root pipeline docs (4 files):** PIPELINE.md (38.8KB) + pipeline_setup.md (24.2KB) + pipeline_setup_final_report.md (14KB) + pipeline_setup_progress.md (23.5KB) → merge into ONE `common/docs/PIPELINE.md`
2. **AI_MOVIE_AUDIO_SETUP_GUIDE.md + _FINAL.md** → keep FINAL, delete old
3. **CURRENT_TASK.md (698.9KB) + CURRENT_TASK_2026-11-30_prev.md (704.5KB)** → keep current, archive prev to `project-memory/archive/`
4. **CHANNEL_ARCHITECTURE_V3 + V4 + ARCHITECTURE_DIAGRAM_V4** → keep V4 only, archive V3
5. **screenplay/ "(1)" duplicates:** `00_INDEX_AND_RULES (1).md`, `11_MAJOR_LOCATION_PLATES_RICH (1).md`, `v1 (1).md` → delete (identical copies)
6. **MINIMAX_H3_MICRO_EXPRESSIONS.md + _REFERENCE.md** → merge
7. **research_watch/DAILY_WATCH.md (609.7KB)** → split: rolling last 30 days active, older → archive/
8. **EXPERIMENTS.md (430KB) + WORKFLOW_HISTORY.md (346KB)** → prune: keep last 90 days active, older → archive/
9. **WORKFLOW_QUEUE.md (69.5KB)** → split into `common/docs/WORKFLOW_QUEUE.md` (shared) + per-channel queues in each channel repo
10. **session_tmp/ (1.4GB, 5,951 files)** → prune: keep last 14 days, archive rest

---

## 3. TARGET STRUCTURE (Java-style: common library + 3 modules)

```
D:\models\vsCodeMcp/                      ← COMMON (shared root = shared library)
├── AGENTS.md                             (≤15KB: core rules for ALL channels + routing table)
│   ├── TOP 5KB: 10 hard rules (D192, D367, T949, 8-stage, build checklist, D041, D462, D478-481, D490-492, D518)
│   ├── NEXT:   workflow format rules (version:0.4, widgets_values, subgraphs)
│   └── TAIL:   routing table ("CH1 work → channels/learnhadith/AGENTS.md", etc.)
│
├── docs/                                 (SHARED docs only — no channel-specific)
│   ├── H3_REALISM_PROMPTING_GUIDE.md
│   ├── MINIMAX_H3_R2V_PROMPTING_GUIDE.md
│   ├── KREA2_2PASS_WORKFLOW_GUIDE.md
│   ├── IDEOGRAM_V4_ULTRAWIDE_FILM_LANGUAGE.md
│   ├── CAMERA_SHOT_VOCABULARY.md
│   ├── WORKFLOW_BUILD_STANDARD.md
│   ├── STRICT_ENFORCEMENT.md
│   ├── LORA_LOOKUP.md, LoRA_INVENTORY.md
│   ├── MODEL_INVENTORY.md, MODEL_ONBOARDING.md
│   ├── WORKFLOW_QUEUE.md                 (shared queue)
│   └── research/, research_watch/, captures/
│
├── project-memory/                       (SHARED state)
│   ├── DECISIONS.md, EXPERIMENTS.md, WORKFLOW_HISTORY.md
│   ├── CURRENT_TASK.md                   (shared tasks only)
│   ├── MODEL_ROUTING.md, H3_ECOSYSTEM.md
│   ├── CAREER.md, LIFE_PLAN.md, JOB_PREP.md, PERSONAL_PLAN.md, MOVIE_RESUME.md
│   └── archive/                          (old CURRENT_TASK, old EXPERIMENTS, old DAILY_WATCH)
│
├── utilities/  prompts/  workflows/      (shared tools + shared reusable workflows)
├── rag/  data/  batch_logs/  services/   (shared infra)
├── repos/  tools/  vendor/  research/    (vendored — DO NOT TOUCH)
│
└── channels/
    ├── learnhadith/                      ← CH1 PROJECT (own git repo = own home)
    │   ├── AGENTS.md                     (CH1 rules, ≤8KB — 8-stage + CH1 specifics)
    │   ├── docs/                         (ARCHITECTURE_CH1, LESSON_SHORTS, CH1 board)
    │   ├── workflows/                    (CH1 workflows)
    │   ├── prompts/                      (CH1 prompts)
    │   ├── services/lesson-api           (moved from root)
    │   └── project-memory/               (CH1 CURRENT_TASK, EXPERIMENTS, DECISIONS)
    │
    ├── pradhaana/                        ← CH2 PROJECT
    │   ├── AGENTS.md                     (CH2 rules, ≤8KB)
    │   ├── docs/                         (PRADHAANA_PRASHNAM, channel2_references, DOODLE_*, MALAYALAM_*)
    │   ├── workflows/                    (CH2 workflows)
    │   ├── prompts/                      (CH2 prompts)
    │   └── project-memory/               (CH2 state)
    │
    └── the-jaisal-cut/                   ← CH3 PROJECT
        ├── AGENTS.md                     (CH3 rules, ≤8KB — 8-stage at TOP)
        ├── docs/                         (CH3_FILM_AGENT_ARCHITECTURE, EPISODE1_*, INTRO_*, JAISAL_CUT_QUALITY_RULES)
        ├── screenplay/                   (moved from root — 40 files)
        ├── workflows/                    (movietest/ moved here; episode1/ already here)
        ├── prompts/                      (v91_dataset, KREA2_character_dataset)
        ├── Jaisal-intro/                 (moved from root — 181MB)
        ├── challenge/                    (moved from root — if CH3)
        └── project-memory/               (CHARACTER_SHEET, HANDOFF, batches)
```

**Key principles:**
- **Each channel = own git repo** (already exists) = own home = own ownership
- **Each channel has its own AGENTS.md** (small, focused, top rules first)
- **Common = shared library** (root) — rules, guides, utilities, shared memory
- **No cross-channel file access** without going through common/
- **Naming convention:** `<channel>/<type>/<name>_<version>.<ext>` (e.g., `channels/the-jaisal-cut/workflows/episode1/scene4_backyard_v01.json`)

---

## 4. MIGRATION PLAN (execute in this order)

| Step | Action | Verify |
|---|---|---|
| 0 | **BACKUP:** git commit vsCodeMcp (clean state), zip root clutter | `git status` clean + zip exists |
| 1 | **CREATE structure:** `channels/{learnhadith,pradhaana,the-jaisal-cut}/{docs,workflows,prompts,project-memory}` | dirs exist |
| 2 | **MOVE CH1 files** → `channels/learnhadith/` (docs, workflows, prompts, services/lesson-api) | `Get-ChildItem` count matches |
| 3 | **MOVE CH2 files** → `channels/pradhaana/` (docs, references, doodle, malayalam) | same |
| 4 | **MOVE CH3 files** → `channels/the-jaisal-cut/` (docs, screenplay, Jaisal-intro, challenge, prompts, workflows/movietest) | same |
| 5 | **ORGANIZE root clutter:** dedupe pipeline docs, move credentials, archive zips | root ≤ 10 files |
| 6 | **WRITE AGENTS.md (root):** ≤15KB core rules + routing table (top 10 rules in first 5KB) | `wc -c` ≤ 15360 |
| 7 | **WRITE channel AGENTS.md** (3 files, ≤8KB each, 8-stage at top) | each ≤ 8192 bytes |
| 8 | **MOVE D137 character section + 8-stage** into top 5KB of root AGENTS.md | visible in first 5KB |
| 9 | **BUILD verify_delivery.py** (forcing function: Test-Path UI dir, prompt match, ref image, doc box, version:0.4, counters, queue row) | script runs, prints PASS/FAIL |
| 10 | **DEDUPE** (10 items in §2) | file count reduced |
| 11 | **SPLIT WORKFLOW_QUEUE** into shared + per-channel | 4 files (shared + 3 channels) |
| 12 | **PRUNE session_tmp** (keep last 14 days) | size reduced |
| 13 | **COMMIT + PUSH** all 4 repos (vsCodeMcp + 3 channels) | git log clean |
| 14 | **VERIFY:** read back top of each AGENTS.md, confirm 8-stage + D137 visible, confirm no cross-channel leakage | all PASS |

**Total estimated effort:** 2-3 hours (mechanical, no creative decisions)

---

## 5. QUESTIONS FOR AUTHOR (before executing)

1. **Structure:** Keep everything in `vsCodeMcp/` (one DSH workspace, recommended) OR split into 4 sibling workspaces (`D:\models\{common,ch1,ch2,ch3}`)?
2. **challenge/** (consistent-short, story-short, HIGGSFIELD_RESULTS) — which channel owns this? CH3?
3. **profile/** (kerala maps) — CH3 or CH2?
4. **services/lesson-api** → CH1, correct?
5. **account_credentials.txt** (root) — keep in repo or move to secure location? (security concern)
6. **Dedupe:** OK to delete the 10 redundant files listed in §2?
7. **WORKFLOW_QUEUE split:** OK to split into shared + 3 per-channel queues?
8. **session_tmp prune:** OK to delete files older than 14 days?
9. **After migration:** should each channel's AGENTS.md be a **copy** of the core rules (redundant but reliable for small models) or a **pointer** to common/AGENTS.md (DRY but requires reading 2 files)?

**Recommendation:** (1) keep in vsCodeMcp, (2) challenge → CH3, (3) profile → CH3, (4) lesson-api → CH1, (5) move credentials out, (6) yes dedupe, (7) yes split queue, (8) yes prune, (9) **copy** core rules into each channel AGENTS.md (small models follow copies better than pointers).
