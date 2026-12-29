# CH2 EP1 RELEASE PLAN — 2026-12-28 (author away 2h; agent working)

Status: deadlines passed. Release target = Scene 1 end-to-end (compositor proof
already exists; sprites + plate + narration are the remaining blockers).

## What is PROVEN (do not redo)
- Compositor engine: `compose.py` build/sheet/verify — 1080x1920/30fps,
  camera moves + fx, seeded 261662374822964. Preview renders clean (G6).
- **Gate 2 Step 3 DONE 12-28:** caption mechanics — ml_text cards at native
  size, centered, bottom safe area, one card per line slice, never two.
  `verify` G2 = PASS (5/5 cards, 9/9 shots contiguous + covers).
  Stand-in card mapping in `shots.yaml` (`card:` fields) — author replaces.
- Audio locks: VoiceStudio cloning, author records all characters, no RVC /
  design voices (D581); Demucs clean proven; bed mix G5 PASS.
- Krea2 runs alongside LLM @8105 (32.4 GB VRAM free measured) — sequential,
  ~17-37 s/run. No switching needed.

## Gate 1 verdict — Krea2 v1-v5 (measured 12-26..12-28)
- v1: proportions normal, pose 3 broken. v2: bean-head + flat grey + dot eyes
  landed; limbs still stubby shapes, hair swoop. v3/v4 (single-pose): line
  limbs resisted at large scale (grey tubes + nose/ears). v5 (small-figure
  scale): size landed, limbs STILL grey tubes.
- **Conclusion: Krea2 t2i gives bean-head/flat/grey reliably but cannot
  produce South-Toons line limbs + empty face. Wording is not the lever.**
  Single-pose test tool: `utilities\build_pose_test.py <0-4>` (Pixaroma
  cycles only in the UI; API runs get the whole blob as text → sheet).
- DECISION NEEDED (author, on return): accept Krea2 visuals as-is, or Qwen 2.1
  fallback (below), or H3 pivot.

## Qwen 2.1 fallback — RESOLVED 12-28: STACK WAS ON DISK (author correction, agent searched wrong tree first)\n\nCORRECTION: the full stack lived in E:\\ComfyUI_windows_portable\\ComfyUI\\models (non-live tree).\nCopied byte-exact (sha256 src==dst verified) into the live tree 12-28 and TESTED:\nALL 5 poses generated (shunyan_q21_00001..00005, ~17s each). stand / sit-sad / face\nEXCELLENT (thin black line limbs, empty dot-eye face, flat hair cap); sit + walk FAIR\n(3/4 view, ear, grey trouser legs). Gate 1 effectively solved on Qwen 2.1.\nNext: author accepts set or regenerates sit+walk; then cut sprites (rembg) -> assets\\sprites.\n\n## (Superseded) Qwen 2.1 fallback — download decision (D518, NOT started)
VNCCS `VNCCS_PoseStudio_QI2.1_REFERENCE.json` needs (all verified on HF,
Comfy-Org/Qwen-Image-2.1, sha256 in API listing):
1. `models\diffusion_models\qwen_image_2.1_bf16.safetensors` — 14,230,280,616 B
   (int8_convrot variant: 7,256,783,064 B — safer VRAM with brain up)
2. `models\text_encoders\qwen3vl_8b_int8_convrot.safetensors` — 9,350,798,360 B
3. `models\vae\qwen_image_2.1_vae_bf16.safetensors` — 675,509,688 B
4. LoRA `loras\QI2.1\VNCCS\VNCCS_QI2_PoseStudioV1.safetensors` — Civitai (URL TBD)
Total bf16 route ~24.3 GB. Ask author: bf16 or int8? Start now or after a
bandwidth check? (12-18 incident cap was 200 kb/s — 24 GB would take ~34 h
at that rate; do not assume.)
Then: adapt VNCCS workflow to Shunyan bean-head prompts + seed 261662374822964,
validate 0/0, run 1 pose, judge. Both Krea2 + Qwen fail = H3 pivot (author call).

## Gate 1 CLOSE-OUT (2026-12-29, agent)
- v5 `CH2_GATE1_shunyan_sheet.json`: validate_workflow 0 errors / 0 warnings
  (12 nodes converted) against live ComfyUI :8188. **Krea2 route CLOSED.**
- Engine = Qwen 2.1 (bf16, on disk). Sprite set accepted by author 12-28;
  14 sprites cut into `assets\sprites\` (5 Shunyan poses + bus_side +
  5 NPCs + extras). Gate 1 = DONE. P1 plate generated 12-28.

## Remaining release checklist (in order)
1. **Sprites (Gate 1)** — decision above. Then agent cuts poses (rembg, same
   scale) -> `D:\models\vsCodeMcp\benchmark_1224\scene01\assets\sprites\`
   as `shunyan__sit_side.png`, `shunyan__sit_side_sad.png`,
   `shunyan__face_closeup.png`, `shunyan__stand_front.png`, `bus_side.png`.
2. **P1 plate** — `krea2_t2i_env_cine.json` (1080x1920, 3-4 candidates)
   -> `assets\plates\P1.png` (author picks). P2-P7 same pattern.
3. **Narration (author, irreducible)** — 7 scenes, 2 takes, 10-15 cm mic,
   quiet room -> `audio\author_recordings\` (`CH2_EP1_S<scene>_<take>.m4a`).
   Then agent clean chain (Demucs -> highpass 70 -> peak -5 -> trim -> measure)
   -> `S01_L01.wav`..`S01_L05.wav`. Real durations replace placeholder_s.
4. **Card mapping (author)** — replace STAND-IN `card:` fields in shots.yaml
   with the real card for each line.
5. **Gate 2 Step 4** — audio back-to-back + SFX + loudness -15.5 LUFS,
   9x16 + 16x9 outputs, verify G0-G6 (agent, once sprites + audio exist).
6. **Gate 3 (after Gate 1)** — H3 idle motion cycle from approved
   `shunyan__stand_front.png` via `h3_r2v_pose_test.json` (camera locked,
   no music, same seed) -> `motion\shunyan_idle\`. Scene 1 does not wait.
7. **Housekeeping:** BatchDaily GO or keep Disabled (0x800710E0 unrooted);
   R1 H3 upsampler GO?; Brave CDP :9222 relaunch (Work - Brave);
   D582/D583 DECISIONS unwritten; RAG 12-28 manual run in flight (pwsh-4).

## Open decisions for the author (return)
a) Sprites: Krea2 accept / Qwen download (bf16 or int8) / H3 pivot?
b) Card->line mapping (shots.yaml `card:`).
c) P1 plate: run krea2_t2i_env_cine now, pick candidate.
d) Recording session: when? (afternoon plan from 12-26 stands)
e) Bandwidth check before the 24 GB download?
