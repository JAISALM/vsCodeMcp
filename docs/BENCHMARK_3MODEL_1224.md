# BENCHMARK — 3-MODEL PRACTICAL TEST (before the first 6–10 min episode)

**Author order (12-23 15:1x):** "we want practical test for all three models before we are rolling the first episode — i dont want to test out the first episode itself because it will have 6-10 min of length... we will setup the same test for all the models... i will go the chat/workspace we need to go to evoke those skills... im not going to run that in this session."

**Purpose:** pick the production model for the first real episode (6–10 min). The test is a SCALED-DOWN version of the same production work (1 scene / 60–90 s class) — never the episode itself.

---

## 1. THE THREE MODELS (identical brief for all)

| # | Model | Endpoint | Serve |
|---|---|---|---|
| 1 | **Muse Glimmer 1.5 NVFP4** | `http://127.0.0.1:8105/v1` | `D:\models\museglimmer\Run-Muse-Glimmer-1.5-NVFP4.bat` |
| 2 | **NemoChonk** | `http://127.0.0.1:8110/v1` | `D:\models\nemo\start_nemo_8110.bat` (256K ctx) |
| 3 | **Qwen4 (basalt)** | `http://127.0.0.1:8112/v1` | **`D:\basalt\start_basalt_max_8112.bat`** (CANONICAL, D495 — engine `D:\basalt\basalt-v0.7.3-windows-x64`, model `D:\models\qwen\qwen4\Qwen4-35B-A3B-MXFP8.basalt` 57.62 GB, `--kv int8 --max-context 262144 --vision dynamic --reasoning-effort high --temperature 0.2`; desktop shortcut `start_basalt_8112` — 12-24 06:3x dedup: the duplicate `D:\models\qwen\start_qwen4_8112.bat` (built this turn) + dangling `start_basalt_q4_8112.lnk` shortcuts (fallback variant bat lost in C→D move; config documented in canonical's header) REMOVED) |

**HARD RULE (D554/D436): ONE MODEL AT A TIME** — single 5090, shared KV pool. Stop the previous server before starting the next. Never two brain-servers up.

**Order (fairness-neutral):** Muse → NemoChonk → Qwen4. (Or author preference — record actual order here.)

---

## 2. WHICH SKILLS — SPECIFIC LIST (the "few we need")

From our skill catalog, exactly these — no more:

| Task | Skill | Why it's in the test |
|---|---|---|
| T1 | **`style-sampling`** | THE episode task — "make a new episode in a proven video style" = the first-episode shape, scaled to 1 scene |
| T2 | **`hyperframes`** | build/edit/render contract — can the model drive our actual render stack |
| T3 | **`media-use`** | assets for a scene (voiceover local, NO music D041) — the lane we'll live in |
| T4 | *(no skill — raw model)* | CH2 Malayalam punchline-first script (D257) + one H3 R2V prompt (D462 guide) — isolates pure writing quality |
| T5 | *(no skill — coding)* | fix a deliberately broken HyperFrames component / JSON workflow — tests the author's "Muse > Qwen 3.8 in coding" observation with a verifiable output |

Deliberately EXCLUDED: `reverse-any-video` (reference-rebuild lane — not on the first-episode critical path), `hyperframes-registry` (lookup helper, not a capability), `hyperframes-cli` (subsumed by T2).

---

## 3. HOW WE RUN THE TESTS (per model, repeat 3×)

1. **Serve ONE model** (bat above) → verify `GET http://127.0.0.1:<port>/v1/models` returns 200.
2. **Point the workspace at it:** the chat/workspace whose profile `agent-default-model` = this model (web profile dropdown / profile patch `agent-default-model` line). Fresh chat per task (no context carry-over between tasks or models).
3. **Workspace:** the lane workspace where the skills + our docs live (`D:\models\vsCodeMcp`), so T4 can read `docs/H3_REALISM_PROMPTING_GUIDE.md` + `docs/channels/CH2_PRADHANA.md` and outputs land in the project.
4. **Paste the task brief** from `prompts/BENCHMARK_TASKS_1224.md` — T1 → T2 → T3 → T4 → T5, each as a FRESH chat, each allowed to run to completion (no mid-run steering — that IS the test).
5. **Save outputs** to `D:\models\vsCodeMcp\benchmark_1224\<muse|nemo|qwen4>\T1..T5\` (the briefs instruct the model to use this path).
6. **Stop the model** before starting the next one.

**Timing:** each model ≈ 1–2 h depending on loops. Whole bench ≈ half a day. Inside ComfyUI D493 window (06:00–18:00) for any T2/T3 renders.

---

## 4. SCORING (identical rubric, filled after EACH model)

| Axis | 1 = fail | 5 = clean | Notes / evidence (file paths) |
|---|---|---|---|
| Skill invocation (T1–T3) | wrong skill / no skill / wrong args | right skill, right params, one-shot | |
| Instruction following | brief constraints ignored | all constraints honored (length, style, D041, path) | |
| Output completeness | missing files / broken render | all artifacts exist, render plays, audio clean | |
| Quality | unusable | would ship without rework | |
| T4 Malayalam + H3 prompt | formula/realism-guide broken | D257 formula + D462 levers all present | |
| T5 coding | doesn't fix / breaks more | fixes first- or second-try, explains root cause | |
| Failure mode | loops >3 / re-derives pipeline / gives up | self-heals or names the blocker cleanly (D291) | |
| Wall time per task | > 2 h any task | < 30 min avg | |

**Verdict gate (author only):** after all 3 models complete → author reviews `benchmark_1224\*` side-by-side → names the production model for the first episode → record: `EXPERIMENTS.md` entry + `DECISIONS.md` (check D413 "Qwen 4 family does ALL CH1+CH2 animation" — this bench may change it).

---

## 5. FAIRNESS CONTROLS

- SAME brief text (one file, never paraphrased between models).
- SAME output folder pattern, SAME style/topic/length (topic line = author fills once, identical for all 3).
- NO mid-run steering; NO "hint" messages — a model that needs hints fails the axis.
- Fresh chat per task (context carry-over = confound).
- One GPU, one server at all times (D554).

## 6. PRE-FLIGHT CHECKLIST (before model 1)

- [ ] all 3 bats serve + `/v1/models` 200 (test each once, stop after)
- [ ] profile model routing confirmed per workspace (web profile `agent-default-model`)
- [ ] `benchmark_1224\` folder created
- [ ] D041 no-music reminder is INSIDE the briefs (it is)
- [ ] first episode's actual topic + style locked (author) — so T1 maps to the real thing
