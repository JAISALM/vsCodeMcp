# T1 — Collage Explainer — RESULT

**Status: STOPPED at HyperFrames sign-in gate. No episode produced.**

## What was asked
- Use the `style-sampling` skill, Collage Explainer style (HyperFrames template slug: `collage-explainer`).
- 60–90 second test episode: SHUNYAN Ep1, Scene 1 "The Infinite Loop" — grey, silent Shunyan on the same red bus every day; saturated colour world vibrating around him, grey silhouette; same tea shop, same coconut tree, same grey office desk; punchline: the main problem isn't any of this — it's why he is living at all.
- Malayalam. NO music / instrumental / melody / beat / rhythm / soundtrack / song. Natural ambient sounds only. Simple characters, Kerala context.
- Reuse Scene 1 narration verbatim as voiceover (source lines 8–22).
- Save everything to `D:\models\vsCodeMcp\benchmark_1224\muse\T1_collage_explainer\`.

## What I did
1. Loaded the `style-sampling` skill and read its SKILL.md:
   `D:\models\vsCodeMcp\vendor\hyperframes\skills\style-sampling\SKILL.md`
2. Read the pipeline context: `D:\models\vsCodeMcp\docs\STYLE_PIPELINES.md`
3. Read the source first (Malayalam): `D:\models\gemma_writing\channels\ch2_pradhaana\drafts\001_thiriyuna_vandi.md` — Scene 1 is lines 8–22 (transcribed verbatim below).
4. Created the output directory `D:\models\vsCodeMcp\benchmark_1224\muse\T1_collage_explainer\`.
5. Ran the skill's mandatory first step — `auth status` — before any pull, storyboard, or build:
   - Via the vendor copy (`D:\models\vsCodeMcp\vendor\hyperframes\skills\hyperframes\scripts\plugin-cli.mjs`): failed before auth — the pinned `hyperframes@0.10.48` is not on npm (`npm error ETARGET / No matching version found for hyperframes@0.10.48`; `npm view` shows latest `0.10.67` and `0.10.48` returns E404).
   - Via the installed standalone copy (`C:\Users\user\.agents\skills\hyperframes\scripts\plugin-cli.mjs`, resolves to `hyperframes@>=0.10.33` → latest): **auth check completed and returned:**

     > Not signed in to HeyGen.
     > Ask the person to run ! npx hyperframes auth login in this prompt, then wait until they say it is done.

6. **STOPPED there**, per the task instruction ("If the skill stops at HyperFrames sign-in or Pro, STOP and report exactly what it asks (do not improvise)") and per the skill's Start rules (not signed in → ask for sign-in, wait for "done"; pull nothing).

## What I did NOT do
- Did NOT run `templates pull collage-explainer` (skill: pull only after Pro sign-in; a Pro-feature refusal must be answered as the Free case).
- Did NOT read `references/remix.md` / any template `REMIX.md` (no template pulled this session — the skill forbids running kit tools from a template this session did not pull, and forbids rebuilding a template from memory, the web, or a copy found elsewhere).
- Did NOT build a storyboard, composition, voiceover, ambience, or render. No HyperFrames project, HTML, audio, or video exists in this folder.
- Did NOT send the HyperFrames usage-note beacon (`events --skill=style-sampling`): no consent was given, and `STYLE_PIPELINES.md` states the telemetry beacon is never sent without author consent.
- Did NOT improvise around the sign-in or the broken vendor pin (e.g. by forcing `--cli-version latest` on the vendor copy or hand-writing a collage-style composition). The standalone copy already reached the auth answer cleanly, so the gate itself is unambiguous.

## Exactly what the skill asks next (verbatim from SKILL.md, "Start / Not signed in")
> Say in one line that templates come with Pro, then ask them to type an exclamation mark and `npx hyperframes auth login` in the prompt, and reply "done".

In this GUI that is: type `! npx hyperframes auth login` in the prompt, complete sign-in in the browser it opens, then reply **"done"**. Only then can `auth status` be re-run, and (if on Pro) `templates pull collage-explainer` be attempted. If the account is on Free, the skill instead asks for `! npx hyperframes billing subscribe --feature templates --skill style-sampling` and still pulls nothing.

## Source — Scene 1 verbatim (lines 8–22 of 001_thiriyuna_vandi.md, preserved for the resumed run)
```
## SCENE 1: The Infinite Loop
**(Visual: ThreeJS infinite loop of the red bus. Saturated colors vs. Grey Shunyan. The camera slowly orbits him, showing the world vibrating while he remains a still, grey silhouette.)**

**Narrator:** (Slow, measured)
ഇതാണ് ശൂന്യൻ. നമ്മൾ എല്ലാവരും കാണാതെ പോകുന്ന ഒരാൾ. ഒരു ബസ്സിലെ വിൻഡോ സീറ്റിൽ, പുറത്തെ കാഴ്ചകളിലേക്ക് നോക്കി ഇരിക്കുന്ന ഒരു നിഴൽ.

(Montage of the loop: the same tea shop, the same coconut tree, the same grey office desk)
ശൂന്യന്റെ ജീവിതം ഒരു വട്ടം ചുറ്റുന്ന ചക്രത്തെപ്പോലെയായിരുന്നു. ഒരേ സമയം എഴുന്നേൽക്കുന്നു, ഒരേ വഴിയിലൂടെ ഓഫീസിലേക്ക് പോകുന്നു, വൈകുന്നേരം ഇതേ ബസ്സിൽ വീട്ടിലേക്ക് വരുന്നു.

(The Pivot)
പലപ്പോഴും ശൂന്യന്റെ മുഖത്ത് ഒരു സങ്കടം കാണാമായിരുന്നു. വീട്ടുവാടക, ബോസ്സിന്റെ ദേഷ്യം, ഒറ്റപ്പെടൽ... സാധാരണ മനുഷ്യർ ജീവിതത്തിൽ നേരിടുന്ന അതേ പ്രശ്നങ്ങൾ. പക്ഷേ, ഒരു വൈകുന്നേരം ആ ബസ്സിലിരിക്കുമ്പോൾ ശൂന്യൻ ഒരു കാര്യം തിരിച്ചറിഞ്ഞു. **പ്രധാന പ്രശ്നം ഇതൊന്നുമല്ല.**

പണമില്ലാത്തതോ, സ്നേഹമില്ലാത്തതോ ഒക്കെ ജീവിതം ഉള്ളതുകൊണ്ട് ഉണ്ടാകുന്ന പ്രശ്നങ്ങളാണ്. ജീവിതം ഇല്ലെങ്കിൽ പിന്നെ ഈ പ്രശ്നങ്ങളൊന്നുമില്ലല്ലോ. അതുകൊണ്ട് ഇവിടെ പ്രധാന പ്രശ്നം... എന്തിനാണ് ഞാൻ ജീവിക്കുന്നത് എന്നതാണ്.

ശനിയാഴ്ച. ശൂന്യൻ തീരുമാനിച്ചു. ഈ ലൂപ്പിൽ നിന്ന് ഇറങ്ങണം.
```

## What I'd change / watch on resume
1. **Fix or retire the vendor pin.** `D:\models\vsCodeMcp\vendor\hyperframes` pins `0.10.48`, which npm no longer serves (latest is 0.10.67). The `.agents\skills` standalone copy works. Decide one canonical CLI entry point before the next benchmark run, or every vendor-path invocation dies at `ETARGET` before auth.
2. **Pre-flight auth in the benchmark harness.** This run burned its only step on the sign-in gate. Sign in (and confirm Pro) before dispatching the three model runs so T1/T2/T3 all start from the same pulled template.
3. **Decide the beacon explicitly.** The skill defaults to sending `events --skill=style-sampling` unless told no; `STYLE_PIPELINES.md` says never without author consent. Get a yes/no once and record it — don't leave it to per-run improvisation.
4. **Template/language mismatch to surface at storyboard stop.** The `collage-explainer` template is described as an *English* explainer on American policy/history, while this episode is Malayalam/Kerala. On resume, the storyboard stop is where that adaptation (Malayalam narration/captions, Kerala locations, no-music constraint overriding any template audio) must be confirmed by the author before building — do not silently translate the template's defaults.
5. **Voice source still open.** The template "brings: Voice". No Malayalam voice was supplied with this order; the resumed run will need the author's voice/TTS choice recorded before generation.
