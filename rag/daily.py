"""Daily RAG pipeline: fetch news -> index new news -> reindex changed project MD.

Usage: python daily.py [--project-only] [--news-only]
Scheduled via Windows task VsCodeMcp-RagDaily (run_daily_rag.bat).
"""
import os
import sys
import atexit
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

# Scheduler sessions may lack a writable system temp dir (verified 2026-10-25) —
# pin TEMP/TMP into the workspace before anything imports tempfile-dependent code.
_tmp = os.path.join(ROOT, "temp")
os.makedirs(_tmp, exist_ok=True)
os.environ.setdefault("TEMP", _tmp)
os.environ.setdefault("TMP", _tmp)

# D291 (2026-11-30): per-run audit markers. The 11-30 06:00 task instance died with
# ZERO evidence (block-buffered shared log lost the traceback). Now:
#   - START marker with the real PID at module entry (works for --news-only too),
#   - END marker via atexit (fires on normal exit AND uncaught exception),
#   - a run that is hard-killed leaves START without END = the visible failure signal.
# AUDIT_LOG is a SEPARATE file from scheduled.log (proven 2026-11-30 06:27): while a
# run is active, its cmd redirect + python handles block other processes (and even
# the run's own second handle) from opening scheduled.log for append. audit.log is
# never held by any process (per-write open/close + fsync), so a START marker always
# lands, even while another run is in progress. Morning check reads audit.log
# (START/END pairs), scheduled.log (live content/tracebacks) and skips.log (skipped
# triggers) — all three, one audit surface.
AUDIT_LOG = os.path.join(ROOT, "news", "logs", "audit.log")


def _audit(msg: str) -> None:
    try:
        os.makedirs(os.path.dirname(AUDIT_LOG), exist_ok=True)
        with open(AUDIT_LOG, "a", encoding="utf-8", errors="replace") as f:
            f.write(msg + "\n")
            f.flush()
            os.fsync(f.fileno())
    except Exception:
        pass


_pid = os.getpid()
_args = " ".join(sys.argv[1:]) or "(full pass)"
_audit(f"=== RAG RUN START {datetime.now():%Y-%m-%d %H:%M:%S} pid={_pid} args={_args} ===")
atexit.register(
    lambda: _audit(
        f"=== RAG RUN END {datetime.now():%Y-%m-%d %H:%M:%S} pid={_pid} ==="))


def main():
    project_only = "--project-only" in sys.argv
    news_only = "--news-only" in sys.argv
    log = os.path.join(ROOT, "news", "logs",
                       f"daily_{datetime.now():%Y-%m-%d}.log")
    os.makedirs(os.path.dirname(log), exist_ok=True)
    with open(log, "a", encoding="utf-8") as lf:
        lf.write(f"\n===== {datetime.now():%Y-%m-%d %H:%M} =====\n")
        lf.flush()

        if not project_only:
            import fetch_news
            new = fetch_news.run()
            lf.write(f"fetch: {len(new)} new items\n")
            lf.flush()
            import ingest_news
            ingest_news.run()

        if not news_only:
            import ingest_project
            ingest_project.run()

        # Per-pipeline fetchers (D255) — separate RAGs per pipeline, isolated
        # stores. Non-fatal: a pipeline failure never breaks the general store.
        if not project_only:
            try:
                import run_pipeline
                run_pipeline.run_all()
                lf.write("pipelines: ran run_all (see stdout)\n")
            except Exception as e:
                lf.write(f"pipelines FAILED (non-fatal): {e}\n")

        lf.write("done\n")
    print("daily RAG complete")


if __name__ == "__main__":
    main()
