$ErrorActionPreference = 'Stop'
$dest = 'F:\Emuladores\Xbox360\Skate3'
New-Item -ItemType Directory -Force -Path $dest | Out-Null
$url = 'https://archive.org/download/skate-3_202405/Skate%203.iso'
$out = Join-Path $dest 'Skate 3 (XBOX360 PAL).iso'
$aria = 'C:\Users\User\AppData\Local\Microsoft\WinGet\Links\aria2c.exe'
$expected = 6405615616

if (Test-Path $out) {
  $len = (Get-Item $out).Length
  if ($len -eq $expected) { Write-Output "JA COMPLETO: $out ($len bytes)"; exit 0 }
}

# --out absoluto: com caminho relativo o aria2c resolve contra o cwd e cria "<cwd>\F:\..."
& $aria --continue=true --max-connection-per-server=16 --split=16 --min-split-size=4M --file-allocation=none --auto-file-renaming=false --console-log-level=warn --summary-interval=30 --out=$out $url
$code = $LASTEXITCODE
if ($code -ne 0) { Write-Output "ARIA EXIT: $code"; exit $code }

# o aria2c as vezes termina com exit 0 antes de soltar o handle
for ($i = 0; $i -lt 120; $i++) {
  if (-not (Get-Process aria2c -ErrorAction SilentlyContinue)) { break }
  Start-Sleep -Seconds 5
}

$len = (Get-Item $out).Length
Write-Output "TAMANHO FINAL: $len (esperado $expected)"
if ($len -ne $expected) { Write-Output 'TAMANHO DIVERGENTE'; exit 2 }

$h = (Get-FileHash -Path $out -Algorithm MD5).Hash.ToLower()
Write-Output "MD5: $h"
if ($h -eq 'ca140c44da42ec07a325d7dfb46e486f') {
  Write-Output 'MD5 CONFERE'
  $ariaCtl = "$out.aria2"
  if (Test-Path $ariaCtl) { Remove-Item $ariaCtl -Force; Write-Output 'CONTROLE .aria2 REMOVIDO' }
} else { Write-Output 'MD5 DIVERGENTE'; exit 3 }
