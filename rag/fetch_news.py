"""Daily news fetchers: Reddit (JSON API), HuggingFace (API), X (syndication, best-effort).

All unauthenticated. Every failure is logged, not fatal — the next daily run retries.
Output: one .md file per item in news/<YYYY-MM-DD>/ + a daily digest + seen.json dedup.
"""
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta

import requests

ROOT = os.path.dirname(os.path.abspath(__file__))
NEWS_DIR = os.path.join(ROOT, "news")
STATE = os.path.join(NEWS_DIR, "state")
LOGS = os.path.join(NEWS_DIR, "logs")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 DSH-RAG/1.0"

CFG = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))

MCP_FETCH = os.path.join(ROOT, "mcp_fetch.js")
NODE = "node"


def _mcp_fetch(url, max_len=12000, timeout=90):
    """Fetch a URL with the SAME engine VS Code's websearch MCP uses
    (D:\\MCP\\web-search-mcp: axios fast path -> randomized chromium fallback).
    Returns (status, text, err). status in success|blocked|low_quality|error."""
    import subprocess
    try:
        res = subprocess.run([NODE, MCP_FETCH, url, str(max_len)],
                             capture_output=True, text=True, timeout=timeout,
                             encoding="utf-8", errors="replace")
        for line in (res.stdout or "").splitlines():
            line = line.strip()
            if line.startswith("{"):
                d = json.loads(line)
                return d.get("fetchStatus", "error"), d.get("content") or "", d.get("error")
        return "error", "", (res.stderr or "no JSON on stdout")[:200]
    except Exception as e:
        return "error", "", str(e)[:200]


def _parse_redlib(html):
    """Best-effort parse of a redlib (libreddit-fork) HTML top page -> post dicts.

    Markup varies across mirror versions, so every field is best-effort regex;
    a block only counts if a /comments/ anchor is found.
    """
    posts = []
    for b in re.split(r'class="thing', html)[1:]:
        m_title = re.search(r'<a[^>]+href="([^"]*?/comments/[a-z0-9]+/[^"]*)"[^>]*>(.*?)</a>', b, re.S)
        if not m_title:
            continue
        href = m_title.group(1)
        title = re.sub(r'<[^>]+>', '', m_title.group(2)).strip()
        m_id = re.search(r'/comments/([a-z0-9]+)/', href)
        m_score = re.search(r'title="([\d,]+)"', b[:4000])
        m_author = re.search(r'href="(/user/[^"]+)"', b)
        m_time = re.search(r'<time[^>]+title="([^"]+)"', b) or re.search(r'<time[^>]*>([^<]+)</time>', b)
        posts.append({
            "id": m_id.group(1) if m_id else re.sub(r"[^a-z0-9]", "_", href)[-30:],
            "title": title,
            "url": ("https://www.reddit.com" + href) if href.startswith("/") else href,
            "score": int(m_score.group(1).replace(",", "")) if m_score else 0,
            "author": m_author.group(1).split("/")[-1] if m_author else None,
            "time": m_time.group(1).strip() if m_time else None,
        })
    return posts


def _seen():
    os.makedirs(STATE, exist_ok=True)
    p = os.path.join(STATE, "seen.json")
    if os.path.exists(p):
        return json.load(open(p, encoding="utf-8"))
    return {}


def _save_seen(seen):
    os.makedirs(STATE, exist_ok=True)
    json.dump(seen, open(os.path.join(STATE, "seen.json"), "w", encoding="utf-8"), indent=0)


def _save_item(date, source, item_id, title, url, body, extra_meta):
    seen = _seen()
    key = f"{source}:{item_id}"
    if key in seen:
        return None
    os.makedirs(os.path.join(NEWS_DIR, date), exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9_-]", "_", item_id)[:60]
    safe_src = re.sub(r"[^A-Za-z0-9_-]", "_", source)[:24]
    fn = os.path.join(NEWS_DIR, date, f"{safe_src}_{safe}.md")
    if os.path.exists(fn):
        seen[key] = date
        _save_seen(seen)
        return None
    meta = {"source": source, "id": item_id, "url": url, "fetched": date}
    meta.update(extra_meta)
    hdr = "\n".join(f"{k}: {v}" for k, v in meta.items() if v is not None)
    with open(fn, "w", encoding="utf-8") as f:
        f.write(f"---\n{hdr}\n---\n\n# {title}\n\n{body}\n")
    seen[key] = date
    return fn


def fetch_reddit(date, log):
    out = []
    enrich_queue = []  # (sub, id, url, score) — depth-tier candidates (2026-11-17)
    limit = CFG.get("reddit_limit_per_sub", 30)
    for sub in CFG["subreddits"]:
        data = None
        # tier 1: JSON API. Attach REDDIT_SESSION_COOKIE when set (user env,
        # 2026-10-25 — the cookie itself is VALID, verified via JWT exp 2026-10-26;
        # but a valid cookie does NOT beat an IP-level wall: 2026-10-26 matrix test
        # returned 403 on every .json host with AND without the cookie).
        hdrs = {"User-Agent": UA}
        cookie = os.environ.get("REDDIT_SESSION_COOKIE", "")
        if cookie:
            hdrs["Cookie"] = f"reddit_session={cookie}"
        for period in ("day", "week"):
            if data is not None:
                break
            purl = f"https://www.reddit.com/r/{sub}/top.json?t={period}&limit={limit}&raw_json=1"
            try:
                r = requests.get(purl, headers=hdrs, timeout=30)
                if r.status_code == 200:
                    data = r.json()
                else:
                    log.append(f"reddit r/{sub} ({period}): HTTP {r.status_code}")
            except Exception as e:
                log.append(f"reddit r/{sub} ({period}): {e}")
        if data is None:
            # tier 2: VS Code's own engine (D:\MCP\web-search-mcp: axios + randomized chromium)
            status, txt2, err = _mcp_fetch(
                f"https://www.reddit.com/r/{sub}/top.json?t=day&limit={limit}&raw_json=1", 16000)
            if status == "success":
                s = txt2.find("[")
                e2 = txt2.rfind("]")
                if s >= 0 and e2 > s:
                    try:
                        data = {"data": {"children": json.loads(txt2[s:e2 + 1])}}
                    except Exception:
                        pass
            if data is not None:
                log.append(f"reddit r/{sub}: via web-search-mcp engine (VS Code engine)")
            else:
                log.append(f"reddit r/{sub}: mcp engine {status} ({err or 'no JSON array'})")
        if data is None:
            # tier 2b: redlib mirror — Anubis proof-of-work is auto-solved by the
            # engine's chromium (verified 2026-10-26 that the gate is JS-computable).
            # Best-effort: if a mirror's markup resists _parse_redlib, log and move on.
            for mirror in CFG.get("reddit_mirrors", []):
                if data is not None:
                    break
                murl = f"https://{mirror}/r/{sub}/top?t=week"
                try:
                    mstatus, html, merr = _mcp_fetch(murl, 24000)
                except Exception as e:
                    log.append(f"reddit r/{sub}: mirror {mirror} fetch failed: {e}")
                    continue
                if mstatus == "success" and len(html) > 2000:
                    posts = _parse_redlib(html)
                    if posts:
                        saved = 0
                        for p in posts[:limit]:
                            fn = _save_item(date, f"reddit/{sub}", p["id"], p["title"],
                                            p["url"], p["title"][:6000],
                                            {"author": p["author"], "score": p["score"],
                                             "age": p["time"],
                                             "note": f"redlib mirror {mirror} (reddit.com walled)"})
                            if fn:
                                saved += 1
                        log.append(f"reddit r/{sub}: via redlib mirror {mirror} ({saved} new posts)")
                        if saved:
                            data = {"data": {"children": []}}
                            break
                    else:
                        log.append(f"reddit r/{sub}: mirror {mirror} returned HTML but no posts parsed")
                else:
                    log.append(f"reddit r/{sub}: mirror {mirror} {mstatus} ({merr or 'no content'})")
        if data is None:
            # tier 3 (VERIFIED WORKING 2026-10-26): browser-rendered HTML top page.
            # The JSON API is IP-walled (403 with AND without a valid session cookie),
            # but the HTML top page auto-solves the JS challenge in the persistent
            # profile and renders shreddit-post cards carrying title/score/author/
            # created-timestamp/comment-count as attributes (reddit_html_top.py).
            # This is exactly what VS Code's integrated browser does — same engine.
            html_posts = None
            try:
                import subprocess
                env = dict(os.environ)
                env["PYTHONIOENCODING"] = "utf-8"
                # Pin the child's temp into the workspace (verified 2026-10-26: a
                # nested child doing mkdtemp in the system Temp gets EPERM under
                # the session's file-sandbox scope; a workspace temp dir works).
                _pin = os.path.join(ROOT, "temp")
                os.makedirs(_pin, exist_ok=True)
                for _k in ("TEMP", "TMP", "TMPDIR"):
                    env[_k] = _pin
                res = subprocess.run(
                    [r"C:\Program Files\Python310\python.exe",
                     os.path.join(ROOT, "reddit_html_top.py"), sub, "week"],
                    capture_output=True, text=True, timeout=300, encoding="utf-8",
                    errors="replace", env=env)
                if res.returncode == 0:
                    try:
                        html_posts = json.loads(res.stdout)
                    except Exception:
                        log.append(f"reddit r/{sub}: HTML tier stdout unparseable")
                else:
                    tail = (res.stderr or "").strip().splitlines()
                    log.append(f"reddit r/{sub}: HTML top page tier rc={res.returncode} "
                               f"{' | '.join(tail[-4:])[:400] or 'no posts rendered'}")
                # grace for the profile lock to release before the next sub
                time.sleep(5)
            except Exception as e:
                log.append(f"reddit r/{sub} HTML top page tier failed: {e}")
            if html_posts is not None:
                saved = 0
                for p in html_posts:
                    fn = _save_item(date, f"reddit/{sub}", p["id"], p["title"],
                                    p["url"] or f"https://www.reddit.com/r/{sub}/",
                                    p["title"],
                                    {"author": p["author"], "score": p["score"],
                                     "age": p["created"], "comments": p["comments"],
                                     "note": "browser-rendered HTML top page (JSON API walled)"})
                    if fn:
                        saved += 1
                        enrich_queue.append((sub, p["id"],
                                             p["url"] or f"https://www.reddit.com/r/{sub}/",
                                             p["score"] or 0))
                log.append(f"reddit r/{sub}: via HTML top page tier "
                           f"({saved} new of {len(html_posts)} posts)")
            else:
                log.append(f"reddit r/{sub}: HTML top page tier got no posts "
                           f"(gated this run); retry next run")
            continue
        try:
            for ch in data["data"]["children"]:
                d = ch["data"]
                if d.get("sticked") or d.get("stickied"):
                    continue
                body = (d.get("selftext") or d.get("title") or "")[:6000]
                fn = _save_item(date, f"reddit/{sub}", d["id"], d.get("title", "?"),
                                d.get("permalink", ""), body,
                                {"author": d.get("author"), "score": d.get("score"),
                                 "comments": d.get("num_comments"),
                                 "flair": d.get("link_flair_text")})
                if fn:
                    out.append(fn)
                    if d.get("permalink"):
                        enrich_queue.append((sub, d["id"],
                                             f"https://www.reddit.com{d['permalink']}",
                                             d.get("score") or 0))
        except Exception as e:
            log.append(f"reddit r/{sub}: parse error {e}")
    # depth tier (2026-11-17): the list tiers carry title/score only — the
    # .json endpoints are IP-rate-limited even with a valid session cookie
    # (verified 2026-11-17: HTTP 403 with cookie, browser "whoa"/"Blocked").
    # The HTML POST PAGES render in the same persistent profile the card tier
    # uses, so the top-scoring NEW posts get a per-post browser-head pass for
    # the full body + top comments (reddit_post_fetch.py, paced, best-effort).
    if enrich_queue:
        _enrich_reddit_posts(date, log, enrich_queue)
    return out


def fetch_reddit_new(date, log):
    """Intra-day NEW-list coverage (2026-11-29, author: "these ind of finds
    should be done through RAG, but still i need to do things manually").
    Root cause: the top-list tiers only see what is ALREADY ranked - a post a
    few hours old (e.g. a release post) is not in the top-30 snapshot yet, so
    it is missed until it climbs (the author kept discovering such posts by
    hand and pasting links). For each sub, browser-render the NEW list (the
    same proven card tier as the top page, reddit_html_new.py), save the fresh
    posts (dedup via _save_item/seen.json), and depth-enrich the genuinely-new
    ones that were not already enriched in this run (same pacing/backoff
    rules as the top tier's depth pass)."""
    import subprocess
    out = []
    enrich_queue = []
    limit = CFG.get("reddit_new_limit_per_sub", 30)
    for sub in CFG["subreddits"]:
        html_posts = None
        try:
            env = dict(os.environ)
            env["PYTHONIOENCODING"] = "utf-8"
            _pin = os.path.join(ROOT, "temp")
            os.makedirs(_pin, exist_ok=True)
            for _k in ("TEMP", "TMP", "TMPDIR"):
                env[_k] = _pin
            res = subprocess.run(
                [r"C:\Program Files\Python310\python.exe",
                 os.path.join(ROOT, "reddit_html_new.py"), sub],
                capture_output=True, text=True, timeout=300,
                encoding="utf-8", errors="replace", env=env)
            if res.returncode == 0:
                try:
                    html_posts = json.loads(res.stdout)
                except Exception:
                    log.append(f"reddit r/{sub} (new): stdout unparseable")
            else:
                tail = (res.stderr or "").strip().splitlines()
                log.append(f"reddit r/{sub} (new list): rc={res.returncode} "
                           f"{' | '.join(tail[-3:])[:300] or 'no posts rendered'}")
            time.sleep(5)  # profile-lock grace between subs (same as top tier)
        except Exception as e:
            log.append(f"reddit r/{sub} (new list) failed: {e}")
            continue
        if html_posts is None:
            continue
        saved = 0
        for idx, p in enumerate(html_posts[:limit]):
            fn = _save_item(date, f"reddit/{sub}", p["id"], p["title"],
                            p["url"] or f"https://www.reddit.com/r/{sub}/",
                            p["title"],
                            {"author": p.get("author"), "score": p.get("score"),
                             "age": p.get("created"), "comments": p.get("comments"),
                             "note": "browser-rendered HTML NEW list (intra-day coverage, 2026-11-29)"})
            if fn:
                saved += 1
                out.append(fn)
                # Enqueue for depth only if not already enriched in THIS run
                # (a post in both the top snapshot and the new list was already
                # depth-enriched by the top pass, which rewrites the same file).
                # Restrict to the NEWEST 8 per sub (the new list is newest-first):
                # the morning top pass already covers high-scored posts; the
                # fresh low-scored ones are exactly the release posts the author
                # used to find by hand (2026-11-29 test: top-by-score picked a
                # month-old pinned post over the day's releases).
                if idx < 8:
                    try:
                        already = "enriched: true" in open(fn, encoding="utf-8").read()
                    except Exception:
                        already = False
                    if not already:
                        enrich_queue.append((sub, p["id"],
                                             p["url"] or f"https://www.reddit.com/r/{sub}/",
                                             p.get("score") or 0))
        log.append(f"reddit r/{sub} (new list): {saved} new of {len(html_posts)} posts")
    if enrich_queue:
        _enrich_reddit_posts(date, log, enrich_queue)
    return out


def fetch_reddit_search(date, log):
    """Reddit KEYWORD search tier (2026-11-30, D292 — author: "lets try the
    keywords for getting the posts … we should give same priority to the
    keywords as well"; D294 scoping — author: "for reddit, we dont need to go
    further beyond the usual subreddits, qwen, localllama, comfyui, stable
    diffusion, neural cinema etc would be fine"). Closes the structural blind
    spot of the list tiers: a few-days-old post that is no longer hot (top)
    and not today's (new) is invisible to BOTH.

    Routing (every tier measured 2026-11-30): browser head = network-policy
    wall on SEARCH pages · engine (mcp_fetch.js) = unsolved challenge shell
    · JSON API = IP-walled → PLAIN XHR to /svc/shreddit/search/ through the
    user's real browser context (CDP :9222) = 200 SSR first page, no tab
    opened, no head-profile lock. The SERP is GLOBAL — Reddit silently IGNORES
    the `subreddit=` param (measured: identical results with/without; sub-
    search pages hydrate client-side, results not reachable via XHR or the
    captured graphql calls) — so sub-scoping is CLIENT-SIDE: each card's href
    carries its subreddit, and items outside `reddit_search_scope` (the
    author's usual subs, config) are dropped. The SERP also blends true
    matches with trending filler — the title-relevance filter (reddit_search.
    relevance_filter) is the second gate. D202: a CDP-down skip names the
    next tier."""
    import urllib.parse
    terms = (CFG.get("reddit_search_terms") or [])[:6]
    scope = CFG.get("reddit_search_scope")
    pages = int(CFG.get("reddit_search_pages", 3))
    if not terms:
        return []
    if not _cdp_live():
        log.append("reddit_search: CDP :9222 down — tier skipped; next tier = "
                   "real browser (author one-time action: close ALL Brave "
                   "windows once; the D278 startup item re-attaches the flag)")
        return []
    try:
        import reddit_search as _rs
    except Exception as e:
        log.append(f"reddit_search: unavailable ({e})")
        return []
    out = []
    for i, term in enumerate(terms):
        if i:
            time.sleep(8)  # pacing — depth-tier rule (no bursts)
        slug = term[:24].lower()
        try:
            items = _rs.fetch_serp(term, "week", pages=pages)
            in_scope = _rs.scope_filter(items, scope)
            kept = _rs.relevance_filter(in_scope, term)
            saved = 0
            for it in kept:
                fn = _save_item(date, f"reddit_search/{slug}", it["id"],
                                it["title"], it["url"], it["title"],
                                {"sub": it.get("sub", ""),
                                 "note": f"reddit keyword search {term!r} "
                                         "(2026-11-30, D292, scoped D294)"})
                if fn:
                    saved += 1
                    out.append(fn)
            log.append(f"reddit_search {term!r}: {len(in_scope)} of "
                       f"{len(items)} SERP items in scope, {len(kept)} kept, "
                       f"{saved} new"
                       + ("" if items else " (empty SERP)"))
        except Exception as e:
            log.append(f"reddit_search {term!r}: {e}")
    return out


def _depth_wall_active():
    """True if the post-page IP wall was seen within the backoff window.
    2026-11-28 (author: "why are we blocked and you haven't reported anything"):
    while walled, STOP probing post pages — each probe may extend the flag
    (the 11-23 pacing rule)."""
    try:
        m = json.load(open(os.path.join(ROOT, "state", "reddit_depth_walled.json")))
        return (time.time() - m.get("at", 0)) < m.get("hours", 12) * 3600
    except Exception:
        return False


def _set_depth_wall(hours=12):
    d = os.path.join(ROOT, "state")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "reddit_depth_walled.json"), "w") as f:
        json.dump({"at": time.time(), "hours": hours}, f)


def _cdp_live():
    """Is the user's real Brave running with --remote-debugging-port=9222?
    (the top tier — real_browser_fetch.py auto-launches Brave with the flag
    only when NO Brave instance is running; a running unflagged instance
    cannot be flagged in place.)"""
    import socket
    s = socket.socket()
    s.settimeout(1.5)
    try:
        s.connect(("127.0.0.1", 9222))
        return True
    except Exception:
        return False
    finally:
        s.close()


def _depth_wall_markers(text):
    low = (text or "").lower()
    return ("whoa there" in low or "network policy" in low
            or "prove your humanity" in low)


def _depth_via_cdp(log, by_url, date):
    """CDP fallback (top tier): route the depth pass through the user's real
    logged-in Brave via :9222 (utilities\\real_browser_fetch.py). Paced 10 s
    apart. The shreddit post page renders the top comments inline, so the
    plain-text output carries body + comments."""
    import subprocess
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    _pin = os.path.join(ROOT, "temp")
    os.makedirs(_pin, exist_ok=True)
    for _k in ("TEMP", "TMP", "TMPDIR"):
        env[_k] = _pin
    script = os.path.join(ROOT, "..", "utilities", "real_browser_fetch.py")
    got = 0
    for i, u in enumerate(by_url):
        if i:
            time.sleep(10)
        try:
            res = subprocess.run(
                [r"C:\Program Files\Python310\python.exe", script, u, "--text"],
                capture_output=True, text=True, timeout=240,
                encoding="utf-8", errors="replace", env=env)
        except Exception as e:
            log.append(f"reddit CDP tier failed for {u}: {e}")
            return
        body = (res.stdout or "").strip()
        if res.returncode != 0 or _depth_wall_markers(body) or len(body) < 400:
            log.append(f"reddit CDP tier blocked/empty for {u} (rc={res.returncode}) — "
                       f"Brave must run with --remote-debugging-port=9222 "
                       f"(close ALL Brave windows once so the flag can attach)")
            return
        _sub, _pid, _sc = by_url[u]
        safe = re.sub(r"[^A-Za-z0-9_-]", "_", _pid)[:60]
        safe_src = re.sub(r"[^A-Za-z0-9_-]", "_", f"reddit/{_sub}")[:24]
        fn = os.path.join(NEWS_DIR, date, f"{safe_src}_{safe}.md")
        hdr = (f"source: reddit/{_sub}\nid: {_pid}\nurl: {u}\nfetched: {date}\n"
               f"score: {_sc}\nenriched: true\n"
               f"note: full text via real-browser CDP tier (post-page head tier walled 2026-11-28)")
        with open(fn, "w", encoding="utf-8") as f:
            f.write(f"---\n{hdr}\n---\n\n# reddit/{_sub} post {_pid}\n\n{body[:8000]}\n")
        got += 1
    log.append(f"reddit CDP tier (real browser): {got}/{len(by_url)} post pages fetched")


def _enrich_reddit_posts(date, log, queue):
    """Depth tier: full body + top comments for the top-scoring new posts
    (one browser session, paced 10 s apart, stops on the first whole-IP
    rate-limit; remaining posts enrich on a later run). Rewrites the card-tier
    store file (same name _save_item would produce) with the full content."""
    import subprocess
    max_posts = CFG.get("reddit_enrich_max", 4)
    queue = sorted(queue, key=lambda t: -(t[3] or 0))[:max_posts]
    by_url = {}
    for _sub, _pid, u, _sc in queue:
        by_url[u] = (_sub, _pid, _sc)
    walled = _depth_wall_active()
    cdp = _cdp_live()
    if walled and not cdp:
        # 2026-11-28: do NOT re-probe a walled post-page surface (each probe
        # may extend the IP flag). The list tier keeps running on its own.
        log.append("reddit depth tier SKIPPED — post pages IP-walled (network-policy "
                   "flag; backoff to stop re-extending the flag). next tier: real-browser "
                   "CDP — close ALL Brave windows once (relaunches with "
                   "--remote-debugging-port=9222) and the next run routes through it")
        return
    if walled and cdp:
        # head is walled but the real browser is live — route straight through it
        _depth_via_cdp(log, by_url, date)
        return
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    _pin = os.path.join(ROOT, "temp")
    os.makedirs(_pin, exist_ok=True)
    for _k in ("TEMP", "TMP", "TMPDIR"):
        env[_k] = _pin
    try:
        # 2026-11-28 (D279): depth head = STEALTH head (real browser binary, own
        # profile, own port, no automation fingerprint) — the old bundled-Chromium
        # head (reddit_post_fetch.py) is what Reddit’s 11-23 wall keys on.
        res = subprocess.run(
                [r"C:\Program Files\Python310\python.exe",
                 os.path.join(ROOT, "stealth_post_fetch.py"),
                 *[u for u in by_url], "--top", "5"],
                capture_output=True, text=True, timeout=900, encoding="utf-8",
                errors="replace", env=env)
    except Exception as e:
        log.append(f"reddit depth tier failed: {e}")
        return
    data = json.loads(res.stdout) if res.stdout.strip().startswith("{") else None
    if not data:
        if _depth_wall_markers((res.stderr or "") + (res.stdout or "")):
            _set_depth_wall()
            log.append(f"reddit depth tier WALLED (network-policy block on post pages) — "
                       f"12 h backoff set. failed tier: browser head. next tier: "
                       f"real-browser CDP (Brave --remote-debugging-port=9222). "
                       f"raw: {(res.stderr or '').strip()[-160:]}")
        else:
            log.append(f"reddit depth tier: no JSON (rc={res.returncode} "
                       f"{(res.stderr or '').strip()[-200:]})")
        if cdp:
            _depth_via_cdp(log, by_url, date)
        return
    enriched = 0
    for r in data.get("results") or []:
        hit = by_url.get(r["url"])
        if not hit or not (r.get("body") or r.get("comments")):
            continue
        _sub, _pid, _sc = hit
        safe = re.sub(r"[^A-Za-z0-9_-]", "_", _pid)[:60]
        safe_src = re.sub(r"[^A-Za-z0-9_-]", "_", f"reddit/{_sub}")[:24]
        fn = os.path.join(NEWS_DIR, date, f"{safe_src}_{safe}.md")
        lines = [r["body"][:6000], ""]
        if r.get("comments"):
            lines.append("## Top comments (per-post browser-head depth tier)")
            for c in r["comments"]:
                # 2026-11-29: stealth_post_fetch emits COMMENTS AS STRINGS
                # (author + age inlined in the text); the dict form is kept for
                # any structured tier. (Old code assumed dicts only and crashed
                # on the string form - AttributeError on the first new post.)
                if isinstance(c, dict):
                    who = f"u/{c.get('author') or '?'}"
                    sc = f" ({c['score']} pts)" if c.get("score") else ""
                    lines.append(f"### {who}{sc}\n\n{c.get('text', '')}")
                else:
                    lines.append(str(c))
        hdr = (f"source: reddit/{_sub}\n"
               f"id: {_pid}\n"
               f"url: {r['url']}\n"
               f"fetched: {date}\n"
               f"score: {_sc}\n"
               f"enriched: true\n"
               f"title: {r.get('title', '')}\n"
               f"note: full body + top comments via per-post browser head "
               f"(JSON API IP-rate-limited even with valid session cookie, 2026-11-17)")
        with open(fn, "w", encoding="utf-8") as f:
            f.write(f"---\n{hdr}\n---\n\n# {r.get('title') or _pid}\n\n"
                    + "\n".join(lines) + "\n")
        # D280 (2026-11-28): link/asset harvest — the thread's actual assets
        # (workflow/model links, author handles, already-on-disk files) are
        # surfaced STRUCTURALLY instead of left in prose for a human to dig
        # out (author directive: "it always needs a human help").
        try:
            from link_harvest import harvest_text, render_assets_md
            _harvest_src = (r.get("body") or "") + "\n" + "\n".join(
                (c.get("text") if isinstance(c, dict) else str(c))
                for c in (r.get("comments") or []))
            assets = harvest_text(_harvest_src)
            _am = render_assets_md(assets)
            if _am:
                with open(fn, "a", encoding="utf-8") as f:
                    f.write(_am)
            if assets.get("local_matches"):
                log.append(f"reddit depth tier: post {_pid} — thread link "
                           f"MATCHES A FILE ALREADY ON DISK: "
                           + ", ".join(m["file"] for m in assets["local_matches"]))
            if assets.get("civitai_models"):
                log.append(f"reddit depth tier: post {_pid} — civitai "
                           f"model(s) linked: "
                           + ", ".join(c.get("url", "?") for c in assets["civitai_models"]))
        except Exception as _e:
            log.append(f"reddit depth tier: link harvest failed for {_pid}: {_e}")
        enriched += 1
    if enriched == 0:
        probe = json.dumps(data.get("note", "")) + "".join(
            (r.get("body") or "")[:300] for r in data.get("results") or [])
        if _depth_wall_markers(probe):
            _set_depth_wall()
            log.append("reddit depth tier WALLED (all post pages returned the block page) — "
                       "12 h backoff set. next tier: real-browser CDP "
                       "(Brave --remote-debugging-port=9222)")
            if cdp:
                _depth_via_cdp(log, by_url, date)
                return
    log.append(f"reddit depth tier: {enriched}/{len(queue)} top-scoring new "
               f"posts enriched with full body+comments"
               + (f" — {data['note']}" if data.get("note") else ""))


def fetch_hf(date, log):
    out = []
    specs = [
        ("hf/models-trending", f"https://huggingface.co/api/models?sort=trendingScore&limit={CFG['hf']['trending_models']}"),
        ("hf/models-downloads", f"https://huggingface.co/api/models?sort=downloads&limit={CFG['hf']['top_downloads_models']}"),
        ("hf/datasets-trending", f"https://huggingface.co/api/datasets?sort=trendingScore&limit={CFG['hf']['trending_datasets']}"),
    ]
    for source, url in specs:
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=30)
            r.raise_for_status()
            for d in r.json():
                pid = d.get("modelId") or d.get("id")
                title = pid
                body = d.get("description") or d.get("cardData") or ""
                if isinstance(body, dict):
                    body = json.dumps(body, ensure_ascii=False)
                fn = _save_item(date, source, pid, title, d.get("url", f"https://huggingface.co/{pid}"),
                                str(body)[:4000],
                                {"likes": d.get("likes"), "downloads": d.get("downloads"),
                                 "trending": d.get("trendingScore")})
                if fn:
                    out.append(fn)
        except Exception as e:
            log.append(f"hf {source}: {e}")
    return out


_X_TIER_STATE = {"t0": None, "budget": None}


def _x_tier_within_budget(log):
    """Shared hard time budget across BOTH X tiers (accounts + search).
    2026-12-03 (D348): the 17:30 evening run stalled 31+ min inside the X
    tiers — throttled X + 36 sequential browser fetches + per-child
    timeouts of 300-420 s each = a theoretical ~4 h worst case, which the
    task engine stamped 0x41301. The budget caps the X cost at
    `x_tier_budget_sec` (config, default 900 s); the remaining
    handles/terms are static and get retried at the next bookend
    (06:00 / 17:30), so deferral loses nothing. D202: the skip line names
    the next tier."""
    now = time.monotonic()
    if _X_TIER_STATE["t0"] is None:
        _X_TIER_STATE["t0"] = now
        _X_TIER_STATE["budget"] = int(CFG.get("x_tier_budget_sec", 900))
    if now - _X_TIER_STATE["t0"] > _X_TIER_STATE["budget"]:
        log.append("x tier: time budget exhausted "
                   f"({int(now - _X_TIER_STATE['t0'])}s > "
                   f"{_X_TIER_STATE['budget']}s) — remaining handles/terms "
                   "deferred to the next bookend (06:00/17:30); next tier = "
                   "X via real-browser CDP (:9222) if needed right now")
        return False
    return True


def fetch_x(date, log):
    """Best-effort unauth: syndication timeline-profile widget JSON.

    Parses the __NEXT_DATA__ blob for tweet entries. Fails gracefully per account.
    """
    out = []
    for i, acct in enumerate(CFG["x_accounts"]):
        if i:
            time.sleep(8)  # syndication rate-limits rapid sequential calls (429 seen 2026-10-25)
            if not _x_tier_within_budget(log):
                break
        url = f"https://syndication.twitter.com/srv/timeline-profile/screen-name/{acct}"
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=30)
            m = re.search(r'<script id="__NEXT_DATA__" type="application/json"[^>]*>(.*?)</script>',
                          r.text, re.S)
            if not m:
                # tier 2: same engine VS Code uses (randomized headers may dodge the 429)
                status, txt2, err = _mcp_fetch(url, 16000)
                m2 = re.search(r'<script id="__NEXT_DATA__" type="application/json"[^>]*>(.*?)</script>',
                               txt2, re.S) if status == "success" else None
                if m2:
                    m = m2
                    log.append(f"x {acct}: via web-search-mcp engine after {err or 'blocked'}")
                else:
                    # tier 3: OUR OWN Playwright browser head (the proven route —
                    # same engine class as VS Code's integrated browser; D202/D203).
                    # Anonymous X is login-walled; with X_AUTH_TOKEN/X_CT0 set the
                    # tier injects the session cookies and reads the full timeline.
                    import subprocess
                    try:
                        child_env = dict(os.environ)
                        child_env["PYTHONIOENCODING"] = "utf-8"
                        # X session cookies: process env first, then the
                        # USER-level registry (HKCU\Environment). The cookies
                        # were set user-level (2026-11-05) — processes started
                        # before that, or in a different context, never
                        # inherit them, so without this the child fetches
                        # anonymous (login-walled) timelines. 2026-11-17.
                        if sys.platform == "win32":
                            import winreg
                            for _vk in ("X_AUTH_TOKEN", "X_CT0"):
                                if not child_env.get(_vk):
                                    try:
                                        _k = winreg.OpenKey(
                                            winreg.HKEY_CURRENT_USER, r"Environment")
                                        _v, _t = winreg.QueryValueEx(_k, _vk)
                                        # D256 gotcha (latent here since the
                                        # 11-19 fix landed only in
                                        # x_browser_fetch.py): CloseHandle does
                                        # not exist — AttributeError was
                                        # swallowed BEFORE the assignment below
                                        # ever ran, so the registry fallback
                                        # silently never set the cookie.
                                        winreg.CloseKey(_k)
                                        if _v:
                                            child_env[_vk] = _v
                                    except Exception:
                                        pass
                        _temp_pin = os.path.join(ROOT, "temp")
                        os.makedirs(_temp_pin, exist_ok=True)
                        for _tk in ("TEMP", "TMP", "TMPDIR"):
                            child_env[_tk] = _temp_pin
                        res = subprocess.run(
                            [r"C:\Program Files\Python310\python.exe",
                             os.path.join(ROOT, "x_browser_fetch.py"), acct],
                            capture_output=True, encoding="utf-8", errors="replace",
                            timeout=300, env=child_env)
                        data = json.loads(res.stdout) if res.stdout.strip().startswith("{") else None
                        if data and data.get("tweets"):
                            log.append(f"x {acct}: via browser-head tier "
                                       f"({len(data['tweets'])} tweets)")
                            for t in data["tweets"][:25]:
                                fn = _save_item(date, f"x/{acct}", t["id"],
                                                t["text"][:120].replace("\n", " "),
                                                t["url"], t["text"],
                                                {"created_at": t.get("date", "")})
                                if fn:
                                    out.append(fn)
                            continue
                        note = (data or {}).get("note", "no tweets rendered")
                        log.append(f"x {acct}: no __NEXT_DATA__ (HTTP {r.status_code}, "
                                   f"engine {status}) -> browser-head tier: {note}")
                        continue
                    except Exception as e:
                        log.append(f"x {acct}: no __NEXT_DATA__ (HTTP {r.status_code}, "
                                   f"engine {status}) -> browser-head tier failed: {e}")
                        continue
            data = json.loads(m.group(1))
            found = []

            def walk(o):
                if isinstance(o, dict):
                    if "full_text" in o and ("id_str" in o or "id" in o):
                        found.append(o)
                    for v in o.values():
                        walk(v)
                elif isinstance(o, list):
                    for v in o:
                        walk(v)

            walk(data)
            cutoff = datetime.now() - timedelta(days=3)
            for t in found[:25]:
                ts = t.get("created_at", "")
                try:
                    parsed = datetime.strptime(ts[:19], "%a %b %d %H:%M:%S %z %Y")
                    if parsed < cutoff:
                        continue
                except Exception:
                    pass
                tid = t.get("id_str") or t.get("id")
                title = (t.get("full_text") or "")[:120].replace("\n", " ")
                fn = _save_item(date, f"x/{acct}", str(tid), title or "tweet",
                                f"https://x.com/{acct}/status/{tid}",
                                (t.get("full_text") or "")[:4000],
                                {"created_at": ts, "likes": t.get("favorite_count")})
                if fn:
                    out.append(fn)
        except Exception as e:
            log.append(f"x {acct}: {e}")
    return out


_CIVITAI_USER_CACHE = os.path.join(NEWS_DIR, "state", "civitai_users.json")


def _load_civitai_users():
    try:
        return json.load(open(_CIVITAI_USER_CACHE, encoding="utf-8"))
    except Exception:
        return {}


def _save_civitai_users(cache):
    try:
        os.makedirs(os.path.dirname(_CIVITAI_USER_CACHE), exist_ok=True)
        with open(_CIVITAI_USER_CACHE, "w", encoding="utf-8") as f:
            json.dump(cache, f, indent=1)
    except Exception:
        pass


def _civitai_detail(mid, hdrs):
    try:
        r = requests.get(f"https://civitai.com/api/v1/models/{mid}",
                         headers=hdrs, timeout=20)
        return r.json() if r.status_code == 200 else {}
    except Exception:
        return {}


def fetch_civitai(date, log):
    """Civitai public API (verified reachable no-auth from this machine,
    2026-10-26 probe: order=HOT/NEWEST/POPULAR OK; types enum includes
    ComfyWorkflows/Workflows/LORA; /posts endpoint is 404 so 'interesting
    posts' is approximated by the HOT feed).

    The LIST endpoint returns slim items (no stats/user) — stats come from
    the DETAIL endpoint (GET /models/{id}: stats.downloadCount/thumbsUp/
    commentCount, baseModels, userId) + a userId→username cache
    (news/state/civitai_users.json). Detail calls run only for items that
    will actually be saved (dedup check first)."""
    out = []
    cfg = CFG.get("civitai", {})
    base = "https://civitai.com/api/v1"
    hdrs = {"User-Agent": UA}
    fetches = [
        ("hot", f"{base}/models?limit={cfg.get('hot_limit', 30)}&order=HOT"),
        ("newest", f"{base}/models?limit={cfg.get('newest_limit', 25)}&order=NEWEST"),
        ("comfyworkflows", f"{base}/models?limit={cfg.get('workflow_limit', 15)}"
                           f"&types=ComfyWorkflows&order=NEWEST"),
        ("newloras", f"{base}/models?limit={cfg.get('lora_limit', 15)}"
                     f"&types=LORA&order=NEWEST"),
    ]
    user_cache = _load_civitai_users()
    seen = _seen()
    unresolved = []  # (uid, mid) pairs the no-auth API can't resolve -> browser tier
    for kind, url in fetches:
        try:
            r = requests.get(url, headers=hdrs, timeout=30)
            if r.status_code != 200:
                log.append(f"civitai {kind}: HTTP {r.status_code}")
                continue
            items = r.json().get("items", [])
            saved = 0
            for it in items:
                mid = it.get("id")
                if not mid:
                    continue
                if f"civitai/{kind}:{mid}" in seen:
                    continue
                # enrich (list items are slim) — only for items being saved
                det = _civitai_detail(mid, hdrs)
                time.sleep(0.4)
                stats = det.get("stats") or {}
                dl = stats.get("downloadCount", 0)
                likes = stats.get("thumbsUpCount", 0)
                base_models = ", ".join(det.get("baseModels") or []) or "n/a"
                uid = det.get("userId")
                user = user_cache.get(str(uid)) if uid else None
                if user is None and uid:
                    try:
                        ru = requests.get(f"{base}/users/{uid}", headers=hdrs, timeout=20)
                        if ru.status_code == 200:
                            user = ru.json().get("username") or "u/?"
                        else:
                            user = f"uid:{uid}"
                    except Exception:
                        user = f"uid:{uid}"
                    user_cache[str(uid)] = user
                    time.sleep(0.3)
                if user and user.startswith("uid:"):
                    unresolved.append((uid, mid))
                user = user or "u/?"
                desc = (det.get("description") or it.get("description") or "")[:3000]
                body = (f"Type: {it.get('type')} · Base models: {base_models}\n"
                        f"Author: u/{user} · Downloads: {dl:,} · Likes: {likes:,} · "
                        f"Comments: {stats.get('commentCount', 0):,}\n\n{desc}")
                fn = _save_item(date, f"civitai/{kind}", str(mid),
                                f"[{it.get('type')}] {it.get('name', '?')} (u/{user}, {dl:,} dl)",
                                f"https://civitai.com/models/{mid}", body,
                                {"kind": kind, "type": it.get("type"),
                                 "author": user, "downloads": dl,
                                 "likes": likes})
                if fn:
                    saved += 1
                    out.append(fn)
            log.append(f"civitai {kind}: {saved} new of {len(items)}")
        except Exception as e:
            log.append(f"civitai {kind}: {e}")
        _save_civitai_users(user_cache)
        time.sleep(1.5)
    # browser-head author tier (D203): Civitai model pages SSR
    # 'href="/user/<name>"' (verified 2026-10-27) while /users/{id} is 401
    # no-auth. Runs as a SUBPROCESS under the SYSTEM python — the RAG venv does
    # NOT have `playwright` (verified 2026-10-28: "No module named 'playwright'"
    # in-venv). ONE browser session for all unresolved uids (deduped by uid).
    if unresolved:
        import subprocess
        try:
            _pairs_file = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                       "temp", "civitai_author_pairs.json")
            os.makedirs(os.path.dirname(_pairs_file), exist_ok=True)
            with open(_pairs_file, "w", encoding="utf-8") as f:
                json.dump([[str(u), str(m)] for u, m in unresolved], f)
            child_env = dict(os.environ)
            child_env["PYTHONIOENCODING"] = "utf-8"
            _temp_pin = os.path.join(ROOT, "temp")
            os.makedirs(_temp_pin, exist_ok=True)
            for _tk in ("TEMP", "TMP", "TMPDIR"):
                child_env[_tk] = _temp_pin
            res = subprocess.run(
                [r"C:\Program Files\Python310\python.exe",
                 os.path.join(ROOT, "civitai_author_resolve.py"), _pairs_file],
                capture_output=True, encoding="utf-8", errors="replace",
                timeout=3000, env=child_env)
            data = json.loads(res.stdout) if res.stdout.strip().startswith("{") else {}
            for uid, name in (data.get("resolved") or {}).items():
                user_cache[uid] = name
            log.append(f"civitai author browser tier: {len(data.get('resolved') or {})} "
                       f"resolved, {len(data.get('unresolved') or [])} unresolved")
        except Exception as e:
            log.append(f"civitai browser author tier failed: {e}")
    _save_civitai_users(user_cache)
    return out


def _x_child_env():
    """Child env for the X browser tier: X session cookies (process env first,
    then the user-level registry HKCU\\Environment — long-lived / scheduled
    contexts started before the cookies were set never inherit them) plus
    TEMP/TMP/TMPDIR pinned into the workspace (sandbox EPERM otherwise).
    Pattern proven 2026-11-17; D271 keyword tier reuses it."""
    child_env = dict(os.environ)
    child_env["PYTHONIOENCODING"] = "utf-8"
    if sys.platform == "win32":
        import winreg
        for _vk in ("X_AUTH_TOKEN", "X_CT0"):
            if not child_env.get(_vk):
                try:
                    _k = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment")
                    _v, _t = winreg.QueryValueEx(_k, _vk)
                    winreg.CloseKey(_k)
                    if _v:
                        child_env[_vk] = _v
                except Exception:
                    pass
    _temp_pin = os.path.join(ROOT, "temp")
    os.makedirs(_temp_pin, exist_ok=True)
    for _tk in ("TEMP", "TMP", "TMPDIR"):
        child_env[_tk] = _temp_pin
    return child_env


def fetch_x_search(date, log):
    """KEYWORD TIER (2026-11-26, D271): X 'Latest' search per configured term.

    The account tier (fetch_x) only reads TIMELINES of configured authors —
    the author's complaint: he still lurks hours on X manually for good
    content. This reads x.com/search?q=<term>&f=live (Latest tab) through the
    SAME proven tier as the account timeline (browser head + X_AUTH_TOKEN /
    X_CT0 cookies via x_search_fetch.py), so results land in the store and
    the digest like everything else.
    """
    terms = CFG.get("x_search_terms") or []
    out = []
    import subprocess
    for i, term in enumerate(terms):
        if i:
            time.sleep(10)  # X search is rate-sensitive — pace it
            if not _x_tier_within_budget(log):
                break
        try:
            child_env = _x_child_env()
            res = subprocess.run(
                [r"C:\Program Files\Python310\python.exe",
                 os.path.join(ROOT, "x_search_fetch.py"), term, "--max", "15"],
                capture_output=True, encoding="utf-8", errors="replace",
                timeout=420, env=child_env)
            data = json.loads(res.stdout) if res.stdout.strip().startswith("{") else None
            if not data:
                log.append(f"x_search {term!r}: no JSON ({(res.stderr or '')[:120]})")
                continue
            if data.get("gated"):
                log.append(f"x_search {term!r}: {data.get('note')}")
                continue
            slug = re.sub(r"[^a-z0-9]+", "_", term.lower()).strip("_")
            n = 0
            for t in data["tweets"]:
                fn = _save_item(date, f"x_search/{slug}", t["id"],
                                t["text"][:120].replace("\n", " "),
                                t["url"], t["text"],
                                {"created_at": t.get("date", ""),
                                 "links": t.get("links", [])})
                if fn:
                    out.append(fn)
                    n += 1
            log.append(f"x_search {term!r}: {len(data['tweets'])} rendered, {n} new")
        except Exception as e:
            log.append(f"x_search {term!r}: {e}")
    return out


def fetch_hf_search(date, log):
    """KEYWORD TIER (2026-11-26, D271): Hugging Face model search per
    configured term (plain-HTTP API — zero walls, no cookies). Complements
    the trending/trending-datasets tiers with topical recall."""
    terms = CFG.get("hf_search_terms") or []
    out = []
    for term in terms:
        try:
            r = requests.get("https://huggingface.co/api/models",
                             params={"search": term, "limit": 15},
                             headers={"User-Agent": UA}, timeout=30)
            items = r.json() if r.status_code == 200 else []
            n = 0
            for m in items[:15]:
                mid = m.get("id", "")
                if not mid:
                    continue
                fn = _save_item(date, f"hf_search/{term[:24].lower()}", mid,
                                mid[:120], f"https://huggingface.co/{mid}",
                                json.dumps({"downloads": m.get("downloads"),
                                            "likes": m.get("likes"),
                                            "lastModified": m.get("lastModified")},
                                           default=str),
                                {"downloads": m.get("downloads"),
                                 "likes": m.get("likes")})
                if fn:
                    out.append(fn)
                    n += 1
            log.append(f"hf_search {term!r}: {len(items)} results, {n} new")
        except Exception as e:
            log.append(f"hf_search {term!r}: {e}")
    return out


# Mechanical deep-dive candidate selection (deterministic, no creative calls).
# Bucket 0 = new HF model repos (highest lane value: models/ports) · bucket 1 = reddit/X items.
# Keywords = the author's standing watch list (config-adjacent; keep in sync with
# config.json x_search_terms / hf_search_terms when those change).
DEEP_DIVE_KEYWORDS = (
    "krea", "minimax", "h3", "qwen4", "qwen-4", "basalt", "ideogram",
    "lora", "sana", "video", "comfyui", "comfy", "wan2", "hunyuan",
    "seedance", "flux", "nvfp4", "gguf", "controlnet", "style",
    "kling", "veo", "gen-4", "runway", "luma",
)


def _deep_dive_candidates(new, cap=8, recommended=3):
    """Signal-rank this run's new items into a numbered DEEP-DIVE section.

    Returns a list of markdown lines like:
      1. * title — url — news/<date>/<file>.md
    Top `recommended` entries carry the '*' marker. Empty list = nothing
    matched (section is then omitted from the digest).
    """
    cands = []
    seen_urls = set()
    for idx, fn in enumerate(sorted(new)):
        try:
            with open(fn, encoding="utf-8", errors="replace") as f:
                head = f.read(2000)
        except OSError:
            continue
        src, url, title = "", "", os.path.basename(fn)
        for line in head.splitlines():
            s = line.strip()
            if s.startswith("source:"):
                src = s.split(":", 1)[1].strip()
            elif s.startswith("url:"):
                url = s.split(":", 1)[1].strip()
            elif s.startswith("# "):
                title = s[2:].strip()
        haystack = f"{src} {title} {url}".lower()
        if not any(k in haystack for k in DEEP_DIVE_KEYWORDS):
            continue
        if url:
            key = url.lower().rstrip("/")
            if key in seen_urls:
                continue
            seen_urls.add(key)
        bucket = 0 if src.startswith(("hf_models", "hf_search")) else 1
        cands.append((bucket, idx, title, url, fn))
    cands.sort(key=lambda t: (t[0], t[1]))
    lines = []
    for i, (_, _, title, url, fn) in enumerate(cands[:cap], 1):
        star = "*" if i <= recommended else " "
        rel = os.path.relpath(fn, NEWS_DIR).replace("\\", "/")
        lines.append(f"{i}. {star} {title} — {url} — news/{rel}")
    return lines


def run(date=None):
    date = date or datetime.now().strftime("%Y-%m-%d")
    os.makedirs(LOGS, exist_ok=True)
    log = []
    new = []
    new += fetch_reddit(date, log)
    new += fetch_reddit_new(date, log)
    new += fetch_reddit_search(date, log)
    new += fetch_hf(date, log)
    new += fetch_civitai(date, log)
    new += fetch_x(date, log)
    new += fetch_x_search(date, log)
    new += fetch_hf_search(date, log)
    _save_seen(_seen())

    # digest
    digest = os.path.join(NEWS_DIR, f"digest_{date}.md")
    cands = _deep_dive_candidates(new)
    with open(digest, "a", encoding="utf-8") as f:
        f.write(f"\n## {datetime.now():%Y-%m-%d %H:%M} run\n")
        if new:
            for fn in sorted(new):
                src = os.path.basename(os.path.dirname(fn))
                f.write(f"- [{src}] {os.path.basename(fn)}\n")
        else:
            f.write("- no new items\n")
        if cands:
            f.write(f"\n### DEEP-DIVE candidates ({len(cands)}; '*' = recommended)\n"
                    f"- agent: present the numbered list and ASK the author which to deep-dive\n")
            for c in cands:
                f.write(f"- {c}\n")
        for l in log:
            f.write(f"- LOG: {l}\n")
    try:
        print(f"new items: {len(new)}; log lines: {len(log)}")
        for l in log:
            print("  LOG:", l)
    except OSError:
        pass  # stdout may be closed (manual launch w/o redirect) — never crash the run
    return new


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else None)
