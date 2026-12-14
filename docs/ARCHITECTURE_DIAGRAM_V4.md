# ARCHITECTURE DIAGRAM — v4 companion (2026-12-14, for author's AI-architecture study)

Two diagrams (mermaid — paste directly into Lucidchart: Insert → Mermaid) + the learning map.
Source of truth remains `CHANNEL_ARCHITECTURE_V4.md`; this file is the visual companion.

## 1) SYSTEM MAP (who does what, where, and what flows where)

```mermaid
flowchart TB
    GOAL["Business goal (career-critical)<br/>5 Jaisal-Cut videos by Mar 2027<br/>+ 3 daily content channels"]

    subgraph HUMAN["HUMAN LAYER — the Author (never automated)"]
        A1["Creative owner: picks, edits, judges"]
        A2["GPU operator (D192): queues every ComfyUI run"]
        A3["Quality gate: watches, listens, approves"]
    end

    subgraph AGENT["AGENT LAYER — roles (v4 section 10)"]
        R1["Story Analyst<br/>screenplay to shots"]
        R2["Planner<br/>shot to brief + spec"]
        R3["Builder<br/>spec to workflow JSON"]
        R4["Validator<br/>ch3-pack checks G1-G8 + C0-C5"]
        R5["Critic<br/>FRESH-CONTEXT subagent (never rubber-stamps)"]
        R6["Compiler<br/>lane + spec to final shot, descriptor stamped"]
        R7["Librarian<br/>memory, ledger, commits"]
    end

    subgraph KERNEL["KERNEL — D:\models\vsCodeMcp (code + policy only, shared by all channels)"]
        K1["v4 policy: roles, states, gates"]
        K2["ch3-pack: validate.py, compile_shot.py, fixers"]
        K3["audio_check.py (EBU R128 loudness gate)"]
        K4["project-memory: DECISIONS, boards, CURRENT_TASK<br/>(source of truth — agents forget, files do not)"]
        K5["RAG daily + fetch ladder (research)"]
    end

    subgraph CHANNEL["CHANNEL — D:\models\ch3-film (content only)"]
        C1["screenplay\episode1 (40 files)"]
        C2["briefs + lanes (11) + shots"]
        C3["audio: profiles (voice descriptors) + params (24 kHz, -16 LUFS)"]
        C4["capabilities: live object_info (6,376 node types) + model list"]
        C5["LEDGER.md (lifecycle state store)"]
    end

    subgraph RUNTIME["RUNTIME — the Author's machine"]
        U1["ComfyUI :8188 on RTX 5090 (E:\comfyUi_latest)"]
        U2["UI dir user\default\workflows (T949: every shot must exist here)"]
        U3["ffmpeg (D:\ffmpeg)"]
        U4["Resolve (final edit)"]
    end

    subgraph VOICE["VOICE (v4 section 8)"]
        V1["EN: H3 in-video native — voice = descriptor string stamped by compiler"]
        V2["ML: TTS engine (P3: rvc or seedvc or voicestudio) to wav to H3 mouth regen"]
        V3["Gate: 3-shot blind A/B + author listen gate"]
    end

    GOAL --> A1
    A1 -->|brief + picks| R1
    R1 --> R2 --> R3 --> R4
    R4 -->|PASS 0/0| R6
    R4 -->|FAIL: name it (D291)| R3
    C2 --> R3
    C3 --> R6
    C4 --> R4
    K1 -.policy.-> R1
    K1 -.policy.-> R5
    K2 --> R4
    K3 --> V3
    R7 --> K4
    R6 -->|shot JSON + T949 UI sync| U2
    U2 --> U1
    A2 -->|QUEUES (agent never runs GPU)| U1
    V1 --> U1
    V2 --> U1
    U1 -->|mp4 + native audio| A3
    U1 --> U3 --> U4
    A3 -->|review verdict| C5
    R5 -->|fresh-eyes review| C5
    A3 -->|approve: RELEASED| GOAL
```

## 2) LIFECYCLE STATE MACHINE (v4 §4 — the gate pipeline)

```mermaid
stateDiagram-v2
    [*] --> BRIEFED: author asks for a shot
    BRIEFED --> SPECIFIED: brief + spec JSON (Planner)
    SPECIFIED --> BUILT: workflow JSON (Builder)
    BUILT --> VALIDATED: ch3-pack PASS 0/0 (Validator)
    BUILT --> BUILT: FAIL: named (D291) -> fix -> retry (max 3)
    VALIDATED --> REVIEWED: author review + fresh-context Critic
    REVIEWED --> RUN_JUDGED: author runs on 5090 (D192) + judges
    REVIEWED --> SPECIFIED: verdict BAD -> new spec (old file stays as fixture)
    RUN_JUDGED --> RELEASED: verdict GOOD -> compiler-eligible
    RUN_JUDGED --> SPECIFIED: verdict BAD -> new spec
    RELEASED --> [*]
```

## 3) LEARNING MAP — the AI-architecture concepts this project actually demonstrates

| Concept in industry terms | Where it lives here |
|---|---|
| **Policy vs content separation** (framework vs app) | Kernel (code+rules, shared) vs channel repos (content). One-way promotion: channel may promote code UP only when a 2nd channel needs it identical — prevents one show from silently rewriting shared rules. |
| **CI/CD pipeline** | The state machine: each state = a stage, each transition = a test that must pass. Nothing "gets built" without its gate; a FAIL is data (named, D291), not a shrug. |
| **Test isolation / code review by a non-author** | The Critic = fresh-context subagent: it never saw the build, so it cannot rubber-stamp. Same idea as a reviewer who didn't write the PR. |
| **Human-in-the-loop (HITL) gates** | Author = the two gates automation must not cross: creative pick (D367) and GPU run (D192). The agent prepares; the human decides and spends the resource. |
| **Durable state outside the conversation** | LEDGER.md + project-memory/DECISIONS.md: the chat is a scratchpad, the files are the database. Any new session reads the files, not the chat. |
| **Prompt-as-data contract** | Voice descriptor = a stable STRING in a YAML, stamped verbatim by the compiler at build time (like a compile-time constant), never improvised per-shot. |
| **Resource isolation** | Agent never queues GPU work (D192): agent jobs would compete with the author's runs on one VRAM pool. Same reason a CI worker doesn't share a GPU with interactive work without a queue. |
| **Contract versioning** | `schema_version` on every stable file; additive changes only; `kernel.lock` pins which kernel revision a channel was validated against. |
| **Fixture-based regression testing** | The BAD files are kept ON PURPOSE (keystone-8s, olympic-5s) — known-fail inputs that prove the validator still catches the bug class. |
