# Raw CDP cookie export: Storage.getCookies over the live Brave browser websocket.
# Usage: pwsh -File export_cdp_cookies.ps1 <out.txt>
param([string]$Out = "D:\models\shorts\tactical\footage\yt_cookies.txt")

$ErrorActionPreference = "Stop"
$version = Invoke-RestMethod "http://127.0.0.1:9222/json/version" -TimeoutSec 8
$wsUri = $version.webSocketDebuggerUrl
Write-Host "CDP endpoint: $wsUri"

$ws = New-Object System.Net.WebSockets.ClientWebSocket
$cts = New-Object System.Threading.CancellationTokenSource
$cts.CancelAfter(30000) | Out-Null
$ws.ConnectAsync([Uri]$wsUri, $cts.Token).GetAwaiter().GetResult()
Write-Host "connected"

$req = '{"id":1,"method":"Storage.getCookies"}'
$bytes = [System.Text.Encoding]::UTF8.GetBytes($req)
$seg = New-Object System.ArraySegment[byte](,$bytes)
$sendCts = New-Object System.Threading.CancellationTokenSource
$sendCts.CancelAfter(30000) | Out-Null
$ws.SendAsync($seg, [System.Net.WebSockets.WebSocketMessageType]::Text, $true, $sendCts.Token).GetAwaiter().GetResult()
Write-Host "Storage.getCookies sent"

$buf = New-Object byte[] 16777216
$respSeg = New-Object System.ArraySegment[byte](,$buf)
$text = ""
for ($i = 0; $i -lt 20; $i++) {
    $rcts = New-Object System.Threading.CancellationTokenSource
    $rcts.CancelAfter(30000) | Out-Null
    $result = $ws.ReceiveAsync($respSeg, $rcts.Token).GetAwaiter().GetResult()
    $chunk = New-Object byte[] $result.Count
    [Array]::Copy($buf, 0, $chunk, 0, $result.Count)
    $text += [System.Text.Encoding]::UTF8.GetString($chunk)
    if ($result.EndOfMessage) { break }
}

$json = $text | ConvertFrom-Json
$all = $json.result.cookies
Write-Host ("total cookies: " + $all.Count)
$yt = $all | Where-Object { $_.domain -match "youtube\.com" }
Write-Host ("youtube cookies: " + @($yt).Count)

$lines = New-Object System.Collections.Generic.List[string]
$lines.Add("# Netscape HTTP Cookie File")
$lines.Add("# Exported via raw CDP Storage.getCookies (live Brave)")
foreach ($c in $yt) {
    $dom = $c.domain
    $flag = if ($dom.StartsWith(".")) { "TRUE" } else { "FALSE" }
    $path = if ($c.path) { $c.path } else { "/" }
    $secure = if ($c.secure) { "TRUE" } else { "FALSE" }
    $exp = [long]$c.expirationDate
    if ($exp -lt 0) { $exp = 0 }
    $line = ($dom + "`t" + $flag + "`t" + $path + "`t" + $secure + "`t" + $exp + "`t" + $c.name + "`t" + $c.value)
    $lines.Add($line)
}
[System.IO.File]::WriteAllLines($Out, $lines)
Write-Host "wrote $Out"

$ws.CloseAsync([System.Net.WebSockets.WebSocketCloseStatus]::NormalClosure, "done", $cts.Token).GetAwaiter().GetResult()
