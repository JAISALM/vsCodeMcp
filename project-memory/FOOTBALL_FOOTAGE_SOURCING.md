# FOOTBALL FOOTAGE SOURCING — CORE REUSABLE PLAYBOOK (2026-12-02, verified end-to-end)

> The one doc to open before ANY football-footage hunt. What works, what's dead,
> what we tried, and the standing workflow. Built from the 2026-12-02 session
> (target: Arsenal 2–2 Man City, 2026-11-29) where the author field-tested every tier.

## 0) THE WORKING METHOD (use this first, every time)

**Reddit `r/footballhighlights` = the verified free full-match source (2026).**
How:
1. Open `https://www.reddit.com/r/footballhighlights/` (works in any normal browser).
2. Search the sub (or its /new list) for: `<Home> vs <Away> <dd Mon yyyy>` (e.g.
   "Arsenal vs Manchester City, Premier League, 29 Nov 2026").
   → Per-match threads exist within ~1 day of the game; top commenters drop file links.
3. Read the COMMENTS — active providers seen 2026-12-02 (reliable, multi-language
   versions, 1080p–2160p): **u/DemonOfNorth** (Top 1% commenter), **u/Ok_Friend_530**
   (Sky Main Event 2160p UHD fulls), **u/jack_D_beast** (per-match Gofile fulls),
   u/GoaltoGoals (extended highlights).
4. Link types you'll see (all human-downloadable, no client needed):
   - **Gofile** `https://gofile.io/d/<id>` — BEST: open → click Download. Free, no
     signup, no client. Speed-throttled on free tier (pick the 1080p ~3–5 GB file over
     the 2160p ~10 GB pair when bandwidth matters). Files are usually single MKV
     (e.g. `EPL.2026.11.29.Arsenal.vs.Manchester.City.1080p.HDTV.DD5.1.x264-RMZ.mkv`).
   - **MEGA** `https://mega.nz/file/<id>` — free MEGA account, 5 GB/24h, download via
     web or MEGA app.
   - **soccerhighlightshd.com** — extended highlights pages (e.g. 18-min 1080p).
   - **rutracker** `https://rutracker.org/forum/viewtopic.php?t=...` — torrents
     (needs a torrent client; author's rutracker.nl attempt = gated, not his path).
5. There is ALSO a daily digest post by **u/noisyland** (Top 1%): "Various `<date>`
   football torrents & fileshares (full matches)" — every match of the day, each line
   tagged TORRENT and/or FILESHARING (EPL/La Liga/Bundesliga/Serie A/Ligue 1/MLS...).
   Use it when a specific per-match thread doesn't exist.
6. BBC MOTD episodes (720p, ~1h30m, MEGA) also surface in this sub — useful for
   post-match analysis context.

**VERIFIED EXAMPLE (2026-11-29 target, all confirmed live 12-02):**
- Thread: `https://www.reddit.com/r/footballhighlights/comments/1y8mahb/`
- 1080p single file 4.9 GB: `https://gofile.io/d/7kxp4XP4`
- 2160p UHD (2×~5 GB halves): `https://gofile.io/d/0fo6Qpbf`
- 18:15 extended: `https://soccerhighlightshd.com/arsenal-vs-manchester-city/2026/11/29/` ← **DOWNLOADED by author** → `F:\football_made_simple\arsenal_vs_mancity_11292026.mp4` (18:12, 720p, 323 MB ✅)
- 1080p alt: `https://gofile.io/d/H6yYCNBR`

## 1) FULL SITE LADDER TRIED 2026-12-02 (results in author's India browser)

| Tier / site | Result |
|---|---|
| **Reddit r/footballhighlights (Gofile/MEGA)** | ✅ **WORKS — the source** (links above, files verified on host) |
| **footballorgin.com** | ⚠️ ALIVE & has every target-league match same-day (9.4K posts, daily uploads) — playback works in browser (mixdrop player → direct mp4 on `*.mxcontent.net`), BUT right-click save blocked by player JS + CDN 403s all non-browser clients (UA/Referer/Sec-Fetch all tried; in-page fetch = CORS) = watch-only for us. Keep as fallback viewer + link-finder. |
| **footballia.eu** | ✅ ALIVE (50K-match archive) but = HISTORICAL library; recent uploads lag ~30 days. Good for old matches, useless for last-72h. (footballia.org/.net = DNS-DEAD for author — use .eu) |
| **Kooora.com** | ❌ stats/match-centre only — no usable VOD for author |
| **YallaShoot** | ❌ "yesterday matches" list, no download option |
| **Footfull.com / footyfull.com** | ❌ DNS-DEAD (footfull.com was PARKED on hugedomains = sold) |
| **Footflix.site** (the old footy-full family) | ❌ DNS-DEAD (confirmed dead by the Reddit thread too, 4mo ago) |
| **FullMatchHD / fullmatcharchive** | ❌ DNS-DEAD (rotating clones, all dead) |
| **rutracker.nl** | ⚠️ gated for author (invite/login) — skip; rutracker.org topics work IF you have a torrent client |
| **YouTube** (full matches) | ⚠️ his browser plays fine; from our machine = IP-throttled (storyboards only, all clients) — extended highlights (8–18 min) are the YouTube-savvy tier; fulls better via Reddit |
| **wheresthematch.com/live-streams/** | ✅ useful LIVE SITE TRACKER (operating vs seized, Oct 2026): operating = 6streams, 720pstream, Futbollibre, MamaHD, CricTime...; seized = Buffstreams, Crackstreams, CricHD. For live matches, not VOD. |
| **FIFA+ / UEFA.tv / FanCode / JioCinema** | legal free tiers (region-dependent) — fine for highlights, not our pirate-grade fulls |

## 2) DROP + NAMING (author's convention, 2026-12-02)

- **Drop folder (this season's workspace): `F:\football_made_simple\`** (author's
  football workspace — also holds his reference .eml tactical articles +
  Tactical_Glossary.pdf). Older convention `D:\models\shorts\tactical\footage\inbox\`
  still valid as backup.
- Naming: `arsenal_vs_mancity_11292026.mp4` style (teams + date) is FINE — agent
  will rename/organize if needed. Quality: 720p acceptable (author).
- After drop, agent runs: **ffprobe verify (duration/res/codec) → T0 data-sheet
  cross-check → D327 board → D328 <90s short → deep-dive.**

## 3) PRODUCTION ORDER (author, 2026-12-02 16:1x — governs sequencing)

1. **TACTICAL VIDEO from the 18-min extended FIRST** (board + narration, coach-level,
   D327 format; NO match footage in published video — D330; NO music — D041).
2. **90-SECOND SHORT = the audience-acquisition piece** (YouTube Shorts + Instagram +
   Facebook, @malabarballer): detail-rich (HOOK→SETUP→MECHANISM→THE DIFFERENCE→CTA,
   D328), **full tactical video link in the DESCRIPTION** → drives YouTube watch-hours
   when people follow through.
3. **90-MIN DEEP DIVE** planned after (needs the full-match file: links in §0;
   author to grab `gofile.io/d/7kxp4XP4` 1080p when ready).
4. Funnel rule (D329): deep-dive long-form (YouTube) + 90-sec shorts (IG/FB) → CTA.

## 4) AGENT SIDE-STACK (parked, reusable if automation returns)

- `utilities\page_dump.py` / `x_cdp_fetch.py` — open ANY page in author's LIVE Brave
  (CDP :9222), dump text+links. The tier that read X, Reddit, footballorgin, Gofile.
- `utilities\mixdrop_*.py` — mixdrop player mechanics (play click → direct mp4 URL).
- `utilities\yt_cdp_download.py` — YouTube CDP Fetch-intercept downloader (YouTube
  full-match tier, if IP-throttle ever lifts).
- `utilities\export_cdp_cookies.ps1` — raw CDP cookie export (Netscape format).
- Data T0: ESPN site API via `fetch_match.py` (proven); sheet for 11-29 already at
  `D:\models\shorts\tactical\arsenal_mancity_11-29_data.md`.

## 5) DECISION LOG POINTERS

- D329 = scope/funnel/cherry-pick · D330 = no footage in published video ·
  D331(a–k) = manual mode, site maps v1→v2→Reddit, mixdrop mechanics,
  production order, drop folder. All in `project-memory\DECISIONS.md`.
- Current task state: `project-memory\CURRENT_TASK.md` (top section).
