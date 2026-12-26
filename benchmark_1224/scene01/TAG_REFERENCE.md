# VoiceStudio / OmniVoice — Tag Reference (verified from source, 2026-12-25)

Source of truth: `backend/services/ssml_lite.py` + `omnivoice/utils/text.py`
+ `backend/api/routers/generation.py` in the VoiceStudio project checkout.
Tags are NEVER spoken aloud. All tags are case-insensitive.

## 1. App-parsed: [pause] — the only tag the single `/generate` call parses

Syntax: `[pause]` · `[pause 250ms]` · `[pause 1s]` · `[pause 300]` (bare number = ms)
- Bare `[pause]` = **350 ms** (`PAUSE_DEFAULT_MS`). Max clamp: **10,000 ms**.
- Consecutive markers sum (clamped). Leading marker = leading silence.
- **Mechanism:** the text is split into spans; each span is generated
  SEPARATELY; silence of N ms is stitched between spans (`generation.py`
  `_render_with_pauses` → `parse_pause_markers`). No model change needed.
- ⚠️ Each span is an independent generation. Short spans sound disjoint
  ("cuts"). Keep spans >= 1 full sentence.

## 2. Model control tokens (passed through; the model interprets them)

Multipliers below match the app's longform constants exactly
(`ssml_lite.py`: SLOW_SPEED=0.85, FAST_SPEED=1.15, EMPHASIS_SPEED=0.92).

| Tag | Effect |
|---|---|
| `[slow]...[/slow]` | x0.85 speed (relative to base `speed`) |
| `[fast]...[/fast]` | x1.15 speed (relative to base `speed`) |
| `[emphasis]...[/emphasis]` | x0.92 speed + emphasis flag |
| `[spell]...[/spell]` | spell the run letter-by-letter (chars spaced: "USA" -> "U S A") |

Rules (ssml_lite semantics): tags nest, **innermost wins**; an **unclosed**
tag applies to the end of the line; a stray close tag is ignored; markers
are stripped from the spoken text. In longform/audiobook renders the app
pre-splits these into speed segments; in single `/generate` the model
applies them directly.

⚠️ Multipliers are RELATIVE: at base speed 0.85, `[slow]` = 0.85 x 0.85
= 0.7225 effective. Stacking `[slow]` on a slow base overshoots.

## 3. Model event tokens (passed through; render as audible sounds)

Verified working 2026-12-09 (helper `voice_script_rain_house.md`):
`[laughter]`, `[sigh]`, `[confirmation-en]`, `[question-en]`,
`[question-ah]`, `[question-oh]`, `[question-ei]`, `[question-yi]`,
`[surprise-ah]`, `[surprise-oh]`, `[surprise-wa]`, `[surprise-yo]`,
`[dissatisfaction-hnn]`.
⚠️ They render as AUDIBLE sounds, not intonation. Avoid in narration
unless the sound itself is wanted (Claude 05_NARRATION_SPEC: AVOID).

## 4. Pronunciation

- `[[respelling]]` — inline respelling override for a word.
- Pronunciation lexicon (per-project): word -> respelling, applied as pure
  text substitution before synthesis. IPA/CMU rows save but are NOT yet
  lowered to engine markup (Phase 2).

## 5. DOES NOT WORK (do not use)

- `[breath]` — CosyVoice 3 only.
- `[emotion:TEXT]` — not supported.
- `[voice:NAME]` — Audiobook/Stories tabs only, not `/generate`.

## 6. Other delivery levers (not tags)

- `instruct` (free text): e.g. "calm curious storyteller, warm, intimate".
  Performance direction; the reference clip's delivery is the stronger
  signal (zero-shot cloning mirrors the reference).
- `speed` (base, 0.5-2.0), `num_step` (16 draft / 32 quality),
  `profile_id` (clone identity), `language` (always pass `ml` explicitly
  for Malayalam, never "Auto").

## Empirical results, Scene 1 L01 (calm clone 2796c10e, speed 0.85, steps 32)

| Variant | Stops | Pitch range | Duration | Pace |
|---|---|---|---|---|
| Plain text | 0 | 5.3 st | 9.35 s | 1.82 w/s |
| + `[emphasis]` on final word only | 0 | 4.1 st (narrower) | 10.74 s | 1.58 w/s |
| + `[slow]` last sentence | 0 | 5.7 st | 11.83 s | 1.44 w/s |
| + `[pause 250ms]` x2 | 0 | 9.1 st | 12.26 s | 1.39 w/s |

Findings: the full set widens pitch toward South Toons (~11 st) with ZERO
hard stops at -50 dB; 250 ms pauses did not create digital-silence cuts.
The slowness is the relative [slow] multiplier, fixable post-generation
with `atempo=1.10` (~1.53 w/s) without touching notation.
