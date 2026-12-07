# lesson-api — channel 1 daily engine API (D393 / D394)

**Stack (verified on this machine 2026-12-08):** JDK **25 LTS** (Temurin
`C:\Program Files\Eclipse Adoptium\jdk-25.0.3.9-hotspot`, JAVA_HOME set) +
**Spring Boot 4.2.0** (latest stable on Maven Central) + **Maven 3.9.16**.
Port **8090** (free — verified; not 8188/8106/8107/8108/9222/9223/3080).

**What it is:** the interval program + TOP-5 selection as a proper Java service —
NOT a wrapper over the Python. The rules (Knobs.java) are data + math, mirrored
1:1 by `utilities/lesson_ledger.py`; both write/read the SAME truth file
(`data/lesson/ledger.jsonl` — L0, git-versioned) — zero divergence, no database
(MongoDB = overkill at ~1000 rows in 2 years, D393).

**Contract (D393, author's words):** context he picked that day → scored pool →
interval/overlap/dedup gates → **TOP 5** → **HE PICKS 1 FROM THE 5**.

## Run

```bat
cd D:\models\vsCodeMcp\services\lesson-api
mvn spring-boot:run                     :: dev
mvn -q package && java -jar target\lesson-api.jar   :: prod jar
```

## Endpoints

```
GET  /health
GET  /api/candidates?context=hardship,comfort,palestine&n=5     <- THE DAILY GATE
GET  /api/episodes?since=2026-12-01&type=verse&ref=2:286
POST /api/episodes          {"date":"2026-12-08","type":"verse","ref":"2:286",
                             "surah":"2","ayah_from":286,"ayah_to":286,
                             "source":"THE QURAN 2:286","context":"hardship,palestine",
                             "title":"...","file":"data/daily/...","status":"produced"}
GET  /api/episodes/export.csv    <- the author's xlsx view (his exact columns)
GET  /api/stats
```

## Tests

`mvn test` — parity with the Python self-test, incl. the author's exact overlap
case (7:25-28 → 7:23-27: 21d allowed / 5d blocked).

## Knobs (ONE place — Knobs.java; Python mirror: lesson_ledger.py KNOBS)

verse 30d · hadith 45d · story 60d · calendar 21d exact-repeat ·
same-surah overlap >= 14d · same-surah disjoint -0.5 · same-context-7d -1.0.

## Access from phone/laptop (D394 — the workstation angle)

Tailscale = the deployment layer: the PC is an always-on workstation; once the
author links his Tailscale account (`tailscale up` → open the URL, 1 min, free
personal plan), the API + the DSH GUI are reachable on the tailnet from his
phone/laptop — private, unlimited, zero free-tier limits. Free cloud hosting
(Render/Railway/Fly) stays the fallback ONLY for when the PC is off.
