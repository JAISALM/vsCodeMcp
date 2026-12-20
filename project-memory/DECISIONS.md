

## D522 (2026-12-19, HARD RULE — LoRA training data skin quality check)
- **Date:** 2026-12-19
- **Decision:** BEFORE training any character LoRA, audit ALL training images for skin marks, patterns, acne scars, follicle marks, or uneven skin texture. Training images MUST have clean, consistent skin texture unless the pattern is intentional and desired in outputs.
- **Reason:** T18 Krea2 character LoRAs (jaisal_v3, zidhan_v3) trained on images with visible skin marks/patterns on cheeks. The LoRA learned these patterns and reproduced them in outputs — visible as "skin condition" marks on Jaisal (who has light facial hair only) and interpreted as "hair follicles" on Zidhan (who has full beard). Author flagged this as the ONLY issue with T18 outputs (12-19 13:0x IST).
- **Rule:** 
  1. Inspect ALL training images at 100% zoom for skin marks, patterns, scars, follicle visibility
  2. Remove or augment images with unwanted skin patterns
  3. If patterns are intentional (e.g., desired beard follicle texture), document this in the LoRA card
  4. Test outputs at 100% zoom on cheeks/forehead/neck before locking the LoRA
- **Status:** HARD RULE — applies to ALL future LoRA training (character, style, any type)
- **Trigger:** T18 outputs showed skin pattern issue; author wants this prevented in future training


## D523 (2026-12-19, HARD RULE — Channel repo push policy)
- **Date:** 2026-12-19
- **Decision:** ONLY push workflows to channel repos AFTER they are FINALIZED/LOCKED. Do NOT push workflows immediately after creation.
- **Reason:** Author: "dont push the workflows after creation, that will make the repo based workflow files bloated like the vscodemcp project". Channel repos should contain ONLY production-ready, finalized workflows — not experimental/test variants.
- **Rule:**
  1. Build/test workflows in `vsCodeMcp` (rough working copy, captures everything)
  2. Iterate/test in `vsCodeMcp` until workflow is FINALIZED/LOCKED
  3. ONLY THEN push to channel repo (`channels/<channel-name>/workflows/`)
  4. Channel repos = curated, production-ready workflows only
  5. `vsCodeMcp` = rough patch, captures all experimental/test work
- **Status:** HARD RULE — applies to ALL channel repos (learnhadith, pradhaana, the-jaisal-cut)
- **Trigger:** Full-body workflow pushed to channel repo immediately after creation (2026-12-19 13:5x) — author flagged this as wrong approach
- **Action needed:** Remove prematurely pushed workflows from channel repos, or mark them as "test/experimental" not "production"

## D524 — Jaisals Workbook: parent structure + skills library + model routing (2026-12-19, author GO "lets implement things")
- **Decision:**
  1. Parent `D:\models\jaisals_workbook\`: `00-kernel` (junction→vsCodeMcp) · `01-ch1-learnhadith` + `02-ch2-pradhaana` (real folders, git copied with history+remotes) · `03-ch3-jaisal-cut` (junction→ch3-film) · `04-personal` (plain) · `05-skills-library` (new git repo).
  2. **Skills architecture:** `05-skills-library` = single source of truth (`registry/SKILLS.md` pinning · `acquired/` 6 author-named sources · `derived/` 10 skills) → channel runtime = each channel repo's `.agents/skills/` generated copies (hash-checked; DSH local provider rank 100/200, project root = nearest `.git`). Promotion rule: a skill enters a channel when that channel claims it; SHARED only when a 2nd channel needs it.
  3. **Model routing (author, final):** CH3 = Qwen3.8 (27B Q4, step cap 150, files ≤12KB) · CH1+CH2 = Qwen4-A35 (35B-A3B, small-context only, files ≤8KB, step cap 40) · frontier = author-only finishing · Gemma tool-less.
- **Evidence:** drift90 pack gate PASS (0 errors, G1-G8+C0-C2) · Part B hash-verified into 3 channels · CH1 2 + CH2 6 docs pulled hash-verified · all byte caps under limits · tags: `pre-workbook-20261219` (all 5 repos) + ch1-v1/ch2-v1/ch3-v1 + skills-v1 · backup zip 142 entries spot-checked · credentials clean (not in git log --all).
- **Open items (author / Claude cross-check 20 Dec 04:00-06:00 IST):** CH1 release picks (2 PICK-PENDING rows) · vork NEEDS-REVIEW · 3 channel repos → private (author) · DSH skill-surface test in a fresh CH2 session · `wb` tool (start/verify/deliver/advance/close/episode-lint) = post-release build, one command per session · kernel.lock (ch3, pin 89e2bbd) re-check after 25 Dec (fixtures re-pass → bump).
- **Status:** IMPLEMENTED 2026-12-19 (this session) — fully reversible: tags + zip + junction removal; no moves out, no deletions, no workspace switch, no UI-dir writes.

## D526 (2026-12-20 ~07:0x IST, author) — CH2 schedule author-owned + content plan + CH3 is author's focus
- **Date:** 2026-12-20
- **Author (verbatim):** "cha2 delay and deliverables -> its on me, i will write scripts today and probably wrap it up… so that tomorrow afternoon we can work on cha2 content… one long format where we do the animation like the youtube channel we referenced, and we will make shorts of the same content as parts as well, then i will write one short form content on my own… hopefully if we are able to complete the video by 25 we will release both the videos on time, i think its achievable… im more worried on the ch3 content, thats where im stuck but with the new structure i hope everything resolved quickly"
- **Decision:**
  1. **CH2 schedule = author-owned (his words "its on me"):** scripts TONIGHT 20 Dec · build work 21 Dec afternoon · **video complete by 25 Dec → publish 25 Dec with CH1** (accepts cross-checked plan §13 "CH2 starts as its script allows" with a concrete 25-Dec target; Claude's de-schedule risk is on the author, not a plan change).
  2. **CH2 content (author's plan — D367, not agent-decided):** (a) Story A = long-format, animation in the style of the referenced YouTube channels; (b) shorts cut from Story A as parts; (c) Story B = own short-format. All 3 scripts by the author tonight.
  3. **CH3 = author's stated worry ("thats where im stuck")** — content is his (D367); the agent's job is to keep the intake path unambiguously ready (5 templates + EPISODE.md NOT-READY + source `screenplay\episode1\` 40 files) and state the unblock list exactly (see `HANDOFF_20261220_FINAL.md` §6): decide what ep01 is → fill 5 input files ≤12 KB → author sets READY.
- **Evidence:** CH2 AGENTS.md release line updated (author's schedule + `board\PLAN_20261220.md` pointer) · plan file in CH2 `board\` (author's words, 3 stories/shorts, flow, roster, caps) · handoff doc `project-memory\HANDOFF_20261220_FINAL.md` §5/§6/§10.
- **Status:** ACTIVE — CH2 is now author-driven to 25 Dec; CH3 path verified ready, content decision = author.

## D525 (2026-12-20 06:38 IST, author) — CH2 model routing re-confirmed + style roster + per-episode style flow
- **Date:** 2026-12-20
- **Author (verbatim):** "35B-A3B will be used for animation and other stuff, as u know we are doing animation with code right? three js is code? and its comparatively better than qwen 3/8… so by that we need qwen 4 there, so our setup should suffice the qwen 4 means, when we work on one type of style it must obey that skills along with the script and beats"
- **Decision:**
  1. **CH2 build model = Qwen4-A35 (35B-A3B)** — re-confirmed AFTER the Claude cross-check (whose §7 suggested 35B-A3B read-only-only). Author's call stands: Qwen4 does CH2's code-animation builds (three.js etc.). 27B remains CH3's + fallback for multi-file work beyond Qwen4's scope.
  2. **CH2 per-episode flow (author's "easiest" model, confirmed):** script → `story-inbox/` marked READY (author-only) → work order NAMES the style skill → Qwen4 obeys THAT skill + script + beats. Already enforced mechanically: CH2 AGENTS.md L19 (one skill loaded, never hand-copy) + L20 (READY gate) + L22 (≤8 KB reads, one file at a time).
  3. **CH2 style roster = 3:** `style-doodle` (local, free) · `explainer3d-reel` (Zack D Films 3D cutaway reel — **PAID ~$2.60/min**: gpt-image-2 stills + Seedance clips + ElevenLabs; needs VidLab + ElevenLabs keys; quote BEFORE spend) · `finn-vox-maps` (Vox/Johnny Harris map studio — **LOCAL/free**: Three.js + Esri tiles + Puppeteer render; ElevenLabs optional). **D041:** both new skills' music beds are instrumental (pluck/pad; Rhodes/marimba) → SKIP, narration + natural SFX only.
- **Evidence:** 2 skills moved kernel → `05-skills-library\acquired\` (68 files/5.14 MB + 9 files/0.07 MB; kernel clean) · registry rows with pins + D041 notes · CH2 copies hash-verified 0 mismatches · library `2e6f343` + CH2 `d652fe3` (status clean).
- **Status:** ACTIVE — CH2 is now a 3-style channel; style choice per episode = author's call at work-order time (D367 intact: agent presents the 3 options + cost data, author names one).

## D527 (2026-12-20 08:5x IST, author + agent) — CH3 ep01 production spec + two-stage community-workflow flow (PROPOSAL stage)
- **Date:** 2026-12-20
- **Author (verbatim, key):** "i think the final would be v4 screenplay where we have all the dialogues in it" (×2, 07:0x + 07:13) · T2V "only when there is no absolute connection/continuation needed... something common... least used item" · I2V "simple shots, closeups, or closed environments... walking shot inside a room... 360 reference of each room... this will be common on our project" · R2V "most used workflow... blender reference with camera movements and blocking, minimax can paint over the blocking with the character and environment details" · "our workflow catalogue is very rich, its time to produce the result now" · two-stage: "we can provide a workflow or a reddit post... once we built that workflow or copied to our local (proven workflow from community) then we can use another agent for build the workflow for our purpose... we must segregate items but we need atmost quality at the end"
- **Decision (proposal stage — author's Claude check in progress 08:3x; lock pending the fresh document):**
  1. **v4 = CANONICAL ep01 script** — `ch3-film\screenplay\episode1\episode1_full_script_FINAL_v4.md` (v1–v3 superseded). 02 already split verbatim: `episodes\ep01\input\02_screenplay_a..f.md` (6 parts ≤12 KB, 815 body lines = 803 v4 + headers, 0 overlap, verified).
  2. **Per-scene routing rule (author's spec):** T2V (rare; non-continuous common shots: sun-timelapse/rain/leaf) → I2V (common; closeups/closed envs + character sheet + object sheet + **360° room panorama for in-room search/walks**) → R2V (most used; action ref-video / **blender blockout camera+blocking paint-over**).
  3. **Catalogue verified on disk** (`E:\minimax_workflow`: 21 hubs + 13 root masters, 30,075 files / 6.04 GB / 400 JSONs, 08:0x): every lane has existing cover — CodecOPSD = `Exo2Ego_4090_Sage_8step_CodecOPSD.json` · ref2v = 2-Stage (EN) + sam cinematic (+2char) · continuation = Ep29 + Herrgotts suite · camera = minimaxH3Camera_v20 · upscalers = LBH + 2pass latent · **blockout→video master 12-18 (259 KB)** · fasth3 4-step adapter 1.48 GB (unused — author's call).
  4. **BLOCKOUT stage (author's idea 07:13)** — author-gated, between scene-planning and H3 build: per-scene still (real plate + silhouette + camera per shot) → contact sheet → author reviews scene-by-scene → approved scenes proceed. GO + fidelity = author's call (with Claude).
  5. **Two-stage community flow** — `workflow-scout` (NEW role: author's pointer → staged copy + CARD: what/source/needs/**LANE FIT**/**GAPS** + validate 0/0) → `ch3-film\staging\community\` (CREATED 08:4x, CARD.md) → `workflow-builder` (existing) → gates unchanged (S1–S7 + D478/D480/T949). New gate **G9 proposed** (no card + no validate = not consumable). Fits the existing layers — no new architecture (1 role + 1 folder + 1 gate).
  6. **Process rule (this session):** NO subagent calls — long forks stalled the DSH server twice (~07:0x, root-caused; server verified healthy). All work in small bounded verified steps.
- **Evidence:** `E:\minimax_workflow\JAISALS_WORKBOOK_CH3_PROPOSAL_20261220.md` + `JAISALS_WORKBOOK_IMPLEMENTATION_DETAILS_20261220.md` (catalogue §5 · flow §6 · suggestions §7 · 7 asks §8) · morning check GREEN (BatchDaily 12-20 06:00:01 = 0x0, 12-19 flag CLEARED; RagDaily paused per D497) · D524/D525/D526 above.
- **Status:** PROPOSAL — SUPERSEDED by D528 (author brought back Claude's fresh document 08:25 and ordered: "lets implement this").

## D528 (2026-12-20 08:5x IST, author + Claude) — Plan V3(2) §14 = CH3 production spec, IMPLEMENTING
- **Source:** `E:\minimax_workflow\JAISALS_WORKBOOK_PLAN_V3 (2).md` (08:25) = V3(1) + **§14 (L554–621)** + 4 cross-refs (L6 TOC · L65 change-register row 13 · L418 · **L545 decision #11 = author-approved**). Diff verified: no other changes.
- **§14 rules (implementation list):**
  1. **14.1 Route by shot, not scene** — `episodes/ep01/routing.yaml` keyed by shot ID; **default lane per scene** (shots inherit unless overridden); fields: `lane` (T2V|I2V|R2V|CONT|VFX) · `lane_id` (RELEASED, hash-pinned) · `coverage` (single|two-shot|ots) · `audio_mode` (silent|en_native|ml_lipsync) · `refs` (assets.yaml IDs, never paths) · `clip_frames` (checked vs fps + allowed set) · `approved` (**author-only**). Gates (mechanical): every shot has a lane · lane_id RELEASED · refs resolve · clip_frames valid. Two-person lane only when blocking needs both in frame (coverage tip). `ROUTING.md` = generated read-view.
  2. **14.2 Evidence rule (ends approach-shopping)** — locked routing = **v0 hypothesis**; re-route only after a **recorded failed attempt** (clip ID + reason) in `routing_changes.md`; **run the riskiest shot class first** (EP1: s06 Tournament crowd · s04 two-person dialogue).
  3. **14.3 Lane release pipeline** — catalogue file → **STAGED** (`staging/community/` + scout card) → **VALIDATED** (validate 0/0, read-only) → **RUN-JUDGED** (one test run, **author**) → **RELEASED** (copied to `workflows/video/lanes/`, **SHA-256 pinned**, lane manifest). **G9 entry:** no card / no validation / no named destination (D518) → no release. Custom nodes = code → card lists each as repo@commit, install only with author approval. Reddit/X text = untrusted data; scout writes staging/ only. **R2V default = CodecOPSD (author-verified); first R2V scene: compare two other candidates on that one scene, CAPPED 90 min, record identity similarity + camera adherence + run time, then lock.**
  4. **14.4 Blockout by lane** — **still per scene** (real plate + silhouettes, 960x540) = the cheap approval gate for EVERY scene, approve scene-by-scene as we go (not all upfront); **animated blockout only** for R2V-camera or two-person continuation shots (there it IS the reference video); simple I2V/closeups: blockout only after a failed attempt.
  5. **14.5 Reference catalogue** — assets live outside git; repo keeps **`assets.yaml`** (ID · path · SHA-256 · what it is · what it serves); read-back verifies description + metadata (text-only Qwen can't see pixels); `wb episode-lint` refuses READY while any `(author: not in sources — fill)` slot open or path fails Test-Path; shots reference **IDs, never paths**.
  6. **14.6 Clip-length check** — unit = **shot/clip**, not scene (a 2:15 scene = sum of clips ≤15 s); check duration AND frame count at fps together (C0 bug class); allowed set from the ch3-pack **fixture, not memory**; **rename the gate to `clip-length` in the pack code** (found: `ch3-film\.agents\skills\{scene-planner,workflow-builder}\SKILL.md` + library sources).
  7. **14.7 Stop-loss (protect 25 Dec)** — today noon, in priority: **MUST** = routing.yaml w/ scene defaults + BLOCKOUT GO decision + intake READY · **SHOULD** = one scene's still blockout · **COULD** = first H3 build. **12:30 STOP-LOSS:** routing not locked → freeze CH3 → **CH2 smoke test** (throwaway 10 s script through style-doodle + one other style; log steps vs 40-step cap; each SKILL.md vs 8 KB read cap; style-doodle = guaranteed 25 Dec fallback). **CH1:** source check (quoted text + attribution) in release gates — **VERIFIED ALREADY PRESENT** (CH1 AGENTS.md L10: "insert verbatim from the author-named verified corpus, with attribution; author reviews before publish").
  8. **14.8 Hygiene** — **no standing red**: documented failures (4 empty 0-B placeholders · qwen-svg false FAIL) become allowlist entries with reason + expiry → 37/37 green; **one canonical path per repo** in paths.yaml (CH3 reached via junction — logs must not show two paths for one repo).
- **Facts gathered for implementation (08:5x):** v4 full scene list = 31 entries (24 CORE + 7 EXT; **no Scene 24** in canonical) · CH1 attribution gate present (L10) · ComfyUI UP (8188 = 200) → VALIDATED step runnable · 17-grid gate locations = the 2 SKILL.md files above.
- **Status:** IMPLEMENTING (author away at market; step-by-step, small, no subagents) — progress in CURRENT_TASK.
