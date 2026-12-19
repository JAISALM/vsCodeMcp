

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
