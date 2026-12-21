<#
smart_download.ps1 - portable resume-proof downloader + auto-restart watcher.
PURE ASCII ONLY (D273 rule: PS 5.1 reads BOM-less .ps1 as ANSI; any non-ASCII
byte like an em-dash injects a stray quote and breaks parsing).
No dependencies beyond curl.exe (preinstalled on Windows 10+). Works on ANY laptop -
no local LLM, no agent, no project.

USAGE (PowerShell):
  powershell -NoProfile -ExecutionPolicy Bypass -File .\smart_download.ps1 `
    -Url  "https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt/resolve/main/Qwen4-35B-A3B-MXFP8.basalt" `
    -Out  "C:\models\qwen4\Qwen4-35B-A3B-MXFP8.basalt" `
    -ExpectedBytes 61871688510
  # laptop behind a proxy? add:  -Proxy "http://127.0.0.1:8888"
  # gated link (login/cookies)? add:  -ExtraHeader "Authorization: Bearer xxx"

WHERE THE EXPECTED BYTE COUNT COMES FROM:
  (a) the browser download panel - it shows the total size of the file, or
  (b) curl -sIL "URL"  -> the LAST "content-length" line (after redirects), or
  (c) the server/author. It is the completion condition - the script stops only on
      byte-exact match (or reports an overshoot to verify).

WHY IT NEVER "BREAKS IN THE MIDDLE" (the actual mechanism - nothing is unbreakable):
  1. `curl -C -` sends  Range: bytes=<current file size>-  on EVERY start, so every
     restart continues from the file's EXACT byte. The FILE is the state, not the
     process. Kill it, sleep, reboot, switch networks - the next start continues.
  2. The outer while-loop is the watcher:
       downloader dead            -> restart (resumes from exact byte)
       downloader alive but STALLED (no byte growth for -StallSeconds)
                                    -> kill it + restart (resumes from exact byte)
       bytes == ExpectedBytes     -> COMPLETE (byte-exact, verified)
  3. Health is judged on BYTES OVER TIME, never on curl's instantaneous speed
     (it dips to 0 and recovers - that is not a cut).

HARD RULES (learned from a real 57 GB overnight transfer):
  - ONE WRITER per file: this script kills a stale curl targeting the same -Out
    before starting its own (two writers on one file = corrupted interleaved bytes).
  - Judge on 5-minute byte deltas, not speed lines.
  - `--retry-all-errors` covers resets/timeouts/5xx; the outer loop covers the
    cases curl's retry can't (live-but-dead connection, quota throttle, max-time).
#>
param(
  [Parameter(Mandatory=$true)][string]$Url,
  [Parameter(Mandatory=$true)][string]$Out,
  [Parameter(Mandatory=$true)][long]$ExpectedBytes,
  [string]$Proxy = "",
  [string[]]$ExtraHeader = @(),
  [int]$MaxTimePerAttempt = 28800,
  [int]$StallSeconds = 120,
  [int]$PollSeconds = 5
)

$ErrorActionPreference = "Stop"
$parent = Split-Path -Parent $Out
if ($parent -and -not (Test-Path -LiteralPath $parent)) {
  New-Item -ItemType Directory -Path $parent -Force | Out-Null
}

function Get-FileSize([string]$p) {
  if (Test-Path -LiteralPath $p) { (Get-Item -LiteralPath $p).Length } else { 0 }
}

function Start-Downloader {
  $a = @("-L", "-C", "-", "--retry", "10", "--retry-delay", "5",
         "--retry-all-errors", "--max-time", "$MaxTimePerAttempt",
         "-o", $Out)
  foreach ($h in $ExtraHeader) { $a += @("-H", $h) }
  if ($Proxy) { $a += @("-x", $Proxy) }
  $a += $Url
  $p = Start-Process -FilePath "curl.exe" -ArgumentList $a -PassThru -WindowStyle Hidden
  Write-Host ("  [start] curl pid={0} - resumes from byte {1}" -f $p.Id, (Get-FileSize $Out))
  return $p
}

function Get-RunningDl {
  Get-CimInstance Win32_Process -Filter "Name='curl.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine -like "*$Out*" } |
    Select-Object -First 1
}

Write-Host ("smart_download  url  = {0}" -f $Url)
Write-Host ("                out  = {0}" -f $Out)
Write-Host ("                goal = {0} bytes ({1:N2} GB)" -f $ExpectedBytes, ($ExpectedBytes/1GB))

$lastSeen   = Get-FileSize $Out
$lastTickSize = $lastSeen
$lastGrowth = Get-Date
$lastReport = [datetime]::MinValue
$firstPass  = $true
$restarts   = 0

while ($true) {
  $cur = Get-FileSize $Out

  if ($cur -ge $ExpectedBytes) {
    if ($cur -eq $ExpectedBytes) {
      Write-Host ("COMPLETE - byte-exact: {0} bytes" -f $cur)
    } else {
      Write-Host ("STOP - file is {0} bytes, expected {1}. Verify (hash/parse) before use." -f $cur, $ExpectedBytes)
    }
    break
  }

  $dl = Get-RunningDl
  if (-not $dl) {
    $restarts++
    Write-Host ("[{0}] no downloader alive for this file -> starting (restart #{1})" -f (Get-Date -Format "HH:mm:ss"), $restarts)
    Start-Downloader | Out-Null
    $lastGrowth = Get-Date
    Start-Sleep -Seconds $PollSeconds
    continue
  }

  if ($firstPass) {
    Write-Host ("  [adopt] found a running curl for this file (pid={0}) - it continues; I watch it and restart on stall" -f $dl.ProcessId)
    $firstPass = $false
  }

  if ($cur -gt $lastSeen) { $lastSeen = $cur; $lastGrowth = Get-Date }

  if ((Get-Date) - $lastGrowth -gt (New-TimeSpan -Seconds $StallSeconds)) {
    Write-Host ("[{0}] STALLED - no byte growth for {1}s; killing curl pid={2}, resuming from byte {3}" -f (Get-Date -Format "HH:mm:ss"), $StallSeconds, $dl.ProcessId, $cur)
    Stop-Process -Id $dl.ProcessId -Force -ErrorAction SilentlyContinue
    Start-Sleep -Seconds 3
  }

  # LIVE progress (every poll): % + KB/s + ETA - ONE command, keeps refreshing
  # until byte-exact completion (2026-12-21, author: "live progress, not static").
  # NOTE: `[type]::Method(...)` in parameter-argument position is a PS 5.1
  # parse quirk (it arrives as the string "[Math]::Max") - compute first, bind second.
  $liveSecs = $PollSeconds
  if ($liveSecs -lt 3) { $liveSecs = 3 }
  if ((Get-Date) - $lastReport -gt (New-TimeSpan -Seconds $liveSecs)) {
    # GOTCHA (proven 2026-12-21): (Get-Date - $x) mis-binds in PS 5.1
    # ("-Date parameter"); the working form is ((Get-Date) - $x), like L120.
    # First tick: $lastReport is [datetime]::MinValue -> cap the window (Int32 overflow).
    $dtSec = [Math]::Round(((Get-Date) - $lastReport).TotalSeconds, 0)
    if ($dtSec -lt 1) { $dtSec = 1 }
    if ($dtSec -gt 3600) { $dtSec = 3600 }
    $spdKB = 0
    if ($cur -gt $lastTickSize -and $dtSec -le 120) { $spdKB = [Math]::Floor(($cur - $lastTickSize) / $dtSec / 1KB) }
    $pct = [Math]::Min(1, $cur / [double]$ExpectedBytes)
    if ($spdKB -gt 0 -and $cur -lt $ExpectedBytes) {
      $etaMin = [Math]::Ceiling(($ExpectedBytes - $cur) / ($spdKB * 1KB) / 60)
      # PS gotcha (proven 2026-12-21): number + "string" = addition, not
      # concatenation - use string interpolation for the ETA text.
      $etaH = [int][Math]::Floor($etaMin/60)
      $etaM = [int]($etaMin % 60)
      $etaStr = "$etaH h $etaM min"
      Write-Host ("  [live] {0,8:N2} / {1,8:N2} GB  {2,6:P1}   {3,6:N0} KB/s   ETA {4}" -f ($cur/1GB), ($ExpectedBytes/1GB), $pct, $spdKB, $etaStr)
    } else {
      Write-Host ("  [live] {0,8:N2} / {1,8:N2} GB  {2,6:P1}   (no growth in last window - curl retrying?)" -f ($cur/1GB), ($ExpectedBytes/1GB), $pct)
    }
    $lastTickSize = $cur
    $lastReport = Get-Date
  }

  Start-Sleep -Seconds $PollSeconds
}
Write-Host "smart_download: finished."
