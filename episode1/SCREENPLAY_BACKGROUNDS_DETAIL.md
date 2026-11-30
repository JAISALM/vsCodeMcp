# EPISODE 1 — THE 34 BACKGROUNDS, ONE BY ONE (working doc v2, 2026-11-30)

Working doc for the author's row-by-row review. Each item carries: **where it's used**
(scene + shot IDs), **its purpose** (story job), **must-show / avoid**, **the FULL current
prompt** (verbatim from `utilities\env_batch_nodepaste.txt`, line = BG#), and a
**Final (paste this)** block — the paste-ready prompt with the era strict-add already
merged in (see §0). Edit either block HERE and paste back into the txt. All 34 finals
are also collected in one file: `utilities\env_batch_final_prompts.txt` (line = BG#) —
paste that file's line N over `env_batch_nodepaste.txt` line N.

Prompt source of truth = `utilities\env_batch_nodepaste.txt` — BG# = line number =
generation queue order = `ep1_env_00NN` / `h3i_env_00NN`. Scene lines =
`episode1_full_script_FINAL_v4.md`. World = `EPISODE1_SCREENPLAY.md` PART A.
1950 plates are generated IN COLOUR and graded B&W in post (survivors: the two tees,
fire, the watch).

---

## §0 · STRICT PROCESS — no spill, no unwanted items (permanent rule, D301)

The recurring failure: unwanted items bleeding into the frame (floodlights, modern
vehicles, professional stadium, crowds of faces, extra text, anachronisms). The model
fills any gap with whatever it wants — so the prompt must leave NO gap. Four rules:

**R1 — Closed set.** Every item in the frame must be either (a) on the plate's MUST-SEE
list, or (b) a natural environment element (soil, sky, water, palms, paddy, sand). If it
is not named in the prompt, it must not appear. Unnamed object in the output = reject.

**R2 — Standard tail (already in every prompt, keep verbatim):**
```
empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

**R3 — Era strict add (append BEFORE the tail, every prompt gets exactly one):**

`ADD-1950` (plates BG1–7, BG13–22):
```
strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms
```
`ADD-2026-C` (plates BG8–12, the village ground):
```
strict era 2026 Kerala village — no 1950 elements (no wooden ships, no vintage props), no professional stadium, no floodlights, no digital boards, no corporate logos, no brand text, no watermarks
```
`ADD-2026-F` (plates BG28–34, the homestead):
```
strict era 2026 Malabar homestead — no 1950 elements, no modern buildings, no glass, no air conditioners, no televisions, no modern furniture, no photographs on any wall, no logos, no brand text, no watermarks
```

**R4 — Text rule.** The ONLY text in the frame = banners named in the prompt
(THE FINAL 6 PM, the open-hand emblem, the scoreboard numbers). Any other text,
signage, brand or watermark = reject.

**ACCEPTANCE CHECK (run on every generated plate, before it is accepted):**
1. **MUST-SEE:** every must-see object present? Missing → reject.
2. **Spill scan:** anything from the era strict-add list present, or ANY object not named
   in the prompt? Any → reject.
3. **Era check:** everything reads as the correct era? (1950 = zero modern objects;
   2026 = zero vintage objects.)
4. **Tail check:** empty plate = zero people/faces/hands; text = only named banners.
5. **Reject → re-roll with a NEW seed** (record the seed in the plate ledger).
   Never accept with a spill. Never "fix it in post" for unwanted objects — a plate with
   a spill is wasted for its scene, because the unwanted object will sit there in every
   shot that uses it.

**i2i rule:** a derived plate (e.g. B1 from C1) carries the SAME set — derive by i2i from
the accepted parent, never a fresh t2i re-roll (the ground must stay identical).

---

## §1 · Quick view (all 34)

| BG# | Plate | Loc | Used in (scene · shots) | Purpose in one line |
|---|---|---|---|---|
| 1 | A0 | A9 | Sc22 "Uruguay — The Mud" · 22-01, 22-03..22-10 (+Sc23 first half) | the paddy field grown to the size of the world |
| 2 | A1 | A9 | Sc17/18/19/21 · 17-01, 19-01..06, 21-01/02 | a tiny team before a sea of strangers |
| 3 | A2 | A9 | Sc16/17 · 16-06..09 | the walk from shadow into light |
| 4 | A3 | A9 | Sc23 · 23-01..03 | two friends, one rail between them — the 360° flip rail |
| 5 | B1 | A4 | Sc7 · 7-01..07 | everything stops; one sandal, empty seats |
| 6 | B2 | A4 | Sc7 · 7-01 insert | the sandal is the evidence someone ran out |
| 7 | B3 | A4 | Sc7 · 7-04 | the long walk down from the observer's seat |
| 8 | C1 | A4 | Sc6 · 6-01..14; Sc23 · 23-04..06 | a final at 6 PM: this small ground is the whole world |
| 9 | C2 | A4 | Sc6 · 6-03, 6-04 | the kids' view: villagers have come to watch them |
| 10 | C3 | A4 | Sc6 + Sc23 (ends 3-1) | the score is the story |
| 11 | C4 | A4 | Sc6 (gallery rail) | the rail rhymes with A3 (the flip lands at the ground) |
| 12 | C5 | A4 | Sc6 (sideline corner) | where the teams wait: bench, bottle, bag, speaker |
| 13 | D1 | A6 | Sc9/11 · shore at dusk, MARJAN near | the shore where the ship waits |
| 14 | D1a | A6 | Sc9 | the ship far away — the distance to cross |
| 15 | D1b | A6 | Sc11 · boarding | the gangplank: the threshold into the voyage |
| 16 | D2 | A7 | Sc12/14/15 · deck at dawn | setting off: coconut mountains + the route map |
| 17 | D2a | A7 | Sc15 | the voyage at night: first city lights (Rio near) |
| 18 | D2b | A7 | Sc15 | above the deck at midday: the coconuts are shrinking |
| 19 | D2c | A7 | Sc14/14A | the cabin: the chalk route Madras→Rio |
| 20 | D2d | A7 | Sc15 | the mast: THE X in the rigging |
| 21 | D3 | A6/A7 | Sc9 · pathimari at night | the night boat + the folded blank form (the cable) |
| 22 | D4 | A9 | Sc20 "The Quarrel" | the quay at night: MARJAN moored, city lights |
| 23 | E1 | A6 | Sc10A "The Coconut Calculator" | counting life by coconuts (exactly 12) |
| 24 | E2 | A6 | Sc10B "The Wave-Watcher" | reading the sea by one leaping fish |
| 25 | E3 | A6 | Sc10C "The Wingers" (THE X SPOT) · reused Sc15/17/19/22 | the X: two palms crossing = the wingers' move |
| 26 | E4 | A6 | Sc10D "The Coir Makers" | the rhythm of the pounding boards |
| 27 | E5 | A6 | Sc10E "The Thief" | the market: the chase, the basket toppling |
| 28 | F1 | A1 | Sc1 "The Sacred Morning" | the house at dawn: the Azan over the paddy |
| 29 | F2 | A1 | Sc1/1A | Jaisal's room: the stopped clock, the football under the cot |
| 30 | F3 | A1 | Sc1 | the kitchen: steam, mint, the morning starting |
| 31 | F4 | A1 | Sc1/4/25 | grandpa's stillness: the chair facing the window |
| 32 | F5 | A2 | Sc1–2/4 | a man digging a grave for the past |
| 33 | F6 | A2 | Sc4 · 4-08 insert | he washes off the mud, but not the past |
| 34 | F7 | A1 | Sc4 | the watcher at the window sees the stillness |

---

## §2 · One by one (current prompt + paste-ready final)

### A-group — the Maracanã (A9, 1950 → B&W post)

### BG1 · A0 — Maracanã, rain hour (line 1)
- **Used:** Sc22 (v4 L696) · shots 22-01, 22-03..22-10 + Sc23 first half · **Loc A9**
- **Purpose:** the paddy field has grown to the size of the world: the struggle is the same at every scale.
- **Must show:** the small hand-painted open-hand banner tied to a plank barrier · **Avoid:** a glossy modern stadium, floodlights, a crowd of faces
- **Change:** KEEP
- **Prompt (line 1, current — edit here, paste back):**
```
A vast 1950 concrete football stadium bowl under a heavy overcast sky, rising tiers of raw wet concrete stained dark with rain, stairways dividing the sections, an open upper rim against grey cloud, rain falling in thin silver sheets, the pitch firm red-orange laterite churned by boots exactly like a Kerala red-earth field, the white chalk lines cut into the red soil, boot-marks across the surface with a few water streaks reflecting the grey sky, white-painted timber goalposts with rope nets, a low timber barrier and plank benches along the pitch edge echoing a village ground grown huge, a wooden scoreboard with sliding numbers at the far end, a hand-painted bedsheet banner on two bamboo poles at one corner with a small round open-hand emblem, wet concrete steps running with water, wide frame from the opposite gallery, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A vast 1950 concrete football stadium bowl under a heavy overcast sky, rising tiers of raw wet concrete stained dark with rain, stairways dividing the sections, an open upper rim against grey cloud, rain falling in thin silver sheets, the pitch firm red-orange laterite churned by boots exactly like a Kerala red-earth field, the white chalk lines cut into the red soil, boot-marks across the surface with a few water streaks reflecting the grey sky, white-painted timber goalposts with rope nets, a low timber barrier and plank benches along the pitch edge echoing a village ground grown huge, a wooden scoreboard with sliding numbers at the far end, a hand-painted bedsheet banner on two bamboo poles at one corner with a small round open-hand emblem, wet concrete steps running with water, wide frame from the opposite gallery, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG2 · A1 — Maracanã, dry overcast (line 2)
- **Used:** Sc17 (606), Sc18 (627), Sc19 (642), Sc21 (690) · 17-01, 19-01..06, 21-01/02 · **Loc A9**
- **Purpose:** scale: a tiny team before a sea of strangers.
- **Must show:** the small open-hand banner almost lost against the vast concrete · **Avoid:** fireworks, triumphant glamour
- **Change:** KEEP (the crowd = far tiny shapes with no faces; faces stay a post layer)
- **Prompt (line 2, current):**
```
The same vast 1950 concrete stadium bowl on a dry overcast day, tiers of pale weathered concrete packed with a sea of small shapes of hats and paper flags in the distance, the pitch worn grass with patches of bare earth and fresh white lines, white-painted timber goalposts with rope nets, a low timber barrier along the pitch edge, the wooden scoreboard at the far end, a thin round open-hand emblem banner on two poles at one corner, soft grey light with no shadows, wide frame from the opposite gallery, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The same vast 1950 concrete stadium bowl on a dry overcast day, tiers of pale weathered concrete packed with a sea of small shapes of hats and paper flags in the distance, the pitch worn grass with patches of bare earth and fresh white lines, white-painted timber goalposts with rope nets, a low timber barrier along the pitch edge, the wooden scoreboard at the far end, a thin round open-hand emblem banner on two poles at one corner, soft grey light with no shadows, wide frame from the opposite gallery, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG3 · A2 — Maracanã tunnel (line 3)
- **Used:** Sc16 (585) 16-06..09 + Sc17 · **Loc A9**
- **Purpose:** the walk from shadow into light: the moment before everything is decided.
- **Must show:** a bare bulb above the dark and a blazing bright opening at the end · **Avoid:** a grand hero entrance
- **Change:** KEEP
- **Prompt (line 3, current):**
```
A long narrow concrete stadium tunnel in 1950 opening onto the pitch, wet brick walls, a single bare bulb on a cord, a low arched ceiling, puddles on the floor catching the overcast daylight, the bright rectangle of the pitch and the packed tiers beyond, a flagpole with a flag snapping in the wind at the opening, low frame at ankle height looking toward the opening, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A long narrow concrete stadium tunnel in 1950 opening onto the pitch, wet brick walls, a single bare bulb on a cord, a low arched ceiling, puddles on the floor catching the overcast daylight, the bright rectangle of the pitch and the packed tiers beyond, a flagpole with a flag snapping in the wind at the opening, low frame at ankle height looking toward the opening, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
*note: the bare bulb is a 1950 object, allowed*

### BG4 · A3 — Maracanã pitch-edge rail (line 4)
- **Used:** Sc23 (719) 23-01..03 · **Loc A9**
- **Purpose:** two friends, one rail between them: the quarrel and the reconciliation happen here.
- **Must show:** a single trail of boot-prints crossing the mud toward the rail · **Avoid:** empty romantic mist
- **Change:** KEEP — the rail MUST rhyme with C4 (BG11): mirror any change on both.
- **Prompt (line 4, current):**
```
A low weathered timber and iron rail at the edge of a 1950 stadium pitch, wet with rain beads, the first row of plank benches behind it and the churned red-orange laterite pitch beyond, grey mist over the empty concrete tiers, puddles reflecting the sky, a single boot-print trail crossing the red soil toward the rail, low frame at rail height, the rail in sharp foreground, the empty bowl soft behind, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A low weathered timber and iron rail at the edge of a 1950 stadium pitch, wet with rain beads, the first row of plank benches behind it and the churned red-orange laterite pitch beyond, grey mist over the empty concrete tiers, puddles reflecting the sky, a single boot-print trail crossing the red soil toward the rail, low frame at rail height, the rail in sharp foreground, the empty bowl soft behind, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### B-group — the silent stadium (A4 in 1950-B&W, empty, amber)

### BG5 · B1 — The ground, empty, amber (line 5) — ALTER (derive from new C1)
- **Used:** Sc7 (313) 7-01..07 · **Loc A4**
- **Purpose:** everything stops. Only a sandal and empty seats remain: someone has left something behind.
- **Must show:** one rubber sandal in the mud and an empty plank gallery · **Avoid:** a crowd, any people
- **Change:** **REGENERATE BY i2i FROM THE NEW C1** (same set, new amber light); scoreboard = 0-0.
- **Prompt (line 5, current):**
```
The same small village football ground in amber golden hour, completely empty, the plank-and-bamboo gallery seats all unoccupied, firm red-orange laterite with scattered footprints that glow in the raking light, one rubber sandal lying in the red soil near the centre circle, the boundary rope sagging between posts, a hand-painted bedsheet banner on two bamboo poles with a round open-hand emblem, the wooden scoreboard reading 0-0, a portable speaker on a wooden stool silent, coconut palms in silhouette behind, long shadows, wide still frame, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The same small village football ground in amber golden hour, completely empty, empty plank-and-bamboo galleries five rows high on both long sides with long amber shadows, firm red-orange laterite with scattered footprints that glow in the raking light, one rubber sandal lying in the red soil near the centre circle, the boundary rope sagging between posts, a hand-painted bedsheet banner on two bamboo poles with a round open-hand emblem, the wooden scoreboard reading 0-0, a portable speaker on a wooden stool silent, coconut palms in silhouette behind, long shadows, wide still frame, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
*i2i from the accepted new C1 (same ground) — not a t2i re-roll*

### BG6 · B2 — The sandal (insert) (line 6)
- **Used:** Sc7 7-01 insert · **Purpose:** the sandal is the evidence someone ran out.
- **Must show:** a single worn sandal with footprints leading away · **Avoid:** a pair of shoes, any person
- **Change:** KEEP
- **Prompt (line 6, current):**
```
Close detail of one worn rubber sandal lying in firm red-orange laterite with footprints leading away, golden rim light on the red soil, a blur of empty plank gallery behind, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
Close detail of one worn rubber sandal lying in firm red-orange laterite with footprints leading away, golden rim light on the red soil, a blur of empty plank gallery behind, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG7 · B3 — Gallery steps (line 7)
- **Used:** Sc7 7-04 · **Purpose:** the long walk down from the observer's seat into the game he has been avoiding.
- **Must show:** steps leading down from the gallery to the mud · **Avoid:** a bright cheerful stand
- **Change:** KEEP
- **Prompt (line 7, current):**
```
The empty plank-and-bamboo gallery steps of a village football ground in amber light, worn wooden planks and bamboo rails, long shadows across the steps, the red-soil pitch beyond, shot from the top of the steps looking down, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The empty plank-and-bamboo gallery steps of a village football ground in amber light, worn wooden planks and bamboo rails, long shadows across the steps, the red-soil pitch beyond, shot from the top of the steps looking down, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### C-group — the final ground, 6 PM (A4, 2026 colour)

### BG8 · C1 — Wide from the gallery end (line 8) — ALTER (the keystone)
- **Used:** Sc6 (281) 6-01..14 + Sc23 23-04..06 · **Loc A4**
- **Purpose:** a final at 6 PM: this small ground carries everything these kids have.
- **Must show:** two hand-painted banners (THE FINAL 6 PM + the open-hand emblem) over a plank gallery · **Avoid:** a professional stadium, flood-lit pitch
- **Change:** **ALTER — regenerate at the locked A4 scale.** Current prompt says the gallery is "on one side" — the locked world has galleries on BOTH long sides, five rows high, a ~500-person festival feel.
- **Prompt (line 8, current):**
```
A small village five-a-side football ground in a harvested paddy field at 6 PM in low golden light, a short red-soil pitch with a rope boundary on bamboo posts and two small goals made of painted timber, a plank-and-bamboo gallery on one side crowded with empty seats and a few abandoned plastic chairs, a hand-painted bedsheet banner on two bamboo poles reading THE FINAL 6 PM in rough block letters, a second bedsheet banner with a round open-hand emblem, an empty ticket-booth post made of bamboo and a plank, a portable speaker on a wooden stool at the far touchline, a hand-painted wooden scoreboard on a post with sliding numbers, churned red-orange soil glowing in the last light, wet green paddy fields and coconut palms behind the gallery, glowing humid dust in the air, wide frame from the gallery end, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A village five-a-side football festival ground in a harvested paddy field at 6 PM in low golden light, a large 100 by 60 metre ground with a short red-soil pitch with a rope boundary on bamboo posts and two small goals made of painted timber, plank-and-bamboo galleries five rows high on BOTH long sides with bunting and rows of empty seats and a few abandoned plastic chairs, tube-light rigs on the bunds, a hand-painted bedsheet banner on two bamboo poles reading THE FINAL 6 PM in rough block letters, a second bedsheet banner with a round open-hand emblem, an empty ticket-booth post made of bamboo and a plank, an ice-cream cart on the east bund, a few abandoned scooters along the east bund, a portable speaker on a wooden stool at the far touchline, a hand-painted wooden scoreboard on a post with sliding numbers, churned red-orange soil glowing in the last light, wet green paddy fields and coconut palms behind the gallery, glowing humid dust in the air, wide frame from the gallery end, strict era 2026 Kerala village — no 1950 elements (no wooden ships, no vintage props), no professional stadium, no floodlights, no digital boards, no corporate logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG9 · C2 — Reverse from the pitch centre (line 9) — ALTER (after BG8)
- **Used:** Sc6 6-03, 6-04 · **Purpose:** the kids' view: villagers have come to watch them.
- **Must show:** the plank gallery filling toward the lens · **Avoid:** an empty grey ground
- **Change:** **ALTER after BG8** — same new ground (both-side galleries).
- **Prompt (line 9, current):**
```
The same village ground seen from the centre of the red-soil pitch looking back at the plank-and-bamboo gallery, long shadows stretching toward the lens, the rope boundary and bamboo posts in the foreground, the two hand-painted banners on poles behind the gallery, the wet green paddy and coconut palms glowing behind, golden dust in the air, low wide frame, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The same village festival ground seen from the centre of the red-soil pitch looking back at the plank-and-bamboo galleries five rows high on both long sides, long shadows stretching toward the lens, the rope boundary and bamboo posts in the foreground, the two hand-painted banners on poles behind the gallery, bunting and tube-light rigs, the wet green paddy and coconut palms glowing behind, golden dust in the air, low wide frame, strict era 2026 Kerala village — no 1950 elements (no wooden ships, no vintage props), no professional stadium, no floodlights, no digital boards, no corporate logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG10 · C3 — The scoreboard (insert) (line 10)
- **Used:** Sc6 + Sc23 (ends 3-1) · **Purpose:** the score is the story.
- **Must show:** sliding number plates in flaking paint · **Avoid:** a digital board
- **Change:** KEEP the prompt (reads 0-0/blank). The **3-1 state for Sc23 = a post step** (re-set the sliding plates) — no re-roll.
- **Prompt (line 10, current):**
```
A hand-painted wooden scoreboard on a bamboo post, sliding number plates in flaking white and red paint, a plank frame stained by rain, a coconut palm blurred behind, low golden light raking across the paint, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A hand-painted wooden scoreboard on a bamboo post, sliding number plates in flaking white and red paint, a plank frame stained by rain, a coconut palm blurred behind, low golden light raking across the paint, strict era 2026 Kerala village — no 1950 elements (no wooden ships, no vintage props), no professional stadium, no floodlights, no digital boards, no corporate logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG11 · C4 — Gallery rail close (line 11)
- **Used:** Sc6 (gallery rail shots) · **Purpose:** the rail rhymes with A3 (BG4) — the 360° flip lands at the ground.
- **Must show:** one empty plastic chair at the very front (Jaisal's observer seat) · **Avoid:** a new bright stand
- **Change:** KEEP (the prompt already has "one empty plastic chair at the very front of the gallery"). Mirror any change with BG4.
- **Prompt (line 11, current):**
```
A close view of the plank-and-bamboo gallery of a village football ground, rough worn planks lashed to bamboo uprights with coir rope, a low bamboo rail at the front, a few red and white plastic chairs, red-soil dust on the lowest plank, golden light raking along the grain, the pitch soft behind, one empty plastic chair at the very front of the gallery, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A close view of the plank-and-bamboo gallery of a village football ground, rough worn planks lashed to bamboo uprights with coir rope, a low bamboo rail at the front, a few red and white plastic chairs, red-soil dust on the lowest plank, golden light raking along the grain, the pitch soft behind, one empty plastic chair at the very front of the gallery, strict era 2026 Kerala village — no 1950 elements (no wooden ships, no vintage props), no professional stadium, no floodlights, no digital boards, no corporate logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG12 · C5 — Sideline corner (line 12) — ALTER (small)
- **Used:** Sc6 (sideline corner) · **Purpose:** where the teams wait: bench, water bottle, school bag, speaker.
- **Must show:** the open-hand banner + plank bench + speaker on a stool · **Avoid:** a professional dugout
- **Change:** **ADD the second flex banner: black with silver stars** (Rockstar Boys).
- **Prompt (line 12, current):**
```
The sideline corner of a village football ground: a bedsheet banner with a round open-hand emblem on two bamboo poles, a plank bench with mismatched water bottles and a school bag, a portable speaker on a wooden stool a short distance away, red-soil boot-marks everywhere, coconut palms and wet paddy behind, low golden light, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The sideline corner of a village football ground: a bedsheet banner with a round open-hand emblem on two bamboo poles, a second flex banner of black cloth with silver stars on two bamboo poles beside it, a plank bench with mismatched water bottles and a school bag, a portable speaker on a wooden stool a short distance away, red-soil boot-marks everywhere, coconut palms and wet paddy behind, low golden light, strict era 2026 Kerala village — no 1950 elements (no wooden ships, no vintage props), no professional stadium, no floodlights, no digital boards, no corporate logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### D-group — shore, MARJAN, voyage, Rio (A6/A7/A9)

### BG13 · D1 — The shore at dusk, MARJAN anchored near (line 13)
- **Used:** Sc9 (374) + Sc11 (452) 11-01.. · **Loc A6**
- **Purpose:** the shore where the ship waits.
- **Must show:** the huge three-deck uru with painted bow eyes, nets on poles like cobwebs, the gangplank · **Avoid:** a modern port
- **Change:** KEEP
- **Prompt (line 13, current):**
```
A Kerala fishing shore at dusk in 1950, drying fishing nets strung on wooden poles like giant cobwebs, a long wooden gangplank laid from the sand toward the water, the huge three-deck Beypore-style wooden uru MARJAN anchored near with a dark timber hull, big painted eyes on the bow, a vast folded square sail, thick coir rigging, coconut palms at the far edge, the sun low and amber on the water, long shadows on the wet sand, upturned fishing boats, tidal pools, wide frame, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A Kerala fishing shore at dusk in 1950, drying fishing nets strung on wooden poles like giant cobwebs, a long wooden gangplank laid from the sand toward the water, the huge three-deck Beypore-style wooden uru MARJAN anchored near with a dark timber hull, big painted eyes on the bow, a vast folded square sail, thick coir rigging, coconut palms at the far edge, the sun low and amber on the water, long shadows on the wet sand, upturned fishing boats, tidal pools, wide frame, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG14 · D1a — MARJAN small and far (line 14)
- **Used:** Sc9 · **Purpose:** the ship far away — the distance to cross.
- **Must show:** the uru small near the horizon, one trail of footprints to the water · **Change:** KEEP
- **Prompt (line 14, current):**
```
The same Kerala fishing shore with the huge wooden uru MARJAN small and distant near the horizon line, nets on poles in the foreground, wet sand with a single trail of footprints leading down to the water, long amber shadows, wide still frame, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The same Kerala fishing shore with the huge wooden uru MARJAN small and distant near the horizon line, nets on poles in the foreground, wet sand with a single trail of footprints leading down to the water, long amber shadows, wide still frame, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG15 · D1b — The gangplank (line 15)
- **Used:** Sc11 (boarding) · **Purpose:** the threshold into the voyage.
- **Must show:** the long worn gangplank low-frame, painted eyes above · **Change:** KEEP
- **Prompt (line 15, current):**
```
A long wooden gangplank worn smooth by feet and rope, laid from wet sand up to the dark timber hull of the wooden uru MARJAN, painted eyes on the bow above, coir ropes and wooden pegs, low dusk light on the planks, low frame looking up the gangplank at the deck, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A long wooden gangplank worn smooth by feet and rope, laid from wet sand up to the dark timber hull of the wooden uru MARJAN, painted eyes on the bow above, coir ropes and wooden pegs, low dusk light on the planks, low frame looking up the gangplank at the deck, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG16 · D2 — MARJAN deck at dawn (line 16)
- **Used:** Sc12 (480), Sc14 (527), Sc15 (550) · **Loc A7**
- **Purpose:** setting off: the coconut mountains + the route map on the cabin wall.
- **Must show:** half-set glowing sail, painted bow eyes, coconut mountains, the hand-painted route map · **Change:** KEEP
- **Prompt (line 16, current):**
```
The deck of a large Beypore-style wooden uru ship at sea at dawn, a huge square sail half-set and glowing, big painted eyes on the bow, coils of coir rope on the planks wet with dew, mountains of coconuts in nets and baskets stacked against the mast and heaped at the stern, a low wooden cabin forward with a hand-painted route map on its wall and a swinging lantern, the endless dark-blue sea, first gold light on the water, wide frame from the stern looking forward, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The deck of a large Beypore-style wooden uru ship at sea at dawn, a huge square sail half-set and glowing, big painted eyes on the bow, coils of coir rope on the planks wet with dew, mountains of coconuts in nets and baskets stacked against the mast and heaped at the stern, a low wooden cabin forward with a hand-painted route map on its wall and a swinging lantern, the endless dark-blue sea, first gold light on the water, wide frame from the stern looking forward, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG17 · D2a — Deck at night (line 17)
- **Used:** Sc15 · **Purpose:** the voyage at night: first city lights (Rio is near).
- **Must show:** one swinging lantern, field of stars, city lights low on the horizon · **Change:** KEEP
- **Prompt (line 17, current):**
```
The same large wooden uru deck at night under one swinging lantern, a field of stars, the lights of a far city glittering low on the horizon, rope coils, the dark mast and furled sail, the planks glowing warm around the lantern and falling into blue shadow, the painted eyes at the bow barely visible, wide frame from the stern, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The same large wooden uru deck at night under one swinging lantern, a field of stars, the lights of a far city glittering low on the horizon, rope coils, the dark mast and furled sail, the planks glowing warm around the lantern and falling into blue shadow, the painted eyes at the bow barely visible, wide frame from the stern, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
*the far city lights are scripted — allowed*

### BG18 · D2b — Above the deck at midday (line 18)
- **Used:** Sc15 · **Purpose:** the coconuts are shrinking (the pile is small and low now).
- **Must show:** the small pile against the mast, rope coils, the sail's shadow, the long wake · **Change:** KEEP
- **Prompt (line 18, current):**
```
The deck of a wooden uru seen from above at midday on an endless open sea, the pile of coconuts now small and low against the mast, rope coils, the shadow of the sail across the planks, glare on the water, a long wake behind, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The deck of a wooden uru seen from above at midday on an endless open sea, the pile of coconuts now small and low against the mast, rope coils, the shadow of the sail across the planks, glare on the water, a long wake behind, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG19 · D2c — The cabin, route map (line 19)
- **Used:** Sc14 (527) + Sc14A (542) · **Purpose:** the route: a chalk line from Madras to Rio.
- **Must show:** the hand-painted world map + chalk route, the swinging kerosene lantern · **Change:** KEEP
- **Prompt (line 19, current):**
```
The interior of a small wooden ship's cabin at night, a hand-painted world map on the wall with a chalk route line from Madras to Rio, a low table, rolled charts, a swinging kerosene lantern throwing warm moving light, rough planks, brass fittings, a round porthole with black water beyond, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The interior of a small wooden ship's cabin at night, a hand-painted world map on the wall with a chalk route line from Madras to Rio, a low table, rolled charts, a swinging kerosene lantern throwing warm moving light, rough planks, brass fittings, a round porthole with black water beyond, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG20 · D2d — The mast (line 20)
- **Used:** Sc15 · **Purpose:** the X: the rigging crosses like an X (the same X as E3).
- **Must show:** the rigging crossing against the sky, dawn light on the sail · **Change:** KEEP (the X must match E3's crossing angle).
- **Prompt (line 20, current):**
```
The tall wooden mast of a large uru seen from the deck looking straight up, a huge square sail edged with gold dawn light, coir rigging crossing like a net against the sky, a gull far above, the planks wet with dew at the bottom of the frame, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The tall wooden mast of a large uru seen from the deck looking straight up, a huge square sail edged with gold dawn light, coir rigging crossing like a net against the sky, a gull far above, the planks wet with dew at the bottom of the frame, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG21 · D3 — Pathimari at night (line 21)
- **Used:** Sc9 (the pathimari section) · **Loc A6/A7**
- **Purpose:** the night boat carrying the cable: the folded blank form on the plank beside the lantern.
- **Must show:** the slim lateen boat, one lantern, the folded blank form · **Change:** KEEP
- **Prompt (line 21, current):**
```
A slim lateen-sailed pathemari boat at night on dark water, a single swinging lantern at the stern casting a warm pool of light on bare planks, the lateen sail loose and still, stars reflected in the black water, soft phosphorescence at the bow, tight frame from water level, a folded blank form on the plank beside the lantern, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A slim lateen-sailed pathemari boat at night on dark water, a single swinging lantern at the stern casting a warm pool of light on bare planks, the lateen sail loose and still, stars reflected in the black water, soft phosphorescence at the bow, tight frame from water level, a folded blank form on the plank beside the lantern, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG22 · D4 — Rio quay at night (line 22)
- **Used:** Sc20 (662) "The Quarrel" · **Loc A9**
- **Purpose:** the quarrel's ground: MARJAN moored, city lights, one lantern.
- **Must show:** the moored MARJAN with painted eyes in the dark, the city lights in long streaks · **Change:** KEEP
- **Prompt (line 22, current):**
```
A 1950 Rio harbour quay at night, the MARJAN moored alongside with its painted bow eyes in the dark, the city lights and the hill silhouette above the clouds on the far shore, one lantern on the rail, black water reflecting the city lights in long streaks, wet stone, iron bollards and coiled rope, wide frame from the rail looking out, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A 1950 Rio harbour quay at night, the MARJAN moored alongside with its painted bow eyes in the dark, the city lights and the hill silhouette above the clouds on the far shore, one lantern on the rail, black water reflecting the city lights in long streaks, wet stone, iron bollards and coiled rope, wide frame from the rail looking out, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
*the 1950 Rio city lights are scripted — allowed*

### E-group — the five recruitments (A6, Sc10)

### BG23 · E1 — Coconut grove (line 23)
- **Used:** Sc10A (415) · **Purpose:** counting life by coconuts (the coconut calculator).
- **Must show:** one low branch with **exactly twelve** coconuts dead centre, shafts of gold light · **Change:** KEEP (the count is sacred — exactly 12)
- **Prompt (line 23, current):**
```
A dense old coconut grove in golden afternoon light, leaning coconut palms with thick ringed trunks, one low branch with exactly twelve coconuts hanging from it, shafts of gold light cutting through the fronds, dust and pollen floating in the beams, coconut husks and dark earth on the ground, a stone at the grove edge, wide frame with the twelve-coconut branch dead centre, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A dense old coconut grove in golden afternoon light, leaning coconut palms with thick ringed trunks, one low branch with exactly twelve coconuts hanging from it, shafts of gold light cutting through the fronds, dust and pollen floating in the beams, coconut husks and dark earth on the ground, a stone at the grove edge, wide frame with the twelve-coconut branch dead centre, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG24 · E2 — Sea shallows (line 24)
- **Used:** Sc10B (427) · **Purpose:** reading the sea by one leaping fish (the wave-watcher).
- **Must show:** the silver fish mid-arc, the long spear on the sand · **Change:** KEEP
- **Prompt (line 24, current):**
```
Waist-deep shallows over a sandy sea floor in hard midday glare, the water clear to the sand, a silver fish mid-arc above the surface, a long spear lying on the sand at the waterline, the horizon dead level, glare and small whitecaps, wide frame from the beach looking out, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
Waist-deep shallows over a sandy sea floor in hard midday glare, the water clear to the sand, a silver fish mid-arc above the surface, a long spear lying on the sand at the waterline, the horizon dead level, glare and small whitecaps, wide frame from the beach looking out, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG25 · E3 — THE X SPOT (set-piece) (line 25)
- **Used:** Sc10C (433) the iconic shot; REUSED in Sc15 (mast) + Sc17/19/22 (match shots) — the most-reused background in the film.
- **Purpose:** the X: two areca palms crossing = the wingers' move.
- **Must show:** the perfect X crossing at the top, dead centre · **Change:** KEEP — DO NOT ALTER (set-piece; every reuse depends on this exact geometry).
- **Prompt (line 25, current):**
```
Two tall, very thin arecanut palms side by side in a dry grove at golden hour, their trunks so flexible that they lean, bending toward each other and crossing in a perfect X at the top against a bright sky, shafts of gold light through the sparse leaves, the dry grove floor scattered with arecanut husks and fallen fronds, low sun raking across the trunks so the crossing point glows, medium-wide frame with the X dead centre, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
Two tall, very thin arecanut palms side by side in a dry grove at golden hour, their trunks so flexible that they lean, bending toward each other and crossing in a perfect X at the top against a bright sky, shafts of gold light through the sparse leaves, the dry grove floor scattered with arecanut husks and fallen fronds, low sun raking across the trunks so the crossing point glows, medium-wide frame with the X dead centre, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG26 · E4 — Coir beach (line 26)
- **Used:** Sc10D (438) · **Purpose:** the rhythm of the pounding boards (no instruments — the thump is the sound).
- **Must show:** long rows of wooden husk-pounding boards, fibre piles · **Change:** KEEP
- **Prompt (line 26, current):**
```
A Kerala coir beach in gold light, long rows of wooden husk-pounding boards in a line, piles of coconut husks and loose golden fibre, half-pounded husks, the sand packed hard from years of pounding, a few coir ropes drying on poles, the sea at the far edge, low gold sun, wide frame along the rows, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A Kerala coir beach in gold light, long rows of wooden husk-pounding boards in a line, piles of coconut husks and loose golden fibre, half-pounded husks, the sand packed hard from years of pounding, a few coir ropes drying on poles, the sea at the far edge, low gold sun, wide frame along the rows, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG27 · E5 — Market alley (line 27)
- **Used:** Sc10E (442) · **Purpose:** the market: the chase, the basket toppling.
- **Must show:** the alley running straight to a vanishing point (the distance rule), mackerel baskets, the tailor's stall · **Change:** KEEP
- **Prompt (line 27, current):**
```
A narrow Kerala village market alley at midday, wooden market tables with baskets of silver mackerel and vegetables, a well at the corner, a tailor's stall with a treadle machine, cattle and carts at the far end, hawkers' stalls with cloth awnings, hard midday glare and short crisp shadows, the alley running straight to a vanishing point, wide frame down the alley, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A narrow Kerala village market alley at midday, wooden market tables with baskets of silver mackerel and vegetables, a well at the corner, a tailor's stall with a treadle machine, cattle and carts at the far end, hawkers' stalls with cloth awnings, hard midday glare and short crisp shadows, the alley running straight to a vanishing point, wide frame down the alley, strict era 1950 — no floodlights, no stadium lights, no light poles, no electric lights, no digital or electronic boards, no modern vehicles (no cars, no trucks, no buses, no scooters), no modern buildings, no glass, no plastic, no logos, no brand text, no watermarks, no anachronisms, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### F-group — the house (A1/A2, 2026 colour)

### BG28 · F1 — The house exterior at dawn (line 28)
- **Used:** Sc1 (124) · **Purpose:** the house at dawn: the Azan over the paddy, the minaret 300 m east.
- **Must show:** the minaret in silhouette, the water tank on a pillar, the meter box, puddles · **Change:** KEEP (already matches A1: tank, meter, minaret, no photographs)
- **Prompt (line 28, current):**
```
A modest Malabar family house at dawn, whitewashed walls streaked with green monsoon algae, a sloping Mangalore-tile roof with moss and a few cracked tiles, a small front veranda with a low parapet and two plain concrete pillars, a dark-brown wooden front door, barred windows with half-open wooden shutters, a plastic chair on the veranda, a concrete water tank on a pillar, an electric meter box on the wall, coconut palms and a mango tree beside the house, a damp dirt yard with puddles and red laterite earth, a rope clothesline, a distant mosque minaret in silhouette against a blue-grey sky with the first pale gold on the horizon, wide frame from the yard, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A modest Malabar family house at dawn, whitewashed walls streaked with green monsoon algae, a sloping Mangalore-tile roof with moss and a few cracked tiles, a small front veranda with a low parapet and two plain concrete pillars, a dark-brown wooden front door, barred windows with half-open wooden shutters, a plastic chair on the veranda, a concrete water tank on a pillar, an electric meter box on the wall, coconut palms and a mango tree beside the house, a damp dirt yard with puddles and red laterite earth, a rope clothesline, a distant mosque minaret in silhouette against a blue-grey sky with the first pale gold on the horizon, wide frame from the yard, strict era 2026 Malabar homestead — no 1950 elements, no modern buildings, no glass, no air conditioners, no televisions, no modern furniture, no photographs on any wall, no logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG29 · F2 — Jaisal's bedroom (line 29)
- **Used:** Sc1 + Sc1A (143) · **Purpose:** his room: the stopped clock, the football under the cot he doesn't look at.
- **Must show:** the football under the cot, the stopped clock, no photographs on any wall · **Change:** KEEP
- **Prompt (line 29, current):**
```
A small bedroom in a Malabar house at dawn, limewashed pale green walls with damp patches near the ceiling, a red-oxide cement floor, a simple wooden cot with a thin striped mattress and a folded cotton sheet, a folded prayer mat at the end of the cot, a plastic chair holding folded clothes, a steel almirah in the corner, a wall clock stopped at the wrong time, a barred window with half-open wooden shutters letting in cold blue light, red-soil-stained football socks drying on the window bar, the dusty corner of an old football under the cot, no photographs or pictures on any wall, a switched-off ceiling fan, wide frame from the doorway, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A small bedroom in a Malabar house at dawn, limewashed pale green walls with damp patches near the ceiling, a red-oxide cement floor, a simple wooden cot with a thin striped mattress and a folded cotton sheet, a folded prayer mat at the end of the cot, a plastic chair holding folded clothes, a steel almirah in the corner, a wall clock stopped at the wrong time, a barred window with half-open wooden shutters letting in cold blue light, red-soil-stained football socks drying on the window bar, the dusty corner of an old football under the cot, no photographs or pictures on any wall, a switched-off ceiling fan, wide frame from the doorway, strict era 2026 Malabar homestead — no 1950 elements, no modern buildings, no glass, no air conditioners, no televisions, no modern furniture, no photographs on any wall, no logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG30 · F3 — The kitchen (line 30)
- **Used:** Sc1 · **Purpose:** the morning starting: steam, mint, the kettle.
- **Must show:** the fridge with fresh mint stems, the dented kettle steaming · **Change:** KEEP
- **Prompt (line 30, current):**
```
A small Kerala kitchen at dawn, a two-burner gas stove on a tiled counter, a dented steel kettle with steam rising, a steel rack of glasses and plates, a plastic bucket and a brass pot, a white single-door fridge with a few fresh mint stems standing in a glass, a window with an iron grille showing orange sunrise, a stone grinder in the corner, a hanging bundle of curry leaves, a wet floor, wide frame from the doorway, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A small Kerala kitchen at dawn, a two-burner gas stove on a tiled counter, a dented steel kettle with steam rising, a steel rack of glasses and plates, a plastic bucket and a brass pot, a white single-door fridge with a few fresh mint stems standing in a glass, a window with an iron grille showing orange sunrise, a stone grinder in the corner, a hanging bundle of curry leaves, a wet floor, wide frame from the doorway, strict era 2026 Malabar homestead — no 1950 elements, no modern buildings, no glass, no air conditioners, no televisions, no modern furniture, no photographs on any wall, no logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG31 · F4 — Grandpa's room (line 31)
- **Used:** Sc1 (1-05..07), Sc4 (4-01, 4-09..11), Sc25 (25-01..05) · **Purpose:** grandpa's stillness: the chair facing the window.
- **Must show:** the easy chair facing the window, the tumbler, nothing on the walls · **Avoid:** a hospital feel · **Change:** KEEP
- **Prompt (line 31, current):**
```
A plain room in a Malabar house with limewashed white walls, a wooden easy chair with long arms facing a barred window with white curtains stirring, a small wooden side table with a steel tumbler and a pair of spectacles, a ceiling fan turning slowly, a bed with a white sheet in the corner, a folded prayer mat on a shelf, a pair of leather sandals under the chair, dust floating in the window light, nothing on the walls, wide frame from the doorway, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A plain room in a Malabar house with limewashed white walls, a wooden easy chair with long arms facing a barred window with white curtains stirring, a small wooden side table with a steel tumbler and a pair of spectacles, a ceiling fan turning slowly, a bed with a white sheet in the corner, a folded prayer mat on a shelf, a pair of leather sandals under the chair, dust floating in the window light, nothing on the walls, wide frame from the doorway, strict era 2026 Malabar homestead — no 1950 elements, no modern buildings, no glass, no air conditioners, no televisions, no modern furniture, no photographs on any wall, no logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG32 · F5 — The backyard + the grave pit (line 32) — ALTER (small)
- **Used:** Sc1–2 (1-08, 2-01), Sc4 (4-02..07) · **Purpose:** a man digging a grave for the past.
- **Must show:** the half-dug pit with fresh red soil, the shovel, the long shape under the torn sack · **Avoid:** a tidy garden
- **Change:** **ADD the A2 details the prompt lacks: the low fence with a gap at the far end + the bund path running down between palms toward the paddy** (the exit route).
- **Prompt (line 32, current):**
```
A Kerala homestead backyard in morning mist, tall coconut palms with thick wet trunks, banana plants with torn leaves, wet red laterite earth, a half-dug pit with fresh red-brown soil heaped beside it, a shovel standing upright in the earth, a long shape under a torn sack beside the pit, a tin-roofed shed, a washbasin with a steel tap and a bucket against the back wall, a coir-rope clothesline, light mist between the trunks, wide frame from the back door, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A Kerala homestead backyard in morning mist, tall coconut palms with thick wet trunks, banana plants with torn leaves, wet red laterite earth, a half-dug pit with fresh red-brown soil heaped beside it, a shovel standing upright in the earth, a long shape under a torn sack beside the pit, a tin-roofed shed, a washbasin with a steel tap and a bucket against the back wall, a coir-rope clothesline, a low fence with a gap at the far end and a bund path running down between the palms toward the paddy, light mist between the trunks, wide frame from the back door, strict era 2026 Malabar homestead — no 1950 elements, no modern buildings, no glass, no air conditioners, no televisions, no modern furniture, no photographs on any wall, no logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG33 · F6 — The washbasin (insert) (line 33)
- **Used:** Sc4 4-08 · **Purpose:** he washes off the mud, but not the past.
- **Must show:** brown water swirling toward the drain · **Avoid:** clean clear water · **Change:** KEEP
- **Prompt (line 33, current):**
```
A concrete washbasin with a steel tap against a limewashed back wall, reddish soil-streaked water swirling toward the drain, a bar of green soap, a towel on a nail, morning light, close frame, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
A concrete washbasin with a steel tap against a limewashed back wall, reddish soil-streaked water swirling toward the drain, a bar of green soap, a towel on a nail, morning light, close frame, strict era 2026 Malabar homestead — no 1950 elements, no modern buildings, no glass, no air conditioners, no televisions, no modern furniture, no photographs on any wall, no logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

### BG34 · F7 — The barred window (line 34)
- **Used:** Sc4 4-01 · **Purpose:** the watcher at the window sees the stillness.
- **Must show:** the barred window at eye level, the chair facing the light inside · **Avoid:** an open modern window · **Change:** KEEP
- **Prompt (line 34, current):**
```
The side of a modest Malabar house with a barred window and half-open wooden shutters at eye level, a view through the bars into a dim room with a chair facing the light, a coconut palm and a plastic chair beside the wall, dappled late-morning sun, wide frame from outside the window, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```
- **Final (paste this):**
```
The side of a modest Malabar house with a barred window and half-open wooden shutters at eye level, a view through the bars into a dim room with a chair facing the light, a coconut palm and a plastic chair beside the wall, dappled late-morning sun, wide frame from outside the window, strict era 2026 Malabar homestead — no 1950 elements, no modern buildings, no glass, no air conditioners, no televisions, no modern furniture, no photographs on any wall, no logos, no brand text, no watermarks, empty scene, no people, no humans, no faces, no hands, shot like a documentary still, natural textures with no smoothing, soft honest lighting, shallow depth of field, subtle film grain, true-to-life colour
```

---

## §3 · The alteration list (what actually changes)

| # | BG# | Change | Why |
|---|---|---|---|
| 1 | **BG8 C1** | REGENERATE at locked A4 scale (BOTH-side galleries five rows, 100×60 m, bunting, tube-lights, ticket booth, ice-cream cart, abandoned scooters, festival feel) | C2 table: the world is now bigger and a festival |
| 2 | **BG9 C2** | REGENERATE after #1 (same ground, from the pitch centre) | same as above |
| 3 | **BG5 B1** | i2i FROM the new C1 (same set, amber light, empty, 0-0 board) | the silent stadium must be the SAME ground |
| 4 | **BG12 C5** | ADD the flex banner: black cloth with silver stars | A4 dressing |
| 5 | **BG32 F5** | ADD the low fence with a gap + the bund path to the paddy | A2 geometry |
| 6 | BG10 C3 | no prompt change — the 3-1 state for Sc23 = post step | avoid a re-roll |
| 7 | all 1950 (A/B/D/E) | rule, not prompt: generate in colour, grade B&W in post, lift the survivors (tees, fire, watch) | the look of the mind-trip |
| 8 | **all 34** | every item now carries a **Final (paste this)** block with the era strict add (§0 R3) already merged in before the tail — paste it as-is or edit it here — and run the ACCEPTANCE CHECK (§0) on every output | the no-spill process (D301) |

Everything else = KEEP as written. All 34 paste-ready finals are collected in
`utilities\env_batch_final_prompts.txt` (line = BG#). After your row-by-row review, paste
the changed lines back into `utilities\env_batch_nodepaste.txt` (queue order = BG#
stays, so the `ep1_env_00NN` / `h3i_env_00NN` numbering is preserved) — or tell me the
line numbers and I'll write them. Regens you queue (D192); every output passes the
ACCEPTANCE CHECK before it's accepted.
