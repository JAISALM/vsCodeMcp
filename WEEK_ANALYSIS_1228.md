# WEEK ANALYSIS — Dec 22–28, 2026 (CH2 / Pradhana)
**Written 2026-12-28 15:3x IST. Purpose: complete, honest handoff so another person/agent
can assess without re-asking. No spin. Every claim below was measured or is marked unproven.**

## 1. Bottom line (read this first)
- **No publishable video exists.** No finished episode, no approved frame.
- The author wrote **4 episodes** of script (planning 5th/6th) and paused/abandoned
  CH1 upload, CH3 short-film work, and CH4 entirely for this. That time is spent.
- The core problem was **never solved**: putting a flat cartoon character into a
  photoreal/3D world so he looks like he belongs there, at a quality worth publishing,
  **without supervising every frame**. Every route tried this week failed that test.
- The author's verdict on the last route (Ideogram sticker insert): "drifting completely
  away from SouthToons aesthetics... each and every frame needs my supervision, correction
  and rework." **He is fed up and wants to stop or get outside help.**

## 2. What the goal was
CH2 "Pradhana" — Malayalam animated Shorts, 9:16, 2D flat billboard characters over soft
3D-rendered worlds (SouthToons reference), grey hero Shunyan (11-year-old Malayali boy)
against a saturated world, pre-rendered Malayalam caption cards, author-recorded narration
cloned in VoiceStudio, no music (hard rule D041). Episode 1 script: `story_ep1_full_draft.md`
(7 scenes, 8–10 min). Deadline pressure was self-imposed; Jan 10 was a soft target.

## 3. What actually works (measured, usable)
| Item | Evidence |
|---|---|
| Qwen Image 2.1 character generation | 5 poses + 9 extra assets generated ~17–23 s each, seed pinned 261662374822964. Sprite set accepted by author. Files: `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\` (13 PNGs). |
| Qwen 2.1 plates | P1, P1v2, P1side, P1ksrtc generated, all visually good as standalone images. |
| Audio chain | VoiceStudio 0.6.3 (MCP :3900) cloning works; Demucs clean ~1.2 dB (echo is recording-side); bed mix G5 PASS (loudness within 2 LU of −16). `mix_bed.py`, `audio\mix_S01*.wav`. |
| Captions | 130 pre-rendered ml_text cards at `D:\models\vsCodeMcp\benchmark_1224\assets\ml_text`; caption mechanics in `compose.py` (opaque-bbox sizing) verified. |
| Compositor mechanics | `compose.py` renders 1080×1920/30fps video from plate+sprite+camera+fx, ffmpeg pipe, G6 clean. **Mechanics only — integration look rejected.** |
| Ideogram 4.6 Edit insert | Model inserts a character into a photo in ~60 s and preserves flat style. **Mechanics only — needs per-frame supervision (see §4).** |
| VoiceStudio tag system | Source-verified: `[pause Nms]`, `[slow]/[fast]/[emphasis]` = speed only. Only proven emotion lever = emotional performance in the reference clip (author records all scenes). |

## 4. What failed (measured, do not repeat)
1. **Krea2 character generation (v1–v5, Dec 26–28):** bean head / flat grey / dot eyes
   reliable; **line limbs + empty face could not be controlled at any prompt/scale.**
   v3/v4/v5 stand tests all grey tube limbs + nose/ears. Wording iteration stopped.
   Stack: `utilities\rebuild_gate1_sheet.py` (v5, audit 22/22 PASS). Verdict: REJECTED.
2. **Compositor integration (demo frame + golden frames V1, V1b, P1v2):** sprite floats
   in window, no seat contact/shadow, too small, caption dominates. Root cause found:
   `cmd_build` used `spr.width * scale * 0.45` (scale 1.0 → 21.7% of height) and an
   eyeballed anchor (0.62). Side-view variant (P1side) fixed geometry but author rejected
   the flip approach as a hack. **Integration never approved.**
3. **Ideogram 4.6 Edit insert route (7 attempts, Dec 28):** each attempt fixed one flaw
   and introduced another (legs stretched → head balloon → thin body → floating).
   Sticker outline (v6/v7) made the character project, but the character drifted from
   SouthToons identity (ears, detailed hair, normal cartoon kid) and **every frame
   required prompt correction + author supervision**. Author verdict: not automatable.
4. **Pixaroma API quirk (proven):** UI→API converter passes the whole state blob as one
   text input, so the encoder sees all 5 prompts → 3-pose sheet. Workaround used:
   `utilities\build_pose_test.py` (single-pose, no Pixaroma).
5. **Claude's integration answer (Dec 28, `F:\claude_helper`):** assessed and partially
   wrong (caption cause is height not width; harmonize tint 0.35 browns the grey hero;
   shadow/grain/vignette already partly exist in `compose.py`). Do not follow blindly.

## 5. State of the other channels (author's report, Dec 28)
- **CH1:** upload paused for this work. No progress this week.
- **CH3 (short film):** work completely paused.
- **CH4:** abandoned.
- **CH2:** scripts written (4 episodes + planning 5th/6th), no video.

## 6. Key assets on disk (full paths)
- Scripts: `D:\models\vsCodeMcp\benchmark_1224\claude_handoff_southtoons\02_what_we_have\story_ep1_full_draft.md`
- Sprites (13, Qwen 2.1, accepted): `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\`
- Plates: `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\plates\P1.png` ·
  `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output\P1v2_00001_.png`, `P1side_00001_.png`, `P1ksrtc_00001_.png`
- Compositor: `D:\models\vsCodeMcp\benchmark_1224\scene01\compose.py` + `shots.yaml`
- Gate detail: `D:\models\vsCodeMcp\benchmark_1224\scene01\GATES_1_2_3_DETAIL.md`
- Handoff (full): `D:\models\vsCodeMcp\benchmark_1224\scene01\SESSION_HANDOFF_1226_FULL.md`
- Builders: `D:\models\vsCodeMcp\utilities\build_q21_one.py`, `build_q21_plate.py`,
  `build_ideogram_edit_sh01.py`, `build_pose_test.py`
- Qwen 2.1 stack (live tree): `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\`
  (diffusion_models `qwen_image_2.1_bf16.safetensors` 14.2 GB · text_encoders
  `qwen3vl_8b_int8_convrot.safetensors` 10.1 GB · vae `qwen_image_2.1_vae_bf16.safetensors`
  · loras `QI2.1\VNCCS\VNCCS_QI2_PoseStudioV1.safetensors`)
- Ideogram 4.6 (live tree, copied Dec 28, sha256 verified): `models\diffusion_models\ideogram_4.6_bf16.safetensors`
  17.3 GB · `models\loras\qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors` 1.6 GB
- Latest insert outputs: `E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\output\ideogram_4_6_edit_sh01_00006_.png`
  (sticker, floating) and `..._00007_.png` (sticker, seated — best frame, still unapproved)
- Audio: `D:\models\vsCodeMcp\benchmark_1224\scene01\audio\` (mixes, ambience 14/14 CC0 packs)
- RAG: daily news digest `D:\models\vsCodeMcp\rag\news\digest_2026-12-28.md` (14070 items)

## 7. Hard rules that constrained this work (from DECISIONS.md)
- D041: no music anywhere. D581: author records all characters, VoiceStudio cloning only,
  no RVC/design voices. D192: agent must not run ComfyUI (waived by author Dec 26–28 for
  sequential runs only while the LLM brain is up). D367: no creative decisions without
  author choice. D493: ComfyUI runs only 06:00–18:00 IST. Seed everywhere: 261662374822964.
- Brain (LLM): Muse-Glimmer-1.5-30B-NVFP4 on http://localhost:8105 (no `-np` flag).
  ComfyUI on http://127.0.0.1:8188, RTX 5090 34.2 GB.

## 8. Open decisions (nobody has decided these)
1. Stop CH2, or one final compositor test (programmatic sticker outline + camera move)?
2. H3 short-film fallback (real images + H3 R2V) — loses grey-vs-saturated device, needs
   script rewrite. Jaisal-Cut lane fallback, not CH2 replacement.
3. Card→line mapping in `shots.yaml` (currently STAND-IN mappings).
4. Recording session (author: all 7 scenes, 2 takes each) — not yet done.
5. RAG deep-dive pick 1–8 (digest_2026-12-28.md lines 280–287).

## 9. Honest assessment for the person helping
The scripts and audio chain are real assets. The visual pipeline was never proven
end-to-end at publishable quality, and the two routes tried (pixel compositor,
per-frame AI edit) both failed the automation test — each frame needed human
correction. The author is emotionally exhausted and at a decision point about
whether CH2 is viable at all. Any help should start from §4 (what failed, with
evidence) rather than re-proposing those routes, and from §8.1 (stop or one test).


## ADDENDUM 2026-12-28 15:4x - all-cartoon approved; Thames finding; proportions diagnosis
- Author approved ALL-CARTOON (flat characters + flat backgrounds). All-cartoon was NEVER
  tried before Dec 28 (plates were soft-3D photoreal by design-spec default). First
  all-flat frame (golden_sh01_flat.png) reads as one unified style; remaining flaws are
  sprite quality only (bean head, thin legs, feet at bench level).
- Proportions = biggest blocker (author). Thames investigation: characters are code-drawn
  via D:\models\shorts\remotion\src\bridge\toon.ts (909-line Canvas2D Pen API, builds
  adult/stout/kid, design space 600x1000) as billboards (src\thames\char.tsx). Proportions
  are numbers - identical every frame, no diffusion model. The CH2 toon.ts kid rework was
  never done; Tests A/B failed on execution (missing Bridge.tsx, Kenney GLBs, Lambert
  interiors, 0-byte QA), not approach. HyperFrames skills (reverse-any-video,
  style-sampling) are a different, newer system - not Thames.
- Open decision: (1) code-drawn Shunyan (toon.ts rework), (2) flat Qwen 2.1 sprites +
  compose.py batch, (3) stop CH2. Author picks.
- All memory files updated for fresh session: DECISIONS D582-D586, EXPERIMENTS,
  WORKFLOW_HISTORY, PROJECT_STATE, WORKFLOW_QUEUE, LORA_LOOKUP, CURRENT_TASK, plus
  SESSION_HANDOFF_1228.md (root).