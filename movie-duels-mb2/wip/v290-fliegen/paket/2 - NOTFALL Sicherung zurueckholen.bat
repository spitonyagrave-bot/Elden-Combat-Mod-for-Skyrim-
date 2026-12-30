@echo off
setlocal
title Movie Duels - Sicherung zurueckholen
for /f "usebackq delims=" %%D in (`powershell -NoProfile -Command "[Environment]::GetFolderPath('MyDocuments')"`) do set "DOCS=%%D"
set "BASE=%DOCS%\MovieDuels-Sicherungen"
set "LAST="
for /f "delims=" %%F in ('dir /b /ad /o-n "%BASE%" 2^>nul ^| findstr /v /b "_"') do if not defined LAST set "LAST=%%F"
if not defined LAST (
  echo  Keine Sicherung gefunden in %BASE%. Es wurde NICHTS veraendert.
  pause
  exit /b 1
)
set "B=%BASE%\%LAST%"
set "DST="
set "GAME="
for /f "usebackq delims=" %%L in ("%B%\Herkunft.txt") do (
  if not defined DST (set "DST=%%L") else if not defined GAME set "GAME=%%L"
)
echo.
echo  Neueste Sicherung: %LAST%
echo  Holt zurueck: Einstellungen, Tasten, Spielstand und (falls gesichert) die alte DLL und Dialoge.
echo  Das Spiel muss GESCHLOSSEN sein.
echo.
choice /c JN /m "Jetzt zurueckholen"
if errorlevel 2 exit /b 0
for /f "usebackq delims=" %%T in (`powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd_HH-mm-ss"`) do set "STAMP=%%T"
set "VOR=%BASE%\_vor-Zurueckholen\%STAMP%"
mkdir "%VOR%\MD" >nul 2>&1
robocopy "%DST%" "%VOR%\MD" *.cfg /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
if exist "%DST%\openworld\" robocopy "%DST%\openworld" "%VOR%\MD\openworld" /E /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
if exist "%GAME%\MovieDuels-gamex86_64.dll" (
  mkdir "%VOR%\Spielordner" >nul 2>&1
  copy /y "%GAME%\MovieDuels-gamex86_64.dll" "%VOR%\Spielordner\" >nul
  if exist "%GAME%\zzz_OpenWorld.pk3" copy /y "%GAME%\zzz_OpenWorld.pk3" "%VOR%\Spielordner\" >nul
  if exist "%GAME%\zzz_MB2_Menue.pk3" copy /y "%GAME%\zzz_MB2_Menue.pk3" "%VOR%\Spielordner\" >nul
  if exist "%GAME%\zzz_OpenWorld_Coruscant.pk3" copy /y "%GAME%\zzz_OpenWorld_Coruscant.pk3" "%VOR%\Spielordner\" >nul
  if exist "%GAME%\autoexec_sp.cfg" copy /y "%GAME%\autoexec_sp.cfg" "%VOR%\Spielordner\" >nul
  if exist "%GAME%\openworld\" robocopy "%GAME%\openworld" "%VOR%\Spielordner\openworld" /E /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
)
robocopy "%B%\MD" "%DST%" *.cfg /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
if exist "%B%\MD\openworld\" robocopy "%B%\MD\openworld" "%DST%\openworld" /MIR /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
if exist "%B%\Spielordner\MovieDuels-gamex86_64.dll" (
  copy /y "%B%\Spielordner\MovieDuels-gamex86_64.dll" "%GAME%\" >nul
  if exist "%B%\Spielordner\zzz_OpenWorld.pk3" copy /y "%B%\Spielordner\zzz_OpenWorld.pk3" "%GAME%\" >nul
  if exist "%B%\Spielordner\zzz_MB2_Menue.pk3" copy /y "%B%\Spielordner\zzz_MB2_Menue.pk3" "%GAME%\" >nul
  if exist "%B%\Spielordner\zzz_OpenWorld_Coruscant.pk3" copy /y "%B%\Spielordner\zzz_OpenWorld_Coruscant.pk3" "%GAME%\" >nul
  if exist "%B%\Spielordner\autoexec_sp.cfg" copy /y "%B%\Spielordner\autoexec_sp.cfg" "%GAME%\" >nul
  if exist "%B%\Spielordner\openworld\" robocopy "%B%\Spielordner\openworld" "%GAME%\openworld" /E /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
)
echo.
echo  FERTIG. Alles ist wieder wie am %LAST%.
echo  (Der Stand von eben liegt zur Sicherheit in %VOR%)
pause
