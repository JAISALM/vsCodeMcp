# ARCHITECTURE DIAGRAM — v4 companion (v2, 2026-12-14)

v2 = corrected against the author's review 12-14 14:4x (six disagreements, all settled against the v4 text — see D454).
Mermaid — paste into Lucidchart (Insert → Mermaid). Source of truth: `CHANNEL_ARCHITECTURE_V4.md`.

## 1) SYSTEM MAP — two paths, one gate pipeline

The author's fix, applied: **LANE path** = full lifecycle (a lane is the reusable rig; it must earn RELEASED) · **SHOT path** = compile only, from RELEASED lanes (v4 L78: "The compiler only reads RELEASED lanes"). The Critic sits ON the critical path between Validator PASS and the GPU run (v4 L72).

```mermaid
flowchart TB
    GOAL["Business goal: 5 Jaisal-Cut videos by Mar 2027 + 3 daily channels"]

    subgraph HUMAN["HUMAN LAYER — the Author (never automated)"]
        A1["Creative owner: approves specs, picks, edits (v4 §3)"]
        A2["GPU operator (D192): queues every ComfyUI run"]
        A3["Judge: watches, listens, records verdict (RUN-JUDGED, v4 L73)"]
    end

    subgraph AGENT["AGENT LAYER — roles (v4 §3: one responsibility per role)"]
        R1["Story Analyst (structuring, not prose — D412)"]
        R2["Planner: brief + measurable spec"]
        R3["Builder: modify the reference · assumption log"]
        R4["Validator: pack assertions → 0 errors"]
        R5["CRITIC: fresh-context subagent = true context separation (v4 §11 note)"]
        R6["Compiler: RELEASED lane + shotlist ONLY (v4 L46/L78)"]
        R7["Librarian: ledger · manifest · fixtures · commit (RELEASED gate, v4 L74)"]
    end

    subgraph KERNEL["KERNEL D:\models\vsCodeMcp — code + policy, NO channel content (v4 §2)"]
        K1["v4 policy: §3 roles · §4 lifecycle + BLOCKED · §6 voice · §7 frozen repo map"]
        K2["generic engine (v4 §2: validator/compiler framework, audio step runner) — v0.1 state: audio_check.py done; engine\ split = promotion at P4 (second channel needs it)"]
        K3["project-memory: DECISIONS · boards · CURRENT_TASK (agents forget, files do not)"]
        K4["RAG daily + fetch ladder (research)"]
    end

    subgraph CHANNEL["CHANNEL D:\models\ch3-film — content only (v4 §2)"]
        C1["screenplay\episode1 (40 files)"]
        C2["lanes\ (11) + briefs\ + shots\ (compiler-generated, never hand-edited)"]
        C3["pack\ = CH3 ASSERTIONS + FIXTURES (C0-C5 · H3 chain · bad: keystone-8s + olympic-124 · good: flex6, S1)"]
        C4["audio\: profiles (voice descriptors, v4 §6) + params (24 kHz · -16 LUFS)"]
        C5["capabilities\ (live object_info 6,376 types + model list)"]
        C6["LEDGER.md = the §4 state store (v4 §11-A: the compiler reads STATE from here)"]
    end

    subgraph RUNTIME["RUNTIME — the Author's machine"]
        U1["ComfyUI :8188 · RTX 5090 (E:\comfyUi_latest)"]
        U2["UI dir user\default\workflows — T949 = RELEASED handoff GATE (v4 §11-B)"]
        U3["ffmpeg (D:\ffmpeg)"]
        U4["Resolve (final edit)"]
    end

    subgraph VOICE["VOICE (v4 §6) — data, three paths, one profile per character"]
        V1["EN: H3 in-video native — descriptor stamped VERBATIM by compiler"]
        V2["ML: TTS engine (P3: rvc or seedvc or voicestudio) to wav to H3 mouth regen"]
        V3["Gates: test-line to listen gate to P3 3-shot blind A/B"]
    end

    subgraph LANE["LANE PATH — full lifecycle (v4 §4 table)"]
        R1 --> R2
        A1 -->|"gate to SPECIFIED: author APPROVES measurable requirements (v4 L69)"| R2
        R2 --> R3 --> R4
        R4 -->|0 errors| R5
        R4 -->|FAIL: named (D291) · 3 rounds = stop-the-line (v4 L79)| R3
        R5 -->|gaps = build wrong → REBUILD (not a re-spec)| R3
        R5 -->|traceability clean, no empty rows| A2
        A2 -->|runs on 5090| U1
        U1 -->|output| A3
        A3 -->|verdict GOOD| R7
        A3 -->|verdict BAD = requirements wrong → new spec| R2
        R7 -->|"RELEASED: manifest complete + fixtures updated (v4 L74/L81)"| C2
    end

    subgraph SHOT["SHOT PATH — mechanical compile only"]
        C2 -->|"RELEASED lanes only (v4 L78); state read from LEDGER (v4 §11-A)"| R6
        C4 -->|descriptor stamped verbatim (silent shots exempt)| R6
        R6 -->|shot JSON| C2
        C2 -->|shot validate 0/0 + T949 sync verified| U2
        U2 --> U1
    end

    V1 --> U1
    V2 --> U1
    V3 --> A3
    K1 -.gates every transition.-> R5
    K1 -.gates every transition.-> R6
    C3 --> R4
    C5 --> R4
    K2 --> R4
    K3 --> R7
    R7 --> C6
    U1 --> U3 --> U4
    A3 -->|RELEASED verdict = the goal moves| GOAL
```

## 2) LIFECYCLE STATE MACHINE (v4 L62-63 + L69/L72/L79 — corrected v2)

```mermaid
stateDiagram-v2
    [*] --> BRIEFED: Planner: purpose, success criterion, must-asks answered (v4 L68)
    BRIEFED --> SPECIFIED: AUTHOR approves measurable requirements (v4 L69)
    SPECIFIED --> BUILT: Builder: modify reference, assumption log, no TODOs (v4 L70)
    BUILT --> VALIDATED: Validator: 0 errors vs live snapshot + spec assertions (v4 L71)
    VALIDATED --> REVIEWED: CRITIC fresh-context: traceability no empty rows, gaps empty/accepted (v4 L72)
    REVIEWED --> RUN_JUDGED: AUTHOR runs on 5090 (D192) + verdict recorded (v4 L73)
    RUN_JUDGED --> RELEASED: Librarian: manifest complete, fixtures updated (v4 L74/L81)
    REVIEWED --> BUILT: Critic gaps = build wrong → rebuild (author ruling 12-14)
    RUN_JUDGED --> SPECIFIED: verdict BAD = requirements wrong → author's new spec
    BUILT --> BLOCKED: 3 rounds without pass → stop-the-line + report (v4 L79)
    VALIDATED --> BLOCKED: unanswered question (v4 L63)
    BLOCKED --> BUILT: answer received → resume where it stopped
    RELEASED --> [*]
```

## 3) LEARNING MAP — the AI-architecture concepts this project demonstrates (v2)

| Concept | Where it lives here |
|---|---|
| **Policy vs content separation** | Kernel (rules + generic engine, shared) vs channel repos (content, assertions, fixtures). One-way promotion: channel code goes UP to the kernel only when a 2nd channel needs it identical — ch3's pack stays in ch3 until Ch1/Ch2 pull the generic core up (P4). |
| **CI/CD pipeline with named states** | The §4 state machine: 7 states, each transition has an OWNER and a GATE (v4 L66-74). Nothing reaches the GPU below REVIEWED (v4 L77). |
| **Explicit blocked state** | BLOCKED (v4 L63): an unanswered question or 3 failed rounds parks the item with a report — a pipeline state, not an embarrassment. |
| **Review by a non-author** | Critic = fresh-context subagent on the critical path (v4 L72): never saw the build, cannot rubber-stamp. |
| **Human-in-the-loop gates** | Author owns three transitions: SPECIFIED (L69), RUN-JUDGED (L73), and creative picks (D367). The agent prepares; the human approves and spends the GPU. |
| **Durable state outside the conversation** | LEDGER = the state store that makes the state machine executable (v4 §11-A); DECISIONS = the database. Chat is a scratchpad. |
| **Prompt-as-data contract** | Voice descriptor = stable STRING in YAML (v4 §6), stamped verbatim by the compiler — a compile-time constant, never improvised per-shot. |
| **Resource isolation** | D192: agent never queues GPU work — one VRAM pool, the author's runs must win. |
| **Contract versioning** | `schema_version` additive-only + `kernel.lock` (ch3 pinned to kernel `89e2bbd`). |
| **Fixtures are assertions, not mementos** (author rule 12-14) | A BAD file stays a fixture ONLY if a validator assertion catches the cause: keystone-8s (C0 ✓), olympic-124 (C0+G4 ✓, rebuilt as `pack\fixtures\olympic_pre_fix_c0_124.json`). A file that validates fine but looks bad is an output-quality lesson (v4 L82) → archive it, or add the rule + assertion that would catch it. |
| **Static validity ≠ output quality** | The validator proves the graph is valid (v4 L82); whether it looks right is the author's RUN-JUDGED step — two different gates, never conflated. |

## 4) Corrections applied in v2 (author's review 12-14 14:4x — all settled against v4 text)

1. **Compiler timing** — v1 drew Validator→Compiler directly. v4 L78 = RELEASED lanes only (L46: "released lane + shotlist.json"). Fixed: two paths; compiler reads RELEASED state from the LEDGER.
2. **Critic wiring** — v1 had it only pointing at the ledger. v4 L72 = the REVIEWED gate owner, between VALIDATED and RUN-JUDGED. Fixed: on the critical path; gaps → BUILT (rebuild), not re-spec.
3. **Pack location** — v1 mislabeled ch3-pack as kernel. v4 L24/L25/L122/L140: generic framework = kernel `engine\`; ch3 assertions + fixtures = channel `pack\`. Implementation was already correct (pack in `ch3-film\pack\`); the diagram is fixed. Open: when to do the kernel `engine\` split — now vs P4 promotion (author's call, D454).
4. **Section numbers** — roles = §3 (not §10), voice = §6 (not §8). Fixed throughout.
5. **State machine** — author approval at SPECIFIED (L69) ✓ · Critic gaps → BUILT ✓ · BLOCKED state added (L63/L79) ✓.
6. **Fixture rule** — assertion-caught fixtures only; olympic pre-fix rebuilt as a real fixture (C0+G4 verified FAIL on it); everything else that "validates fine but looks bad" = archive, not fixture.
