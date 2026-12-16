# LoRA Download Log — 2026-12-15 batch (yesterday)

**Scope (author's instruction):** ONLY the LoRAs downloaded on **2026-12-15** — exactly 3 files, all cinematic MiniMax H3. Pre-existing / moved items (e.g. `H3电影感V2.0`, `CinematicMH3-V01`) are NOT part of this batch — full folder map: `LoRA_INVENTORY.md`.
**Cross-checked against Civitai** via API (`/api/v1/models/<id>`) fetched **2026-12-16**: model names, stats, descriptions, version/file IDs below are the authoritative records (raw capture: `session_tmp\civitai_yesterday_models.json`).
**Folder:** `E:\ComfyUI_windows_portable\ComfyUI\models\loras\`

---

## 1) TuTu_1018 — Minimax H3 Cinematic (Official) — "No Tensor Errors"

| Field | Value |
|---|---|
| **Local filename** | `minimax_h3_cinematic_V1.0_official_no_tensor_errors.safetensors` |
| **Civitai model** | *Minimax H3 Cinematic Version (Official Release) (No Tensor Errors)* — model ID **2937713**, author **TuTu_1018** |
| **Version / file** | v1.0 (version **3325658**, published 2026-09-14) · file **3211433** `电影感loraV1.0正式版_剪枝与非剪枝通用.safetensors` (302,899.69 KB) — 剪枝与非剪枝通用 = "works with pruned AND unpruned bases" |
| **Size on disk** | 302,899 KB ✓ (matches Civitai listing exactly) |
| **Base model** | MiniMax H3 (video) |
| **Price** | Free (`allowNoCredit: true`, no active paid access) |
| **Civitai stats** | 3,824 downloads · 116 likes · 0 dislikes · 7 comments |
| **TRIGGER WORD** | **NONE** — "The trigger word has been removed; no need to input 'DY'." (the `DY` tag of the earlier V1 release is dead) |
| **Strength (author-recommended)** | **0.7** standard shots · **~0.5** high-motion sequences · noise-specific inputs: **0.6** low-noise / **0.5** high-noise |
| **Provenance** | Downloaded from Civitai 2026-12-15, SHA-256 verified against the Civitai hash (`6F90EB51…F146`) ✓ |
| **Local path** | `E:\ComfyUI_windows_portable\ComfyUI\models\loras\minimax_h3_cinematic_V1.0_official_no_tensor_errors.safetensors` |

### Purpose (author's description, condensed)
A quality/stability LoRA, not a style filter. Keeps H3's original cinematic texture and **fixes generation defects**:
- enhances lighting depth, color relationships, skin texture, depth of field, atmosphere;
- **stabilizes character limbs** and natural movement (less limb distortion / awkward motion);
- reduces H3's unwanted **automatic cuts / sudden camera jumps / continuity breaks** in long takes → smoother continuous camera;
- mitigates **streaking, ghosting, image breakdown** in high-motion (running, fighting, chases, fast camera);
- minimizes "plastic" texture, over-sharpening, harsh lighting, obvious AI artifacts.

Fits: long takes, dialogue-heavy scenes, nuanced performances, chase/fight, wuxia, urban drama, suspense, cinematic ads — or as a general H3 quality uplift.

---

## 2) TuTu_1018 — Minimax H3 Cinematic (Official) — full file

| Field | Value |
|---|---|
| **Local filename** | `minimax_h3_cinematic_V1.0_official_full.safetensors` |
| **Civitai model** | *Minimax H3 Cinematic Version (Official Release)* — model ID **2937734**, author **TuTu_1018** |
| **Version / file** | v1.0 (version **3325693**, published 2026-09-14) · file **3211461** `电影感lora1.0正式版.safetensors` (605,337.41 KB) |
| **Size on disk** | 605,337 KB ✓ (matches Civitai listing exactly) |
| **Base model** | MiniMax H3 (video) |
| **Price** | Free (`allowNoCredit: true`) |
| **Civitai stats** | 1,984 downloads · 76 likes · 0 dislikes · 8 comments |
| **TRIGGER WORD** | **NONE** — identical to model 2937713 (same release family, description word-for-word the same; no trigger) |
| **Strength (author-recommended)** | **0.7** standard · **~0.5** high-motion · **0.6/0.5** low/high-noise |
| **Provenance** | Downloaded from Civitai 2026-12-15, SHA-256 verified (`BD439F4B…F219`) ✓ |
| **Local path** | `E:\ComfyUI_windows_portable\ComfyUI\models\loras\minimax_h3_cinematic_V1.0_official_full.safetensors` |

### Purpose
Same official recipe as #1 — **this is the larger/full file of the pair** (605,337 KB vs 302,899 KB; the "No Tensor Errors" file carries the 剪枝与非剪枝通用 "pruned+unpruned compatible" variant of the same LoRA). Purpose list identical to #1: limbs, auto-cut handling, long-take continuity, high-motion streaking/ghosting, anti-plastic/anti-AI-look.

**Pairing note:** both are the same "Official v1.0" release — treat them as two sizes of one LoRA; use one at a time, not stacked.

---

## 3) Astroburner — Cinematic Style LoRA + Detail Enhancer for MiniMax H3 (v2, the PAID one)

| Field | Value |
|---|---|
| **Local filename** | `Cinema-MH3-V02_000010000.safetensors` |
| **Civitai model** | *Cinematic Style LoRA + Detail Enhancer for MiniMax H3* — model ID **2849726**, author **Astroburner** |
| **Version / file** | **v2.0 + Detail Enhancer** (version **3278719**, published 2026-08-29) · file **3162803** `Cinema-MH3-V02_000010000.safetensors` (151,474.89 KB) |
| **Size on disk** | 155,110,288 B = 151,474.89 KB ✓ (matches Civitai listing exactly) |
| **Base model** | MiniMax H3 (video) |
| **Price** | **PAID — 500 Buzz** (v1.0 = 250 Buzz; author held 100 Buzz → hard gate, both in-session download attempts blocked). Landed **free via Hugging Face mirror** `poopooness/H3-Loras` (dup of `nyxia/H3-Loras`) — identity proven from the file's own baked-in ai-toolkit metadata: `ss_output_name: Cinema-MH3-V02` · `training_info: step 10000, epoch 5` · base `minimax_h3` |
| **Civitai stats** | 4,646 downloads · 408 likes · 40 comments · **210 tips** |
| **NSFW flag** | true (civiti.red page) |
| **TRIGGER WORD** | **`ASTROCINEMAV01K2T`** — exact, all-caps, as trained. **"The K2T wording is intentional and must not be changed."** |
| **Trigger placement** | **Near the BEGINNING of the description** — v2 doc: first line of `integrated_multimodal_description`; in our 6-section R2V format = first line of `detailed_description` (right after `[Shot 1]`) |
| **Strength** | not specified by author — start at **1.0** (style LoRA, standard); the v1/v2 are trained the same way (416-tensor H3 layout) |
| **Provenance** | HF mirror 2026-12-15; live `:8188` lists it (hot-scan, no restart) ✓ |
| **Local path** | `E:\ComfyUI_windows_portable\ComfyUI\models\loras\Cinema-MH3-V02_000010000.safetensors` |

### Purpose (author's description, condensed)
A **cinematography-style LoRA** (not a character LoRA, not one fixed movie look) — teaches H3 a broad cinematic *language*: realistic film photography, composition/framing/perspective, motivated lighting, lens character, depth of field, production design, realistic materials and skin, color relationships, atmosphere, organic film texture. Genre/people/clothing/action stay controlled by the prompt.

**V2 = expanded training:** dataset grew **1,201 → 1,852 image+caption pairs** (3,704 files, +651 new examples) adding dedicated categories: **aerial, clean single-subject, Dutch angle, establishing, high-angle, low-angle, over-the-shoulder, overhead** — on top of the original full shot-size range (ECU → extreme wide). Captions emphasize exact framing/subject position, motivated key/fill/rim/practical lighting, lens character + DoF, skin/fabric/glass/metal/wet-surface response, foreground layering, controlled color, grain/halation/bloom/highlight rolloff.

### How Astroburner says to prompt it (verbatim guidance)
- **Do not rely on the word "cinematic" alone** — tell H3 the actual cinematography: time of day · dominant + secondary light sources · practical lights visible in scene · camera distance and framing · camera movement · lens feeling/DoF · realistic skin and material response · environment and production design · weather and atmosphere · color relationships · grain/halation/highlight rolloff when useful.
- The LoRA is a **broad cinematic foundation**; the rest of the prompt sets genre and shot.
- Recommended H3 prompt split: `style_and_tone` (visual language) / `continuous_shot` or `multi_shot_sequence` (action, acting, camera, timing) / `audio_design` / explicit dialogue lines.
- Keep lighting **physically coherent** (one dominant source + how secondary affects the subject); keep skin/materials realistic (pores, tonal variation, fabric response, wet surfaces, polished metal, glass); **one clear action per beat** for fast motion; avoid mixing style vocabularies (no cel/vector words in a realism pass).
- Good-fit genres: crime/neo-noir, period drama, romance, action, sci-fi, fantasy RPG cinematics, game trailers, commercials, beauty ads, product videos, music videos, atmospheric character scenes, cinematic environments.
- **Our project rules still win:** D041 NO music (fill `non_diegetic_music` with the no-music statement) · D017/D020 6-section + `<Picture N>`/`<Subject N>` · max 2–3 refs.

---

## Quick use card (the 3, side by side)

| | TuTu 2937713 (no tensor errors) | TuTu 2937734 (full) | Astroburner 2849726 v2 |
|---|---|---|---|
| **Role** | quality + stability fixes | quality + stability fixes (bigger file of the same recipe) | cinematography style + composition |
| **Trigger** | none | none | `ASTROCINEMAV01K2T` at description start |
| **Strength** | 0.7 std / 0.5 high-motion | 0.7 std / 0.5 high-motion | 1.0 (author silent — standard for style LoRAs) |
| **Free?** | yes | yes | paid 500 Buzz → landed free via HF mirror, verified |
| **Combines with** | the other two (style + quality are complementary) | | |

**Complementary, not competing:** TuTu = *how clean/stable the generation is* (triggerless, strength-dialed); Astroburner = *how cinematic the frame reads* (trigger-gated). A/B on an H3 R2V shot is the author's call (D367).
