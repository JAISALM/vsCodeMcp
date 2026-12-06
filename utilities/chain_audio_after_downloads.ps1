# Chain: wait for whisper model.bin -> transcribe Midhun refs -> wait for Higgs weights -> plain ML audition.
# Stability-gated (size frozen 45s) so retry-loop gaps never trigger early.
$ErrorActionPreference = "Continue"
$log = "D:\models\vsCodeMcp\rag\temp\chain_audio.log"
function Log($m) { $line = (Get-Date -Format "HH:mm:ss") + " " + $m; Add-Content -Path $log -Value $line; Write-Output $line }
function Wait-Stable($path, $minMB, $stableSec = 45) {
    $last = -1; $sameSince = Get-Date
    while ($true) {
        $len = if (Test-Path $path) { (Get-Item $path).Length } else { 0 }
        $mb = [math]::Round($len / 1MB, 1)
        if ($len -ne $last) { Log ("waiting " + (Split-Path $path -Leaf) + ": " + $mb + " MB"); $last = $len; $sameSince = Get-Date }
        if ($len -gt ($minMB * 1MB) -and ((Get-Date) - $sameSince).TotalSeconds -ge $stableSec) { return $true }
        if (((Get-Date) - $sameSince).TotalSeconds -ge 1800) { Log "TIMEOUT 30min waiting stability"; return $false }
        Start-Sleep -Seconds 15
    }
}
$wbin = "D:\models\vsCodeMcp\models\fw-large-v3\model.bin"
$hsaf = "E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\TTS\higgs_audio_v3\model.safetensors"
$refs = "D:\models\shorts\remotion\out\ml_audition\refs"

function ExpectedMB($url) {
    $hdr = curl.exe -sIL --max-time 60 $url | Select-String -Pattern "^content-length:" | Select-Object -Last 1
    if ($hdr) { return [math]::Floor(([long]($hdr.Line -split ":")[1].Trim()) / 1MB) }
    return 0
}
$expW = ExpectedMB "https://huggingface.co/Systran/faster-whisper-large-v3/resolve/main/model.bin"
$expH = ExpectedMB "https://huggingface.co/bosonai/higgs-tts-3-4b/resolve/main/model.safetensors"
Log ("expected whisper model.bin MB: " + $expW + " | expected higgs safetensors MB: " + $expH)

Log "CHAIN START"
$okW = Wait-Stable $wbin ([math]::Max(2800, $expW - 2))
if ($okW) {
    $env:FW_WHISPER_MODEL = "D:\models\vsCodeMcp\models\fw-large-v3"
    Log "transcribing Midhun refs with local whisper large-v3"
    & "E:\comfyUi_latest\ComfyUI_windows_portable\python_embeded\python.exe" "D:\models\vsCodeMcp\utilities\transcribe_malayalam.py" "$refs\MITHUN_AUDIO_MALAYALAM_1_24k.wav" "$refs\MITHUN_AUDIO_MALAYALAM_2_24k.wav" 2>&1 | ForEach-Object { Log ("whisper: " + $_) }
    Log ("transcribe exit=" + $LASTEXITCODE)
    Get-ChildItem "$refs\*.ml.txt" | ForEach-Object { Log ("TRANSCRIPT FILE: " + $_.FullName + " " + $_.Length + " bytes") }
} else { Log "WHISPER DOWNLOAD NOT COMPLETE - transcripts skipped" }

$okH = Wait-Stable $hsaf ([math]::Max(8000, $expH - 2))
if ($okH) {
    Log "running Higgs plain ML audition"
    & "D:\tts-higgs\Scripts\python.exe" "D:\models\vsCodeMcp\utilities\ml_higgs_audition.py" 2>&1 | ForEach-Object { Log ("higgs: " + $_) }
    Log ("audition exit=" + $LASTEXITCODE)
    Get-ChildItem "D:\models\shorts\remotion\out\ml_audition\higgs_plain_s*.wav" | ForEach-Object { Log ("AUDITION FILE: " + $_.FullName + " " + [math]::Round($_.Length/1KB,1) + " KB") }
} else { Log "HIGGS DOWNLOAD NOT COMPLETE - audition skipped" }
Log "CHAIN DONE"