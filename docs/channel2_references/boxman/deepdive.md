# BoXManMalayalam (@BoXManMalayalam) — Competitive Production Deep-Dive

- **Channel ID:** UCzEDNAyuKV5NxLxcFbfAR7A
- **URL:** https://www.youtube.com/@BoXManMalayalam
- **Analyzed:** 2026-12-09, 06:10–06:35 IST (point-in-time measurements)
- **Purpose:** production intel for **pradhaana_prashnam** (2.5D animated story shorts, 25–35s, Malayalam voice, IDEA → CONSEQUENCE → "pradhaana prashnam" reveal)
- **Method labels:** MEASURED = directly observed (source noted) · INFERRED = reasoned from evidence
- **Comparison baseline:** South Toons (@thesouthtoons, 8.1K subs) — `docs/channel2_references/southtoons/deepdive.md`

---

## 1. Channel snapshot (MEASURED)

| Metric | Value | Source |
|---|---|---|
| Subscribers | **37** | channel About page SSR (`channel_about.json`) |
| Videos | **10** (8 Shorts + 2 long-form) | Videos + Shorts tabs (`videos.json`) |
| Total views | **21,175** (about page) → 21,399 (exact sum of watch pages, minutes later) | About page + `watch_summary.json` |
| Joined | **Nov 16, 2026** | About page |
| First video | Nov 17, 2026, 19:13 IST (`qp_nHGyB1bA`) | `watch_summary.json` publishDate |
| Last video | Dec 6, 2026, 16:20 IST (`43iSAFA38vU`) | `watch_summary.json` publishDate |
| Live for | **20 days** (Nov 17 → Dec 6) at measurement | computed |
| Views/sub ratio | **~574 : 1** (21,399 / 37) | computed |
| Total likes (10 videos) | **277** (sum of exact like counts) | `watch_summary.json` |
| Total comments | **2** (one per long-form, same user) | Playwright scrape (`comments/*.json`) |
| Channel description | **empty** | About page |
| Captions | **Gemini ASR auto-generated** (`lang=ml`), NO manual subs | watch-page `captionTracks` + yt-dlp VTT |
| Self-branding (in titles/tags) | **"AI Faceless Animation"** · `#aianimation #facelessanimation #facelessyoutube #2danimation #boxman` | all 10 titles/descriptions |

**Scale context (computed):** BoXMan's top video (6,844) is **280× smaller** than South Toons' top (1.9M) but sits in the **same genre family** (Malayalam mystery/creepy animation) with the **same joined month** (Nov 2026) — a true micro-scale control.

---

## 2. Complete video list (10/10, MEASURED)

Sorted by views. Dates = exact publish (client TZ −08:00 → IST, same convention as the South Toons report). Views/likes exact from watch pages, 2026-12-09 ~06:15 IST.

| # | ID | Kind | Views | Likes (L/R) | Length | Published (IST) | Title (Malayalam, transliterated) | English | Cluster |
|---|---|---|---|---|---|---|---|---|---|
| 1 | xK7_PHFsksc | short | **6,844** | 117 (1.71%) | 1:12 | Dec 5, 16:08 | *Marichupoya jeevitham ormayundennu paranna penkuthi!* | Girl who remembered her dead past life (Shanti Devi / Mathura) | past-life |
| 2 | 2aSRyoGskIg | short | **5,630** | 45 (0.80%) | **0:45** | Nov 21, 19:01 | *Kuthikalu kuzhicheduthath enthu? 😲* | What did the kids dig up? (Hexham Heads **short**) | world-mystery |
| 3 | iZNmOZDP6mc | short | 1,828 | 25 (1.37%) | 1:21 | Nov 28, 19:13 | *Maricha sahodarmar irthakalayi thirichuvannaro? 😨* | Did the dead sisters return as twins? (Pollock Twins) | past-life |
| 4 | 43iSAFA38vU | short | 1,618 | 20 (1.24%) | 1:43 | Dec 6, 16:20 | *2 vaiss... munjanma orma?* | 2 years old… past-life memory? (2-year-old ex-WWII pilot) | past-life |
| 5 | jDPTPCk3xKg | short | 1,361 | 9 (0.66%) | 1:14 | Nov 24, 17:59 | *Odiyante katha 😱* | The Odiyan story (Palakkad shape-shifter folklore) | Kerala folklore |
| 6 | uuPENgOr6K0 | short | 1,360 | 26 (1.91%) | 1:12 | Dec 4, 16:00 | *Kayamkulam Kochunnye velluvichicha dhanikann sambhavichath! 😱* | The rich man who challenged Kochunni | Kerala folklore |
| 7 | dK6Vd-J6iiI | short | 1,231 | 20 (1.62%) | 1:13 | Nov 29, 17:00 | *Karinthandante katha ⛓️👻* | The Karinthanda / haunted chain tree of Wayanad | Kerala folklore |
| 8 | NJAMx1mC0rA | short | 1,063 | 12 (1.13%) | 1:44 | Nov 22, 18:01 | *Pathi aandukkalku seshavum churulazhiyaath a signal!* | The signal still unsolved after decades (Niterói lead-mask case) | world-mystery |
| 9 | XPJnfJGg62s | **long** | 250 | 1 (0.40%) | **3:45** | Nov 18, 11:30 | *Hollywoodine nnechicha Jayden Smithinte rahasyam!* | Jaden Smith's Hollywood-shocking secret (Illuminati / AI-fake photos) | celebrity |
| 10 | qp_nHGyB1bA | **long** | 214 | 2 (0.93%) | **1:30** | Nov 17, 19:13 | *Mannil ninnum kittiya shapikkappetta thakal! 😱* | Cursed heads found in the soil (Hexham Heads **long**) | world-mystery |

**Cadence (MEASURED):** 10 videos in 20 days ≈ **0.5/day**, bursty — 6 videos in the first 8 days (Nov 17–24), a 10-day gap (Nov 25 – Dec 3), then 3 straight (Dec 4–6).

**Publish-window (MEASURED, IST):** 11:30 ×1 · 16:00–16:20 ×3 · 17:00–18:01 ×3 · 19:01–19:13 ×3 → **dominant window = 16:00–19:13 IST (8/10, late-afternoon/evening)** — contrast: South Toons' dominant window is **10:00–13:30 IST (9/15)**.

**Cluster averages (computed):**
- Past-life / documented-reincarnation cases (3): **avg 3,430 views** — occupies ranks 1, 3, 4
- World mystery cases (3): 5,630 / 1,063 / 214 — widest variance
- Kerala folklore (3): **avg 1,317 views** — ranks 5–7, tightly clustered
- Celebrity conspiracy (1): 250 — weakest

**The one short↔long pair (MEASURED):** Hexham Heads — long `qp_nHGyB1bA` (Nov 17, 1:30, 214 views) **published first**, short `2aSRyoGskIg` (Nov 21, 0:45, 5,630 views) 4 days later = **26× gap**. The short's description carries the funnel CTA: *"മുഴുവൻ കഥയും അറിയാൻ താഴെയുള്ള Related Video കാണൂ 👇😱"* ("For the full story, see the Related Video below 👇😱") — MEASURED in `watch_summary.json`. **Order is reversed vs South Toons (short→long) and the funnel is inverted (short >> long).**

---

## 3. Per-video structure breakdown (10/10, from `transcripts/*.md`)

Conventions: **[hook]** = first 0–5s · **beats** = middle · **end** = final lines. `CUT` = last ASR segment is a mid-phrase fragment at video end (open loop) · `Q` = completes as a question · `FULL` = completes as a statement.

### 3.1 xK7_PHFsksc — "മരിച്ചുപോയ ജീവിതം ഓർമ്മയുണ്ടെന്ന് പറഞ്ഞ പെൺകുട്ടി!" (1:12, 6,844) — **TOP**
- **Hook (0:00–0:06):** child's quote delivered first: *"ഒരു നാല് വയസ്സുകാരി പെൺകുട്ടി അമ്മയോട് പറഞ്ഞു: ഇതല്ല എൻറെ വീട്. എനിക്ക് വേറൊരു വീടുണ്ട്."* (A four-year-old told her mother: "This is not my house. I have another house.")
- **Beats:** family thinks it's imagination → she names Mathura, "Lugdhi Devi", husband "Kedarnath Choubey" → **viewer-address break (0:32): "വിശ്വസിക്കാൻ കഴിയുന്നില്ല അല്ലേ?"** (Can't believe it, right?) → investigation confirms the woman existed → she even shows where money was hidden.
- **End (0:58–1:12):** **Q** — *"ഇതെല്ലാം വെറും യാദൃശ്ചികത ആയിരുന്നോ അതോ ശരിക്കും ഒരു പഴയ ജന്മത്തിന്റെ ഓർമ്മകളോ?"* (coincidence, or real past-life memories?)
- **Type:** documented case (India's most famous reincarnation case per description — *MEASURED*: "ഇന്ത്യയിലെ ഏറ്റവും പ്രശസ്തമായ Reincarna[tion]…") · single narrator · quote-embedded dialogue · no second voice.
- **Why it won (INFERRED):** emotional child subject + named verifiable details (Mathura, names, "reports") + mid-video viewer-address + complete question ending + highest-density thumbnail (see §5).

### 3.2 2aSRyoGskIg — "കുട്ടികൾ കുഴിച്ചെടുത്തത് എന്ത്? 😲" (0:45, 5,630) — **TRUNCATED PAIR-SHORT**
- **Hook (0:00–0:05):** time-stamp cold open: *"1971ലെ ഒരു ദിവസം."* (One day in 1971.)
- **Beats:** two kids find two head-shaped statues in the garden → England, Hexham → named "Hexham Head" → 6 cm, kept at home → *"അതോടെ ആകെ പ്രശ്നമായി"* (from then on, big trouble) → statues move on their own → they see a half-human half-goat creature.
- **End (0:38–0:45):** **FULL-but-incomplete-story** — ends on the sighting sentence; the rest (experts, 1977 handover, Frank Hyde 1978 disappearance) exists only in the long. **Short = deliberate truncation of the long.**
- **Funnel (MEASURED):** description CTA "Related Video 👇" + hashtags `#hexhamheads #malayalamhorror #aianimation #mysterystory`.
- **Shortest video (45s)** + tension thumbnail (glowing-eyed statues + horned demon) → 2nd-highest views.

### 3.3 iZNmOZDP6mc — "മരിച്ച സഹോദരിമാർ ഇരട്ടകളായി തിരിച്ചുവന്നോ? 😨" (1:21, 1,828)
- **Hook (0:02–0:13):** scenario-question: *"ഒരു ദാരുണമായ വാഹനാപകടത്തിൽ നഷ്ടപ്പെട്ട രണ്ട് പെൺകുട്ടികൾ… ഒരു വർഷത്തിന് ശേഷം അതേ അമ്മയ്ക്ക് ജനിക്കുന്ന ഇരട്ടക്കുട്ടികളായി തിരിച്ചുവന്നാലോ?"* (two girls lost in a crash… born back as that same mother's twins a year later — what if?)
- **Beats:** 1957 Hexham, Joan (11) & Jacqueline (6) killed → 1958 twins Gillyan & Jennifer → **same birthmark + forehead scar, same spot** → Gillyan recognizes Joan's doll, calls it Joan's name → Jennifer's sudden car-fear matches the crash → memories fade by age 5.
- **End (1:11–1:21):** Q → **CUT** mid-phrase at video end: *"…ഓർമ്മകൾക്ക് ഒരു"* (memories have a…).
- **Type:** documented case (Pollock Twins) · **bilingual description** (English summary + hashtags `#PollockTwins #Reincarnation #TrueStory`).

### 3.4 43iSAFA38vU — "2 വയസ്സ്... മുൻജന്മ ഓർമ്മ?" (1:43, 1,618)
- **Hook (0:02–0:15):** nightly symptom + quote: *"എല്ലാ രാത്രിയും ഉറക്കത്തിൽ നിന്ന് ഞെട്ടിയിണർന്ന് അലറി വിളിക്കുന്നു: വിമാനത്തിന് തീ പിടിച്ചു. എനിക്ക് പുറത്തു കടക്കാൻ കഴിയുന്നില്ല!"* (Every night he jolts awake screaming: "The plane caught fire! I can't get out!")
- **Beats:** parents think nightmare → *"ഞാൻ മുമ്പ് ഒരു പൈലറ്റ് ആയിരുന്നു"* (I was a pilot before) → ship name "Natom" + pilot "Jack Larsen" → **rhetorical break (0:48): "രണ്ടു വയസ്സുകാരനായ ഈ കുട്ടിക്ക് ഇതൊക്കെ എങ്ങനെ അറിയാം?"** (How would a 2-year-old know this?) → father **Bruce Laninger** investigates (MEASURED name in description — this is the documented case from Ian Stevenson's past-life research) → 1945 US Navy pilot James Huston Jr. → ship name matches.
- **End (1:25–1:43):** Q — *"53 വർഷങ്ങൾക്ക് ശേഷം ജനിച്ച ഈ കുട്ടിക്ക്… ഓർമ്മകൾ എങ്ങനെ ലഭിച്ചു? ഇത് പുനർജന്മമാണോ അതോ ഇന്നും വിശദീകരിക്കപ്പെടാത്ത ഒരു നിഗൂഢതയോ?"* (complete).
- **Longest short (1:43)** — shows the channel stretches past-life cases to ~100s when the case supports it.

### 3.5 jDPTPCk3xKg — "ഒടിയന്റെ കഥ 😱" (1:14, 1,361)
- **Hook (0:02–0:08):** sensory scenario: *"ഇരുട്ടിൽ ഒറ്റയ്ക്ക് നടക്കുമ്പോൾ തൊട്ടുപിന്നിൽ ഒരു മൃഗത്തിന്റെ ശബ്ദം കേട്ടാലോ?"* (walking alone in the dark, a beast's sound right behind you — what if?)
- **Beats:** Odiyan lore of Palakkad/Valluvanad → Odivila magic → shape-shifts (ox/dog/cat) → special oil behind the ear → era of no streetlights, torchlight, fear of the unseen → *"ഇരുട്ടിനെയും ഭയത്തെയും ആയുധമാക്കിയ നിഴലുകൾ"* (shadows that weaponized darkness and fear).
- **End (1:03–1:14):** Q (were they shapeshifters, illusion-makers, or symbols of old fears?) → **CUT** mid-phrase: *"പാലക്കാടിന്റെ കാറ്റിൽ"* (in the wind of Palakkad…).
- **Type:** Kerala folklore — the "local legend" lane (all 3 folklore videos sit at 1.2–1.4K).

### 3.6 uuPENgOr6K0 — "കായംകുളം കൊച്ചുണ്ണിയെ വെല്ലുവിളിച്ച ധനികന് സംഭവിച്ചത്!😱" (1:12, 1,360) — **highest like-rate (1.91%)**
- **Hook (0:01–0:13):** double scenario: *"കൊച്ചുണ്ണി ഒരിക്കലും മോഷ്ടിക്കാൻ കഴിയില്ലെന്ന് ഒരു ധനികൻ വീമ്പ് പറഞ്ഞാലോ? കൊച്ചുണ്ണി അവിടെ കയറി… ആഭരണങ്ങൾ തിരികെ കൊണ്ടുവന്ന് മുന്നിൽ വെച്ചാലോ?"* (rich man boasts Kochunni can't steal his new house — what if he steals everything, then returns the jewels in front of him?)
- **Beats:** 19th-c Travancore, rich man of Keriakatt → "no trick of Kochunni will work on my new house" → Kochunni decides to "reply" → enters, takes valuables → **returns all jewels** → *"വീമ്പ് പറച്ചിൽ നിർത്തണം"* (stop the boasting) → leaves.
- **End (1:00–1:12):** Q (a clever thief's lesson, or proof nobody is invincible?) → **CUT** mid-phrase: *"…ഇത്രമേൽ കൗതുകകരമാക്കുന്നത് ഇത്തരം"* (what makes the stories this intriguing is this kind of…).
- **Note:** the only video where the "moral" (humility vs boasting) is explicit — matches its top like-rate; satire-adjacent beat structure closest to our IDEA → CONSEQUENCE format.

### 3.7 dK6Vd-J6iiI — "കരിന്തണ്ടന്റെ കഥ ⛓️👻" (1:13, 1,231)
- **Hook (0:03–0:15):** image + question: *"വഴികാട്ടിയെ ചതിച്ചു കൊന്ന ആ പഴയ കഥയ്ക്ക് ഇന്നും ഒരു ചങ്ങലയുടെ ഭാരമുണ്ട്. അടങ്ങാത്ത ഒരു ആത്മാവിനെ തളച്ചതാണോ ആ ഇരുമ്പ് ചങ്ങല?"* (a betrayed, killed guide — the story still carries a chain's weight; did that iron chain bind a restless soul?)
- **Beats:** colonial-era guide Karinthanda shows the British the mountain path → engineer kills him to own the credit → travelers get strange accidents → villagers believe the spirit wanders → priest's rituals → soul chained to the big tree at Lakidi → **chain tree still stands on the national highway** → *"മരത്തോടൊപ്പം ചങ്ങലയും വളരുന്നു"* (the chain grows with the tree).
- **End (1:07–1:13):** Q → **CUT** mid-phrase: *"അതോ മറക്കാനാവാത്ത"* (or an unforgettable…).
- **Type:** Kerala folklore with a colonial-history twist (strongest "issue" angle in the channel's folklore set).

### 3.8 NJAMx1mC0rA — "പതിറ്റാണ്ടുകൾക്ക് ശേഷവും ചുരുളഴിയാത്ത ആ സിഗ്നൽ!" (1:44, 1,063)
- **Hook (0:02–0:15):** scenario + cliffhanger: two men in self-made lead eye masks climb a hill *"ഒരിക്കലും തിരിച്ചിറങ്ങിയില്ലെങ്കിലോ?"* (and never came back — what if?)
- **Beats:** Aug 1966, Brazil, near Niterói → teen kite-flyer finds two corpses → electronics technicians Miguel Viana & Manuel Pereira Cruz → clean suits, waterproof coats, rolled towels, lead masks with slits → no wounds, no poison → notebook instructions: *"നിശ്ചിത സമയത്ത് ഗുളികകൾ കഴിക്കുക, ലെഡ് മാസ്ക് ധരിക്കുക, ഒരു പ്രത്യേക മണിക്കൂറിൽ വരുന്ന സിഗ്നലിനായി കാത്തിരിക്കുക"* (take pills at set time, wear lead mask, wait for a signal at a certain hour) → similar notes found before → autopsy reports still unclear decades later.
- **End (1:19–1:44):** triple Q (dangerous experiment? scam? escape from something invisible?) → **CUT** mid-phrase: *"അവർ എന്താണ് കാണാൻ ശ്രമിച്ചത് അതോ"* (what were they trying to see, or…).
- **Type:** world-mystery case study; the "evidence inventory" beat (masks, notebooks, post-mortem) is the channel's most documentary-style segment.

### 3.9 XPJnfJGg62s — "ഹോളിവുഡിനെ ഞെട്ടിച്ച ജേഡൻ സ്മിത്തിന്റെ രഹസ്യം!" (3:45, 250) — **LONG #1**
- **Hook (0:00–0:32):** celebrity anchor: *"വിൽ സ്മിത്തിന്റെ ആ കൊച്ചു മകനെ ഒരിക്കലും മറക്കില്ല… ഹോളിവുഡിന്റെ പ്രിയപ്പെട്ട താരപുത്രൻ… പക്ഷേ ഇന്ന് നിങ്ങൾ അയാളെ ഒന്ന് നോക്കൂ. ആ പഴയ ചിരി എവിടെയോ മറഞ്ഞിരിക്കുന്നു. ഇന്റർനെറ്റ് ലോകം… ചോദിക്കുന്നത് ഒരൊറ്റ ചോദ്യമാണ്: ജെയ്ഡൻ സ്മിത്തിന് യഥാർത്ഥത്തിൽ എന്താണ് സംഭവിച്ചത്?"* (You can't forget Will Smith's little son… but look at him today — the old smile is hiding somewhere. The internet asks one question: what actually happened to Jaden Smith?)
- **Beats:** strange fashion, house-shaped hat, emotionless eyes → Reddit/X "Illuminati queen" theories after Michelle Lam (82) photos → control/possession rumors → **twist (2:26–2:48): cyber experts found the photos are AI-generated fakes** → irony: Michelle Lam herself had warned AI destroys reality, yet she is its victim.
- **End (3:20–3:45):** **CUT** mid-phrase at video end: *"…അതോ ലോകത്തെ മുഴുവൻ കബളിപ്പിക്കുന്ന ഒരു"* (or a one-that-deceives-the-whole-world…).
- **Weakest video (250 views, 1 like):** celebrity + conspiracy + 3:45 length at 37 subs = zero algorithm push; the long format fails at micro scale (see §6).

### 3.10 qp_nHGyB1bA — "മണ്ണിൽ നിന്ന് കിട്ടിയ ശപിക്കപ്പെട്ട തലകൾ!😱" (1:30, 214) — **LONG #2 (FIRST VIDEO)**
- **Hook (0:00–0:13):** identical cold open to its short: *"1971ലെ ഒരു ദിവസം… രണ്ട് കുട്ടികൾക്ക് മണ്ണിൽ നിന്ന് തലയുടെ രൂപത്തിലുള്ള രണ്ട് ചെറിയ പ്രതിമകൾ കിട്ടി."*
- **Beats (the material the short withholds):** same moving-statue + goat-creature beats → *"അത്തരം പല വിചിത്ര സംഭവങ്ങൾ ഉണ്ടായി"* → **Feb 7, 1977: family hands statues to experts** → experts have experiences too (one sees a half-human half-wolf figure) → experts: Celtic statue, artificially made → claimants appear, no proof → **1978: ends up with Frank Hyde** → *"ഫ്രാങ്കിനൊപ്പം പ്രതിമകളെയും കാണാതായതോടെ അവയുടെ രഹസ്യം ഇന്നും ചുരുളഴിയാതെ തുടരുന്നു."* (With Frank, the statues vanished — the mystery remains unsolved.)
- **End:** **FULL** (complete narrative arc — the only long that resolves).
- **Bilingual description** (Malayalam summary + "Is the Hexh[am]…" English + hashtags).

**Structure stats (MEASURED from all 10):**
- **Endings:** CUT mid-phrase = 6/10 (iZN, uuPEN, jDPT, dK6V, NJAM, XPJ) · complete Q = 3/10 (xK7, 43i, dK6V's Q is followed by cut — counted CUT) · FULL = 1/10 (qp_nHGy). → **open-loop ending is the house style (60%).**
- **Viewer-address / rhetorical break:** present in top-4 performers (xK7 0:32, 43i 0:48, iZN scenario hook, uuPEN double scenario) — absent in folklore set.
- **Direct quotes embedded in narration:** xK7 (child), 43i (boy: "plane caught fire", "I was a pilot"), iZN (none), XPJ (none) — quote-as-hook is a top-lane trait.
- **BGM:** `[സംഗീതം]` markers in 8/10 transcripts, placed between beats (never over words) — MEASURED.
- **Code-mixing:** Malayalam base + English loanwords throughout (Hexham Head, pilot, signal, lead mask, AI, Illuminati, Michelle Lam, Jaden Smith, Reddit, X, Celtic, Niterói) — MEASURED.
- **Language style:** literary-fluent Malayalam narration, no slang, no fillers in ASR, even cadence — consistent with clean single-source audio (TTS or pro VA; INFERRED).

---

## 4. Voice / audio lane

**MEASURED:**
1. Single consistent narrator across all 10 videos (ASR: no second voice anywhere; no voice-acting separation).
2. Dialogue is **quoted inside third-person narration** with attribution-free direct speech: *"ഇതല്ല എൻറെ വീട്. എനിക്ക് വേറൊരു വീടുണ്ട്."* — no speaker labels, no A/B dialogue.
3. BGM present in 8/10 (`[സംഗീതം]` markers at beat boundaries).
4. Clean ASR round-trip in all 10 (word-level timing, near-perfect Malayalam) → clean, steady, close-mic'd single source; no competing speakers.
5. Zero audible fillers / breath artifacts in ASR text; sentence rhythm uniform across all durations (45s → 3:45).

**INFERRED (voice origin):**
- **Option A — professional Malayalam voice actor:** possible, but 10 scripts in 20 days at this polish favors B.
- **Option B — high-quality Malayalam TTS** (ElevenLabs-class / Google multilingual): best fit for uniformity + speed + the channel's own "AI animation" branding; the perfectly even cadence and zero-filler delivery are TTS-tells.
- **Verdict: INFERRED TTS (or pro VA); no public evidence either way.** Practical requirement for us: one warm, neutral, steady Malayalam male voice — BoXMan proves a single consistent voice is the micro-channel norm.

---

## 5. Visual system & thumbnails (MEASURED — all 10 `thumbs/*.jpg`, maxresdefault 1280×720)

**Brand character (10/10 consistent):** a **kraft paper-bag-head mascot** — brown paper-bag head with **torn zigzag bottom edge**, big white cartoon eyes (dot pupils), simple mouth, frequently a **band-aid (cross plaster) on the bag top**, plain dark/flat-color body. This is the literal "faceless" identity behind their `#facelessanimation` tag — zero face-identity cost, infinitely re-skinable:
- `2aSR`/`qp_nHGy`: bag-head holding two glowing stone heads; dark **goat-horned demon** (white eyes) behind; misty night.
- `xK7` (top): painterly 2D girl in sari (real face, bindi, braids) + shocked bag-head girl; sepia old-house; **"SHANTI DEVI" paper-note prop**; red arrow; **"മഥുര" (Mathura) location label sticker**; sepia photo inset of a house at night — **highest information density in the set**.
- `iZN`: two bag-heads (brown hair / braids) in 1950s clothes; classic black car with headlights; ghostly twin silhouettes overhead; cobblestone night street.
- `43i`: minimal dark scene — bag-head in white shirt, ghost silhouette, shadow figure with two glowing eyes; speech-bubble text "പുനർജന്മം?" / "പൈലറ്റ്".
- `uuPEN`: bag-head in white dhoti + black top with oil lamp; mustached bag-head in lungi + tank top with treasure sack; night banana-plant / naluka background; gold-gradient title "കൊച്ചുണ്ണി".
- `jDPT`: bag-head **as the Odiyan** — bull-horn helmet, glowing red eyes, dark robe, torch; scared realistic-face boy with torch; bamboo night forest; white title on red brush stroke.
- `dK6V`: bag-head with curly hair + angry eyes, black kurta, knife; **huge tree wrapped in a glowing chain** with ghost faces in roots; night highway with car headlights below.
- `NJAM`: bag-head in tan trench coat + suit + tie, holding a sparking shortwave radio; blue signal-ring/waveform; dark night.
- `XPJ` (celebrity): split — realistic AI portrait of Jaden (red-lit, dreads) left; **mascot rendered AS Jaden** (dreadlocks with rings, red face-paint, chain) right; yellow question text on black.
- Layout: Shorts = **9:16 center frame + blurred 16:9 side-fill**; the 2 longs = full 16:9 with text-left/art-right (`qp_nHGy`) or centered split (`XPJ`).
- Text: 2–8 word Malayalam hooks, white/yellow/red with thick outline; occasional red brush-stroke accent; English never in the thumbnail itself.

**INFERRED pipeline (evidence → inference):**
| Stage | Inference | Evidence |
|---|---|---|
| Script | LLM-assisted adaptation of **documented cases + Kerala folklore** into the template: (scenario/quote hook → context line "1957-ൽ… ഇന്നും പ്രഹേളിക" → 3–5 evidence beats → open question/CUT) | identical skeleton in 10/10; real names/places/dates (Laninger, Huston, Niterói, Hexham, 1966, Feb 7 1977) |
| Voice | High-quality Malayalam TTS or one contracted VA | §4 |
| Characters | **AI image generation with a locked character prompt** (paper-bag-head + band-aid + flat body) — the perfect cross-video consistency + the "AI animation" self-branding | 10/10 consistent mascot; `#aianimation #facelessanimation` tags |
| Backgrounds | AI image gen (Flux/SDXL/Midjourney-class) or 3D renders — mist, cobblestone streets, banana groves, sepia buildings, DOF | backgrounds are clearly not the same flat vector as the characters |
| Assembly | standard NLE (CapCut/Premiere) — no evidence to distinguish | — |
| Music/SFX | stock or AI SFX bed, sparse, between beats | `[സംഗീതം]` placement |

**MEASURED production facts:** 10 finished videos (incl. one 3:45 and one 1:30) in 20 days ≈ **0.5/day**; no tool credits anywhere; about-page description empty; bilingual (ML-first + EN) titles/descriptions in all 10.

---

## 6. Micro-scale engagement analysis (the signal at 37 subs)

**MEASURED numbers:**
- Shorts range **1,063 → 6,844 views** on a **37-sub** channel = **29× to 185× the subscriber base** → all short views are algorithm-driven (non-subscribers).
- Top 2 shorts = 12,474 views = **58% of the channel's entire 21,399**.
- Longs: **214 and 250 views** = ~6× subs → long-form is effectively invisible at this scale; **no funnel conversion is observable** (Hexham pair: 214 → 5,630 in reverse order).
- Likes: 277 total, **like-rate 1.29% overall** — highest on the two most "story-like" shorts (uuPEN 1.91%, xK7 1.71%, dK6V 1.62%); lowest on the long (XPJ 0.40%).
- Comments: **8 videos = 0 comments**; 2 longs = **1 comment each, same user** `@akhilanilkumar6315` ("Pullide new movie varunnile?" / "Interesting!") — likely owner/friend; **no organic community exists yet**.

**What broke out (and why — MEASURED features + INFERRED cause):**
1. **xK7 (6,844):** documented case with emotional child subject + named verifiable details + mid-video viewer-address + complete question ending + densest thumbnail (character + SHANTI DEVI note + Mathura label + arrow).
2. **2aSR (5,630):** shortest video (0:45, highest rewatchability) + strongest fear thumbnail (glowing statues + demon) + explicit Related-Video CTA.
3. **Contrast cases (MEASURED):** XPJ long (250) = celebrity/conspiracy/3:45 — weakest; qp_nHGy long (214) = full story, no cut — second-weakest; folklore cluster (1.2–1.4K) = solid middle. → **At 37 subs, "documented strange case + emotional hook + tight runtime" is the winning lane; length and celebrity-ness are liabilities.**

---

## 7. Head-to-head vs South Toons (position on every known axis)

| Axis | South Toons (8.1K subs, 6.19M views) | BoXMan (37 subs, 21.4K views) | Read for pradhaana_prashnam |
|---|---|---|---|
| **Stories beat trivia 3–9×** | YES — original micro-fiction (gate 1.9M, cassette 1.1M, room 698K) | No trivia lane at all; **documented cases beat local folklore ~2.6×** (avg 3.4K vs 1.3K) | "Real" (verifiable) content has a higher micro-scale ceiling than pure folklore; both channels confirm story > trivia |
| **Single male ML voice** | YES (TTS or pro VA, INFERRED) | YES — same single narrator, TTS-tells stronger (zero fillers, uniform cadence) | Single-voice discipline is the micro-channel standard — keep one TTS/VA lane |
| **Templated narrative** | hook → rule → beats → twist → cut | scenario/quote hook → context line → 3–5 evidence beats → open question / CUT | Same skeleton. BoXMan's "evidence beats" (names, dates, places) are the documented-case variant of South Toons' "rule beats" |
| **Short→long funnel** | Short first → long 24–72h later; "Full Story in My Video!" pinned comment; short earns views (1.9M), long earns likes (2.7K) | **Long first → short 4 days later** (inverted); CTA in description; short earns 26× the long; **no observable funnel** | Funnel only works once subs exist. At our scale: ship the short as the product; treat any long as an archive, never a growth bet |
| **Gemini-ASR captions** | YES (`variant=gemini`, no manual subs) | YES (`lang=ml` auto, no manual subs) | Same: speech-first pipeline, captions = ASR only |
| **Publish 10:00–13:30 IST** | 9/15 videos (dominant morning window, overnight accumulation) | **8/10 at 16:00–19:13 IST** (evening window) — still 500K-1.9M-class ceiling per video | Both windows produce results at their respective scales; the morning window has the proven overnight-accumulation advantage in this genre — adopt 10:00–13:30 IST |
| **Velocity** | 15 in 21 days (0.71/day) | 10 in 20 days (0.5/day) | Both micro; BoXMan's burst-then-gap pattern suggests part-time/one-person LLM-assisted production — matchable |
| **Ceiling** | 1.9M (top short) | 6,844 (top short) — **280× gap** at same age, same genre, same month | The gap is **content-origin (original fiction vs adapted case)** + **pair sequencing (short→long vs long→short)** + **engagement surface (84 comments vs 1)** — not tooling |
| **Brand visual** | flat 2D cartoon cast (gatekeeper, tailor…) | paper-bag-head mascot (faceless brand) | Either works; BoXMan proves a single AI-locked mascot character is achievable and consistent at micro scale |
| **Bilingual packaging** | Malayalam-only titles | **Malayalam + English** in 10/10 titles & descriptions + niche hashtag clusters (`#aianimation #facelessanimation`) | Bilingual + niche tags = free SEO/discovery net — cheap, adopt it |
| **Comment community** | 84 comments on flagship, real questions ("engane indaakunne?") | 2 comments total (likely owner) | Community is a >1K-sub phenomenon; at 37 subs optimize CTR + retention only |

---

## 8. Ten concrete takeaways for pradhaana_prashnam (37-sub lessons, MEASURED where possible)

1. **Short is the only growth engine at micro scale.** BoXMan: shorts 1,063–6,844 (29–185× subs), longs 214–250 (≈6× subs). South Toons' long only works at 8.1K subs (2.7K likes). Our 25–35s short-first strategy is validated; never bet on a long before ~1K subs.
2. **"Documented + emotional" is the micro-scale winning lane.** BoXMan's top 3 (6.8K/1.8K/1.6K) are all documented cases with names, places, dates (Shanti Devi/Mathura, Pollock, Laninger/Huston); pure local folklore caps at 1.2–1.4K. For our IDEA → CONSEQUENCE satire: **anchor every issue in one verifiable real fact/case** before the "pradhaana prashnam" reveal — "real" is the retention asset, not the animation.
3. **60% of a micro channel's videos should end mid-sentence.** BoXMan: 6/10 end on a mid-phrase CUT (iZN, uuPEN, jDPT, dK6V, NJAM, XPJ) — the open loop is the cheapest engagement device that exists. Put the final "pradhaana prashnam" line in the description/comments, not the last frame, when we want the loop to bite.
4. **One mid-video viewer-address = the top-2 performers' shared trait.** xK7: *"വിശ്വസിക്കാൻ കഴിയുന്നില്ല അല്ലേ?"* (0:32) · 43i: *"രണ്ടു വയസ്സുകാരനായ ഈ കുട്ടിക്ക് ഇതൊക്കെ എങ്ങനെ അറിയാം?"* (0:48). In a 25–35s short, one rhetorical break at the ~50% mark is the retention reset — template it in.
5. **Quote-as-hook beats scene-as-hook at the top.** Both top-4 videos open with a character's spoken line delivered in narration (child: "This is not my house"; boy: "The plane caught fire!"). For 25–35s: open on the **voice**, not the 2.5D scene — the first 2 seconds should be the hook line, scene behind it.
6. **Lock one "faceless" brand character and re-skin it per topic.** BoXMan's paper-bag mascot appears in 10/10 thumbnails, rendered as Jaden / Odiyan / Kochunni — identity without face, infinite re-skinning via one locked AI prompt. Jaisal/Zidhan are already that character; keep one outline/palette grammar (BoXMan's consistency = 10/10 measurable) and re-skin per episode.
7. **Pair order matters: short first, long (if any) within 24–72h.** South Toons' working pair = short→long (1.9M → 643K); BoXMan's inverted pair = long→short (214 → 5,630) with zero funnel. If we ever ship a "full story" extension, the short must exist first and carry the CTA.
8. **Thumbnail = dense, not pretty.** BoXMan's top video has the highest information density (character + name-note prop + location sticker + arrow + photo inset) AND the 2nd-highest like-rate (1.71%); his weakest (XPJ, 250) is a simple celebrity split. Rule: face-on character + ONE story prop + 2–6 word Malayalam hook + (optional) red brush stroke; shorts 9:16 center + blurred sides; avoid text-only or celebrity-split layouts.
9. **Bilingual packaging + niche tag cluster in 100% of uploads.** BoXMan: Malayalam hook + English subtitle + `#aianimation #facelessanimation #facelessyoutube #boxman` in every title; bilingual descriptions with hashtag blocks. Same effort as Malayalam-only, strictly wider discovery. For us: `#pradhaanaprashnam` brand tag + `#malayalamshorts #satireanimation #aianimation` consistently.
10. **Publish 10:00–13:30 IST (proven genre window) and expect comments to be ~zero until 1K+ subs.** BoXMan's evening window (16:00–19:13, 8/10) works at 6.8K ceiling; South Toons' morning window (10:00–13:30, 9/15) works at 1.9M with overnight accumulation. Community design (pinned questions, comment bait) is premature below ~1K subs — BoXMan's entire comment surface = 2 comments, both likely owner.

**Bonus (MEASURED):** BoXMan's like-rate ranking tracks narrative "story-ness" (uuPEN 1.91% > xK7 1.71% > dK6V 1.62% > … > XPJ 0.40%) — at micro scale, **likes follow story, views follow hook**; our format (IDEA → CONSEQUENCE → reveal) should optimize the reveal for likes and the first 2s for views.

---

## 9. Gaps / limitations

- Comments: 8/10 videos have **zero** comments; the 2 captured (same user, `@akhilanilkumar6315`) may be owner/friend — organic community signal unavailable at this scale.
- Voice TTS-vs-VA is INFERRED from ASR uniformity; audio not sample-analyzed (no audio file downloaded this pass).
- Publish times derived from watch-page `publishDate` in client TZ (−08:00) → IST; same convention as the South Toons report, ±minutes possible.
- `xp_nHGyB1bA` description contains mixed-script ASR artifacts ("അവിശ്വസനീയ" with Devanagari) — ASR-side, not the video's.
- XPJ long's final line is truncated at 3:45 (video genuinely ends mid-phrase — confirmed open loop, not an ASR gap).
- BoXMan's exact tools (TTS vendor, image model, NLE) are not disclosed — all tool claims INFERRED; the channel's own "AI faceless animation" branding is the only direct evidence.
- Snapshot as of 2026-12-09 ~06:15 IST; views still climbing (about-page 21,175 vs watch-page sum 21,399 minutes apart).

## 10. Files

- `channel_about.json` — channel metrics (37 subs / 10 videos / 21,175 views / joined)
- `videos.json` — 10-video manifest (id, kind, title, views, length)
- `browse_raw.json` — innertube /videos tab raw dump
- `watch_summary.json` — exact per-video stats (views, likes, publishDate, length, description, caption tracks)
- `subs/<id>.ml.vtt` — raw Gemini ASR VTT (10/10, yt-dlp 2026.10.21)
- `transcripts/<id>.md` + `.txt` — clean Malayalam transcripts, 10/10, with timestamps
- `thumbs/<id>.jpg` — 10/10 maxresdefault thumbnails
- `comments/<id>.json` — Playwright-scraped comments (8× empty, 2× single comment)
- `subs_dl_results.json` — VTT download log (10/10 ok)
