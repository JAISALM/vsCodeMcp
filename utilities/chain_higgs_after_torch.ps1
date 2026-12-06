# Watcher: when D:\tts-higgs torch can run CUDA matmul on the 5090 (cu128 rebuild done),
# run the plain Malayalam Higgs audition unattended. Log: rag\temp\chain_higgs.log
$log = "D:\models\vsCodeMcp\rag\temp\chain_higgs.log"
function Log($m) { $line = (Get-Date -Format "HH:mm:ss") + " " + $m; Add-Content -Path $log -Value $line; Write-Output $line }
$env:TEMP = "D:\models\vsCodeMcp\rag\temp"; $env:TMP = $env:TEMP; $env:TMPDIR = $env:TEMP
Log "CHAIN HIGGS START"
$ok = $false
for ($i = 0; $i -lt 120; $i++) {
    $r = & D:\tts-higgs\Scripts\python.exe -c "import torch; x = torch.randn(32,32, device='cuda'); y = x @ x; print('OK', torch.__version__)" 2>$null
    if ($r -match "OK") { Log ("torch cuda matmul verified: " + $r); $ok = $true; break }
    Start-Sleep -Seconds 30
}
if (-not $ok) { Log "TIMEOUT: torch cuda not verified in 60min - audition skipped"; exit 1 }
Log "running higgs plain audition"
& D:\tts-higgs\Scripts\python.exe "D:\models\vsCodeMcp\utilities\ml_higgs_audition.py" 2>&1 | ForEach-Object { Log ("higgs: " + $_) }
Log ("audition exit=" + $LASTEXITCODE)
Get-ChildItem "D:\models\shorts\remotion\out\ml_audition\higgs_plain_s*.wav" -ErrorAction SilentlyContinue | ForEach-Object { Log ("AUDITION FILE: " + $_.FullName + " " + [math]::Round($_.Length/1KB,1) + " KB") }
Log "CHAIN HIGGS DONE"