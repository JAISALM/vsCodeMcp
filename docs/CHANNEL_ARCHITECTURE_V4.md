# CHANNEL SYSTEM ARCHITECTURE — v4 — 2026-12-14

**Status:** APPROVED (author "P1a go", 2026-12-14 13:5x) — executing P1a. Calls in §10: v4 approved; descriptor pick + ch3-film GitHub remote pending (non-blocking for P1a/P1b).
**Supersedes:** v3 (CHANNEL_ARCHITECTURE_V3.md). v1's 8-stage loop is kept, but restated here as a state machine with one owner per step (§4).
**What v4 adds over v3:** (a) separation of concerns with ONE responsibility per role (§3), (b) a workflow lifecycle with hard gates so half-cooked workflows cannot be released or handed to the author (§4), (c) a "where does it go" rule and a one-way promotion rule, so the layout is decided ONCE and never restructured (§2, §7), (d) kernel pinning (§2).

---

## 1. Design stance

1. **Separate by responsibility.** Every role, folder and script does one job and has a written input and output. If something does two jobs, split it. If a job has no owner, it will be done badly.
2. **Reuse only when proven.** Default is to keep things inside the channel that uses them. Something moves to the shared kernel only after a second channel genuinely needs the identical thing (§2 promotion rule). No "might be useful later" sharing.
3. **Evolve by addition, not by moving.** The folder layout in §7 is frozen. New lanes, rules, profiles and channels are new files or new repos. Changing the layout itself needs a one-line decision record and the author's approval.
4. **Each channel is an independent service** (own repo, stack, lanes, rules, voice profiles). A change in one channel cannot reach another.
5. **Unknown means blocked, not guessed.** An agent that lacks a required answer returns BLOCKED with the exact question. It never fills the gap and keeps going (D367).
6. **Nothing half-cooked leaves a stage.** A workflow only moves forward when its gate checks pass (§4). A failed gate stops the line and reports; it does not deliver a partial.

---

## 2. Where does it go? (decided once)

| Question | Answer |
|---|---|
| Generic code with no channel knowledge (validator/compiler/linter framework, audio step runner, ffmpeg helpers, memory/git discipline) | **Kernel** (`vsCodeMcp`) |
| Anything that encodes a channel's lane, workflow, rule/assertion pack, fixture, voice profile, capability snapshot, script or content | **That channel's repo** |
| Cross-channel POLICY (D041 no music · D367 no creative decisions · D192 author runs GPU · D291 named root cause · D131) | **Kernel**, as text |
| Not sure | **Channel repo.** Move later only through promotion. |

**Promotion rule (one direction only: channel to kernel).** A thing is promoted when (1) a second channel needs it, (2) it is identical in both, and (3) it contains no channel content. Promotion = copy into the kernel, tag a new kernel version, each channel adopts it on its own schedule. The kernel never depends on a channel's content.

**Kernel pinning.** Each channel repo has a `kernel.lock` naming the kernel tag it uses. A kernel change affects no channel until that channel bumps its lock, which is a deliberate commit that re-runs that channel's fixtures first.

**Stable contracts** (change only additively, each carries `schema_version`): shot/line/asset IDs · `shotlist.json` · brief format · lane manifest · voice profile yaml · delivery spec (1080×1920@60, LUFS-checked, D240 ffprobe-verified).

---

## 3. Separation of concerns: one responsibility per role

| Role | Single responsibility | Input | Output | Must NOT |
|---|---|---|---|---|
| **Story Analyst** | Understand the screenplay | screenplay | `film\<n>\` files (bible, scenes, shotlist, assets, continuity) + comprehension check | design workflows, pick models |
| **Planner** | Turn a need into a complete spec | need + project files | brief + derived requirements + must-ask answers | build anything |
| **Builder** | Produce the workflow the spec describes | approved brief + reference lane | workflow JSON + deviation list + assumption log | judge its own work, decide creative or model/duration choices |
| **Validator** (script) | State mechanical facts | workflow + capabilities + assertions | pass/fail list with exact errors | judge quality, edit |
| **Critic** (fresh context) | Find mismatches against the requirements | brief, requirements, workflow, validator report, structural diff | traceability table (requirement to node/param to evidence) + gaps | edit the workflow, defend the build |
| **Compiler** (script) | Stamp shot workflows from data | released lane + `shotlist.json` | shot workflows | make judgement calls, run unreleased lanes |
| **Author** | Run on the GPU and judge the output (D192, D367) | reviewed workflow | verdict | n/a |
| **Librarian** | Turn corrections into rules | author correction | rule + assertion + fixture (same turn, D131) | build workflows |

Three independent chains, each with its own single job and a file contract between them:
- **Video chain:** shotlist to released lane to compiled shot workflows to video files.
- **Audio chain:** lines to voice profile to audio files named by shot ID (§6). Video never depends on how audio was made.
- **Edit/delivery chain:** ID-named video + audio to Resolve/ffmpeg to delivery file.

---

## 4. Workflow lifecycle: no half-cooked workflows

A lane or workflow moves through one state at a time. Each transition has an owner and a gate.

```
BRIEFED -> SPECIFIED -> BUILT -> VALIDATED -> REVIEWED -> RUN-JUDGED -> RELEASED
   \__________________ any gate fails: BLOCKED (question) or stop-the-line (report) ____/
```

| Transition | Owner | Gate (all must be true) |
|---|---|---|
| to **BRIEFED** | Planner | purpose and success criterion written · inputs/outputs listed · reference lane named · every must-ask answered (duration · resolution · model/lane · chain · audio language · seed) |
| to **SPECIFIED** | Author | derived requirements are measurable and the author approved them · deviations from the reference are listed with reasons |
| to **BUILT** | Builder | built by modifying the reference · assumption log filled · nothing left as TODO/placeholder |
| to **VALIDATED** | Validator | 0 errors against the live capability snapshot and the spec assertions (§ duration, chain, refs, envelope, audio flags) |
| to **REVIEWED** | Critic | traceability table has NO empty rows · every requirement points at real evidence · gaps list empty or accepted |
| to **RUN-JUDGED** | Author | ran it, judged the output, verdict recorded |
| to **RELEASED** | Librarian | lane manifest complete · rules/fixtures updated · file moved into the released folder |

**Rules that stop half-cooked output:**
- The author only receives a workflow in state REVIEWED or later, with the traceability table and the assumption log attached. Nothing earlier goes to the GPU.
- The compiler only reads RELEASED lanes. Drafts live in `_wip\` and are invisible to it.
- **Stop-the-line:** after 3 builder/validator rounds without a pass, the agent stops and reports the blocking errors. It does not hand over a partial or "mostly working" file.
- **Lane manifest** (`<lane>.lane.md`, next to every released lane): purpose · inputs · outputs · hard constraints · what was validated and when · fixtures that cover it · known limits · status. A lane with no complete manifest cannot be released.
- **Rule-to-test:** each rule in `rules.md` has an ID, an assertion, and fixtures. The 8 s continuation build and the olympic 5/15 workflow MUST fail; flex6, keystone and S1 MUST pass. The fixtures run after any validator or kernel change.
- **Static validity is not output quality.** The validator proves the graph is valid and matches the spec. Whether it looks right is the author's RUN-JUDGED step.

---

## 5. Channel services (independent)

### Ch1: learnhadithAndQuranDaily
40 s hadith/Quran explainers, EN+ML, warning beat, no recitation audio. Own stack, lanes, rules pack (40 s window, EN+ML order, no-recitation, warning beat) and narrator voice profiles. Repo created when planned.

### Ch2: pradhana_prashnam
Punchline-first issue explainers. 2.5D stickman graphics evolving to Three.js plus more SVG workflows. Own repo, scene format (SVG/Three.js, not ComfyUI JSON), linter (assets exist, 60 fps, punchline-first order, D041), ML narrator profile. HTML-to-video render path, never touches the 5090. Three.js work is a sub-project inside this repo only.

### Ch3: thejaisalcut (film, active)
Screenplay to assets to H3 video to audio (EN in-video, ML lip-sync) to Resolve/ffmpeg to delivery. ComfyUI live tree (D281), 5090 32.6 GB. The repo owns: screenplay, project files, lanes (flex6 baseline, keystone, camref, S1 pika flex, olympic v3_floral, exo2ego, fusion), the ch3 rules pack and fixtures, the live capability snapshot, voice profiles, briefs. Runtime bridge: ComfyUI UI dir (T949).

### Ch4: football (frozen until ~Jan 2027)
New repo, pack and profiles when unfrozen. Nothing else changes.

---

## 6. Voice identity (data, three paths, one profile per character)

Profile file per character, owned by the channel (`audio\profiles\<character>.yaml`): `descriptor` (stable string, stamped verbatim) · `paths.en_invideo` (H3-native, descriptor goes in the shot prompt) · `paths.ml_lipsync` (TTS engine adapter, donor, `consent{status,date,evidence}`, ref clips with sha256) · `state: staged -> test-line -> author-listen-gate -> approved`. Unapproved profile = pipeline refuses.

**Audio chain steps (each one job):** lines (from shotlist) -> synthesize (adapter: voicestudio / seedvc / rvc / higgs) -> mechanical check -> ID-named wav in the channel's own `audio\out\`.

**Mechanical checks:** length vs shot window, LUFS, clipping, silence. Pronunciation: for English, whisper round-trip vs screenplay text is pass/fail. For Malayalam it is a **flag only** (whisper accuracy on Malayalam is uneven); the author's ear is the gate.

**EN in-video consistency, measured not assumed (P3):**
- Assertion: every stamped prompt for a shot where that character **speaks** contains the descriptor verbatim. Silent shots are exempt.
- Test: **3 shots across different scenes/emotions**, with vs without descriptor, **blind-labelled** for the author's listen gate. If the voice doesn't hold, change the descriptor (one field) and restamp. If a voice/audio reference input exists in H3, test that too.
- **Pre-decided fallback:** if the descriptor path fails, EN dialogue uses the same TTS + lip-sync path as ML. No debate at P3.
- Descriptor options for the author's pick include one deliberately plain option as a fair baseline.

---

## 7. Repo map (FROZEN: grows by adding files, never by moving)

```
vsCodeMcp (SHARED KERNEL: generic code + policy; tagged versions)
  engine\            # validator / compiler / linter FRAMEWORKS (no channel knowledge)
  audio\             # step runner + engine adapters (code only, no outputs, no profiles)
  memory\ rag\ utilities\ ffmpeg\
  policy\            # D041 D367 D192 D291 D131
  KERNEL_VERSION     # tag history

ch3-film (CHANNEL SERVICE)
  kernel.lock        # pinned kernel tag
  screenplay\        # episode1\ moves here
  film\<n>\          # bible.md scenes.json shotlist.json assets.json continuity.md
  workflows\
    assets\          # character-sheets\  environments\  backgrounds\  (+ .lane.md manifests)
    video\
      lanes\         # RELEASED lanes only: flex6, keystone, camref, S1-pika-flex, exo2ego, fusion
      shots\         # GENERATED by compiler, never hand-edited
    edit\  lipsync\
    _wip\            # drafts (invisible to compiler)
    _archive\        # retired versions
  pack\              # ch3 assertions + fixtures (bad: 8s-continuation, olympic-5/15; good: flex6, keystone, S1)
  capabilities\      # live /object_info + model listing, regenerated on every install
  audio\
    profiles\        # char1_jaisal.yaml  char2_zidhan.yaml
    out\             # <channel>__<work>__<shot>__<line>__<lang>.wav
  briefs\  rules.md  CH3_JAISALCUT.md (board)  README (runtime bridge T949)

ch2-pradhana, ch1-learnhadith  # same shape: kernel.lock, pack\, profiles, rules, board, README
```

**Naming (strict):** workflows `<group>__<lane>__<purpose>__vNN.json` · audio `<channel>__<work>__<shot>__<line>__<lang>.wav` · one canonical file per purpose (replace in place; old goes to `_archive\` plus git history).

---

## 8. Change-isolation table

| Change | Touches | Does NOT touch |
|---|---|---|
| Ch1 style switch / template | ch1 repo | Ch2, Ch3, kernel |
| Ch2 Three.js evolution | ch2 repo | Ch1, Ch3, kernel, 5090 |
| Ch3 new lane / new film / new rule | ch3-film (lane, pack, manifest) | Ch1, Ch2, kernel |
| Voice engine swap | one yaml field in that channel's profile | other paths, other channels |
| Voice descriptor change | one yaml field, restamp that character's prompts | other characters, channels |
| Kernel change | kernel + new tag | every channel, until it bumps its `kernel.lock` and re-runs its fixtures |
| Promotion of a shared thing | kernel (new tag) + adopting channels, one at a time | channels that don't use it |

Inter-service artifact: final delivery files with stable IDs only. No shared state, no cross-repo copies.

---

## 9. Phase plan (each phase ends with a measured artifact)

| Phase | Work | EXIT |
|---|---|---|
| **P0** | v4 approval · calls recorded · v1/v3 marked superseded | calls committed |
| **P1a** (no GPU) | `ch3-film` repo + folders + first workflow move (character sheets) · `kernel.lock` · capabilities from LIVE /object_info · ch3 pack: validator with 2 bad fixtures + 1 good · keystone lane manifest + compile from a small JSON | bad FAIL / good PASS · keystone shot compiles and validates 0 errors |
| **P1b** (no GPU) | voice profiles (descriptor + consent fields) · audio skeleton (lines -> synth -> check) | one ML line through the check with real numbers |
| **P2** | keystone 90 s is the first shot through the full lifecycle (validator-vs-author-verdict agreement) · screenplay to `film\<n>\` + comprehension check + 3-shot scene | one judged take + traceability table + at least 1 rule firing on real data |
| **P3** | EN descriptor test (3 shots, blind) · first ML line + lip-sync join | EN consistency proven or descriptor revised/fallback applied · wavs pass checks + approved |
| **P4** | Ch1 service · Ch2 service (Three.js/SVG sub-project) · Ch4 on unfreeze | per-channel measured exits |

More fixtures and rules are added only when a real mistake produces them, not upfront.

---

## 10. Author calls (D367)

1. **Approve v4** (responsibility split, lifecycle gates, frozen layout, one-way promotion)
2. **ch3-film repo GO** (author creates the remote, or gives it to push)
3. **Audio contract GO** (steps, ID-named outputs in the channel repo, consent state machine, ML check as flag)
4. **Voice descriptor GO**: 2-3 options including one plain baseline; the author's words win
5. Editor: **Resolve** (labelled recommendation)
6. First loop shot: **keystone 90 s**
7. Language order: **EN then ML**
8. **D437 approve-as-subsumed** (its one-round loop lives inside the §4 lifecycle)

---

## 11. Executability additions (agent, 2026-12-14 — no design change, in P1a scope)

- **A. Lifecycle ledger = the state store for §4.** `ch3-film/workflows/LEDGER.md`: one row per workflow file — file · state · gate evidence (validator report · traceability · verdict path) · last transition (date, who). The compiler enforces "RELEASED/VALIDATED only" **by reading the ledger**. The author opens it to see every file's state. A state machine with no state store is a diagram; the ledger makes it executable and auditable.
- **B. T949 as a gate, not a habit.** The RELEASED→author handoff gate includes: *shot file present in the ComfyUI UI dir (`E:\comfyUi_latest\...\user\default\workflows\<group>\`) + Test-Path verified* (12-08 lesson: 5 workflows invisible for exactly this reason).
- **C. Lane type + audio split.** Lane manifest carries `lane_type: comfy-json | wsl-bat | html-render` — non-ComfyUI lanes (exo2ego WSL kit) carry their own assertions (17n+5 frame rule · 56f envelope) instead of being force-fit into ComfyUI checks. Audio: check **CODE** (length/LUFS/clipping/silence/whisper) = kernel `audio\` (generic); check **PARAMETERS** (shot window, LUFS target, language set) = the channel (brief/profile/pack).
- **Role execution note:** roles = responsibilities + gates + file contracts, executed by the agent in sequence — EXCEPT Critic (fresh-context subagent = true context separation) and Author (human, D192). Story Analyst = agent (structuring, not prose; writer model stays prose-only, D412).
