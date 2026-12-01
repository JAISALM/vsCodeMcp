# CURRENT TASK

## Thames Barrier short — "The Gate for the River" (D314) — 2026-11-30 evening
**Author approved the story at 20:12 and ordered the full build ("i want nothing but a
proper video, just as the reference we have, i dont want any disappointment").**
Pipeline = their SKILL.md (adopted, D314 in DECISIONS.md) run as our D312 loop
(domain agents per file, meter + frame evidence, author gate).

### State (as of 23:10)
**FINAL VIDEO DELIVERED + METERED — awaiting author gate.**
- **`out\thames_final_2k.mp4`** (1440×2560, 71.616 s @ 30, h264+aac, 50.6 MB) = the author's 2K spec.
  Rendered at 1× (1080×1920, `thames_final_1080.mp4` 29.8 MB, exit 0) then ffmpeg lanczos
  upscale (crf 17) — because literal `--scale=1.3333` → 1920×1.3333=2559.936 = **non-integer,
  Remotion's stitcher rejects it** ("height must be an integer"). The author's "--scale 1.3333"
  = ×4/3 intent; 1×+lanczos achieves exactly 1440×2560. **GOTCHA for future: Remotion `--scale`
  must produce integer dimensions — use 1×+ffmpeg or a scale that divides evenly.**
- **Meter (D311) vs `refC_source.mp4`: verdict FAIL overall=1 conf=0.90** (`out\thames\meter_final.json`,
  sheet `out\thames\meter_final_sheet.png`) — **EXPECTED content mismatch**: refC is the OLD
  doodle-proof reference (dam/farm/generator story, orange-vest worker, white captions, bright
  green). Our Thames = the AUTHOR-COMMISSIONED different story (storm→night arc, blue-uniform
  engineer, NO captions per their spec). Judge's 5 fixes = all content/identity items (story
  scenes, outfit, captions), NOT style items — the style family (doodle wobble lines, flat
  colors, simple round-head character) matches. **Reported to author with the sheet; author
  decides: approve as-is vs look-tweaks (brighter palette / outfit / captions — captions are
  against their own spec).**
**POST-CHAIN BLANK BUG FIXED (D315, ~22:45) — the pipeline blocker is gone.** Root cause:
`@react-three/postprocessing` wrapper builds its composer in a passive useEffect that runs
AFTER `@remotion/three`'s two `advance()` calls (onCreated + mount effect), and advance()
never runs again → the priority-1 render never fires while suppressing R3F's default render
→ silent byte-identical blank (both Thames and Bridge comps). Fix = raw `postprocessing`
EffectComposer driven from a priority-1 `useFrame` in `post.tsx` (lazy build + size check +
autoClear guard; lens pre/main get SEPARATE EffectPasses — "Convolution effects cannot be
merged"). Verified full-comp stills: f60 (storm estuary + ink outlines) ✓ · f1150 (DOF snap —
city blurred, engineer sharp) ✓ · f1850 (night city, lit windows, moon glow) ✓.
**ALL 11 FULL-COMP STILLS RENDERED + REVIEWED ✓** `out\thames_stills\F1_{60,200,450,600,780,1000,1150,1400,1650,1850,2050}.png`. tsc clean.

### REMAINING
**NEXT VIDEO = FOOTBALL (D317) — RENDERED 2026-12-01 04:4x per author's direct order ("lets render it
anyway, to look how the video comes") → `out/football_final_1080.mp4` + D315b 2K
`out/football_final_2k.mp4` (78.3 s). Author watched and verdict: "the video is not upto the mark for
explaining complex stuff, but its good simple items" — he attributes the ceiling to the local model's
three.js code-writing ("claude is doing things better because it has more params"). NEW DIRECTION (author,
05:0x): "we will plan our content accordingly … build things with REACHABLE content." **RESEARCH DONE
(05:1x, author ask "check reddit or x, has anyone created these kind of videos locally?"):** (a) the two
reference videos he attached ("allapinne" flood explainer + desert Bedouin cartoon, both ~72 s, 720×1280)
are **2D flat-design motion graphics / hand-drawn 2D — NOT three.js**; "allapinne" = real Malayalam
YouTube channel (human-made, AE-style). (b) Reddit: ZERO posts of local-AI+three.js explainer videos
(closest = LLM as video editor of existing clips, Remotion for data videos). (c) X (searched with his
session cookies via rag/x_search_fetch.py): the live pattern = CLOUD frontier models writing three.js
scenes (Claude Opus/Sonnet, GPT, Gemini — e.g. "The Golden Line" 100%-JS train journey, "miniature
Chittagong with Claude Opus + three.js", AT-AT comparison) + the exact local-model pain documented
("Mini-3D-Coder LoRA … reasoning and code share one 64K window … base model hit the limit 12 times in
70 runs") + tooling ecosystem (HyperFrames HTML→MP4 91.5K★, Remotion Skills). **CONCLUSION shared with
author:** he's not doing something wrong — (1) the reference genre is 2D, and 2D canvas/SVG is the
REACHABLE medium for a local model (3D = camera/depth/composition math where local quality shows),
(2) context-window exhaustion on long 3D scene files is the known ceiling (Mini-3D-Coder LoRA = the
community's fix, worth investigating). **REDDIT POST DRAFTED for him** (his idea: "if no one has posted
these, we prepare a reddit post and ask for help") — r/LocalLLaMA ask "local LLM + programmatic
animation: 2D vs 3D reachable ceiling, context handling, HyperFrames/Remotion" — draft in session
05:1x; HE posts it (no account for us).
Thames v1 stays as the author-gated artifact (7-item quality bar); the football video is the
D316-protocol proof: captions ON (real SentenceBoundary timings), clean cuts (no KICKs, no
boundary white-dips — the round-2 flicker verdict), one strike-flash at f592.
**Done tonight:** story + facts verified (David Luiz 2014 QF 69' 30-35yd over Ospina — NOT the
first draft's "Colombian striker vs Portugal" = wrong, retired pre-voice) · voice 76.13 s +
beats (out/football/beats.json) · `src/football/` built (story.ts world.tsx char.tsx captions.ts
post.tsx Football.tsx, tsc clean, comp registered in Root.tsx) · voice → public/football_audio.wav
· **12 stills at every beat rendering in background (job pwsh-479, out/football/stills/)**.
**Morning (author awake) — RESOLVED 2026-12-01 04:3x:** author looked at the stills ("doesnt
look clean and good … a limitation with local model … but lets render it anyway, to look how
the video comes") — his 5-min gate = RENDER ANYWAY. Rendered `out/football_final_1080.mp4`
(2350 f, 31 MB) + D315b 2K `out/football_final_2k.mp4` (1440×2560, 78.3 s, 50 MB, -c:a
copy). Caption spec re-confirmed by him same message: "should be in sync, do not add
something else as subtitles, it must be what the narration is" — already exactly that (20
verbatim script lines, real SentenceBoundary frames, nothing hand-typed). **AWAITING his
watch-verdict on the video; if shots fail he names the shots/timestamps → fix individually
(no guessing), then re-render ONLY those shots.**
**05:2x UPDATE (author narrowed scope — "focus on these and close it ASAP … do the analysis
thoroughly"):** (1) LINKS DELIVERED — Mini-3D-Coder: X post
`x.com/Khaled865412521/status/2127263041985073650` → HF `huggingface.co/ccore/Inkling-2-Mini-3D-Coder`
(+ public datasets ccore/ThreeJS-3D-Scenes 7.1k examples, ThreeJS-3D-Scenes-v2; base = Thinking
Machines Inkling 2 Mini ~26B, NOT our Qwen; GGUF+Safetensors, apache-2.0) · "20 GitHub projects":
X post `x.com/wanerfu/status/2127260644106019100` → item 01 HyperFrames
`github.com/heygen-com/hyperframes` (HeyGen, Apache 2.0, HTML→MP4, agent-built) + item 02 Remotion
Skills `github.com/remotion-dev/skills` (official 57 skills, `npx skills add remotion-dev/remotion`;
community: Liamrjohnston/remotion-motion-graphics-skill). (2) **HYPERFRAMES PROVEN LOCAL** (test in
`session_tmp/hyperframes_test/hf-demo`): npm i @0.10.4 ✓ · init ✓ · render = 10 s/300 f 1080p MP4 in
13.7 s "artifact validated" (headless Chrome + ffmpeg, 6 workers; Node 25.6.1 + ffmpeg = our stack ✓).
Telemetry beacon skipped (account-linked, no consent). (3) **2D FOOTBALL PROOF DONE** —
`src/football2d/Football2D.tsx` (flat 2D SVG, reuses 3D beats/captions/voice; comp registered, tsc
clean) + 10 stills `out/football2d/stills/st_*.png` — ALL 9 reviewed clean; 2D clearly cleaner than
3D for the explainer shots. Verdict recorded = D318: 2D is the reachable lane, quality good. (4)
Desert ref (refB) = 2.5D hybrid (flat 2D characters + shaded 3D-ish environment), reproducible as
parallax bands + flat characters. **06:1x UPDATE (author, 3 orders + RAG question):** (1) **Mini-3D-Coder MODEL DOWNLOADING** (background job pwsh-510) → `D:\models\inkling\` — `Inkling-2-Mini-3D-Coder-Q4_K_M.gguf` (≈16 GB, the right size for the 5090 32 GB; Q8_0≈28 GB too tight, F16≈52 GB no) + `mmproj-Inkling-2-Mini-BF16.gguf` (612 MB, the VISION projector — the model is multimodal, can take images) + `adapter_model.safetensors` (the LoRA itself) + tokenizer/config set. HF repo is public, no gate. Once done = a local "3D scene writer" model to test against our 3D ceiling. (2) **STYLE-VERSATILITY CONFIRMED** (author: "these items can be used with various style right? … switch the pattern … interesting to see how people react") — YES: HyperFrames = style-agnostic (HTML/CSS/GSAP + ~450-block registry + `style-sampling` skill with 5 proven styles: Collage/Finance/Animated-Science/3D-Brand/3D-True-Crime explainer) → a voice-over channel can ship a DIFFERENT visual pattern per episode, same narration, and A/B audience reaction; Remotion Skills = framework best-practices (57 skills, `npx skills add remotion-dev/remotion`), style-agnostic. (3) **CINEMATIC COMPOSITION PASS DONE** (author: "redo the images again with proper alignment and color effects … rules of third … keep the characters to the attractive side of the frame … attractive and catchy … hold the viewers") — `Football2D.tsx` reworked: rule-of-thirds (subject on LEFT-third line x=380 facing right = look room, goal on RIGHT third x700-960, feet on lower-third line y=1280, S8/S9 subjects exactly ON the 360/540/720 lines); COLOR = gradient sky (night deep-blue→horizon, day warm) + stars (night) / sun+glow (day) + mow-striped pitch + leading lines converging to the goal (2.5D depth cue) + floodlight beams + rim light on the subject's right edge (pops off background) + two-tone shading + cinematic vignette; FIXES round-2 = natural standing rest pose (was mid-stride), hair cap now renders, character scaled 0.85 (was TALLER than the goal — proportions now correct), keeper 0.62 / strikers 0.5. **ALL 10 stills re-rendered + key frames verified clean** (`out/football2d/stills/cst_{100,300,600,950,1150,1340,1460,1600,1950,2150}.png` — hook ✓ two-flights ✓ strike-swing ✓ goal ✓ face ✓ leaf+ball day ✓ practice ✓). (4) **RAG 06:00 QUESTION — ANSWERED: NOT BLOCKED** (evidence: task fired 06:00:01 on schedule while this iteration ran; audit.log `RAG RUN START 06:00:02 pid=38324`, first store file `weekly_watch_2026-12-01.md` written 06:00:06 mid-iteration; RAG = paced latency-bound tiers vs our short CPU bursts + bandwidth-only download; GPU idle per D192) — final END marker + LastTaskResult to be verified at report time.
**06:3x UPDATE (author, 3 points):** (1) **CINEMATIC CAMERA PASS DONE** (author: "i want the goal post in the behind, camera angles like movies — behind shot, aerial shot, etc. — only that will make things interesting") — `Football2D.tsx` reworked again: each shot is now its OWN camera position (a film cut, not one fixed side view): S0 = **BEHIND over-the-shoulder wide** (character back in foreground left, goal far right) · S1 = **AERIAL top-down** (two flight paths read best from above — wobble S-curve on the grass) · S2 = **BEHIND over-the-shoulder close** (kicking boot swings toward ball, goal ahead) · S3 = **SIDE tracking shot** (camera follows the ball, trail behind) · S4 = **NET-CAM** (camera inside the goal looking out: foreground net grid, keeper diving, ball approaching) · S5 = net extreme close-up · S6 = face insert (bokeh) · S7 = **MACRO** (leaf + ball, DOF bokeh) · S8 = **TOP-DOWN practice** (three top-views on thirds + cones + mini goal, day) · S9 = **LOW ANGLE night** (goal towers, floodlights tower). New parts: `BackFigure` (back-view character), `TopFigure` (top-down figure with facing wedge), `TopPitch`, `BehindScene`, `TopScene`, `NetCamScene`, `MacroScene`, `LowAngleScene`, `FaceScene`, `SideScene`. **ALL 10 vantage stills rendered + verified clean** (`out/football2d/stills/v2_{100,300,600,950,1150,1340,1460,1600,1950,2150}.png` — behind-OTS ✓ aerial ✓ behind-strike ✓ side-tracking ✓ net-cam ✓ low-angle ✓ practice ✓). (2) **REPOS INTEGRATED** (author: "you completely missed the repo's for the style, didn't cloned anywhere" — fair, they were only analyzed) — **cloned both into `tools/`**: `tools/remotion-skills` (official remotion-dev/skills — 14 skill areas: best-practices, captions, create, elements, interactivity, maps, markup, multimedia, render, saas, studio, upgrade, docs, license) + `tools/remotion-motion-graphics-skill` (community — 4 skills: **cinematic-camera** = the exact pattern the author described: one shared world 2–2.5× viewport, one keyframe camera timeline, beat choreography open-tight→hold→reveal→travel→settle, 14–24-frame moves, first-pass rejection gate; motion-graphics = intake/approved-reference/visual-critic gates; article-highlights; terminal-inserts). **`docs/STYLE_PIPELINES.md` written** = the standing pipeline doc: 2 lanes (Remotion-2D proven / HyperFrames style-switching) + all integrated assets + per-episode workflow (narration → pick pattern → build → 2K render → publish + watch retention per style = audience A/B) + rules (HyperFrames contract, no telemetry without consent, D315/D315b, D041). (3) **RAG "didn't start" — RESOLVED: it DID start** (task 06:00:01, audit START 06:00:02, store files actively written 06:12–06:17:38 = HF tier + X tier progressing; process tree alive: bat cmd 12376 + uv-python daily.py 38324 + venv tier-python 5272 + node mcp_fetch 12680) — just not FINISHED (recent full passes = 40–47 min → ~06:45–07:00 completion expected). Author's "didn't start" = no digest yet because the pass is mid-run, not that it never started. Digest + END marker to be verified at report time.
**06:48 AUTHOR CORRECTION (v3 simple-storytelling pass) — DONE:** author: "i dont want fancy camera angles, but i need basic storytelling angles … consistency … goalpost out of proportion … net looks like a fishernet … dont do [aerial] just for the sake of doing it" → `Football2D.tsx` reworked AGAIN per D319b: one consistent world (same pitch/goal/character), REAL goal proportion (goal height = 1.35× standing player — main goal 580 px vs 430 px player; mini goal scales with its players), BASIC angles only (side default · behind over-the-shoulder hook+strike · net-cam · face · macro — NO aerial, NO low-angle tower, no zoom gimmicks), REAL net (netting hangs behind the goal frame with cell sag + a few near-net strands at edges — never a full-screen grid). New: `Goal` (proportional + sagging net cells), `Player2D` side profile restored, `SettingScene` (S1 simple side view: straight-to-middle vs cheat rising-then-dipping bezier paths), `PracticeScene` (S8 side view 3 strikers + cones + proportional mini goal), `NightScene` (S9 wide side view night). Leg bug (feet below ground) caught + fixed (hip-relative endpoint). All 10 v3 stills re-rendered + verified (`out/football2d/stills/v3_*.png`). **RAG 12-01 CLOSED CLEAN** (START 06:00:02 → END 06:47:35, digest 250 items). **Download:** mmproj ✓ + adapter ✓ (707.9 MB at `adapter/` path) + Q4_K_M resuming ~4 MB/s (was stalled on HF xet-bridge CDN).
**07:12 V4 BASIC-PASS (author: "composition are not so great, stick to the basics and simplicity, we are trying to tell a story" + "i want new images first and then i will ask u to render it"):** stripped busy detail — Stands = flat two-tone band (no windows), Pitch = one green + one foreground band (no diagonal leading lines), Floodlight = plain pole + head (no glow circles), spot discs removed from S1/S9. Per shot now = sky + ground + goal + character + ball + story. All 10 re-rendered as `out/football2d/stills/v4_*.png` (verified 300/1150/2150/1950/100 clean). **FLOW: stills for author approval FIRST → full 2K render only after he signs off.** **INKLING 3D-CODER DOWNLOAD COMPLETE** (Q4_K_M 16.28 GB RESUME_DONE exit 0 + adapter 707.9 MB + mmproj 612.1 MB, all in `D:\models\inkling\`).
**07:2x NET-CAM STORY FIX (author: "goalkeeper is sleeping and the ball is on the ground"):** ball now tucks into the TOP CORNER (quadratic path, dips under the crossbar), new `DivingKeeper` = airborne, body angled at the ball, arms stretched short of reach, ground shadow below. `out/football2d/stills/v5_1150.png` (wide) + `v5_1340.png` (close) rendered + verified.
**07:3x FOOTBALL2D FULL VIDEO BUILT + 2K DELIVERED (author: "lets build this vidoe, i will be the judge"):** `npx remotion render Football2D out/football2d/football2d_1080.mp4` (2350 frames, 8.07 MB) + ffmpeg lanczos → **`out/football2d/football2d_2k.mp4`** (1440×2560, 30 fps, 78.34 s, 12.62 MB, aac narration 78.34 s — verified with ffprobe). Contains v4 basic compositions + v5 diving net-cam. **AWAITING: author's judgment on the final video.**
**10:0x INKLING SETUP (author GO: "setup the best configuration to run that model, check the forums, the context, the kv cache details... lets try the inkling coder and see how it behaves"):** (1) **BLOCKER FOUND + RESOLVED: our llama.cpp b11960 CANNOT load the model — `unknown model architecture: 'inkling2_loop'`** (load test, fails before the 16 GB tensor load). The model (Thinking Machines Inkling 2 Mini, released 2026-11-17) is NEWER than our build; ccore's README verifies it on **b12600/b12720** → **downloading b12887** (latest, published today; win-cuda-13.5-x64 → `D:\llama-b12887`; `D:\llama` stays untouched — the Qwen :8100 server runs from it). (2) **GGUF IDENTITY RESOLVED — NO REDOWNLOAD NEEDED:** our `Inkling-2-Mini-3D-Coder-Q4_K_M.gguf` is **byte-identical to ccore's official** `gguf/Inkling-2-Mini-3D-Coder-Q4_K_M.gguf` — both exactly **17,478,093,984 bytes** (delta 0); the "16.28 vs 17.48 GB" scare was a GiB-vs-decimal-GB unit confusion (16.28 GiB = 17.48 GB). ccore manifest: epoch 5, step 8925, quantized with b12600, sha256 `6b86d32c…` (verification running). unsloth's repo = base-only quants (no 3D-Coder) — irrelevant. Fits: 17.48 + mmproj 0.64 + KV ~2–4 GB + compute ~2 ≈ 24 GB < 32 GB. (3) **KV-CACHE ANALYSIS (why context is cheap here): 20/24 layers are SWA-1024 → only 4 global layers grow with context = 16 KB/token (vs ~96 KB/token for a normal 26B); SWA windows fixed ~95 MB. 262K ctx = ~2.1 GB (q8_0). BEST SETTINGS: ctx 262144 · KV q8_0 · flash-attn · -ngl 99 · -b 512 · --jinja · port 8104 · MTP spec optional.** (4) **ccore README eval settings: temp 0.9–1.0, top-p 1.0, 64K ctx, reasoning effort 0.9; TRAINING SYSTEM PROMPT: "Use only the Three.js core ES module from …/three.js/0.160.0/three.module.min.js. Do not import addons or legacy examples/js paths; implement any camera controls directly inside the HTML." → output = standalone HTML.** (5) ALL captured in `docs/INKLING_SETUP.md` (committed). (6) **10:25 VERIFIED STATE:** sha256 of our GGUF = manifest EXACT (`6b86d32c…f7fa1de2b` — earlier "mismatch" was a 56-char truncated hash in a fetch display; raw re-fetch matches `Get-FileHash`); **b12887 EXTRACTED to `D:\llama-b12887\` and `inkling2_loop` support PROVEN** (arch validation passes; OOMs only against the running Qwen — measured VRAM 29,074/32,607 MiB in use = coexistence impossible); exactly ONE llama-server on the machine (PID 11444 = Qwen :8100, which THIS CHAT RUNS ON). **ONE-CLICK TEST PACKAGE READY: `D:\models\inkling\test\orchestrator.bat`** (kill Qwen :8100 → Inkling :8101 → football 3D scene test `scene_test_request.json` → extract `scene_index.html` → restart Qwen with original command → health check; all logged to `test\orchestrator.log`). **NEXT = AUTHOR RUNS THE BATCH** (chat drops while Qwen is down — expected; batch is independent). Then: open `test\scene_index.html` in browser + report behavior → author verdict: Inkling-3D vs 2D fallback (v6 improvements pending).
**10:4x AUTHOR ASKED FOR THE INKLING WORKFLOW (new DSH session coming): "will inkling figure out workspace context? same agentic approach as qwen? where/how?" → ANSWERED + BUILT (D321):** Inkling = one-shot specialist tool (no file access, no tools — context distilled by the Qwen agent into `D:\models\inkling\gen\prompts\<name>.txt`) · Qwen STAYS the DSH agent (before/after generation, never during — 29/32 GB VRAM = no coexistence) · **HANDOFF PACKAGE BUILT `D:\models\inkling\gen\`: `swap_inkling.bat` → `run_queue.bat` → `swap_qwen.bat`** (+ `gen_scene.py` = ccore system prompt verbatim, temp 0.95, top_p 1.0, 40960 tokens → `results\<name>.html`; example prompt `prompts\scene_football_example.txt`; logs `gen\logs\`) · best-output settings + iteration pattern + optional mmproj image-ref test documented in `docs/INKLING_SETUP.md` §"HOW TO RUN IT" · **the author's NEW DSH session picks this up from D320/D321 + the doc** (it reads project memory per AGENTS.md).
**10:5x AUTHOR ASKED "why would it give html not the video?":** explained — Inkling = language model → native output is TEXT (Three.js code), not pixels; the HTML scene is the **SOURCE** (live, orbitable, editable) and the MP4 is a **render of it** (same philosophy as the 2D lane: Remotion .tsx = source, MP4 = render). Video routes when satisfied: (1) watch live in browser (camera already animates) · (2) final MP4 = our standard frame-seek + ffmpeg pipeline (deterministic seekable scene, same renderer class as Remotion — D318 insight) · (3) in-browser `canvas.captureStream(30)` + MediaRecorder → webm → mp4. Judge 3D-vs-2D on the LIVE scene (geometry, not a fixed camera angle).
**10:5x INKLING DSH REGISTRATION DONE (author: "change the model in the dsh dropdown — yml change?" + "fine-tuned but agentic coding + thinking too?"):** `inkling-3d` provider ADDED to `C:\Users\user\.dsh\profiles\web\cordis.patch.yml` (port **8104** — 8101 reserved by writing-muse; whole package port-migrated 8101→8104; `INKLING_LOCAL_KEY` user env set; YAML validated) · author flow = swap_inkling.bat → restart DSH GUI → pick Inkling in dropdown → in-session work (agent writes HTML/.md itself) → swap_qwen.bat · capabilities answered YES (base = full thinking MoE; 3D-Coder = narrow LoRA → general coding/editing preserved) + 2 caveats (HTML-output bias; DSH tool-calling UNVERIFIED — first task in the new session must be a small tool task) · see D322 + `docs/INKLING_SETUP.md` §"DSH model registration".
**12-0x INKLING ABANDONED (author verdict, D323) + NEW DIRECTION = 2D LANE PRIMARY + CHANNEL DELIVERABLES:** (1) Inkling test result = "spent 2 hours… not a success" (the run itself completed: 40,960 tokens in ~7 min @ 98.6 tok/s — quality/workflow issue, not speed) → **3D ABANDONED; 2D lane = primary with "proper realism" (v6 polish: panels+spin+thick limbs, in code; full-video re-render still pending) + updates** · Inkling stack stays on disk but DORMANT (D320–D322 = history; DSH registration harmless) · Qwen :8100 back up ✓. (2) **CHANNEL DELIVERABLES (author's plan, D323):** football talks + pradhana_prashnam start once 2D animation is good (D258 3-channel December target) · learnhadithAndQuranDaily = "almost set, we can enhance that" · football = "maybe we wont render, or add extra stuff" (2K video already delivered — reuse first; v6 re-render = "say the word" pending) · pradhana = "new render for sure for each stories" · **nightly render queue once stable (2D lane = unattended ~15 min/video; the H3/doodle lane needs author ComfyUI queueing — D192) · mornings = movie project (backgrounds/prompts author hasn't looked at yet — parked) + coding if needed** · movie project = Jaisal/Zidhan H3. (3) **CAREER WINDOW (author):** ~2 weeks from 12-01 for channel stabilization BEFORE job-market + LeetCode floor resumes (~12-15) — "insha allah im taking things slowly putting trust in allah" (CAREER.md updated). **NEEDS FROM AUTHOR:** (a) v6 re-render green light ("say the word") · (b) first pradhana script (D254: he structures it) · (c) pradhana lane confirmation (recommend 2D lane = the only fully-unattended nightly lane).
**AWAITING AUTHOR CALLS:** (a) judgment on the final 2K video;
(b) lane standard: Remotion-2D (proven, reuses everything) vs HyperFrames (new tool, easier scene
language; /remotion-to-hyperframes port exists) vs both? (c) Mini-3D-Coder route: run Inkling 2 Mini
+ LoRA GGUF locally (26B fits 5090 32 GB) vs replicate the pattern (fine-tune our model on the
public 7.1k ThreeJS-3D-Scenes dataset) vs defer. Reddit post = author posts it himself (no action
for us).**

### History (earlier today)
Stages 1–8 done (script/voice/shot-plan/world/char/post/audio/comp) · world verified
(palette determinism = pure fns of f; gates bottom-hinged; city lowered; tap on cooker;
cameras ×2 rounds; waterUp 2.6) · **D315 post-chain blank bug root-caused + fixed**
(`@react-three/postprocessing` wrapper dead in Remotion still pipeline → raw composer in
priority-1 useFrame) · **ALL 11 full-comp stills reviewed ✓** (hook/setting storm f60/200/450 ·
day actions f600 hammer+building gates / f780 gates rising / f1000 closed gates · DOF snap
f1150 · kitchen tap f1400 · gates row f1650 · night f1850 · callback f2050) · final 2K
render + meter done ~23:0x.

### Gotchas (full list in DECISIONS.md D314)
- pwsh EAP=Stop blocks `npx` → `cmd /c "npx ..."`; embedded python =
  `E:\comfyUi_latest\ComfyUI_windows_portable\python_embeded\python.exe`.
- Remotion stills = `still` subcommand (`render --frame` is rejected).
- edge-tts 7.4.2: chunk types lowercase, SentenceBoundary only (no word events).
- world.tsx = unlit materials on purpose (light = material colors).
- char: flat→"neutral", worried→"nervous" (toon.ts Expr enum).
- `public/thames_audio.wav` = copy of `out/thames/thames_audio.wav` (re-copy if stage8 re-runs).
- D041 = no music ever · their rule = NO captions in the video.
- First world agent (7d5f3e89) burned its whole budget on planning, produced nothing
  → controller built world.tsx directly; future agent prompts: API essentials inline,
  small evidence set, "write the file first, then evidence".
