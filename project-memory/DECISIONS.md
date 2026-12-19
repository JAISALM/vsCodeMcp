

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
