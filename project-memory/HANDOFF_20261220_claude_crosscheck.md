# CLAUDE CROSS-CHECK BRIEF — 2026-12-20, 04:00–06:00 IST (author + Claude session)

**Context for Claude:** Jaisal's 3-channel content system was restructured overnight (2026-12-19) from plan v3.1 (`E:\minimax_workflow\JAISALS_WORKBOOK_PLAN_V3.md`, 636 lines — read it first) + the implementation handoff (`D:\models\vsCodeMcp\project-memory\HANDOFF_20261219_implementation.md` — evidence table). Verify the implementation against YOUR plan line-by-line; flag any divergence. Nothing irreversible was done (tags + zip + removable junctions).

## 1. Read first (in this order, sizes given)
1. Plan v3.1 — 636 lines. Your §1–§13 + Part B (lines 567–636).
2. `D:\models\jaisals_workbook\README.md` (2.3 KB — the map).
3. One channel each: `01-ch1-learnhadith\AGENTS.md` (2.9 KB) → `LEDGER.md` → `SHIP.md` → `docs\AGENT_REFERENCE.md` (Part B generated copy).
4. `03-ch3-jaisal-cut\AGENTS.md` (3.6 KB) → `SHIP.md` → `REPO_PAIRING.md` → `episodes\ep01\input\EPISODE.md` (the lint that stands in for `wb episode-lint`).
5. `05-skills-library\AGENTS.md` + `registry\SKILLS.md` (the skills architecture — THIS IS NEW, added per Jaisal's "we might need a repo right?" — confirm it is sound).

## 2. Confirm against YOUR plan (line-by-line verdicts wanted: MATCH / DIVERGE + why)
| Plan ref | What to check |
|---|---|
| §3.1 structure | Parent = 00-kernel (junction→vsCodeMcp) · 01-ch1 + 02-ch2 **real git folders** (author confirmed real, not junctions) · 03-ch3 = junction→ch3-film · 04-personal plain · + 05-skills-library (new). Divergence from your "04-ch3 real folder" = author-confirmed junction; is that acceptable to you? |
| §4 channel shape | AGENTS.md (7 rules + caps + canary) · SHIP.md · LEDGER.md · paths.yaml · board/ work orders · story-inbox READY-gate · docs/ channel-only + Part B. |
| §5 work orders | One session = one `board\WO-*.md` (deliverable + verify command + budget + stop rule). Until `wb` exists, this IS the mechanism — acceptable? |
| §6 Episode Pack | `episodes/ep01/input/` = 5 author files ≤ 12 KB + EPISODE.md NOT-READY + 4-line lint (READY / all-5-present / ≤ 12 KB / SHA-256) + B3 one-file-at-a-time + digests ≤ 2 KB + scenes.json + STOP. |
| §7 model routing | CH3 = Qwen3.8 27B (cap 150, ≤12 KB) · CH1+CH2 = Qwen4-A35 (cap 40, ≤8 KB) · author-set final. Consistent across all 3 AGENTS.md? |
| §9 wb surface | `wb start/verify/deliver/advance/close/episode-lint` — **NOT BUILT YET** (post-release, one command per session). Interim: manual work orders + explicit verify commands + the 6 skills. Gap acceptable until 25 Dec? |
| Part B | Verbatim into all 3 channels' `docs\AGENT_REFERENCE.md` (hash-verified). DSH note (B4): skills via `.agents/skills/`, no user slash commands, "Run the X skill for Y" pattern. |

## 3. The `wb` orchestrator (explain-or-confirm, Jaisal asked)
Design: **work order = the contract** (board/WO-*.md) → **skill = the procedure** (`.agents/skills/<name>/SKILL.md`, loaded ONLY when the work order names it) → **`wb` = the gatekeeper** (start = open the work order + caps · verify = run the work order's exact verify command and demand pasted PASS · deliver = T949 UI-folder copy + Test-Path same turn · advance = LEDGER row on evidence · close = STATUS.md or done). DSH's native multi-agent (subagent / subagent_fork / workflow tool) stays for CH3's sequential loops (one agent per file, one owner per file — D312). Confirm: is this split (contract/procedure/gate) the right shape, or should `wb` own more?

## 4. Jaisal's calls (author decides — NOT for Claude to pick)
1. **CH1 release picks:** 2 PICK-PENDING rows in CH1 LEDGER.md (candidates: `d_visual_6_42.mp4` 12.4 MB + `21-87_doodle_v4.mp4` 6.6 MB — latest-per-lesson facts). Confirm or swap before 22 Dec verify.
2. **vork** (`voyager-so/vork`): **identity RESOLVED 12-19 night** — downloaded + read: Voyager's 3D/VFX/motion-graphics engine for AI agents (Rust; code-rendered, benchmarked vs Blender EEVEE / Remotion / HyperFrames; npm `@voyager-so/vork` + PyPI `vork`; bundles a 5.8 KB `skills/vork/SKILL.md` + 4 references). Remaining author call: adopt it as a CH2/CH3 style lane (post-release) or keep it parked.
3. **Repo privacy:** 3 channel repos → PRIVATE (his GitHub, his timing).
4. **kernel.lock** (ch3, pin 89e2bbd): bump only after ch3 fixtures re-pass post-25 Dec.
5. **Post-release CH2 styles** (style-svg-motion / style-shader / style-remotion): build order from the acquired sources.

## 5. Asset safety (Jaisal asked — verify the claim)
- **MD files:** all in kernel (docs/ unchanged, junction pass-through) + channel docs pulled hash-verified. Kernel HEAD `f4f7df2`, tag `pre-workbook-20261219`.
- **LoRA:** on disk under `E:\ComfyUI_windows_portable\ComfyUI\models` (untouched by the restructure) + `docs\LORA_LOOKUP.md` rows (kernel, unchanged).
- **Workflow files:** kernel `workflows\` (unchanged) · ch3-film lanes + `workflows\video\shots\` (HEAD 32b2020, drift90 gate PASS 0/0 tonight) · the-jaisal-cut (f9da3d6) · UI runtime dir `E:\comfyUi_latest\...\user\default\workflows` (unchanged — T949 target).
- **Daily watchers (VsCodeMcp-RagDaily / RagEvening / BatchDaily):** OS scheduled tasks pointing at `D:\models\vsCodeMcp\rag\...` — the KERNEL DID NOT MOVE (it is the junction target), so watchers are unaffected. NOTE: RAG paused 12-17→12-24 (D497) — resume 12-25 08:00 slot.
- **Rollback:** `pre-workbook-20261219` all 5 repos · zip `D:\models\backups\workbook_migration_20261219\` (142 entries) · junctions removable without touching targets.

## 6. Open items carried (from handoff §4)
CH1 picks · vork · junction-vs-folder confirm · **DSH skill-surface test in a FRESH CH2 session** (does `style-doodle` show up from `.agents/skills/` and load only when named?) · `wb` build order · kernel.lock · repo privacy · post-release styles.
