$ErrorActionPreference='Stop'
$dst='C:\Users\User\Downloads\Clone Shark'
$rows = Get-Content -LiteralPath (Join-Path $dst '_premove-hash.json') -Raw | ConvertFrom-Json
$map = @{}
foreach($r in $rows){
  $s = $r.src.Replace('\','/')
  $i = $s.IndexOf('/clone-shark/')
  if($i -ge 0){ $rel = 'cs:' + $s.Substring($i + 13); $map[$rel] = $r; continue }
  $j = $s.IndexOf('/sharkbody/')
  if($j -ge 0){ $rel = 'sb:' + $s.Substring($j + 11); $map[$rel] = $r }
}
$targets = @{}
foreach($k in $map.Keys){
  $bare = $k.Substring(3)
  if($k.StartsWith('cs:')){
    if($bare -eq 'nav.txt'){ $targets['evidence/raw/nav-stacktrace.txt'] = $k; continue }
    if($bare -eq '_net_conexoes.txt'){ $targets['evidence/raw/conexoes-requests.json'] = $k; continue }
    if($bare -eq '_status.txt'){ $targets['evidence/raw/status.txt'] = $k; continue }
    if($bare -eq '_dump.txt'){ $targets['spec/mcp-docs-dump.txt'] = $k; continue }
    if($bare -eq 'SPEC.md'){ $targets['SPEC.md'] = $k; continue }
    if($bare -eq 'traffic-map.json'){ $targets['spec/traffic-map.json'] = $k; continue }
    if($bare -eq 'nav.json'){ $targets['spec/nav.json'] = $k; continue }
    if($bare -eq 'guia_concatenado.txt'){ $targets['spec/mcp-guia-concatenado.txt'] = $k; continue }
    if($bare.StartsWith('screenshots/')){ $targets['evidence/screenshots/' + $bare.Substring(12)] = $k; continue }
    if($bare.StartsWith('extract/')){ $targets['evidence/extract/' + $bare.Substring(8)] = $k; continue }
    if($bare.StartsWith('_') -and ($bare.EndsWith('.py') -or $bare.EndsWith('.js'))){ $targets['tools/' + $bare] = $k; continue }
    $targets['evidence/network/' + $bare] = $k
    continue
  }
  $targets['evidence/api-tests/' + $bare] = $k
}
$ok=0; $fail=0
foreach($t in $targets.Keys){
  $p = Join-Path $dst ($t.Replace('/','\'))
  if(-not (Test-Path -LiteralPath $p)){ $fail++; "FALTA | $t"; continue }
  $h = (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash
  $exp = $map[$targets[$t]].sha
  if($h -ne $exp){ $fail++; "DIVERGE | $t" } else { $ok++ }
}
"conferidos_ok=$ok"
"falhas=$fail"
"manifesto_entradas=" + $rows.Count
"origem_clone_restante=" + ((Get-ChildItem -LiteralPath 'H:\Temp\opencode\clone-shark' -Recurse -Force -ErrorAction SilentlyContinue | Measure-Object).Count)
"origem_body_restante=" + ((Get-ChildItem -LiteralPath 'H:\Temp\opencode\sharkbody' -Recurse -Force -ErrorAction SilentlyContinue | Measure-Object).Count)
