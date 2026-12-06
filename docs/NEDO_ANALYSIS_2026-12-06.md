# NeDO — Neural Deformable Optimizer: Thorough Analysis (2026-12-06)

**Trigger:** author's ask on the X post `https://x.com/AnkaHeChen/status/2129458926328639587` — "what does it do, is it useful for our project/future, how do we make money, can it be used for ad making?"

**Verdict (TL;DR):** Real, open-source (Apache-2.0), NVIDIA-collaborative physics solver that runs cloth/soft-body/fracture simulation ~100× faster than the previous state of the art, on commodity hardware (even in-browser via WebGPU). **Not useful for our two pending items (audio pipeline, H3 workflow) or the F3 flat listicle — it's a 3D simulation engine.** Useful where we (or clients) do **3D**: movie 3D lane (cloth on characters, shattering, soft-body props), **ad making (yes — cloth/fashion, soft-body products, glass shatter, interactive in-browser ads)**, 3D product renders, and as an explainer-content topic for the channel.

---

## 1. WHAT IT IS (plain words)

Physics simulation (cloth falling, clothes on moving characters, squishy balls, glass breaking) is solved by **numerical solvers** — math that iterates until the motion equations balance. These are slow, sensitive to mesh detail/stiffness, and need PhD-level tuning to stay stable and intersection-free.

**NeDO replaces the solver's iteration step with a tiny neural network (≈110K parameters, a "9D GNN")** that is trained to minimize the same physics energy (the "incremental potential" of implicit Euler) — **the physics equations ARE the training loss**, so no teacher solver, no simulation dataset, no labels. Fully unsupervised.

- **Trained once on single-layer garments only** (15 garments × 56 human motions, 98 min on ONE RTX 4090).
- **Then generalizes, with zero retraining, to:** multi-layer outfits (2–3 garments), robotic arms manipulating cloth, **stitching** (unseen energy), **volumetric soft bodies** (squishy ball, teapot), **fracture/shattering** (topology change — never in training), 100:1 mass ratios, 100:1 stiffness ratios, extreme twisting.
- **Penetration-free (zero intersections)** where learned one-shot simulators accumulate hundreds–thousands of intersections per frame — because it's iterative and *converging*: fewer iterations = faster, more iterations = numerically exact. It is explicitly "not a surrogate model" — a generic optimizer that converges to ground truth.
- **Adding new physics = writing the gradient of the energy term** (undergraduate math, minutes of work) — no retraining, no architecture change. That's the "democratizes simulation" claim: the barrier to new materials/forces drops from "graduate-level solver engineering" to "derive a gradient."

**Why it matters commercially:** cloth/soft-body sim is a bottleneck in fashion tech (virtual try-on, garment design), film VFX (cloth on characters), games (real-time cloth), and robotics (cloth manipulation). 100× speed + laptop/phone-class runtime (WebGPU demo runs in a browser) changes what's feasible for small teams — including us.

## 2. PROVEN NUMBERS (from the authors' own materials, checked 2026-12-06)

| Claim | Source |
|---|---|
| Trained unsupervised, 98 min, single RTX 4090, 500K steps, 15 garments × 56 motions | Tweet + project page + repo README (checkpoint `2026-12-05.pt`) |
| ≈110K parameters ("9D GNN", 114K in the WebGPU build) | Tweet + project-page demo UI |
| Residual 2 orders of magnitude lower than VBD, 4 orders lower than Newton (same wall-clock) | Project page / abstract |
| Faster than real-time: two-layer outfit, **45K triangles**, single commodity GPU | Abstract |
| Robot cloth-folding scene: 6.4K verts / 12.7K tris at **134 FPS** | Demo video (frame checked) |
| Zero intersections on all test sequences (vs hundreds–thousands for learned one-shots) | Abstract |
| Runs in-browser on **WebGPU** (interactive shirt-folding demo) | Project page + tweet |
| 100× faster than VBD (tweet headline) | Tweet |

## 3. WHAT I VERIFIED (evidence trail, 2026-12-06)

1. **Tweet full text** — via fxtwitter API (plain-HTTP tier, success): full announcement text, author = Dr. Anka He Chen (NVIDIA research scientist — "Developing the Newton solver and the Warp language, building the foundation of Physical AI"). Posted 2026-12-06 06:12 UTC (today). 196K views / 3,961 likes / 3,724 bookmarks.
2. **Project page** `https://zhoujingyu.com/nedo/` (fetched): abstract, generalization list, WebGPU demo (Manipulation / Cloth Sphere / Squishy Ball), convergence plots, recovery-from-degenerate-init results, extreme-twist + deep-bend results.
3. **GitHub repo** `https://github.com/zhojyu/nedo` (README fetched):
   - **License: Apache 2.0** (clean commercial).
   - **Pretrained checkpoint included** (`checkpoints/2026-12-05.pt`).
   - "Simplified implementation … excluding training, configurable history, etc. **The full implementation will be released in a future update.**" (released 2026-12-06; paper 2026-12-04).
   - **Requirements: Linux + NVIDIA GPU (CUDA 12)**, conda `environment.yml`.
   - Repo structure: `nedo/nn` (network), `nedo/solver` (solver + **CUDA Graph**), `nedo/energy` (elasticity, contact, stitches), `nedo/collision` (broad-phase, body BVH, **DAT** — adapted from NVIDIA's Newton solver).
   - 14 ready-made inference scenes: two-layer stairs, 3-garment basketball, breakdance, sleeveless-dress jump, ballet, 5 sheets on rotating sphere, twist, **Franka robot folding a T-shirt**, rumba + high-kick with **stitched** dresses (unseen stitching energy), squishy ball, teapot recovery (random + flattened init), beam 100:1 mass ratio, beam 100:1 stiffness ratio.
   - `infer.py` → `render.py` (pyvista) workflow.
   - Training data from open projects: HOOD, ContourCraft, VTO-Dataset; assets from Gaia, D-LAYERS, Codim-IPC, Newton.
4. **Demo video (96s, 720p)** downloaded to `rag\temp\nedo_demo_720.mp4`, 8 frames extracted (`rag\temp\nedo_frames\`):
   - frame_01: "TRAINING — Garments only: 15 garments × 56 motions — 98 min on one RTX 4090" (5 rigged human figures).
   - frame_05: "GENERALITY: ROBOT — Training set does not include contact from robot" (Franka arm, blue T-shirt, 6.4K verts / 12.7K tris / **134.04 FPS**).
   - frame_08: "GENERALITY: SHATTERING — Trained on garments only. No topology change in training at all" (glass tumbler exploding into fragments on wood).

## 4. LICENSE & STATUS (what's actually usable today)

- **Repo: Apache 2.0** — commercial use clean (channel/ads/client work all fine).
- **Checkpoint: included, released with the repo** — the repo text asserts the training data sources (HOOD/ContourCraft/VTO-Dataset) are open projects; for client/commercial delivery, a one-time check of each dataset's license is the prudent step (standard diligence, no red flags in the materials seen).
- **Status: simplified implementation (inference) shipped 2026-12-06; full implementation (training, configurable history) "in a future update."** So today: run the pretrained weights on new scenes/energies. Training new variants = wait for the full release (or the WebGPU build's approach).
- **Platform: Linux + CUDA 12.** We are on Windows 11 — run path = **WSL2 + NVIDIA GPU** (the RTX 5090 is a *class above* the RTX 4090 they trained on, so headroom is large), or a Linux box. The WebGPU build runs anywhere a modern browser does (that's the zero-install preview tier).

## 5. FIT FOR OUR PROJECTS (honest mapping)

| Our lane | Fit | Notes |
|---|---|---|
| **Pending item 1 — audio pipeline** | ❌ none | Different domain; no interaction. |
| **Pending item 2 — MiniMax H3 continuity/olympic-race workflow** | ❌ none (today) | H3 is generative video; NeDO is deterministic physics. Possible *later* convergence: physics-grounded motion references (real cloth behavior) feeding H3 prompts/refs — speculative, park it. |
| **F3 Kerala SSLC listicle** | ❌ none | Ref-B grammar is flat 2D map/typography. NeDO is 3D cloth/soft-body. |
| **Jaisal Cut movie — 3D lane (when/if we go 3D)** | ✅ real | Cloth on characters (their t-shirts/shirts are in the character bible), rain-scene wet cloth, shattering/soft-body props, 100× faster than solver-tuning. If the movie grows a HyperFrames/Three.js/Blender 3D lane, this is the cloth engine. |
| **Channel content** | ✅ real (explainer lane) | "Simulation is solved" + 100× faster + 110K params + in-browser physics = a strong tech-essay topic in our format (board-driven, data, no music). Optional — author's call. |
| **Ad making (author's question)** | ✅ yes | See §6. |
| **Future/strategic** | ✅ watch-list | It's an NVIDIA+DUT foundation-model move ("physics solvers will evolve in days, not years"). If the full release adds training + more bodies, it becomes a product-rendering differentiator for us as a service. |

## 6. MAKING MONEY WITH IT (ranked, practical)

1. **3D product ads with real physics (strongest fit).** Fashion/sportswear ads (fabric draping, cloth in motion on a character or mannequin), soft-body products (squishy food/toy/packaging behavior), **glass shatter** product moments (the demo's exact strength), cloth-on-character brand scenes. Our selling line vs a stock agency: "real solver-grade physics, rendered in minutes on one GPU, not days on a farm." NeDO's 100× speed is the margin.
2. **Interactive in-browser ads / landing pages (WebGPU build).** The project page itself is the proof: a 3K-vertex shirt you can drag, fold, and drape *in the browser*. Brands (fashion, F&B, gaming) are moving to interactive product experiences; we can deliver "physics you can touch" pages that a typical web shop can't.
3. **Cloth/soft-body rendering service (B2B).** Virtual try-on pre-visuals, garment design reviews, packaging drop-tests, game-dev cloth pre-viz — sell the *result* (renders/turnaround), NeDO is the cost-structure advantage.
4. **Content (our channel).** Tech-explainer episode: "NVIDIA just made physics simulation 100× faster with a 110K-parameter network" — our house format (board, data, no music). Also positions us in the "AI + 3D" space for client conversations.
5. **Movie production (internal).** Jaisal Cut 3D scenes with cloth that behaves (wet cloth, running t-shirt fabric, shattering) — quality upgrade over static 3D or AI-video artifacts where physics realism matters.

**Honest scope note (D367 discipline):** these are *options with the data above*; which lane(s) to actually build is the author's call. Nothing here changes the two pending items.

## 7. HOW WE WOULD RUN IT (mechanical path, if the author green-lights)

1. **Preview tier (zero setup):** open the interactive WebGPU demo `https://zhoujingyu.com/nedo/?fullscreen` in a browser — the proof-of-concept for clients.
2. **Local tier (this machine):** WSL2 + CUDA 12 → `git clone https://github.com/zhojyu/nedo` → `conda env create -f environment.yml` → download `nedo-examples.zip` (Dropbox link in README) → `python infer.py --config examples/configs/two-layers.yaml --weights checkpoints/2026-12-05.pt` → `python render.py outputs/two-layers` (pyvista video). RTX 5090 (32 GB) > their training box (RTX 4090 24 GB), so the 45K-triangle scenes run with headroom.
3. **Watch for:** the FULL implementation (training + configurable history) — "future update" per the repo; when it lands, re-audit (the interesting money is in *training our own* solver variants for client materials).
4. **Compliance:** Apache-2.0 repo = clean; do the one-time checkpoint training-data license check (§4) before client deliverables.

## 8. SOURCES (all accessed 2026-12-06)

- X post (announcement, full text): https://x.com/AnkaHeChen/status/2129458926328639587 (fetched via fxtwitter API)
- Project page: https://zhoujingyu.com/nedo/
- Paper: https://zhoujingyu.com/nedo.pdf
- Code (Apache-2.0): https://github.com/zhojyu/nedo
- YouTube video: https://www.youtube.com/watch?v=L8yE6wU7ZVw (local copy: `rag\temp\nedo_demo_720.mp4`, frames in `rag\temp\nedo_frames\`)
- Authors: Jingyu Zhou, Chenyang Zhou, Junjie Cao (Dalian University of Technology), Miles Macklin, Anka He Chen (NVIDIA)

## 9. DECISION LOG

- **2026-12-06:** Analysis done (this file). Author's two pending items (audio pipeline; MiniMax H3 continuity/olympic-race workflow) re-confirmed for tomorrow — NeDO does NOT interact with them. NeDO = parked on the watch-list until the author picks a lane (ads service / interactive WebGPU / movie 3D / explainer content) or the full implementation releases.
