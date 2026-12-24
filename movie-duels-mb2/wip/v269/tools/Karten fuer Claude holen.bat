@echo off
title Karten fuer Claude holen (liest nur, aendert keine Spieldatei)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t = Get-Content -LiteralPath '%~f0' -Raw; $i = $t.IndexOf('#PS'+'START'); Invoke-Expression $t.Substring($i)"
pause
exit /b
#PSSTART
# Liest nur die pk3-Dateien in GameData\MD und legt Kopien von zehn Karten-Dateien
# in den neuen Ordner MD\_Karten_Auszug. Es wird keine Spieldatei geaendert.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$gd = $env:KARTEN_TEST
if (-not $gd) { $gd = 'C:\Games\SW GAME\Star Wars Jedi Knight - Jedi Academy Single Player\GameData' }
if (-not (Test-Path -LiteralPath $gd)) { Write-Host "Spielordner nicht gefunden: $gd"; return }
$out = Join-Path $gd 'MD\_Karten_Auszug'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$gruppen = [ordered]@{
  'karten-1.zip' = 'duel_senate|jkg_imperialbase|isf|roisd1sp|cwtp'
  'karten-2.zip' = '2010_16|2010_16a'
  'karten-3.zip' = 'byss_outpost|the_academy_v3|duel_tradefed'
}
$neu = @{}
foreach ($g in $gruppen.Keys) {
  $ziel = Join-Path $out $g
  if (Test-Path -LiteralPath $ziel) { Remove-Item -LiteralPath $ziel }
  $neu[$g] = [System.IO.Compression.ZipFile]::Open($ziel, [System.IO.Compression.ZipArchiveMode]::Create)
}
$anzahl = 0
try {
  foreach ($p in (Get-ChildItem -LiteralPath (Join-Path $gd 'MD') | Where-Object { $_.Extension -eq '.pk3' } | Sort-Object Name)) {
    try { $zip = [System.IO.Compression.ZipFile]::OpenRead($p.FullName) } catch { Write-Host "Nicht lesbar: $($p.Name)"; continue }
    try {
      foreach ($e in $zip.Entries) {
        $n = $e.FullName.Replace('\','/')
        if ($n.EndsWith('/')) { continue }
        $z = $null
        foreach ($g in $gruppen.Keys) {
          $m = $gruppen[$g]
          if ($n.ToLower() -match "^(maps/($m)\.(bsp|nav)$|scripts/($m)/)") { $z = $g }
        }
        if (-not $z) { continue }
        Write-Host "$($p.Name): $n"
        $x = $neu[$z].CreateEntry("$($p.BaseName)/$n", [System.IO.Compression.CompressionLevel]::Optimal)
        $a = $e.Open(); $b = $x.Open()
        try { $a.CopyTo($b) } finally { $b.Dispose(); $a.Dispose() }
        $anzahl++
      }
    } finally { $zip.Dispose() }
  }
} finally { foreach ($g in $gruppen.Keys) { $neu[$g].Dispose() } }
Write-Host ""
Write-Host "Fertig, $anzahl Dateien kopiert. Bitte karten-1.zip, karten-2.zip und karten-3.zip im Chat hochladen."
if (-not $env:KARTEN_TEST) { Start-Process explorer.exe $out }
