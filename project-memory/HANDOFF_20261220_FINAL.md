# HANDOFF — JAISALS WORKBOOK · FINAL STATE (20 Dec 2026, ~07:0x IST)
**Purpose:** single canonical reference — zero drift. Any session (any channel) starts here, then the channel's AGENTS.md. Supersedes: `HANDOFF_20261219_implementation.md` §5b/5c (kept for the record), `MORNING_REPORT_20261220.md` (kept).

---

## 1. TL;DR — where we are
- **Workbook structure: IMPLEMENTED + VERIFIED** (36/37 checks PASS; the 1 = four empty 0-B placeholders in old Jaisal-intro, real content verified in ch3-film).
- **Claude cross-check: DONE (20 Dec ~06:13).** Revised plan = `E:\minimax_workflow\JAISALS_WORKBOOK_PLAN_V3 (1).md` = **source of truth**. Aligned; 2 author calls received (routing → D525; CH2 schedule → D526).
- **Skills: ALL 8 SOURCES ACQUIRED** (6 author-named + 2 author-downloads wired into CH2).
- **Releases:** CH1 = 2 videos, author picks 22–23 Dec, publish 25 Dec · CH2 = author's scripts tonight, build 21 Dec pm, publish 25 Dec (author: achievable) · CH3 ep01 = post-25 Dec (author's focus area — content is his, path is ready).
- **Nothing blocked on the agent side.** Everything reversible (tags + zip + removable junctions).

## 2. Structure (do not re-derive)
Parent `D:\models\jaisals_workbook\`:
| Folder | Type | Repo HEAD (20 Dec 07:0x) | Tags |
|---|---|---|---|
| `00-kernel` | JUNCTION → `D:\models\vsCodeMcp` | `bb160d2` (clean; untracked-by-design: `channels/` + `screenplay/`) | `pre-workbook-20261219` |
| `01-ch1-learnhadith` | real repo | `6e1489f` clean | `pre-workbook-20261219`, `ch1-v1` |
| `02-ch2-pradhaana` | real repo | `d652fe3` clean | `pre-workbook-20261219`, `ch2-v1` |
| `03-ch3-jaisal-cut` | JUNCTION → `D:\models\ch3-film` | `2e1c8ef` clean | `pre-workbook-20261219`, `ch3-v1` |
| `04-personal` | plain (PLAN/INBOX/focus) | — | — |
| `05-skills-library` | real repo (NEW) | `2e6f343` clean | `skills-v1`, `skills-v2` |

- Rollback armed: 5 repos tagged `pre-workbook-20261219` · zip `D:\models\backups\workbook_migration_20261219\workbook_migration_20261219_repos.zip` (142 entries) · junctions removable.
- Byte caps PASS: CH1 AGENTS.md 2,875 B · CH2 ~3,1xx B · CH3 3,633 B (caps 6,144 / 6,144 / 8,192).
- Part B (agent reference) in all 3 channels: `docs\AGENT_REFERENCE.md`, byte-identical SHA256 `47F70675…` (cross-checked version, ends `END-OF-REFERENCE-B`).
- Canary line at END of every AGENTS.md ✓ · zero cross-channel path references ✓ (13.1 gate Q2/Q3 pre-passed).

## 3. Model routing — FINAL (D524 + D525)
| Model | Role | Caps |
|---|---|---|
| **Qwen3.8 27B Q4** | **CH3** (episode pack, scene planning, workflow JSON, multi-file) | step cap 150 · files ≤ 12 KB |
| **Qwen4-A35 35B-A3B** | **CH1+CH2** builds (CH2 code-animation: three.js etc. — **author re-confirmed 20 Dec 06:38: "comparitively better than qwen 3/8… we need qwen 4 there"**, overrides cross-check §7 "read-only only") | step cap 40 · one file at a time · reads ≤ 8 KB |
| frontier (GPT/Claude) | **author-only** finishing (scripts) | — |
| Gemma | tool-less, no planning | — |

## 4. CH1 — LearnHadith (2 videos, publish 25 Dec)
- LEDGER (`01-ch1-learnhadith\LEDGER.md`): 8 bakeoff mp4s verified on disk (`..\00-kernel\data\lesson\bakeoff\`).
- **2 PICK-PENDING rows (author's pick, D367):** lesson `6-42` → `d_visual_6_42.mp4` (12.4 MB, 12-08) · lesson `21-87` → `21-87_doodle_v4.mp4` (6.6 MB, 12-18) — both are the latest per lesson (FACT).
- **Timeline:** author verifies 22–23 Dec → picks → ffprobe PASS → release folder + manifest (agent prepares) → **publish 25 Dec** (author action).
- CH1 has NO active skill yet (`lesson-short` PLANNED) — nothing to load.

## 5. CH2 — Pradhaana (author-driven, publish 25 Dec)
- **Author's plan (D526, verbatim intent in `board\PLAN_20261220.md`):** scripts TONIGHT 20 Dec · **Story A** = long-format in the referenced-channel style → **shorts cut from it as parts** · **Story B** = own short-format · build 21 Dec afternoon · complete by 25 Dec.
- **Style roster (3, D525):**
  | Skill | Look | Cost |
  |---|---|---|
  | `style-doodle` | our D312 doodle-explainer loop | local/free |
  | `explainer3d-reel` | Zack D Films 3D cutaway "what-happens-if" (8 beats, 55–75 s) | **PAID ~$2.60/min** (gpt-image-2 + Seedance + ElevenLabs; keys needed; quote before spend) |
  | `finn-vox-maps` | Vox/Johnny Harris map documentary (Three.js + Esri + archival photos) | local/free (ElevenLabs optional) |
  - All hash-verified in `02-ch2-pradhaana\.agents\skills\` (0 mismatches) · source in `05-skills-library\acquired\` · registry pinned.
  - **D041:** both new skills' instrumental music beds → SKIP (narration + natural SFX only).
- **Flow (mechanical, AGENTS.md L19-20):** script → `story-inbox/` READY (author-only) → work order in `board/` NAMES the style skill → Qwen4 obeys THAT skill + script + beats → done = pasted PASS → author reviews.
- Spec default: 1080x1920 · 60 fps · loudness-normalized · ffprobe PASS.

## 6. CH3 — Jaisal-Cut (author's worry — path is ready, content is his)
- **State:** `ch3-film\episodes\ep01\input\` = 5 TEMPLATES (`01_script` … `05_faces`, ~450 B each) + `EPISODE.md` **NOT-READY**. Source material present: `ch3-film\screenplay\episode1\` (40 files; v4 script is the canonical source — distill, don't paste).
- **What unblocks CH3 (author's side, D367 — content is his call):**
  1. Decide what ep01 actually is (story/structure) — this is the "stuck" point; the structure does NOT invent it (rule 6: never guess story).
  2. Fill the 5 input files (each ≤ 12 KB) from `screenplay\episode1\` — agent can distill under a work order + author review (mechanical once the story is decided).
  3. Set `EPISODE.md` Status = READY (author-only) + SHA table.
- **What's ready for him (no action):** CH3 AGENTS.md (3,633 B, caps 150 steps/12 KB) · 5 role skills (`episode-intake` `scene-planner` `workflow-builder` `critic` `delivery`, hash-OK) · Part B · ch3-pack gates G1–G8+C0+C2 (drift90 fixture PASS 0 errors) · LEDGER `workflows\LEDGER.md` · `kernel.lock` pin 89e2bbd (bump ONLY post-25 Dec on fixture PASS).
- **Timeline:** post-25 Dec (author: "with the new structure I hope everything resolves quickly").

## 7. Skills — full inventory (source of truth: `05-skills-library\registry\SKILLS.md`)
- **Acquired (8):** remotion-skills (commit 5aa7ec5) · vork (116 MB; identity: Voyager's 3D/VFX engine for AI agents) · qwen-svg (35.5 MB tech report) · shader-skills (42.6 MB) · hyperframes (kernel `vendor\hyperframes` = 11,946 files/363 MB/30 SKILL.md; tarball 74.8 MB hit 95.7%×3 on line drops) · code-animation-prompts (110.6 MB; **341 style prompts + 196 reference stills**) · **explainer3d-reel** (author download, 5.14 MB, PAID) · **finn-vox-maps** (author download, 70 KB, local).
- **Derived (ours, 10):** style-doodle (CH2, active) · episode-intake/scene-planner/workflow-builder/critic/delivery (CH3, active) · style-svg-motion/style-shader/style-remotion (CH2 PLANNED) · lesson-short (CH1 PLANNED).
- **Live DSH catalog (verified this session):** hyperframes family (from user-level `C:\Users\user\.agents\skills` — 6 skills, no clashes) + channel skills. **No `.dsh/skills` anywhere → no rank-100 shadowing.**
- Pin rule: git = commit · tarball = exact bytes + date · local = file count + moved-date · FAILED = evidence + author call (never silent retry).

## 8. Assets & safety (verified 20 Dec)
- **LoRA:** `E:\ComfyUI_windows_portable\ComfyUI\models` — untouched; `docs\LORA_LOOKUP.md` intact.
- **Workflows:** kernel `workflows/` + ch3-film lanes + UI dir `E:\comfyUi_latest\...\user\default\workflows\` — all unchanged; T949 rule (copy to UI dir same turn, Test-Path) active.
- **MD files:** all carried (kernel docs + channel docs + Part B + 35.5 MB Qwen SVG report + vork).
- **Watchers:** `VsCodeMcp-RagDaily` Disabled (CORRECT — D497 pause 12-17→12-24, resume 12-25 08:00) · `VsCodeMcp-BatchDaily` enabled — **last run 12-19 06:17 result 2147946720 (non-zero, PRE-EXISTING — inspect in the morning routine)** · RagEvening removed (D494).
- **Credentials:** clean in `git log --all` (verified) · kernel untracked leftovers = empty placeholders only.
- **No agent-run GPU workflows (D192)** · ComfyUI 06:00–18:00 IST (D493) · no silent rule-bypass (D518).

## 9. Post-release queue (in order, from cross-checked plan)
1. **1-hour DSH test** (plan §10.3): test skill in a channel `.agents/skills` + a `/status`-style command plugin + one blocking hook + a fresh `wb critic` session — in a fresh CH2 session (author runs; DSH native multi-agent for CH3 loops).
2. **§13.1 architecture review gate** per channel (once each completes one real work order): open-alone · skeleton+canary ✓ (already PASS) · no cross-channel refs ✓ · tool-per-known-failure · first real work order in budget PASS · dup files promote-only-if-identical · migration lessons.
3. **`wb` tool build** (start/verify/deliver/advance/close/episode-lint) — one command per session; interim = manual work orders (already working).
4. **Style order for CH2 variety** (author): 341-prompt library + vork + shader + remotion are the new lane options (post-release, D367).
5. **vork adopt/park** (author call). · **3 channel repos → private** (author). · **kernel.lock bump** (post-25 Dec, fixtures PASS only). · **DSH workspace root switch** + delete old CH1/CH2 shells in kernel (post-release).
6. **CH1 picks** (author, 22–23 Dec) — the one true pre-release decision.

## 10. Timeline (committed)
| When | What | Who |
|---|---|---|
| **Tonight 20 Dec** | CH2 scripts (Story A long + shorts parts + Story B short) | **author** |
| **22–23 Dec** | CH1: verify 2 videos + PICK (2 PICK-PENDING rows) | **author** |
| **21 Dec pm** | CH2 build work starts (Qwen4 + named style skill) | agent+author |
| **by 25 Dec** | CH2 video complete (author: achievable) | agent+author |
| **25 Dec** | **PUBLISH: CH1 (2 videos) + CH2** | **author** |
| **post-25 Dec** | CH3 ep01 (author's content → 5 input files → READY → Qwen3.8 pipeline) · §9 queue | author+agent |

## 11. Open author calls (none block 25 Dec)
1. ~~Model routing~~ → **DONE (D525: Qwen4 = CH2 build model)**
2. ~~CH2 schedule~~ → **DONE (D526: author-owned, 25 Dec target holds)**
3. CH1 picks (22–23 Dec) · 4. vork adopt/park · 5. repo privacy · 6. post-release style order · 7. BatchDaily non-zero inspection (morning routine).

## 12. Evidence index (spot-check commands)
- Verify all: `Invoke-Expression (Get-Content D:\models\vsCodeMcp\project-memory\final_verify_20261219.ps1 -Raw)` → expect 36/37 (the 1 = documented placeholders).
- Registry: `05-skills-library\registry\SKILLS.md` (all 8 rows pinned) · Library log: `05-skills-library\acquired\_clone_log.txt`.
- Cross-check: old vs new plan in `E:\minimax_workflow\` (49,928 B 12-19 20:53 vs 46,114 B 12-20 06:13) · diff = 64 ins/77 del.
- Decisions: `DECISIONS.md` D524 (structure+routing) · D525 (CH2 model+roster) · D526 (CH2 schedule+content).
- Commits (20 Dec): kernel `55c82e2` (cross-check record) → `bb160d2` (D525) → D526 commit · CH2 `d652fe3` (2 new skills) + schedule line · CH1 `b697990` · CH3 `2e1c8ef` (Part B) · library `2e6f343` (8-source registry).
- Part B hash: `47F70675C8C1088595515AC4AE6188A93B48484FAEDD5D035EA6E4533D076223` (3 channels identical).

**Rule of thumb for any new session:** this doc → channel AGENTS.md → work order → skill → gates. If a step contradicts this doc, stop and ask — do not improvise (every AGENTS.md ends with that canary).
