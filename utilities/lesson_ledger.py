#!/usr/bin/env python
"""lesson_ledger.py — channel 1 (learnhadithAndQuranDaily) episode ledger +
interval/dedup rules + TOP-5 selection (T929, 2026-12-07).

ARCHITECTURE (senior verdict — see RECONSTRUCTION_PLAN.md 2.1 + DECISIONS.md):
  LAYER 0 TRUTH  = data/lesson/ledger.jsonl — a versioned TABLE in the repo
                   (git + 22:30 MdDailyCommit -> GitHub = the backup; the
                   2026-10-14 wipe lesson: files + git = durability). JSON =
                   zero-decay format. Scale math: ~1000 rows in 2 years = trivial.
  LAYER 1 RULES  = THIS FILE — the "interval program": knobs + overlap math +
                   scorer + top-5 + CSV export + self-test. Stdlib only. The
                   rules are DATA + MATH, not language — portable as-is into
                   the author's Java/Spring service (Layer 2).
  LAYER 2 API    = (author's call) a thin Spring Boot REST over the same
                   contract — localhost, zero ops, portfolio-grade. NOT a
                   prerequisite: the agent + author run fine on L0+L1 today.
  OVERKILL       = MongoDB (fixed rows + a second service to run/host),
                   microservices, queues — the scale math says no.
  UNDERKILL      = a bare xlsx as the system (no schema, no concurrency with
                   the agent, no history) — xlsx/CSV = an export/view, never
                   the truth.

SELECTION CONTRACT (author's words, T929): the context he picked that day
(from the news) -> the scored pool (data/lesson/corpus.json, author-reviewed)
-> interval/overlap/dedup gates -> TOP 5 -> HE PICKS 1 FROM THE 5 -> we
produce -> ledger append (git commit, D131) -> his upload.

USAGE:
  python lesson_ledger.py --selftest
  python lesson_ledger.py --top5 hardship,comfort
  python lesson_ledger.py --add --date 2026-12-08 --type verse --ref 2:286 \
      --surah 2 --ayah-from 286 --ayah-to 286 --source "THE QURAN 2:286" \
      --context "hardship,palestine" --title "..." --file data/daily/2026-12-08/x.mp4
  python lesson_ledger.py --export-csv data/lesson/ledger_export.csv
  python lesson_ledger.py --stats
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DATA_DIR = os.path.join(ROOT, "data", "lesson")
LEDGER_PATH = os.path.join(DATA_DIR, "ledger.jsonl")
CORPUS_PATH = os.path.join(DATA_DIR, "corpus.json")

# ---- TUNING KNOBS (author's numbers — T929; change here, ONE place) ----
KNOBS = {
    "min_interval_days": {"verse": 30, "hadith": 45, "story": 60, "calendar": 21},
    "overlap_min_days": 14,      # same-surah OVERLAPPING ayahs: allowed only this long after
    "context_repeat_days": 7,    # same context tag within this window = score penalty
    "context_penalty": 1.0,
    "surah_soft_penalty": 0.5,   # same surah (disjoint ayahs) = soft penalty, never a block
    "top_n": 5,
    "tag_hit_weight": 2.0,
}

CSV_COLS = ["date", "type", "verse_ref", "surah", "ayah_from", "ayah_to", "source",
            "context", "title", "file", "status", "notes"]


def _d(s):
    return dt.date.fromisoformat(s)


def load_jsonl(path):
    out = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    out.append(json.loads(line))
    return out


def append_jsonl(path, row):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_jsonl(path, rows):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def can_use(cand, today, ledger):
    """Hard gates: exact-repeat interval + same-surah overlap interval (author's case:
    explained 7:25-28 -> 7:23-27 later is OK ONLY if the interval is long enough)."""
    t = _d(today)
    ctype = cand["type"]
    # 1) exact ref repeat (verse / hadith / story / calendar)
    for r in ledger:
        if r.get("ref") in (cand["id"], cand.get("ref")):
            gap = (t - _d(r["date"])).days
            need = KNOBS["min_interval_days"].get(ctype, 30)
            if gap < need:
                return False, "exact repeat %dd < %dd (type=%s)" % (gap, need, ctype)
    # 2) verse overlap on the same surah (7:25-28 vs 7:23-27 -> intersect = ayahs 25-27)
    if ctype == "verse" and str(cand.get("surah", "")):
        cf = int(cand.get("ayah_from") or 0)
        ct = int(cand.get("ayah_to") or cand.get("ayah_from") or 0)
        worst = None
        for r in ledger:
            if r.get("type") != "verse" or str(r.get("surah", "")) != str(cand["surah"]):
                continue
            a, b = int(r.get("ayah_from") or 0), int(r.get("ayah_to") or 0)
            if a <= 0 or b <= 0:
                continue
            if max(cf, a) <= min(ct, b):  # ranges overlap
                gap = (t - _d(r["date"])).days
                if worst is None or gap < worst:
                    worst = gap
        if worst is not None and worst < KNOBS["overlap_min_days"]:
            return False, "same-surah overlap %dd < %dd" % (worst, KNOBS["overlap_min_days"])
    return True, "ok"


def score(cand, context_tags, today, ledger):
    s = 0.0
    notes = []
    hits = [tg for tg in cand.get("tags", []) if tg in context_tags]
    s += KNOBS["tag_hit_weight"] * len(hits)
    notes.append("%d tag hit(s): %s" % (len(hits), ",".join(hits)) if hits
                 else "no direct tag hit (general comfort lane)")
    if cand["type"] == "verse" and str(cand.get("surah", "")):
        for r in ledger:
            if r.get("type") == "verse" and str(r.get("surah", "")) == str(cand["surah"]):
                s -= KNOBS["surah_soft_penalty"]
                notes.append("same-surah soft -%.1f" % KNOBS["surah_soft_penalty"])
                break
    ctx = set(context_tags)
    for r in ledger:
        used = set((r.get("context") or "").split(","))
        if used & ctx and (t - _d(r["date"])).days < KNOBS["context_repeat_days"]:
            s -= KNOBS["context_penalty"]
            notes.append("same-context recent -%.1f" % KNOBS["context_penalty"])
            break
    return round(s, 2), "; ".join(notes)


def top5(context_tags, today=None, ledger_path=LEDGER_PATH, corpus_path=CORPUS_PATH):
    today = today or dt.date.today().isoformat()
    ledger = load_jsonl(ledger_path)
    with open(corpus_path, encoding="utf-8") as f:
        corpus = json.load(f)
    rows = []
    for cand in corpus:
        ok, reason = can_use(cand, today, ledger)
        if not ok:
            continue
        s, snote = score(cand, context_tags, today, ledger)
        rows.append((s, cand["id"], reason + " | " + snote))
    rows.sort(key=lambda x: (-x[0], x[1]))
    return rows[:KNOBS["top_n"]]


def export_csv(path, ledger_path=LEDGER_PATH):
    rows = load_jsonl(ledger_path)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLS)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") if c in CSV_COLS else "" for c in CSV_COLS}
                       | {"verse_ref": r.get("ref", "")})
    return len(rows)


def stats(ledger_path=LEDGER_PATH):
    rows = load_jsonl(ledger_path)
    by_type = {}
    for r in rows:
        by_type[r.get("type", "?")] = by_type.get(r.get("type", "?"), 0) + 1
    return {"total": len(rows), "by_type": by_type,
            "last": rows[-5:] if rows else []}


def selftest():
    """Deterministic gate tests — the author's exact overlap case included."""
    import tempfile
    import traceback
    results = []

    def case(name, fn):
        try:
            fn()
            results.append((name, "PASS", ""))
        except AssertionError as e:
            results.append((name, "FAIL", str(e)))
        except Exception:
            results.append((name, "ERROR", traceback.format_exc().splitlines()[-1]))

    tmp = tempfile.mkdtemp(prefix="lesson_ledger_test_")
    lp = os.path.join(tmp, "ledger.jsonl")
    cp = os.path.join(tmp, "corpus.json")

    # seed: the shipped ubu episode (bukhari:1, 2026-11-25) — real history
    seed = {"date": "2026-11-25", "type": "hadith", "ref": "bukhari:1",
            "source": "SAHIH AL-BUKHARI 1", "context": "launch", "surah": "",
            "ayah_from": 0, "ayah_to": 0, "title": "Ubu al-Amal (launch)",
            "file": "data/daily/2026-11-25/day1_ubu_al_amal.mp4", "status": "produced"}
    append_jsonl(lp, seed)
    today = dt.date(2026, 12, 8).isoformat()  # 13 days after seed
    test_corpus = [
        {"id": "t_2_286", "type": "verse", "ref": "2:286", "surah": "2", "ayah_from": 286, "ayah_to": 286,
         "source": "test", "tags": ["hardship", "comfort"]},
        {"id": "t_7_23_27", "type": "verse", "ref": "7:23-27", "surah": "7", "ayah_from": 23, "ayah_to": 27,
         "source": "test", "tags": ["hardship"]},
        {"id": "t_7_25_28", "type": "verse", "ref": "7:25-28", "surah": "7", "ayah_from": 25, "ayah_to": 28,
         "source": "test", "tags": ["hardship"]},
        {"id": "t_7_1_5", "type": "verse", "ref": "7:1-5", "surah": "7", "ayah_from": 1, "ayah_to": 5,
         "source": "test", "tags": ["hope"]},
        {"id": "t_94_5_8", "type": "verse", "ref": "94:5-8", "surah": "94", "ayah_from": 5, "ayah_to": 8,
         "source": "test", "tags": ["comfort", "hope"]},
        {"id": "t_h1", "type": "hadith", "ref": "bukhari:1", "source": "test", "tags": ["hardship"]},
    ]
    with open(cp, "w", encoding="utf-8") as f:
        json.dump(test_corpus, f)

    def t_seed():
        rows = load_jsonl(lp)
        assert any(r.get("ref") == "bukhari:1" for r in rows), "seed row missing"
    case("T1 ledger seed (ubu bukhari:1 2026-11-25)", t_seed)

    def t_top5_shape():
        r = top5(["hardship", "comfort"], today, lp, cp)
        assert len(r) == 5, "expected 5, got %d" % len(r)
        ids = [x[1] for x in r]
        assert len(set(ids)) == 5, "ids not distinct"
    case("T2 top5 returns 5 distinct candidates", t_top5_shape)

    def t_exact_block():
        rows = load_jsonl(lp)
        ok, why = can_use(test_corpus[0], today, rows)  # 2:286 never used
        assert ok, why
        append_jsonl(lp, {"date": today, "type": "verse", "ref": "2:286", "surah": "2",
                          "ayah_from": 286, "ayah_to": 286, "context": "x", "source": "t"})
        rows2 = load_jsonl(lp)
        ok2, why2 = can_use(test_corpus[0], today, rows2)
        assert not ok2 and "exact repeat 0d < 30d" in why2, why2
        # roll the test row back out
        write_jsonl(lp, [r for r in rows2 if not (r.get("ref") == "2:286" and r.get("source") == "t")])
    case("T3 exact-repeat gate (verse 30d)", t_exact_block)

    def t_overlap_ok():
        # author's case: 7:25-28 used 21 days ago -> 7:23-27 now = OVERLAP, interval OK
        rows = [{"date": (dt.date(2026, 12, 8) - dt.timedelta(days=21)).isoformat(), "type": "verse",
                 "ref": "7:25-28", "surah": "7", "ayah_from": 25, "ayah_to": 28, "context": "x"}]
        ok, why = can_use(test_corpus[1], today, rows)
        assert ok, why
    case("T4a OVERLAP (7:25-28 -> 7:23-27) 21d >= 14d = ALLOWED", t_overlap_ok)

    def t_overlap_block():
        rows = [{"date": (dt.date(2026, 12, 8) - dt.timedelta(days=5)).isoformat(), "type": "verse",
                 "ref": "7:25-28", "surah": "7", "ayah_from": 25, "ayah_to": 28, "context": "x"}]
        ok, why = can_use(test_corpus[1], today, rows)
        assert not ok and "overlap 5d < 14d" in why, why
    case("T4b OVERLAP (7:25-28 -> 7:23-27) 5d < 14d = BLOCKED", t_overlap_block)

    def t_disjoint_soft():
        rows = [{"date": (dt.date(2026, 12, 8) - dt.timedelta(days=1)).isoformat(), "type": "verse",
                 "ref": "7:25-28", "surah": "7", "ayah_from": 25, "ayah_to": 28, "context": "x"}]
        ok, why = can_use(test_corpus[3], today, rows)  # 7:1-5 disjoint from 7:25-28
        assert ok, why
        s_disjoint, _ = score(test_corpus[3], ["hope"], today, rows)
        s_other, _ = score(test_corpus[4], ["hope"], today, rows)  # surah 94, no penalty
        assert s_disjoint < s_other, "soft penalty not applied (%s vs %s)" % (s_disjoint, s_other)
    case("T5 same-surah disjoint = allowed with soft penalty", t_disjoint_soft)

    def t_hadith_interval():
        rows = load_jsonl(lp)  # bukhari:1 seeded 2026-11-25 (13 days ago)
        ok, why = can_use(test_corpus[5], today, rows)
        assert not ok and "13d < 45d" in why, why
    case("T6 hadith interval (bukhari:1 13d < 45d = BLOCKED)", t_hadith_interval)

    def t_export():
        out = os.path.join(tmp, "export.csv")
        n = export_csv(out, lp)
        assert n >= 1, "no rows exported"
        with open(out, encoding="utf-8-sig") as f:
            hdr = f.readline().strip()
        assert "verse_ref" in hdr and "surah" in hdr and "ayah_from" in hdr, hdr
    case("T7 CSV export carries author's columns (verse/surah/ayah)", t_export)

    for name, status, detail in results:
        print("  [%s] %s%s" % (status, name, (" — " + detail) if detail else ""))
    failed = [r for r in results if r[1] != "PASS"]
    print()
    print("SELFTEST:", "ALL PASS (%d)" % len(results) if not failed else "FAILURES: %d" % len(failed))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--top5")
    ap.add_argument("--add", action="store_true")
    ap.add_argument("--export-csv")
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--date")
    ap.add_argument("--type")
    ap.add_argument("--ref")
    ap.add_argument("--surah")
    ap.add_argument("--ayah-from", dest="ayah_from")
    ap.add_argument("--ayah-to", dest="ayah_to")
    ap.add_argument("--source")
    ap.add_argument("--context")
    ap.add_argument("--title")
    ap.add_argument("--file")
    ap.add_argument("--status")
    a = ap.parse_args()

    if a.selftest:
        sys.exit(selftest())
    if a.top5:
        tags = [t.strip() for t in a.top5.split(",") if t.strip()]
        rows = top5(tags)
        if not rows:
            print("no candidates passed the interval/overlap gates for", tags)
            sys.exit(2)
        print("TOP %d for context %s — AUTHOR PICKS 1 FROM THESE (T929 contract):" % (len(rows), tags))
        for i, (s, cid, reason) in enumerate(rows, 1):
            print("  %d. [%s] (score %s) — %s" % (i, cid, s, reason))
        sys.exit(0)
    if a.add:
        required = ["date", "type", "ref", "source", "title"]
        row = {"date": a.date, "type": a.type, "ref": a.ref, "surah": a.surah or "",
               "ayah_from": a.ayah_from or 0, "ayah_to": a.ayah_to or 0,
               "source": a.source, "context": a.context or "", "title": a.title,
               "file": a.file or "", "status": a.status or "produced", "notes": ""}
        for k in required:
            if not row.get(k) and k != "context":
                print("missing required field: %s" % k); sys.exit(2)
        append_jsonl(LEDGER_PATH, row)
        print("ledger +1 -> %s (%s)" % (row["ref"], row["date"]))
        sys.exit(0)
    if a.export_csv:
        n = export_csv(a.export_csv)
        print("exported %d rows -> %s" % (n, a.export_csv))
        sys.exit(0)
    if a.stats:
        print(json.dumps(stats(), indent=1))
        sys.exit(0)
    ap.print_help()


if __name__ == "__main__":
    main()
