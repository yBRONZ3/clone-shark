$ErrorActionPreference = 'Continue'
$f = 'F:\Emuladores\Xbox360\Skate3\Skate 3 (XBOX360 PAL).iso'
$esperado = 6405615616
$md5Esperado = 'ca140c44da42ec07a325d7dfb46e486f'

Write-Output '--- ARQUIVO ---'
if (-not (Test-Path $f)) { Write-Output 'AUSENTE'; exit 1 }
$i = Get-Item $f
Write-Output ("Nome : " + $i.Name)
Write-Output ("Bytes: " + $i.Length)
Write-Output ("MB   : " + [math]::Round($i.Length/1MB,1))

Write-Output '--- TAMANHO ---'
if ($i.Length -eq $esperado) { Write-Output 'OK: tamanho identico ao publicado' }
else { Write-Output ("DIVERGENTE: faltam " + ($esperado - $i.Length) + ' bytes'); exit 2 }

Write-Output '--- MD5 ---'
$md5 = (Get-FileHash -Path $f -Algorithm MD5).Hash.ToLower()
Write-Output ("MD5  : " + $md5)
if ($md5 -eq $md5Esperado) { Write-Output 'OK: MD5 identico ao publicado' }
else { Write-Output 'DIVERGENTE: arquivo corrompido'; exit 3 }

Write-Output '--- CABECALHO XBOX 360 ---'
$fs = [System.IO.File]::Open($f, 'Open', 'Read', 'ReadWrite')
$buf = New-Object byte[] 16
[void]$fs.Read($buf, 0, 16)
$fs.Close()

# varre o primeiro MB pelo descritor PFI (Xbox 360 original fica em 0x8000, ISO republicada pode deslocar)
$fs2 = [System.IO.File]::Open($f, 'Open', 'Read', 'ReadWrite')
$raw = New-Object byte[] 1048576
$read = 0
while ($read -lt $raw.Length) { $n = $fs2.Read($raw, $read, $raw.Length - $read); if ($n -le 0) { break }; $read += $n }
$fs2.Close()
$scan = $raw[0..($read - 1)]
$pfiAscii = -join ($scan | ForEach-Object { if ($_ -ge 32 -and $_ -lt 127) { [char]$_ } else { '.' } })
$pfiOff = $pfiAscii.IndexOf('MICROSOFT*XBOX*MEDIA')

$hex = ($buf | ForEach-Object { $_.ToString('x2') }) -join ' '
$ascii = -join ($buf | ForEach-Object { if ($_ -ge 32 -and $_ -lt 127) { [char]$_ } else { '.' } })
Write-Output ("Primeiros 16 bytes: " + $hex)
Write-Output ("ASCII            : " + $ascii)
if ($hex -match '^58 53 46 1a') { Write-Output 'OK: assinatura XSF (Xbox 360 filesystem, imagem de disco XGD)' }
else { Write-Output 'ATENCAO: assinatura XSF ausente' }

if ($pfiOff -ge 0) { Write-Output ("OK: descritor PFI MICROSOFT*XBOX*MEDIA no offset 0x" + $pfiOff.ToString('X')) }
else { Write-Output 'ATENCAO: descritor PFI ausente' }

Write-Output '--- SISTEMA DE ARQUIVOS DA ISO ---'
& 'C:\Program Files\7-Zip\7z.exe' l -tIso $f | Select-Object -First 12

Write-Output '--- RESULTADO ---'
Write-Output 'INTEGRIDADE CONFIRMADA: byte a byte identico ao publicado no archive.org'
