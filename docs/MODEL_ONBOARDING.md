# Onboarding a New Local Model into DSH — Runbook

Standardizes the **five-piece kit** every local model needs, and how the pieces
connect. Verified against the live machine state as of 2026-12-05.

---

## 1. The five-piece kit

| # | Piece | Where | Who writes it |
|---|---|---|---|
| 1 | Model file | `C:\models\<family>\...` (or `D:\models\...`) | author download |
| 2 | Bat file | `D:\models\<family>\start_<name>_<port>.bat` | agent, author's style |
| 3 | API key | DSH web **Models page** (credentials service) | author (one field) |
| 4 | Profile entry | `C:\Users\user\.dsh\profiles\web\cordis.patch.yml` | agent, add-only |
| 5 | (optional) user env var | HKCU\Environment, `<PROVIDER>_LOCAL_KEY` | belt-and-braces |

### How the bat and DSH connect (the chain)

```
author double-clicks bat
   -> engine process starts, listens on :PORT, holds --api-key <value>
DSH profile entry (cordis.patch.yml, llm-pi-ai block)
   -> provider route: baseURL http://localhost:PORT/v1 + apiKeyEnv <NAME>
DSH Models page (web) — writes the key value into DSH's CREDENTIALS SERVICE
chat request
   -> DSH resolves the route -> HTTP to :PORT with Authorization: Bearer <key>
```

**Gotcha (learned 2026-12-05, basalt):** a key set ONLY as a raw Windows env var
may be invisible to an already-running DSH GUI ("no credential for provider
route ... which is not set"). The **Models page is the canonical path** — it
writes the credentials service directly, live, no restart. The env var is a
backup for fresh processes only.

---

## 2. Port map (one model per port, 32 GB card)

| Port | Provider (profile id) | Model | Bat |
|---|---|---|---|
| 8100 | qwen-local | Qwen3.8 27B MTP Q4_K_M (llama.cpp) | `D:\models\qwen\Qwen3.8-27B-MTP.bat` |
| 8101 | writing-muse | Muse-Glimmer 30B heretic (260K ctx) | `D:\models\Writing\...` |
| 8102 | writing-qwen3 | Qwen3 32B Uncensored | `D:\models\Writing\...` |
| 8103 | writing-dolphin | Dolphin Mistral 24B Venice | `D:\models\Writing\...` |
| 8104 | inkling-3d | Inkling 2 Mini (UD-Q8_K_XL) | `D:\models\inkling\start_inkling_8104.bat` |
| 8105 | writing-qwen3vl | Qwen3-VL 32B ultra-uncensored | `D:\models\Writing\...` |
| 8106 | writing-gemma4 | Gemma4-31B-QAT HauhauCS | `D:\models\Writing\...` |
| 8107 | writing-ortenzya | Ortenzya 31B | `D:\models\Writing\...` |
| 8108 | heretic-analysis | Heretic abliterated 27B Q4_K_M | `D:\models\qwen\start_heretic_8108.bat` |
| 8110 | qwen4-uncensored | Qwen4-35B-A3B Heretic Q5_K_M GGUF | `D:\models\qwen\qwen4\start_qwen4_8110.bat` |
| 8112 | qwen4-basalt | Qwen4-35B-A3B NVFP4 (basalt main build) | `D:\basalt\start_basalt_8112.bat` |
| 8188 | — | ComfyUI (always live, NEVER touch) | — |

Free next ports: 8111, 8113+. **ONE QWEN AT A TIME** — close the other Qwen bat
before starting a new one (32 GB VRAM). ComfyUI (8188) can stay running.

**Model placement rule (author, 2026-12-07): frequently used models on SSD
(D/E) for speed; cold/archive files on F (HDD).** `Inkling-2-Mini-UD-Q8_K_XL.gguf`
(21.3 GB) moved F: → `D:\models\inkling\` on 2026-12-07 (verified 21.3 GB on D,
F: cleared); bat `set MODEL` + cordis yml `id` updated to the D path, and the
yml entry corrected to match the bat's reality (name = UD-Q8_K_XL, ctx 131072,
text-only — no mmproj).

### Uncensored models + thinking level (2026-12-07, author turn 889)

- **The uncensored model we use = `heretic-analysis` @8108** = **Qwen 3.8 27B
  Heretic abliterated uncensored** (file `D:\models\qwen\RVN-Q4_K_M-mtp.gguf`,
  Q4_K_M + MTP, vision via `--mmproj mmproj-BF16.gguf`). Second uncensored
  option = `qwen4-uncensored` @8110 (Qwen4-35B-A3B Heretic Q5_K_M, synthetic0x).
- **The active default brain is NOT the uncensored one** — the profile's
  `agent-default-model` block points at `qwen-local` @8100 = Qwen3.8-27B
  **NVFP4-MTP-LOW** (plain/censored base). The heretic is the uncensored
  dropdown entry we swap to.
- **Thinking level = HIGH** (author decision 2026-12-07, turn 889; mechanism
  clarified turn 891 from the DSH source at `D:\dsh`) — two places, both in the
  harness: (1) **`cordis.patch.yml` per-model `reasoningEfforts` field** = what
  DECLARES the levels a model offers + the wire value each maps to
  (e.g. `reasoningEfforts: { 'off': null, high: 'high' }`); (2) **DSH web GUI
  thinking-level selector** (code name `reasoningEffort` / the
  `thinking_level_switch` control, per model — the same area the model is
  picked in) = where the author PICKS high. **DONE (turn 892):** `reasoningEfforts:
  { 'off': null, high: 'high' }` added to the `heretic-analysis` model entry
  (add-only; pyyaml-validated — all 11 providers intact). **GOTCHA:** the
  `off` key MUST be quoted (`'off'`) — unquoted, YAML 1.1 parses it as the
  boolean `false` and the level map breaks. Author flow: re-run the DSH bat →
  profile reloads → the thinking-level selector offers `off` / `high` for the
  heretic entry (per-model — visible when the heretic model is picked) → pick
  **high**. **NO Hugging Face download needed** — no separate "high-thinking"
  model file exists; thinking is a mode of the same model we already have (both
  the :8100 NVFP4-MTP-LOW brain and the :8108 heretic carry it; abliteration
  only removed the refusal direction). Reality check: local llama.cpp models
  are also template-driven (Qwen3.8 thinks by default) — the declaration makes
  the level available/selectable in DSH.
- **Usage flow**: `D:\models\qwen\swap_to_heretic.bat` (stops :8100 → starts
  :8108 → DSH chat drops, expected; the bat health-checks :8108 before
  reporting ready) → pick the heretic model in the DSH dropdown → back with
  `swap_to_qwen.bat`. Run BETWEEN tasks, not mid-conversation.

---

## 3. Bat file template (author's style)

```bat
@echo off
REM ============================================================
REM  <ENGINE> - <MODEL SHORT NAME> @ <PORT>
REM  engine : <engine path + version>
REM  model  : <model path> (<size>)
REM
REM  rules  : one Qwen at a time - close the other Qwen bats first
REM           <flag> = <what it does>
REM ============================================================

set ENGINE=<engine root>          REM ROOT dir, not the bin/ subdir
set MODEL=<full model path>
set PORT=<port>
set KEY=<provider-key-value>
set PY=<python exe, if the engine takes --python>

if not exist "<engine exe path>" (
    echo [ERROR] engine not found: <engine exe path>
    goto :end
)
if not exist "%MODEL%" (
    echo [ERROR] model not found: %MODEL%
    goto :end
)

echo.
echo  ======================================================
echo   <ENGINE> - <MODEL SHORT NAME> @ %PORT%
echo  ======================================================
echo.

"<engine exe>" <subcommand> "%MODEL%" --port %PORT% [flags] --api-key %KEY% [--python "%PY%"]

:end
pause
```

Notes:
- **Engine-root contract:** if the guard/serve use `%ENGINE%\bin\<exe>`, set
  `ENGINE` to the ROOT (the release layout `<root>\bin\<exe>`). Never point it
  at `bin/` itself (doubles to `bin\bin` — 2026-12-05 gotcha).
- Keep the header comment block + `pause` — the author reads the bat before
  double-clicking.
- llama.cpp bats may carry `--mmproj <vision.gguf>` (vision is a separate
  file there); the basalt `.basalt` pack has vision + drafters INSIDE.
- Engine-specific flags live in the header comments so the author can tune them.

---

## 4. Profile entry template (add-only)

File: `C:\Users\user\.dsh\profiles\web\cordis.patch.yml`, inside the
`llm-pi-ai` config → `providers:` block. **Rules: re-read the file immediately
before editing (DSH may have rewritten it); add a new block only; every other
byte stays identical; the `agent-default-model` entry at the bottom is
DSH-owned — never edit it.**

```yaml
      # <one-line description> @<port> - run <bat path> first.
      <provider-id>:
        displayName: <human name>
        api: openai-completions
        baseURL: http://localhost:<port>/v1
        apiKeyEnv: <PROVIDER>_LOCAL_KEY
        models:
          - id: <full model file path — this is what shows in the dropdown>
            name: <short display name>
            contextWindow: <engine's actual max ctx>
            maxTokens: 32768
            input: [ text, image ]      REM drop "image" if no vision
```

`<provider-id>` becomes the route name; `<PROVIDER>_LOCAL_KEY` is the env-var
NAME whose value the Models page stores.

---

## 5. Onboarding checklist (in order)

1. **Model file** in place (`C:\models\<family>\...`).
2. **Pick a free port** from the map; note it for all next steps.
3. **Bat file** from the template (engine exe path verified to exist).
4. **Run the bat** → wait for the engine's `ready` / `listening` line.
5. **Profile entry** added (re-read first, parse-verify, other entries untouched).
6. **Models page (DSH web)** → set the API key for the new provider route.
   This is what the chat side actually resolves — the env var alone may not
   reach an already-running GUI.
7. **Verify end-to-end:**
   - engine alive: `Get-Process` + `netstat -ano | findstr :<port>`
   - HTTP: `Invoke-WebRequest http://127.0.0.1:<port>/ -Headers @{Authorization="Bearer <key>"}`
   - chat: pick the model in the dropdown, send a test message.
8. **Memory + commit** (`commit_md.ps1`) — bat path, port, flags, engine quirks.

---

## 6. Engine quirks (known)

- **basalt (main build, @8112):** engine at `D:\basalt\basalt-main\bin\basalt.exe`
  (v0.6.2 prebuilt stays at `D:\basalt\basalt-v0.6.2...` for older packs).
  `serve` needs **Python 3.12+** (`--python C:\Users\user\AppData\Local\Programs\Python\Python312\python.exe`).
  The `.basalt` pack is self-contained (vision tower + DFlash2 drafter inside).
  Flags: `--kv int8|fp16`, `--max-context N`, `--vision off|dynamic|gpu#`,
  `--api-key` (command line only), `--spec` (draft tokens).
  Stats endpoint: `http://127.0.0.1:8112/` (needs the key). Banner legend:
  `pp=prompt read tg=generation c=cached acc=drafts accepted hit=expert cache
  pcie=routed experts over PCIe`.
- **llama.cpp (@8100/8108/8110):** vision = separate `--mmproj` file; MTP/spec
  via `--spec-type draft-mtp` + separate mtp file (8110).
- **Keys are command-line-only for basalt** (`--api-key`), but DSH still
  needs the value via the Models page for its own route.
