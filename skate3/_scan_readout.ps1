$ErrorActionPreference = 'Stop'
$iso = 'F:\Emuladores\Xbox360\Skate3\Skate 3 (XBOX360 PAL).iso'
$fs = [System.IO.File]::OpenRead($iso)

function ReadAt([int64]$off, [int]$len) {
  $fs.Seek($off, 'Begin') | Out-Null
  $b = New-Object byte[] $len
  $read = 0
  while ($read -lt $len) { $n = $fs.Read($b, $read, $len - $read); if ($n -le 0) { break }; $read += $n }
  return $b
}
function U32([byte[]]$b, [int]$o) { return [BitConverter]::ToUInt32($b, $o) }
function Str([byte[]]$b, [int]$o, [int]$n) { return (-join ($b[$o..($o + $n - 1)] | ForEach-Object { if ($_ -ge 32 -and $_ -lt 127) { [char]$_ } else { '.' } })) }

$size = $fs.Length
Write-Output "ISO_SIZE=$size"
$vd = ReadAt 65536 2048
$magic = Str $vd 0 20
Write-Output "VOLUME_MAGIC=$magic"
if ($magic -notlike 'MICROSOFT*XBOX*MEDIA*') { Write-Output 'XDVDFS_INVALIDO'; $fs.Close(); exit 1 }

$rootLba = U32 $vd 20
$rootSz = U32 $vd 24
Write-Output "ROOT_LBA=$rootLba ROOT_SIZE=$rootSz"
if ($rootSz -eq 0 -or $rootSz -gt 65536) { Write-Output 'ROOT_SIZE_ANORMAL'; $fs.Close(); exit 2 }

$root = ReadAt ([int64]$rootLba * 2048) ([int]$rootSz)
$off = 0
$files = 0
$dirs = 0
$totalBytes = [int64]0
$names = New-Object System.Collections.Generic.List[string]
while ($off -lt $rootSz) {
  $len = $root[$off]
  if ($len -eq 0) { $off = [int]([math]::Ceiling(($off + 1) / 2048.0) * 2048); if ($off -ge $rootSz) { break }; continue }
  $lba = U32 $root ($off + 4)
  $sz = U32 $root ($off + 8)
  $attr = $root[$off + 12]
  $nl = $root[$off + 13]
  if ($lba -eq 4294967295) { $off += $len; continue }
  $name = ''
  if ($nl -gt 0 -and $nl -lt 250) { $name = Str $root ($off + 14) $nl }
  $isDir = ($attr -band 16) -ne 0
  if ($isDir) { $dirs++ } else { $files++; $totalBytes += $sz }
  $names.Add($name)
  Write-Output "ROOT $(if ($isDir) { 'DIR' } else { 'FILE' }) lba=$lba sz=$sz attr=$attr name=[$name]"
  $off += $len
}

Write-Output "ROOT_FILES=$files ROOT_DIRS=$dirs ROOT_BYTES=$totalBytes"
Write-Output "NOMES=$(($names | Select-Object -First 20) -join ';')"

$dvdLba = $null
$dvdSz = $null
$off = 0
while ($off -lt $rootSz) {
  $len = $root[$off]
  if ($len -eq 0) { $off = [int]([math]::Ceiling(($off + 1) / 2048.0) * 2048); if ($off -ge $rootSz) { break }; continue }
  $attr = $root[$off + 12]
  $nl = $root[$off + 13]
  if (($attr -band 16) -ne 0) {
    $name = Str $root ($off + 14) $nl
    if ($name -eq 'data') { $dvdLba = U32 $root ($off + 4); $dvdSz = U32 $root ($off + 8) }
  }
  $off += $len
}

if ($dvdLba -eq $null) { Write-Output 'DIR_DATA_AUSENTE'; $fs.Close(); exit 3 }
$dvd = ReadAt ([int64]$dvdLba * 2048) ([int]$dvdSz)
$off = 0
$big = 0
while ($off -lt $dvdSz) {
  $len = $dvd[$off]
  if ($len -eq 0) { $off = [int]([math]::Ceiling(($off + 1) / 2048.0) * 2048); if ($off -ge $dvdSz) { break }; continue }
  $lba = U32 $dvd ($off + 4)
  $sz = U32 $dvd ($off + 8)
  $attr = $dvd[$off + 12]
  $nl = $dvd[$off + 13]
  if ($lba -ne 4294967295) {
    $name = Str $dvd ($off + 14) $nl
    $tipo = if (($attr -band 16) -ne 0) { 'DIR' } else { 'FILE' }
    if ($sz -gt 1000000) { $big++ }
    Write-Output "data/ $tipo lba=$lba sz=$sz attr=$attr name=[$name]"
  }
  $off += $len
}

Write-Output "BIG_FILES=$big"
$fs.Close()
Write-Output 'OK'
