@echo off
title Figuren fuer Claude holen, Teil 2 (liest nur, aendert keine Spieldatei)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t = Get-Content -LiteralPath '%~f0' -Raw; $i = $t.IndexOf('#PS'+'START'); Invoke-Expression $t.Substring($i)"
pause
exit /b
#PSSTART
# Wie Teil 1, aber in kleinen Paketen, weil das erste fuer die Uebertragung zu gross war.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$gd = $env:FIGUREN_TEST
if (-not $gd) { $gd = 'C:\Games\SW GAME\Star Wars Jedi Knight - Jedi Academy Single Player\GameData' }
if (-not (Test-Path -LiteralPath $gd)) { Write-Host "Spielordner nicht gefunden: $gd"; return }
$out = Join-Path $gd 'MD\_Figuren_Auszug'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$pakete = @(
  @('teil1.zip', 'base\assets1.pk3', '^(models/players/(jedi_(hf|hm|tf|zf|rm|kdm|hoth)|imperial|imperial_worker|rebel|stormtrooper|_humanoid)/|shaders/|gfx/menus/players/|ui/)'),
  @('teil2.zip', 'MD\MD_Models_PT.pk3', '^(models/players/(jedi_zm|jedi_female|jedi_hm|jedi_spanki)/|shaders/)'),
  @('teil3.zip', 'MD\MD_Assets2.pk3', '^models/players/_humanoid/'),
  @('teil4.zip', 'MD\MD_Assets.pk3', '^(models/players/jedi_hm/|shaders/|ui/)'),
  @('teil5.zip', 'MD\MD_Models_OT-ST.pk3', '^(models/players/(imperial|rebel)/|shaders/)'),
  @('teil6.zip', 'MD\MD_Models_KOTOR.pk3', '^(models/players/(bastila|jedi_kotor_fem)/|shaders/)')
)
foreach ($k in $pakete) {
  $quelle = Join-Path $gd $k[1]
  if (-not (Test-Path -LiteralPath $quelle)) { Write-Host "Fehlt: $($k[1])"; continue }
  Write-Host "Lese $($k[1]) ..."
  $ziel = Join-Path $out $k[0]
  if (Test-Path -LiteralPath $ziel) { Remove-Item -LiteralPath $ziel }
  $neu = [System.IO.Compression.ZipFile]::Open($ziel, [System.IO.Compression.ZipArchiveMode]::Create)
  try {
    $zip = [System.IO.Compression.ZipFile]::OpenRead($quelle)
    try {
      foreach ($e in $zip.Entries) {
        $n = $e.FullName.Replace('\','/')
        if ($n.EndsWith('/') -or $n.ToLower() -notmatch $k[2]) { continue }
        $x = $neu.CreateEntry($n, [System.IO.Compression.CompressionLevel]::Optimal)
        $a = $e.Open(); $b = $x.Open()
        try { $a.CopyTo($b) } finally { $b.Dispose(); $a.Dispose() }
      }
    } finally { $zip.Dispose() }
  } finally { $neu.Dispose() }
}
# das zu grosse erste Paket (von Teil 1 selbst angelegt) wird nicht mehr gebraucht
$alt = Join-Path $out 'figuren.zip'
if (Test-Path -LiteralPath $alt) { Remove-Item -LiteralPath $alt }
'fertig' | Set-Content -LiteralPath (Join-Path $out 'fertig.txt')
Write-Host ""
Write-Host "Fertig. Du kannst das Fenster schliessen. Claude sieht es von selbst."
