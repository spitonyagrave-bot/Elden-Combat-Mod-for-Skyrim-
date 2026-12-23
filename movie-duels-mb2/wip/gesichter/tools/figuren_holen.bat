@echo off
title Figuren fuer Claude holen (liest nur, aendert keine Spieldatei)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t = Get-Content -LiteralPath '%~f0' -Raw; $i = $t.IndexOf('#PS'+'START'); Invoke-Expression $t.Substring($i)"
pause
exit /b
#PSSTART
# Liest nur die pk3-Dateien des Spiels und legt Kopien der Baukasten-Figuren
# in den neuen Ordner MD\_Figuren_Auszug. Es wird keine Spieldatei geaendert.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$gd = $env:FIGUREN_TEST
if (-not $gd) { $gd = 'C:\Games\SW GAME\Star Wars Jedi Knight - Jedi Academy Single Player\GameData' }
if (-not (Test-Path -LiteralPath $gd)) { Write-Host "Spielordner nicht gefunden: $gd"; return }
$out = Join-Path $gd 'MD\_Figuren_Auszug'
New-Item -ItemType Directory -Force -Path $out | Out-Null
$ziel = Join-Path $out 'figuren.zip'
if (Test-Path -LiteralPath $ziel) { Remove-Item -LiteralPath $ziel }
$liste = New-Object System.Collections.Generic.List[string]
$neu = [System.IO.Compression.ZipFile]::Open($ziel, [System.IO.Compression.ZipArchiveMode]::Create)
$anzahl = 0
$muster = '^(models/players/(jedi_[^/]*|_humanoid|imperial|imperial_worker|rebel|stormpilot|stcommander)/|shaders/.*\.shader$|ext_data/sabers/|ui/[^/]*\.(menu|txt)$)'
try {
  foreach ($d in 'base','MD') {
    foreach ($p in (Get-ChildItem -LiteralPath (Join-Path $gd $d) | Where-Object { $_.Extension -eq '.pk3' } | Sort-Object Name)) {
      Write-Host "Durchsuche $d\$($p.Name) ..."
      try { $zip = [System.IO.Compression.ZipFile]::OpenRead($p.FullName) }
      catch { $liste.Add("FEHLER $d/$($p.Name)"); continue }
      try {
        foreach ($e in $zip.Entries) {
          $n = $e.FullName.Replace('\','/')
          if ($n.EndsWith('/')) { continue }
          $liste.Add("$d/$($p.Name)`t$($e.Length)`t$n")
          if ($n.ToLower() -match $muster -and $e.Length -lt 150MB) {
            try {
              $x = $neu.CreateEntry("$d/$($p.BaseName)/$n", [System.IO.Compression.CompressionLevel]::Fastest)
              $a = $e.Open(); $b = $x.Open()
              try { $a.CopyTo($b) } finally { $b.Dispose(); $a.Dispose() }
              $anzahl++
            } catch { $liste.Add("FEHLER $n") }
          }
        }
      } finally { $zip.Dispose() }
    }
  }
} finally { $neu.Dispose() }
[System.IO.File]::WriteAllLines((Join-Path $out 'inhalt.txt'), $liste)
Write-Host ""
Write-Host "Fertig, $anzahl Dateien kopiert. Du kannst das Fenster schliessen und Claude Bescheid sagen."
