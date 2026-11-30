# ReaVideoBreakdown — Analysis & Adoption Assessment

**Source:** https://github.com/benjiyaya/ComfyUI-ReaVideoBreakdown (method concept "rea-video" by JuneYaooo, Apache-2.0)
**Checked:** 2026-11-30 (author ask: "have we checked this? prepare an md file if it's beneficial for us")
**Verdict: YES — directly beneficial for the H3 film pipeline. Already installed (Node 1 live); Node 2 needs a pack update (proxy was down at check time).**

---

## What it is

Shot-by-shot **video reverse engineering** as two ComfyUI nodes:

### Node 1 — `Video Breakdown (Rea · native VLM)` (class `ReaVideoBreakdown`, category `RE-VIDEO/breakdown`)

`LoadVideo → GetVideoComponents → ReaVideoBreakdown(frames, fps, VLM-CLIP)` →

1. **Shot detection** (OpenCV, CPU): HSV-histogram distance + pixel diff, adaptive thresholds; detects cut / fade / dissolve / flash boundaries.
2. **Per shot**: sample N frames → fed to a **native VLM text encoder** via the core `CLIPLoader` path (same `clip.tokenize(prompt, videos=[frames]) → clip.generate → clip.decode` as ComfyUI's "Generate Text" node). Frames go as a **video batch**, so the VLM sees motion, not stills.
3. **Outputs per shot:**
   - `made_of` — how it was made: live action / AI video / 3D render / code motion-graphics / screen capture / still pan / 2D animation (+ evidence line)
   - subject / setting / lighting / colour / style description
   - **measured camera work** — Lucas-Kanade optical flow + RANSAC similarity fit: pan (px/s), zoom (%/s), static / smooth_move / handheld. *Measured, not guessed.*
4. **Outputs:** `video_md` (full VIDEO.md-style report: front-matter + timeline table + per-shot detail + remake prompts), `breakdown_json` (structured: shot boundaries, composition %, per-shot records), `prompts` (one ready-to-use t2v prompt per shot, delimited `[Shot NN | time | made_of]`), `summary` (one-line verdict), `keyframes` (IMAGE, first frame per shot), `shot_count` (INT).

Widgets: `fps` · `sensitivity` (0.5) · `min_shot_seconds` (0.24) · `frames_per_shot` (1–32) · `max_length` (1024) · `temperature` (0.4 — keep ≤0.5 for stable JSON) · `seed` · `language` (en/zh) · `max_side` (512 — bounds VRAM).

### Node 2 — `VideoPrompt Mod With References` (NOT in our copy yet — see Status)

`breakdown_json + up to 9 reference images (_1…_9) + plain-English user_instruction + same VLM-CLIP` → **rewrites the entire source video as ONE official MiniMax H3 Ref2VA six-section prompt** — `subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music` — with `<Subject N>` / `<Picture N>` labels, shot order/cuts/camera preserved from the breakdown, dialogue as `<d>[Language]…</d>` with stable `(Sx)` speaker IDs, timeline fitted to `target_seconds`. Wire its `prompt` output straight into native `MiniMaxH3ReferenceToVideo`.

**Wiring contract:** the `_N` you feed here MUST be the same image in the same slot as `ref_image_N` on the native H3 node — that's what makes `<Picture N>` line up. **v1 limits:** visual-only (no audio/BPM/OCR/subtitles); audio is wired directly to the native node (`ref_audio_*`), never through this node; no `<Audio N>` tags. Requires a recent ComfyUI that ships the native MiniMax H3 nodes — **we have v0.46.4 ✓ (D286)**.

---

## Status on our machine (checked 2026-11-30)

| Check | Result |
|---|---|
| Installed | **YES** — live tree `custom_nodes\ComfyUI-ReaVideoBreakdown` at commit `d7b80a9` (2026-11-22, "Set Comfy Registry PublisherId") |
| Node 1 registered | **YES** — live `object_info` shows `ReaVideoBreakdown` (req: `images`/`fps`/`clip`; opt: sensitivity, min_shot_seconds, frames_per_shot, max_length, temperature, seed, language, max_side; 6 outputs) |
| Node 2 registered | **NO** — installed copy's `nodes.py` maps only Node 1; local README has no "VideoPrompt Mod" mention → **our copy is behind master** (the live GitHub README documents both nodes) |
| Update | **blocked at check time** — GitHub egress proxy `:8888` was DOWN (connection refused). `git pull` when it's back |
| Extra deps | **none** — numpy 2.2.6 + opencv-python-headless 4.12.0 both present in the embedded python |
| Display packs for the example | `comfyui-custom-scripts` (pysssss ShowText) ✓ + `ComfyUI-Easy-Use` (easy showAnything) ✓ — both installed |
| Bundled example | `custom_nodes\ComfyUI-ReaVideoBreakdown\example_workflows\rea_breakdown.json` (UI format v0.4, 9 nodes; its ShowText widgets carry a full 6-shot demo report) |
| Example VLM | example loads `qwen3.5_9b_int8_convrot.safetensors` type `minimax` — **not our exact file**, but we have a better one (below) |

### VLM (the node's "eyes") — what we have on disk

The node needs a **vision-language** text encoder through the core `CLIPLoader` (a plain text CLIP is detected and warned, not crashed on). Candidates in our models:

| File | Size | Notes |
|---|---|---|
| `text_encoders\qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | 15.7 GB | **Qwen3-VL-32B = H3's own VLM, already proven to load via CLIPLoader type `minimax`** in our H3-IMAGE workflows (D287). **Practical first choice** on a 32 GB card. |
| `text_encoders\qwen3vl_32b_minimax_h3_int8_convrot.safetensors` | 27.1 GB | same model, int8 — max quality, tightest fit (fine for a dedicated analysis pass) |
| `clip\qwen3vl_8b_int8_convrot.safetensors` | 9.4 GB | Qwen3-VL-8B — fast/cheap smoke test |
| `clip\Qwen3-VL-32B-Instruct-MiniMax-H3-L0-49-Q4_K_M.gguf` (+mmproj) | 14.9 + 2.4 GB | GGUF/llama.cpp format — not CLIPLoader-loadable |
| `text_encoders\qwen3.5_9b_*` (pe_i2i int8 / w4a8 gptq) | 9.5 / 7.3 GB | **text-only PE models — cannot see video frames** (not the right tool here) |

VRAM: the VLM pass is a separate queue item (it doesn't co-run with H3 video generation); `max_side 512` + `frames_per_shot 8` keeps activations modest.

### Test material already in the input dir

Our own H3 clips (`jaisal_intro_A_walkin_00015`, `jaisal_intro_B_setup_00007`, `jaisal_intro_C_starting_2ref_00007`, `h3_pose_output_00012`, …) + author refs (`jaisal_prod1_ref.mp4`, `dancer_field_pose.mp4`, `boar_grave_talking_camref.mp4`).

---

## Why it's beneficial for us (the film)

1. **Measured camera work, not guessed** — our R2V prompts (D017 6-section structure) currently describe camera by feel ("camera follows Jaisal along the bridge"). This node measures **pan px/s + zoom %/s + handheld-vs-smooth** from any reference footage → objective camera directions. Calibrate the D017 camera vocabulary against real measured values.
2. **Automated remake prompts** — per-shot ready-to-use video prompts with timecodes (`[Shot NN | time | made_of]`) → feed each block into our H3 R2V chain to remake a reference shot with our characters. This is the "reference shot → our shot" pipeline the film needs.
3. **Node 2 automates D017/D020** — reference video + Jaisal/Zidhan face refs (`_1`/`_2`) + a plain-English instruction ("use _1 as Jaisal, replace character-1, make her speak") → one official H3 Ref2VA prompt with correct `<Subject N>`/`<Picture N>` labels + stable speaker IDs. What we currently author by hand becomes a graph.
4. **QA loop on our own generations** — run the breakdown on our H3 outputs: shot structure + measured camera + `made_of` sanity (did the clip come out smooth-camera AI video as intended?) → objective verification for LongTakeNoCuts v02 clips instead of eyeballing.
5. **Reference triage** — `made_of` classification tells us how a reference shot was actually made (live / AI / 3D / screen capture) → know which references are achievable in H3 before spending generation time.

## Caveats

- v1: **visual only** — no audio/BPM analysis, no OCR, no subtitle export; no `<Audio N>` tags (audio wired directly to the native H3 node).
- Shot detection is content-agnostic but **conservative on extreme slow dissolves** — tune `sensitivity` (up for fast-cut material, down for single-take).
- Description quality = VLM quality (Qwen3-VL-32B is top-tier; no concern).
- Keep `temperature ≤ 0.5` for stable JSON structure.
- Pack is **8 days behind master** (Node 2 missing) — update when the `:8888` proxy is back.

## Next steps (author queues — D192)

1. **Now — Node 1 test:** `rea_breakdown_jaisal_ref_test.json` (built this session, validated): the pack's example adapted → `LoadVideo = jaisal_prod1_ref.mp4` + `CLIPLoader = qwen3vl_32b_minimax_h3_nvfp4_awq` type `minimax` + ShowText previews for video_md / breakdown_json / prompts + keyframes preview. Queue it; read the three ShowText nodes. Then re-point `LoadVideo` at our own H3 clips (e.g. `jaisal_intro_C_starting_2ref_00007`) for the QA-loop use.
2. **When proxy is up:** `git pull` the pack (Node 2) → restart server → build the Jaisal/Zidhan reference-rewrite test (breakdown + 2 face refs + instruction → Ref2VA prompt → `MiniMaxH3ReferenceToVideo`).
3. **Film integration (after the test convinces):** calibrate the D017 camera vocabulary from measured values; adopt Node 2 as the standard "reference shot → character shot" path.
