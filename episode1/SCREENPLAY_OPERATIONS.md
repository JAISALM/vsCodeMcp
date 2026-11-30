# EPISODE 1 — SCREENPLAY OPERATIONS (bridge doc, v2, 2026-11-30)

**Canonical screenplay = `episode1\EPISODE1_SCREENPLAY.md`** (adopted 2026-11-30 from the
author's Claude session; original at `F:\EPISODE1_SCREENPLAY.md`). Its scene numbers match
script v4 (`episode1_full_script_FINAL_v4.md` — never modified), the shot list and the bible.
This file is the OPERATIONAL bridge: it does not restate the screenplay — it answers
"which plate for which scene, what's generated, what's pending" for the one-by-one
background review.

## 1. The world is now fixed (A1–A9, from the screenplay PART A)

| Loc | Space | L-ids (`03`) | Plates | Scenes |
|---|---|---|---|---|
| A1 | The house (east-facing; hall → left grandpa's room / right Jaisal's bedroom / kitchen ahead; no photographs) | L01, L02, L03 | F1, F2, F3, F4, F7 | 1, 1A, 4, 25 |
| A2 | Backyard (parambu) + grave pit + washbasin | L04 | F5, F6 | 1–2, 4 |
| A3 | Practice padam (70×45 m paddy, bunds, 30×18 m kids' pitch, six stones, dead bandicoot no-go) | L05 | **GAP — regenerate** (C2: old plate was a bare patch) | 2, 2A, 3 |
| A4 | The final ground (100×60 m, 42×24 m pitch, galleries 5 rows × 25 m on BOTH long sides, ~500-person festival, THE FINAL 6 PM, open-hand banner, flex banner + speaker east, ticket booth SW, scoreboard NE) — becomes the silent stadium (Sc7, empty, amber, 0-0) and the return (Sc23) | L08 (2026), L10 (1950 silent), rhymes with L26 | C1–C5, B1–B3 | 6, 7, 7A, 23 |
| A5 | Shafiq's house (300 m away, green gate) | L07 | **GAP** | 5, 5A |
| A6 | The 1950 village + shore (road from the stadium gate, 300 m to the fork: left = groves (coconut → arecanut X → coir beach), right = sea 500 m; market in the centre; shore: nets on poles like cobwebs, MARJAN 150 m offshore, gangplank) | L11 (road/fork = **GAP**), L12 (shore), L13–L17 (E-locations) | D1, D1a, D1b, D3, E1–E5 | 8, 9, 10A–E, 11, 14 (bazaar) |
| A7 | The MARJAN (35 m uru, painted bow eyes, one tall mast + square sail, stern cabin with hand-painted route map, coconut heaps that shrink over the voyage, coir rope, lifeboat) | L18 (deck/cabin), L19 (pathimari), L21 (Madras bazaar) | D2, D2a, D2b, D2c, D2d | 12, 14, 14A, 15, 20 (quay) |
| A8 | Madras post office (red brick, 20×12 m hall, east arched windows, brass counters north, telegram counter far right, shrine + brass lamp on the high shelf above it) | L20 | **GAP** | 13 |
| A9 | Rio + the Maracanã (mist, Sugarloaf, Christ above cloud, iron liners; vast concrete bowl, tunnel onto pitch, timber-and-iron rail below the first row; **no floodlights**; Uruguay = red-brown mud swamp "exactly like the Kerala paddy") | L22 (approach), L23 (harbour), L24 (FIFA office), L25 (tunnel), L26 (Maracanã), L27 (dressing room), L28 (quay) | A0–A3, D4 | 16, 17, 18, 18A, 19, 19A, 20, 21, 22, 23 |

**Scale cheat-sheet (screenplay C1 — use in every plate and shot prompt):** coconut palms
15–20 m tall · padam 70×45 m inside raised bunds (always show bunds, palms, neighbouring
roofs, channel, farmers) · final ground 100×60 m with the two galleries, standing crowd
three deep behind goal ends, kids in the palm trunks, scooters along the east bund, bunting,
tube-light rigs, ticket booth, ice-cream cart — always a **festival of ~500 people** even in
empty plates (rows of chairs, abandoned flip-flops, strewn paper cups) · the same ground =
Sc7 (empty, amber, 0-0) and the Sc23 return, identical every time · 1950 village road/groves/
coir/shore run in a line — show distance (road narrowing to a vanishing point) · **no
floodlights in 1950** (the tube-light rigs belong only to the 2026 final ground).

## 2. THE 34 BACKGROUNDS → SCREENPLAY REFERENCE (one by one)

BG# = line in `utilities\env_batch_nodepaste.txt` = generation-queue order = `ep1_env_00NN`
number (Krea2) / `h3i_env_00NN` (H3-image). Loc = the screenplay's A-world. Scene = v4 number
(v4 line in `episode1_full_script_FINAL_v4.md`). Shots = USE-FOR from `13_SHOT_PLATE_MAP.md`.

### A-group — the Maracanã (A9)
| BG# | Plate | Background (short) | Loc | Scene (v4 line) | Shots |
|---|---|---|---|---|---|
| 1 | **A0** | Maracanã bowl, heavy overcast RAIN, laterite churned, empty | A9 | Sc22 "Uruguay — The Mud" (696); Sc23 (719) | 22-01.. (rain hour) |
| 2 | **A1** | Maracanã bowl, dry overcast, packed tiers, worn grass | A9 | Sc17 (606), Sc18 (627), Sc19 (642), Sc21 (690) | 17-01, 19-01..06, 21-01 |
| 3 | **A2** | Stadium tunnel, bare bulb, flag, ankle-height frame | A9 | Sc16 (585), Sc17 (606) | 16-06..09 |
| 4 | **A3** | Pitch-edge rail + first row, rain, boot-print trail (the handshake plate) | A9 | Sc23 "the 360° spin" (719) | 23-xx (the flip rail) |

### B-group — the silent stadium (A4 in 1950-B&W, empty, amber)
| BG# | Plate | Background (short) | Loc | Scene (v4 line) | Shots |
|---|---|---|---|---|---|
| 5 | **B1** | The ground empty, amber golden hour, one sandal, 0-0 board | A4 | Sc7 "The Silent Stadium" (313) | 7-01.. (wide) |
| 6 | **B2** | Insert: worn sandal in laterite, footprints leading away | A4 | Sc7 (313) | 7-01 insert |
| 7 | **B3** | Gallery steps in amber, long shadows (Jaisal's walk down) | A4 | Sc7 (313) | 7-04 |

### C-group — the final ground 6 PM (A4, 2026 colour)
| BG# | Plate | Background (short) | Loc | Scene (v4 line) | Shots |
|---|---|---|---|---|---|
| 8 | **C1** | Ground inside harvested paddy, "THE FINAL 6 PM" banner, wide | A4 | Sc6 (281); Sc23 (719) | 6-01.. (wide) |
| 9 | **C2** | Reverse: from pitch centre toward the filling gallery | A4 | Sc6 (281) | 6-03, 6-04 |
| 10 | **C3** | Scoreboard close: sliding plates, flaking paint | A4 | Sc6 (281); Sc23 (ends 3-1) | insert |
| 11 | **C4** | Gallery plank close: nail holes, rope, torn seat | A4 | Sc6 (281) | 6-xx |
| 12 | **C5** | Sideline corner: bench, water bottle, school bag, speaker | A4 | Sc6 (281) | 6-xx |

### D-group — shore, MARJAN, voyage, Rio (A6/A7/A9)
| BG# | Plate | Background (short) | Loc | Scene (v4 line) | Shots |
|---|---|---|---|---|---|
| 13 | **D1** | Kerala shore at dusk, MARJAN anchored near, painted eyes | A6 | Sc9 (374); Sc11 (452) | 9-xx, 11-01.. |
| 14 | **D1a** | Same shore: MARJAN small and far, footprints to the water | A6 | Sc9 (374) | 9-xx |
| 15 | **D1b** | Gangplank to the MARJAN's hull, dusk | A6 | Sc11 (452) — boarding | 11-xx |
| 16 | **D2** | MARJAN deck at dawn, half-set sails, coconut mountains, route map | A7 | Sc12 (480); Sc14 (527); Sc15 (550) | 12-xx |
| 17 | **D2a** | Deck at night, lantern, first city lights | A7 | Sc15 (550) | 15-xx |
| 18 | **D2b** | Above the deck at midday: coir coils, coconuts small and low | A7 | Sc15 (550) | 15-xx |
| 19 | **D2c** | Ship's cabin at night: world map, chalk route Madras→Rio, lantern | A7 | Sc14 (527); Sc14A (542) | 14-xx, 14A-xx |
| 20 | **D2d** | Looking up the mast in dawn light (the X on the mast) | A7 | Sc15 (550) | 15-xx |
| 21 | **D3** | Pathimari (lateen boat) at night, lantern, blank shape on the planks | A6/A7 | Sc9 (374) — the pathimari section | 9-xx |
| 22 | **D4** | Rio harbour quay at night: MARJAN moored, city lights, iron liners | A9 | Sc20 "The Quarrel" (662) | 20-xx |

### E-group — the five recruitments (A6, Scene 10)
| BG# | Plate | Background (short) | Loc | Scene (v4 line) | Shots |
|---|---|---|---|---|---|
| 23 | **E1** | Coconut grove, golden afternoon, branch with exactly 12 coconuts | A6 | Sc10A "The Coconut Calculator" (415) | 10A-xx |
| 24 | **E2** | Waist-deep shallows, silver fish mid-arc, spear on sand | A6 | Sc10B "The Wave-Watcher" (427) | 10B-xx |
| 25 | **E3** | Two areca palms crossing in an X — **THE X SPOT** (set-piece) | A6 | Sc10C "The Wingers — the iconic shot" (433); REUSED in Sc15 (mast), Sc17/19/22 (match shots) | 10C-xx |
| 26 | **E4** | Coir beach: rows of pounding boards, fibre piles | A6 | Sc10D "The Coir Makers" (438) | 10D-xx |
| 27 | **E5** | Midday market alley: mackerel on ice, tailoring stall | A6 | Sc10E "The Thief" (442) | 10E-xx |

### F-group — the house (A1/A2, 2026 colour)
| BG# | Plate | Background (short) | Loc | Scene (v4 line) | Shots |
|---|---|---|---|---|---|
| 28 | **F1** | House exterior at dawn: minaret 300 m east, puddles, morning light | A1 | Sc1 "The Sacred Morning" (124) | 1-xx |
| 29 | **F2** | Jaisal's bedroom: prayer mat, stopped clock, socks, football under the bed | A1 | Sc1 (124); Sc1A (143) | 1-xx, 1A-xx |
| 30 | **F3** | Kitchen at dawn: steaming kettle, fridge with mint | A1 | Sc1 (124) | 1-xx |
| 31 | **F4** | Grandpa's room: armchair facing the window, prayer mat, fan | A1 | Sc1 (124); Sc4 (218); Sc25 (745) | 1-xx, 4-xx, 25-xx |
| 32 | **F5** | Backyard in mist: half-dug pit, fresh soil, long shape under a torn sack | A2 | Sc1–S2 (124/151); Sc4 (218) | 1-xx, 2-xx, 4-xx |
| 33 | **F6** | Washbasin insert: steel tap, soil-streaked water, green soap | A2 | Sc4 (218) — the washing insert | 4-xx insert |
| 34 | **F7** | Barred window from outside: chair facing the light (Zidhan's view) | A1 | Sc4 (218) | 4-xx |

## 3. Plate status

**A/B in progress (author's hands)** — five representative plates, one per world group:
| BG# | Plate | ep1_env (Krea2) | h3i_env (H3-image) |
|---|---|---|---|
| 1 | A0 | ep1_env_0001 | h3i_env_0001 |
| 5 | B1 | ep1_env_0005 | h3i_env_0005 |
| 13 | D1 | ep1_env_0013 | h3i_env_0013 |
| 26 | E4 | ep1_env_0026 | h3i_env_0026 |
| 28 | F1 | ep1_env_0028 | h3i_env_0028 |

**Regeneration table (screenplay C2 — the locked world changes what plates must show):**
| Plate | Why |
|---|---|
| **A3 / L05 practice padam** (new) | old plate was a bare patch — rebuild with bunds, palms, channel, roofs, farmers + six-stone pitch |
| **C1–C5 final ground** | now 100×60 m, two galleries, bunting, ticket booth, ice-cream cart, ~500 festival crowd, scooters on the bund |
| **B1–B3 silent stadium** | same ground, empty, amber, 0-0 (derive C1 by i2i, same set new light) |
| **A0–A3 Maracanã** | already natural — keep, apply story-job + must-see object |
| **F-set** | keep; layout now follows A1 (hall, left grandpa's room, right bedroom, kitchen behind) |

**Still-GAP plates** (no plate yet): S3 street (L05/L06 lane) · S5/5A Shafiq's house (A5/L07) ·
S8 village road fork (A6/L11) · S13 Madras post office (A8/L20) · S16 shots 16-01..05 (the
approach before the tunnel) · S18 (nearest = A1, same bowl different light).

**Ground-truth rules:** default soil = dry red-orange LATERITE (mud banned — the ONLY
exception is Sc22's scripted rain swamp, "exactly like the Kerala paddy") · 1950 plates
generated IN COLOUR, graded B&W in post (colour survivors = the two tees, fire, the watch —
grade lifted selectively per `06`) · every prompt carries the ENV tail + ENV negative
(`13_SHOT_PLATE_MAP.md`) · **no floodlights in 1950** · rhyme: A4 (2026) / A4 (1950 silent) /
A9 (Maracanã) share gallery proportions + mud.

## 4. World files index

| File | Role |
|---|---|
| `EPISODE1_SCREENPLAY.md` | **THE production screenplay** (A1–A9 world + scenes + BREAKDOWN lines + C1–C3) |
| `episode1_full_script_FINAL_v4.md` | the WRITING (canonical, never modified) |
| `03_LOCATIONS.md` | L01–L28 location table (the L-ids used in this doc) |
| `10_MAJOR_LOCATIONS_RICH.md` / `11_MAJOR_LOCATION_PLATES_RICH.md` | rich location/plate docs (story jobs, must-see objects, avoid-lists, USE-FOR) |
| `13_SHOT_PLATE_MAP.md` | the operational shot→plate map (3-layer rule: plate as ref_image_0 + ENV block + tail/negative) |
| `00`–`09`, `12`–`14`, `QWEN_CORE_BIBLE.md` | cast, props, sound, continuity, prompts, craft, the bible |
| `docs\EPISODE1_CHAR_SCENE_MAP.md` | character ↔ scene map |
| `utilities\env_batch_nodepaste.txt` / `ep1_major_prompts_paste.txt` | the 34-plate prompt queue (node / paste form) |

## 5. Open / next

| Item | Owner | Notes |
|---|---|---|
| Review the screenplay, send notes (scene numbers or lines) | author | C3 step 1 |
| A/B verdict on the 5 plates (§3) | author | Krea2 vs H3-image |
| Sudani references R1–R8 | author → plates | C3 step 3: R1–R8 go into ground/gallery/crowd plates once provided |
| Regenerate A3-padam + C-set + B-set per C2; close the 6 GAP plates | agent (on request) | `11` style: full description + ENV tail/negative, no people, 1950 in colour → B&W post |
| One-by-one background review (§2, row by row) | author + agent | each row = one background, everything needed |
| Shot-level USE-FOR expansion into the H3 chain | agent | per `13`'s 3-layer rule |
| P9/P10/P11 pending tests | PARKED | author: "we will do those testing when we need items like that" (2026-11-30) |
