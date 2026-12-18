$ErrorActionPreference = 'Stop'
$isoPath = 'F:\Emuladores\Xbox360\Skate3\Skate 3 (XBOX360 PAL).iso'
$outPath = Join-Path $PSScriptRoot 'default.xex'
$sectorSize = 2048

$fs = [System.IO.File]::Open($isoPath, 'Open', 'Read', 'ReadWrite')
function Read-At([long]$off, [long]$len) {
  if ($len -le 0) { return ,([byte[]]@()) }
  $buf = New-Object byte[] ([int]$len)
  $fs.Position = $off
  $read = 0
  while ($read -lt $len) {
    $n = $fs.Read($buf, $read, [int]($len - $read))
    if ($n -le 0) { break }
    $read += $n
  }
  return ,$buf
}
function U32([byte[]]$b, [int]$o) { return [BitConverter]::ToUInt32($b, $o) }

function Parse-Dir([long]$lba, [long]$size, [string]$prefix, [int]$depth) {
  if ($depth -gt 4) { return }
  $dirBytes = Read-At ([long]$lba * $sectorSize) ([long]$size)
  $pos = 0
  while ($pos + 14 -le $dirBytes.Length) {
    $start = U32 $dirBytes ($pos + 4)
    $fsize = U32 $dirBytes ($pos + 8)
    $attr = $dirBytes[$pos + 12]
    $nameLen = $dirBytes[$pos + 13]
    if ($nameLen -eq 0 -or ($pos + 14 + $nameLen) -gt $dirBytes.Length) { break }
    $name = [System.Text.Encoding]::ASCII.GetString($dirBytes, $pos + 14, $nameLen)
    $advance = [int]([math]::Ceiling((14 + $nameLen) / 4.0) * 4)
    if ($name -match '^\?+$') { $name = '<junk>' }
    $valid = ($fsize -ne 0xFFFFFFFF -and $start -lt 10000000)
    if ($valid) {
      $full = if ($prefix) { "$prefix/$name" } else { $name }
      $isDir = ($attr -band 0x10) -ne 0
      $kind = if ($isDir) { 'DIR ' } else { 'FILE' }
      Write-Output ("{0} {1} lba={2} size={3} attr=0x{4:X2}" -f $kind, $full, $start, $fsize, $attr)
      if ($name -ieq 'default.xex') {
        $script:foundLba = [long]$start
        $script:foundSize = [long]$fsize
      }
      if ($isDir) { Parse-Dir ([long]$start) ([long]$fsize) $full ($depth + 1) }
    } else {
      Write-Output ("BAD  {0}/<{1}> lba={2} size={3} attr=0x{4:X2}" -f $prefix, $name, $start, $fsize, $attr)
    }
    $pos += $advance
  }
}

Write-Output '=== TREE ==='
Parse-Dir 1642428 2048 '' 0

if ($null -eq $script:foundLba) { Write-Output 'default.xex NOT FOUND'; $fs.Close(); exit 1 }
Write-Output ("FOUND default.xex lba={0} size={1}" -f $script:foundLba, $script:foundSize)

$data = Read-At ([long]$script:foundLba * $sectorSize) ([long]$script:foundSize)
[System.IO.File]::WriteAllBytes($outPath, $data)
$fs.Close()
Write-Output ("WROTE {0} bytes to {1}" -f $data.Length, $outPath)

$sha = (Get-FileHash -Algorithm SHA256 -Path $outPath).Hash
$md5 = (Get-FileHash -Algorithm MD5 -Path $outPath).Hash
Write-Output "SHA256=$sha"
Write-Output "MD5=$md5"

Write-Output ("MAGIC={0}" -f (($data[0..3] | ForEach-Object { '{0:X2}' -f $_ }) -join ' '))
$isXex2 = ($data[0] -eq 0x58 -and $data[1] -eq 0x45 -and $data[2] -eq 0x58 -and $data[3] -eq 0x32)
if (-not $isXex2) {
  $idx = -1
  for ($i = 0; $i -lt [math]::Min($data.Length - 4, 1048576); $i++) {
    if ($data[$i] -eq 0x58 -and $data[$i+1] -eq 0x45 -and $data[$i+2] -eq 0x58 -and $data[$i+3] -eq 0x32) { $idx = $i; break }
  }
  Write-Output "XEX2 magic NOT at 0; first occurrence at $idx"
  exit 2
}

$moduleFlags = U32 $data 4
$peOff = [int](U32 $data 8)
$reserved = U32 $data 12
$secOff = [long](U32 $data 16)
$hdrCount = [int](U32 $data 20)
Write-Output ("module_flags=0x{0:X8} pe_offset=0x{1:X} reserved=0x{2:X} security_offset=0x{3:X} header_count={4}" -f $moduleFlags, $peOff, $reserved, $secOff, $hdrCount)

$tpos = 24
for ($i = 0; $i -lt $hdrCount; $i++) {
  if ($tpos + 8 -gt $data.Length) { Write-Output 'header table out of range'; break }
  $key = U32 $data $tpos
  $val = U32 $data ($tpos + 4)
  Write-Output ("hdr[{0}] key=0x{1:X8} value=0x{2:X8}" -f $i, $key, $val)
  $tpos += 8
}

if ($data[$peOff] -eq 0x4D -and $data[$peOff+1] -eq 0x5A) {
  Write-Output 'PE MZ OK'
  $e_lfanew = [long](U32 $data ([int]$peOff + 0x3C))
  $peSigOff = [long]$peOff + $e_lfanew
  Write-Output ("e_lfanew=0x{0:X} sig={1}" -f $e_lfanew, (($data[$peSigOff..($peSigOff+3)] | ForEach-Object { '{0:X2}' -f $_ }) -join ' '))
  $machine = [BitConverter]::ToUInt16($data, [int]($peSigOff + 4))
  $nsect = [BitConverter]::ToUInt16($data, [int]($peSigOff + 6))
  $optMagic = [BitConverter]::ToUInt16($data, [int]($peSigOff + 24))
  $chars = [BitConverter]::ToUInt16($data, [int]($peSigOff + 24 + 70))
  Write-Output ("machine=0x{0:X4} sections={1} opt_magic=0x{2:X4} characteristics=0x{3:X4}" -f $machine, $nsect, $optMagic, $chars)
} else { Write-Output 'PE MZ MISSING' }

Write-Output ("security_offset=0x{0:X} within_file={1}" -f $secOff, ($secOff -lt $data.Length))
$mediaId = [BitConverter]::ToUInt32($data, [int]($secOff + 0x120))
$gameRegion = [BitConverter]::ToUInt32($data, [int]($secOff + 0x124))
Write-Output ("security media_id=0x{0:X8} game_region=0x{1:X8}" -f $mediaId, $gameRegion)
Write-Output 'VERDICT: structure parsed'
