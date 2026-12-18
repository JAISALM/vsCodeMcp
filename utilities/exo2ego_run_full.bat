@echo off
REM ============================================================
REM EXO2Ego ONE-CLICK RUN  (author only - 06:00-18:00 IST)
REM Recipe: 4090 handoff verbatim (DMD8 + CodecOPSD66 + ego + sage + protected chain + 2x + RIFE)
REM You provide: EXO2EGO_mask.png in input\  (person painted WHITE)
REM Walk away: ~20-40 min cold. Final = output\EXO2EGO_mbappe_protected_final.mp4
REM Resume-safe: re-running reuses finished chunks (status.json).
REM ============================================================
echo.
echo EXO2Ego one-click run starting... (close Brain + heavy Brave tabs first)
echo.
"E:\comfyUi_latest\ComfyUI_windows_portable\python_embeded\python.exe" -u "D:\models\vsCodeMcp\utilities\exo2ego_run_full.py" %*
echo.
echo Exit code: %ERRORLEVEL%
echo (status: D:\models\vsCodeMcp\session_tmp\exo2ego_mbappe_job\status.json)
pause
