@echo off
rem Daily RAG pipeline (Windows tasks VsCodeMcp-RagDaily / VsCodeMcp-RagEvening, Asia/Calcutta)
rem 2026-10-25: pin TEMP/TMP into the workspace (scheduler session cannot write the system temp).
rem 2026-11-30 hardening (D291, root-cause fix for the silent 11-30 06:00 death):
rem   - python -u (unbuffered): every output line lands in scheduled.log live, so a crash can
rem     never lose its traceback in a buffer (the 06:00 instance died with zero log evidence).
rem   - daily.py writes its own audit markers (START with real PID at entry, END via atexit):
rem     a run that dies leaves START without END = the visible failure signal.
rem   - Single-instance guard: if any python daily.py process is already running, this
rem     instance writes a SKIPPED marker to news/logs/skips.log and exits 0 (documented
rem     no-op, never a silent crash). A crashed run leaves no process, so the next
rem     instance always proceeds (self-healing, no stale-lock state).
rem   - Guard uses the process table (holder identity = live PIDs); the guard's own
rem     powershell process never matches (Name filter = python* only).
rem   ASCII-ONLY + CRLF (non-ASCII bytes in this file corrupt cmd line parsing).
set TEMP=D:\models\vsCodeMcp\rag\temp
set TMP=D:\models\vsCodeMcp\rag\temp
if not exist "%TEMP%" mkdir "%TEMP%"
set HF_HUB_CACHE=D:\models\vsCodeMcp\rag\hf_cache
set HF_HOME=D:\models\vsCodeMcp\rag\hf_home

set LOG=D:\models\vsCodeMcp\rag\news\logs\scheduled.log
set SKIPLOG=D:\models\vsCodeMcp\rag\news\logs\skips.log

rem ---- single-instance guard (D291): exit 2 = daily.py already running -> audited skip ----
powershell -NoProfile -Command "$r = Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'python*' -and $_.CommandLine -like '*daily.py*' }; if ($r) { $now = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss'); Add-Content 'D:\models\vsCodeMcp\rag\news\logs\skips.log' ('=== RAG RUN SKIPPED ' + $now + ' daily.py-already-running pids=' + (($r.ProcessId) -join ',') + ' ==='); exit 2 } ; exit 0"
if errorlevel 2 exit /b 0

"D:\models\vsCodeMcp\rag\.venv\Scripts\python.exe" -u "D:\models\vsCodeMcp\rag\daily.py" >> "%LOG%" 2>&1
exit /b %ERRORLEVEL%
