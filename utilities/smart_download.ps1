# smart_download.ps1 - resume-proof downloader with curl's LIVE progress table.
# (v3, 2026-12-21: author: "the pattern has changed ... it was showing the
#  operation percentage, the downloaded item" -> BACK to curl's native
#  progress table (% Total / % Received / Speed / Time / Left / Speed)
#  streaming live in the terminal. The script is only the restart engine
#  (resumes from the exact byte) + the byte-exact verdict at the end.)
#
# PURE ASCII ONLY (D273: PS 5.1 reads BOM-less .ps1 as ANSI; non-ASCII bytes
# break parsing). No dependencies beyond curl.exe (preinstalled Win 10+).
#
# USAGE:
#   powershell -NoProfile -ExecutionPolicy Bypass -File D:\models\vsCodeMcp\utilities\smart_download.ps1 `
#     -Url  "https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/resolve/main/mmproj-Muse-Glimmer-1.5-30B-BF16.gguf" `
#     -Out  "D:\models\Writing\Meta\mmproj-Muse-Glimmer-1.5-30B-BF16.gguf" `
#     -ExpectedBytes 3852786720
#   # laptop behind a proxy? add:  -Proxy "http://127.0.0.1:8888"
#
# WHERE THE EXPECTED BYTE COUNT COMES FROM:
#   (a) the browser download panel, or
#   (b) curl -sIL "URL"  -> the LAST "content-length" line (after redirects), or
#   (c) the server/author. It is the completion condition - the script stops
#       only on byte-exact match (or reports an overshoot to verify).
#
# WHY IT NEVER "BREAKS IN THE MIDDLE" (nothing is unbreakable):
#   1. `curl -C -` sends Range: bytes=<current size>- on EVERY start, so every
#      restart continues from the file's EXACT byte. The FILE is the state,
#      not the process. Kill it, sleep, reboot, switch networks - next start
#      continues.
#   2. curl itself: --retry 20 --retry-all-errors (resets / timeouts / 5xx).
#   3. The outer while-loop is the second safety net: curl exits early
#      (quota throttle, max-time, dead connection) -> restart, resume from
#      the exact byte. Health = byte count on disk, never process state.
#
# HARD RULE (57 GB lesson): ONE WRITER per file - the script writes the file
# only through its own curl; never run two copies of this (or another
# downloader) against the same -Out.
param(
  [Parameter(Mandatory=$true)][string]$Url,
  [Parameter(Mandatory=$true)][string]$Out,
  [Parameter(Mandatory=$true)][long]$ExpectedBytes,
  [string]$Proxy = "",
  [int]$MaxTimePerAttempt = 28800
)
$ErrorActionPreference = "Continue"
$UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
$parent = Split-Path -Parent $Out
if ($parent -and -not (Test-Path -LiteralPath $parent)) {
  New-Item -ItemType Directory -Path $parent -Force | Out-Null
}

function Get-FileSize([string]$p) {
  if (Test-Path -LiteralPath $p) { (Get-Item -LiteralPath $p).Length } else { 0 }
}

Write-Host "smart_download  url  = $Url"
Write-Host ("                out  = {0}" -f $Out)
Write-Host ("                goal = {0} bytes" -f $ExpectedBytes)
$have = Get-FileSize $Out
if ($have -gt 0) { Write-Host ("                resume from byte {0}" -f $have) }

# --- ONE-WRITER LOCK (D551: on 12-21/22 three concurrent writers interleaved
#     7.3 GB of bytes onto the mmproj file - the file is the state, but only
#     ONE process may write it. A second instance now REFUSES instead of
#     interleaving; a stale lock (dead pid) is taken over.) ---
$lock = $Out + ".lock"
$holdPid = 0
if (Test-Path -LiteralPath $lock) {
  $holdLine = (Get-Content -LiteralPath $lock -TotalCount 1)
  if ($holdLine) { $holdPid = [int]$holdLine }
}
if ($holdPid -gt 0 -and $holdPid -ne $PID) {
  $holder = Get-Process -Id $holdPid -ErrorAction SilentlyContinue
  if ($holder) {
    Write-Host ("REFUSED: another download already owns this file (pid {0}, {1}). One writer per file - let it finish or stop it, then re-run." -f $holdPid, $holder.ProcessName)
    exit 2
  }
  Write-Host ("  stale lock (pid {0} not running) - taking over" -f $holdPid)
}
Set-Content -LiteralPath $lock -Value "$PID" -Encoding ascii

try {
$attempts = 0
while ($true) {
  $cur = Get-FileSize $Out
  if ($cur -ge $ExpectedBytes) {
    if ($cur -eq $ExpectedBytes) {
      Write-Host ("COMPLETE - byte-exact: {0} bytes" -f $cur)
      Write-Host "VERDICT: BYTE-EXACT PASS"
      Write-Host "smart_download: finished."
      exit 0
    } else {
      Write-Host ("STOP - file is {0} bytes, expected {1}. Verify (hash/parse) before use." -f $cur, $ExpectedBytes)
      Write-Host "VERDICT: MISMATCH - verify before use"
      Write-Host "smart_download: finished."
      exit 1
    }
  }
  $attempts++
  Write-Host ("[{0}] attempt #{1} - curl resumes from byte {2} - live progress below" -f (Get-Date -Format "HH:mm:ss"), $attempts, $cur)
  # curl's native progress table streams live to this terminal (no -s / -S).
  $curlArgs = @("-L", "-C", "-", "--retry", "20", "--retry-delay", "10",
                "--retry-all-errors", "--max-time", "$MaxTimePerAttempt",
                "-A", $UA, "-o", $Out, $Url)
  if ($Proxy) { $curlArgs += @("-x", $Proxy) }
  & curl.exe @curlArgs
  $code = $LASTEXITCODE
  if ($code -ne 0 -and $code -ne 33) {
    Write-Host ("  curl exited {0} - file on disk is the truth; resuming from its exact byte in 3 s..." -f $code)
  }
  Start-Sleep -Seconds 3
}
} finally {
  Remove-Item -LiteralPath $lock -ErrorAction SilentlyContinue
}
