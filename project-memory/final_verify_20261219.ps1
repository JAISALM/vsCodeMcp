# Final verification pass — Jaisals Workbook (run AFTER the clone round settles)
# Usage: & "D:\models\vsCodeMcp\project-memory\final_verify_20261219.ps1"
$ok = 0; $bad = 0; $allow = 0
# D528 §14.8 — no standing red: documented failures become allowlist entries with reason + expiry
$allowlist = @{
    "the-jaisal-cut (Jaisal-intro): git status clean" = "4 empty 0-B placeholder files (documented 2026-12-19, pre-workbook leftover) - expiry: recheck after 2026-12-25 release"
}
function Check($name, $cond) {
    if ($cond) { $script:ok++; Write-Host ("  PASS  {0}" -f $name) }
    elseif ($script:allowlist.ContainsKey($name)) { $script:allow++; Write-Host ("  ALLOW {0}  [{1}]" -f $name, $script:allowlist[$name]) }
    else { $script:bad++; Write-Host ("  FAIL  {0}" -f $name) }
}

Write-Host "== 1. Parent tree + junctions =="
$parent = "D:\models\jaisals_workbook"
Check "parent dir exists" (Test-Path $parent)
foreach ($d in @("00-kernel","01-ch1-learnhadith","02-ch2-pradhaana","03-ch3-jaisal-cut","04-personal","05-skills-library")) {
    $p = "$parent\$d"
    $isJunction = $null -ne (Get-Item $p -Force -ErrorAction SilentlyContinue | Where-Object { $_.Attributes -band [System.IO.FileAttributes]::ReparsePoint })
    $items = if (Test-Path $p) { (Get-ChildItem $p -Force -ErrorAction SilentlyContinue | Measure-Object).Count } else { 0 }
    Check ("{0} (junction={1}, items={2})" -f $d, $isJunction, $items) ($items -gt 0)
}

Write-Host "== 2. Repo states (git status + tags) =="
$repos = @(
    @{name="kernel (vsCodeMcp)"; path="D:\models\vsCodeMcp"; tags=@("pre-workbook-20261219")},
    @{name="ch1-learnhadith"; path="D:\models\jaisals_workbook\01-ch1-learnhadith"; tags=@("pre-workbook-20261219","ch1-v1")},
    @{name="ch2-pradhaana"; path="D:\models\jaisals_workbook\02-ch2-pradhaana"; tags=@("pre-workbook-20261219","ch2-v1")},
    @{name="ch3 (ch3-film)"; path="D:\models\ch3-film"; tags=@("pre-workbook-20261219","ch3-v1")},
    @{name="the-jaisal-cut (Jaisal-intro)"; path="D:\models\vsCodeMcp\Jaisal-intro"; tags=@("pre-workbook-20261219")},
    @{name="05-skills-library (NEW repo, no pre-workbook state by definition)"; path="D:\models\jaisals_workbook\05-skills-library"; tags=@("skills-v1","skills-v2")}
)
foreach ($r in $repos) {
    $st = git -C $r.path status --porcelain 2>&1
    $dirty = @($st | Where-Object { $_ -match "^\S" })
    # kernel allows untracked-by-design: channels/ + screenplay/
    if ($r.name -like "kernel*") {
        $dirty = @($dirty | Where-Object { $_ -notmatch "channels/" -and $_ -notmatch "screenplay/" })
    }
    Check ("{0}: git status clean" -f $r.name) ($dirty.Count -eq 0)
    if ($dirty.Count -gt 0) { $dirty | Select-Object -First 5 | ForEach-Object { Write-Host ("        {0}" -f $_) } }
    $tags = git -C $r.path tag 2>&1
    foreach ($t in $r.tags) { Check ("{0}: tag {1}" -f $r.name, $t) (@($tags | Where-Object { "$_" -eq $t }).Count -eq 1) }
}

Write-Host "== 3. Byte caps (AGENTS.md) =="
foreach ($pair in @(@("CH1","D:\models\jaisals_workbook\01-ch1-learnhadith\AGENTS.md",6144),
                     @("CH2","D:\models\jaisals_workbook\02-ch2-pradhaana\AGENTS.md",6144),
                     @("CH3","D:\models\ch3-film\AGENTS.md",8192))) {
    if (Test-Path $pair[1]) {
        $len = (Get-Item $pair[1]).Length
        Check ("{0} AGENTS.md = {1} B (cap {2})" -f $pair[0], $len, $pair[2]) ($len -le $pair[2])
    } else { Check ("{0} AGENTS.md exists" -f $pair[0]) $false }
}

Write-Host "== 4. Acquired sources (6) =="
$lib = "D:\models\jaisals_workbook\05-skills-library\acquired"
foreach ($s in @("remotion-skills","vork","qwen-svg","shader-skills","hyperframes","code-animation-prompts")) {
    $d = "$lib\$s"
    if (Test-Path $d) {
        $f = (Get-ChildItem $d -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object).Count
        $mb = [math]::Round(((Get-ChildItem $d -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum / 1MB), 1)
        Check ("{0}: {1} files, {2} MB" -f $s, $f, $mb) ($f -ge 1)
    } else { Check ("{0} present" -f $s) $false }
}

Write-Host "== 5. Generated skill copies (hash-check vs derived) =="
$derived = "D:\models\jaisals_workbook\05-skills-library\derived"
$ch2sk = "D:\models\jaisals_workbook\02-ch2-pradhaana\.agents\skills\style-doodle\SKILL.md"
$ch2src = "$derived\style-doodle\SKILL.md"
if ((Test-Path $ch2sk) -and (Test-Path $ch2src)) {
    $h1 = (Get-FileHash $ch2sk -Algorithm SHA256).Hash
    $h2 = (Get-FileHash $ch2src -Algorithm SHA256).Hash
    Check "CH2 style-doodle hash-match" ($h1 -eq $h2)
} else { Check "CH2 style-doodle present (copy + source)" $false }
$ch3src = "D:\models\ch3-film\.agents\skills"
$ch3ok = $true
foreach ($role in @("episode-intake","scene-planner","workflow-builder","critic","delivery")) {
    $a = "$ch3src\$role\SKILL.md"
    $b = "$derived\$role\SKILL.md"
    if ((Test-Path $a) -and (Test-Path $b)) {
        if ((Get-FileHash $a -Algorithm SHA256).Hash -ne (Get-FileHash $b -Algorithm SHA256).Hash) { $ch3ok = $false }
    } else { $ch3ok = $false }
}
Check "CH3 5 role skills hash-match" $ch3ok

Write-Host "== 6. Part B docs present in all 3 channels =="
foreach ($p in @("D:\models\jaisals_workbook\01-ch1-learnhadith\docs\AGENT_REFERENCE.md",
                 "D:\models\jaisals_workbook\02-ch2-pradhaana\docs\AGENT_REFERENCE.md",
                 "D:\models\ch3-film\docs\AGENT_REFERENCE.md")) {
    Check ("{0}" -f $p) (Test-Path $p)
}

Write-Host ""
Write-Host ("== SUMMARY: {0} PASS / {1} ALLOW / {2} FAIL (total {3}) ==" -f $ok, $allow, $bad, ($ok + $allow + $bad))
if ($bad -gt 0) { exit 1 } else { exit 0 }
