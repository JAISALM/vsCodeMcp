# H3 Long-Video Production Paths — Geiru Context Suite Investigation (2026-12-05)

Author-sent three r/StableDiffusion posts (12-05, "this might be the production path we were
waiting for"): `1ycp24u` (low-VRAM plebs), `1yas75o` (clown fine-tune), `1xxhyy9`
(brightness/keystone). All fetched via the real-Brave CDP tier (`real_browser_fetch.py`),
full bodies + top comments saved `session_tmp\post{1,2,3}_*.html` + `posts_full.txt`.
All linked repos **downloaded locally** to `D:\models\vsCodeMcp\research\geiru\`:

| Repo | Contents |
|---|---|
| `geiru_context_suite/` (roycho87) | The suite: 12 clown example workflows + all node source (51 files) |
| `roycho87_workflows/` | `minimax_wf\foxydits_sucks_slightly_less_at_making_workflows_v7.5.json` (post-1's 228-node low-VRAM workflow) + `seamless_video_combiner\clussy_origin_story.json` |
| `NerdNotes/` (roycho87) | 288 files of measured test data 2026-10-31 → 11-15 (the 50-clip chain tests, attention sweeps) |
| `ComfyUI-MMH3Tools/` (ckinpdx) | Carry Attention + the Looping Sampler family (155 files) |

## The three posts

**1. `1ycp24u` — "Message to us Low VRAM plebs!" (u/Big-Process-696, 21h at fetch):**
H3-class video generated fully locally on an **RTX 4060 8 GB + 32 GB RAM** (928×512,
~1 min compute per 1 s of video) using **roychodraws' Geiru Context Suite + Kijai low-VRAM
nodes**. Workflow link = `github.com/roycho87/workflows/tree/main/workflows/minimax_wf`.

**2. `1yas75o` — "You guys forced my hand… You want the clown? Fine." (u/roychodraws, 3d):**
The **clown fine-tune** release + suite + his **up-scaler beta** (used on 13 joined clips;
"the continuous chain was edited by inserting videos"). Same-post edits: Keystone Attention
memory fixes for low-VRAM OOM + a chunk setting; default strength changed to 10; "Sparse,
Kitchen, Sage, Pytorch, LowVRam, Streamed Blocks, and even Flash should all work with
Keystone Attention." Mystery edit (UNEXPLAINED — top comments don't cover it): "After much
reflection i feel I've made a mistake. I apologize. Too late now, tho." — the clown
fine-tune's exact nature (style LoRA? content?) is not stated in the body. **Our
`Comfyui-MMH3-UltimateUpscale` pack = his up-scaler, ALREADY INSTALLED** (temporal chunking
+ spatial tiling, audio preserved, peak VRAM bounded to one tile).

**3. `1xxhyy9` — "Brightness Issue Solved: Geiru Keystone Attention + Hybrid Improvements"
(u/roychodraws, 19d) — the core post:**
- **Geiru Keystone Attention** = keeps long H3 chains from slowly darkening: clip 1's clean
  first frame (the **keystone**) pulls harder on each new clip than the carried frames;
  prompt/references/sound keep their normal share; runs only on the 13 brightness blocks
  (31-33, 36-44, 47).
- **Measured (NerdNotes tests 19-20, 30-clip beach benchmark, seed 1234):** by clip 10 —
  no protection **−28%**, keystone only **−22%**, Keystone Attention **−8%**; over 30 clips
  flat at ~**−9%** (avg −8.8%) vs −16.7% for keystone+capstone. Best single result:
  **Geiru Keystone Balance on 13 blocks at balance 20 = −6.9%** at clip 10, "watched as
  video, it doesn't darken."
- **Geiru Hybrid Windows:** one long render in overlapping windows, keystone in every
  window; RAM-held full-length copies + per-window crops = **half the GPU memory while
  sampling, same speed, output identical bit for bit** (measured: ~930 MB → ~510-667 MB
  per window).
- **Window Director:** build the render one window at a time; **replace individual windows**
  without touching the ones after (re-roll one shot); per-window degradation-protection
  settings (🎈 marks what must stay the same); node previews = stills per window + hover
  tooltip gif.
- **Motion cost (test 20):** Keystone Attention costs ~10% hair-motion; "watched side by
  side, not enough to matter."
- **Caveats (author's own edits):** sparse attention does NOT work well with Keystone
  Attention (use the noisy_clown + capstone/late-lock variant instead); 5-10% slower with
  keystone on; static shots = texture fix more than colour fix; all tests used the
  **`minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_resized_avg_rank_64_bf16`** turbo LoRA
  (we have the plain v1.0/v1.1 8step — start there, swap if held frames misbehave); the
  suite is "pretty much done" (bug-fix-only phase).
- Credits: ckinpdx (Carry Attention), kijai (core H3 + context windows PR #17425 + memory
  fix PR #17993), JalenBrunson (HybridWindows), seitanism (masked hold method), NikoDemon80
  (Motion Context chain/latent IO), ethanfel (context noise), drozbay (masked extension),
  TrentHunter82 (degrade-node insight).

## Suite node map (all under "Geiru Context Suite" category)

`Geiru Context` (holds prev shot's last frames + audio at the start of this shot;
`degradation_protection` switch; recommended `head_frames` 39 / `drop_last` 17) →
`Geiru Context Noise` (0.8, linear fade — H3 reads the context instead of copying it) →
`Geiru Keystone` (clip 1's frame 0 into every shot's latent 0; `source_clip` re-aim when
the scene changes; optional capstone = clip 1's end frame tacked onto the back) →
`Geiru Late Lock` (picks the step Keystone's latents enter) → sampler; model line →
`Geiru Keystone Attention` (before the guider; `balance` 10 default, `take_from` = context
slice) → guider. Plumbing: `Geiru Shot Counter` / `Geiru Chain` / `Geiru Save Latent` /
`Geiru Load Latent` / `Geiru Context Trim` (cuts the overlap off each decoded clip,
sound included). `Geiru Hybrid Windows` + `Geiru Window Director` = the long-render mode.
`Geiru Anchoring` = holds a source's frames at the END of this shot (in-between shots).
**Clip lengths must be multiples of 3: 141 / 192 / 243 / 294 / 345 frames** (other
lengths put the held audio off H3's audio grid).

## Node-level audit (2026-12-05, live object_info = 5,807 nodes) — what we ALREADY have

**Suite CONTEXT PLUMBING = already live as CORE H3 nodes (zero install):**

| Geiru suite node | Already-live equivalent (verified in object_info) |
|---|---|
| Geiru Context (hold prev shot's tail) | `MiniMaxH3MotionContext` (core) + `H3Context` + `MiniMaxH3ContextWindows` + `MiniMaxH3LongVideoContext{Load,Save}T8` + `MiniMaxH3ContinuationContextsEXPT8` |
| Geiru Chain / Save Latent / Load Latent | `MiniMaxH3MotionContext{Chain,SaveLatent,LoadLatent}` (core — the suite's versions are literal copies of these) |
| Geiru Context Trim | `MiniMaxH3MotionContextTrim` + `H3ContextTrim` |
| Geiru Hybrid Windows | `MiniMaxH3Hybrid{PairInspector,ArtifactBuilder,ModelLoader,ArtifactMaintenance}T8Advanced` + the `H3Relay*` window chain (Plan/Inputs/AppendWindow/FinishWindows/ReviewWindows/Assemble/Attention/CacheManager/EditWindow/EnhanceShot) |
| Geiru Anchoring (end→next start) | `H3BlockTailAnchor` ("Clown Anchoring", installed pack `h3_clown_anchoring`) + `H3RepackAVLatent` |
| Seam joining | `H3ContinuousSeamlessJoinV11` + `H3ContinuousSeamlessJoinV14` (installed) + `SeamlessLoopBlender` + `MiniMaxH3MotionContextSeamProbe` |
| Multishot | `H3MultishotSampler` + `H3MultishotMemorySampler` (Gambino's pack — what our seamless 15s/30s rigs use) |
| Face-refine windows | `MiniMaxH3FaceRefineWindow{Plan,Extract,StudioStart,StudioCommit,StudioCompose}T8Advanced` (core) |

**Truly Geiru-specific + NOT live (what installing the pack adds — only 5 unique nodes):**
`Geiru Keystone` (clip 1's frame 0 pinned into every shot's latent 0) · `Geiru Keystone Attention`
(the attention re-split on the 13 lighting blocks — the brightness engine) · `Geiru Context Noise`
(ethanfel's) · `Geiru Window Director` (per-window build/replace + protection settings) ·
`Geiru Late Lock`. The rest of the suite's nodes are renamed duplicates of core nodes (its own
README: "copied in as Geiru X"), so the install cost = the 5 unique nodes + restart.

**Our production-experiment / minimax workflow folders (author's "some items are there"):**
`workflows\movies\motion\` = 25 H3 production rigs — `minimaxH315SecondSeamlessMulti_v11` +
`minimaxH330SecondSeamlessImage_v13` (the suite's JOIN mechanism already implemented via
Gambino's Multishot + H3ContinuousSeamlessJoin) · `minimaxH3Camera_v20` ·
`minimaxH3BackgroundSwap_v21a_LOCAL` · `MiniMax-H3-Character-Swap-Mask_LOCAL` ·
`minimax_h3_sam_r2v_{2char_cinematic,cinematic}` (SAM3 tracking) · `video_minimax_h3_r2v(+turbo)` ·
`workflows\h3image_vyrekai\minimax_h3_image_16gb_vram.json` (low-VRAM H3 image rig) ·
`special\` (MiniMax H3 Fizgig, NativeAudio_MusicVideo, 2Pass_MusicVideo, boar_grave_talking).
The suite's remaining gap-fill = the degradation-PROTECTION layer (Keystone family +
Window Director) on top of the continuity machinery we already run.

## What we ALREADY have (verified live, ComfyUI v0.46.4, 2026-11-28 core)

- **Core H3 long-video node family (no pack needed):** `MiniMaxH3MotionContext` ("carries
  the end of the previous clip, picture and sound, into the start of this one, so the new
  clip picks up the real motion"), `MiniMaxH3MotionContext{Chain,Trim,SaveLatent,
  LoadLatent,SeamProbe,Badge}`, `MiniMaxH3ContextWindows` (kijai's PR #17425),
  `MiniMaxH3LongVideo{ContextLoad,ContextSave,AcceptedContextLoad}T8`,
  `MiniMaxH3ContinuationContextsEXPT8`, `MiniMaxH3Hybrid{PairInspector,ArtifactBuilder,
  ModelLoader,ArtifactMaintenance,CompatibilityAudit}T8Advanced`, `H3Context{,Trim,
  SaveLatent,LoadLatent}`, `MiniMaxH3NativeMaskedVideoContextT8Advanced`,
  `MiniMaxH3PromptRelayWindowTextEXPT8`, `H3Relay*` (windowed-edit chain),
  `MiniMaxH3FaceRefineWindow*` (core face-refine windows — our hand-built refiner's
  core-level siblings).
- **Installed packs:** `ComfyUI-KJNodes` (Kijai low-VRAM) ✓ · `MaskVidExperiments`
  (drozbay's masked extension — "everything here relies on" it) ✓ ·
  `Comfyui-MMH3-UltimateUpscale` (the clown up-scaler) ✓ · `h3_clown_anchoring`
  (**`H3BlockTailAnchor`** "Clown Anchoring" + `H3RepackAVLatent` — the in-between-shot
  anchor: generate shots 1 & 3, then shot 2 anchored to both; `tail_frames` 39 /
  `drop_frames` 17 default) ✓.
- **Our own seamless-continuity rigs (already in `workflows\movies\motion\`):**
  `minimaxH315SecondSeamlessMulti_v11.json` (3×5 s seamless multi-shot, based on
  **Joey Gambino's H3 Multishot Sampler**, runs on 12 GB, ~21 min for 3 shots @720p) +
  `minimaxH330SecondSeamlessImage_v13.json` (3×10 s, 9 image anchors).
- Turbo LoRAs: `minimax_h3_ref2v_turbo_8step_v1.0/v1.1_768p_comfyui_bf16` on disk.

**Missing (author's call — third-party code, one ComfyUI restart):** the
`geiru_context_suite` pack itself · `ComfyUI-MMH3Tools` (ckinpdx — Carry Attention +
Looping Sampler) · optionally the `resized_avg_rank_64` turbo LoRA (HF: RunningHubAI org
carries the **fl2v** 8step v1.0 + 4step v1.2 variants — `rh-minimax-h3-fl2v-turbo-8step-
v1.0-768p-comfyui-resized-avg-rank-64-bf16.safetensors-lora`; the exact **ref2v** resized
name the suite references was not found on HF — start with our plain v1.0/v1.1) ·
optionally `Geiru-Protection-LoRa-Experimental` (roycho87 repo, experimental).

## MMH3Tools (ckinpdx) — the alternative production path

`MiniMax H3 Looping Sampler` = one node renders N chained chunks in one execution (graph
size constant for 4 or 40 chunks); latent in = the WHOLE clip; chunks written back in
place (no join, no trim, no loss); **a prompt per chunk** (from `cond_set`, one
text-encoder load via `MMH3ReferenceMultiPrompt`); supplied audio pinned to every chunk;
`carry_color_match` stops colour cooking; v2v + ControlNet per chunk. Around it:
`MMH3 Chunk Schedule`, `MMH3 Timeline Preview` (plays the piece so far at real time WITH
SOUND, extends per chunk), `MMH3ScenePlanPrompt` (fixes shared sections + escalation
across N windows before the loop). **CAVEAT (author's own README): "nothing here has been
generated against real weights" — arithmetic unit-tested, quality unmeasured.** The Geiru
suite is the battle-tested path (50-clip community tests, 100 stars).

## Mapping to our three quality faults (the 15 s race)

1. **Behind runners stop after a few seconds:** a single 15 s clip carries ONE field
   description; H3 treats the crowd as set dressing and its prior decays. The production
   fix = **per-window/per-chunk prompts** (Geiru Window Director or MMH3 `cond_set`): each
   window's prompt re-states the field sprinting → the crowd keeps its motion instruction
   alive. (Context noise also stops the model from freezing the carried context.)
2. **NKD event curve "not helping much":** on a SINGLE 15 s clip the M-guide arc is a
   subtle timing nudge — H3 action comes from the PROMPT primarily. The NKD curve earns
   its keep in LONG chains (timing of blocks/launches across windows, one guide per
   window). The runners-freezing while the guide still said "sprint" confirms the prompt
   is the crowd's lever, the curve is the timing lever.
3. **Cuts / zoom-out feel like continuation misses:** our `[Shot 1/2/3]` in one prompt =
   three independent segments hard-joined = pose mismatches at the cuts. The production
   fix = **real-latent carry across shots**: core `MiniMaxH3MotionContext` (no install) or
   the Geiru Context chain (head_frames 39 / drop_last 17 = the new shot's frames 0-21
   are EXACT copies of the previous shot's 153-174; the Seamless Video Combiner workflow
   trims the overlaps, sound included). Plus **Clown Anchoring** (installed) for
   in-between shots, and the **Window Director's replace-selected-window** = re-render one
   shot without re-rendering the rest.

## Integration ladder (for the author to choose)

- **Phase A — zero installs:** core `MiniMaxH3MotionContext` + `MiniMaxH3ContextWindows`
  chain (nikodemon's method, in core) — try the 15 s race as a 3-shot chain (5 s × 3)
  with real-latent carry. Our `minimaxH315SecondSeamlessMulti_v11` is the ready-made
  variant of this.
- **Phase B — install `geiru_context_suite` (+ optionally MMH3Tools):** the full proven
  stack — Context + Keystone + Keystone Attention + Context Noise + Hybrid Windows +
  Window Director, half-VRAM, per-window settings, seamless combiner. NOTE: our kitchen
  route's **VSA sparse attention does not mix with Keystone Attention** — a Geiru chain
  runs on kitchen/sage/pytorch attention instead.
- **Phase C — MMH3Tools Looping Sampler:** the chunk-per-prompt single-node path (newest,
  untested against real weights — treat as experiment, not production, until proven).

Status: investigation complete, repos + data local, compatibility verified. **Author's
decision pending: which phase, and whether to install the packs.**
