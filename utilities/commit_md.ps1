# commit_md.ps1 - vsCodeMcp repo safety standard (2026-10-14; EXTENDED 2026-10-25)
#
# Commits ALL .md files (project memory, docs, scripts, root) + .gitignore + the
# REUSABLE code/workflow dirs (utilities/, prompts/, workflows/, episode1/, docs/,
# rag/ code, challenge/, .vscode/). .gitignore keeps images/media/logs OUT —
# `git add <dir>` respects it.
# Run manually after significant changes, and it is ALSO scheduled to run
# daily at 22:30 as a safety net (Windows task "VsCodeMcp-MdDailyCommit").
#
# Why: sessions can corrupt/nuke files (Gemma incident, 2026-10-14). The git
# commit history is the safety net - if a file is ever nuked again:
#   git log --oneline -- <file>          # find the last good commit
#   git checkout <commit> -- <file>      # restore it
#
# Usage:
#   powershell -ExecutionPolicy Bypass -File "D:\models\vsCodeMcp\utilities\commit_md.ps1"

$ErrorActionPreference = 'Stop'
$repo = "D:\models\vsCodeMcp"
Set-Location $repo

# Stash nothing, add nothing destructive: .md files + .gitignore + reusable
# code/workflow dirs. Quoted '*.md' so PowerShell does NOT glob-expand it
# (git matches it at all depths). `git add <dir>` respects .gitignore, so
# images/media/logs (data/, session_tmp/, tools/, .comfy/, *.exe, ...) stay out.
git add -- '*.md'
git add -- '.gitignore'
git add -- 'utilities' 'prompts' 'workflows' 'episode1' 'docs' 'rag' 'challenge' '.vscode'

# Runtime state is not reusable content - untrack it once if it ever gets tracked.
# (Guard: a bare `git rm --cached` on an untracked path exits non-zero and, with
# $ErrorActionPreference='Stop', its stderr ABORTS this script before the commit
# happened. `git ls-files` is silent + exit 0 when the path is simply absent.)
$trackedRuns = git ls-files -- '.comfy/runs.jsonl'
if ($trackedRuns) { git rm --cached --quiet -- '.comfy/runs.jsonl' | Out-Null }

# Scoped to exactly what this script manages. The repo carries runtime noise
# (.comfy/runs.jsonl, .vscode/mcp.json) that is tracked and always "modified" -
# an unscoped status check would false-positive on those. Out-String keeps the
# empty-output case a real string (command substitution yields $null otherwise).
$paths = @('*.md', '.gitignore', 'utilities', 'prompts', 'workflows', 'episode1', 'docs', 'rag', 'challenge', '.vscode')
$changed = (git status --porcelain --untracked-files=no -- @paths | Out-String).Trim()
if ($changed -eq "") {
  Write-Output "commit_md: nothing to commit (.md + reusable code up to date)."
} else {
  $summary = git diff --cached --stat | Select-Object -Last 1
  $stamp = Get-Date -Format "yyyy-MM-dd HH:mm"
  $msg = "auto-safety-commit $stamp - .md + reusable code/workflows (daily standard)"

  git commit -m $msg | Out-Null
  Write-Output "commit_md: committed."
  git log -1 --format="commit_md: %h %s"
  Write-Output ("commit_md: {0}" -f $summary)
}

# Always try to push so the GitHub remote (origin/main) is the true safety net
# (D131). `git push -q` is silent on success; a failed push never fails the
# local commit (the next run retries it).
try {
  $prevEAP = $ErrorActionPreference
  $ErrorActionPreference = 'Continue'
  $pushOut = (git push -q origin main 2>&1 | Out-String).Trim()
  # A successful push still prints "To https://..." on stderr, so an output-based
  # check misreports it as a failure (D311, 2026-11-30). Judge the ACTUAL sync
  # state instead: a clean "## main...origin/main" line means fully synced.
  $sb = (git status -sb 2>&1 | Select-Object -First 1 | Out-String).Trim()
  $ErrorActionPreference = $prevEAP
  if ($sb -match '^\s*## main\.\.\.origin/main\s*$') {
    Write-Output "commit_md: push OK (origin/main up to date)"
  } else {
    Write-Output ("commit_md: PUSH FAILED - local commits still safe (state: " + $sb + ") output: " + $pushOut)
  }
} catch {
  Write-Output ("commit_md: PUSH ERROR - local commits still safe: " + $_.Exception.Message)
}
