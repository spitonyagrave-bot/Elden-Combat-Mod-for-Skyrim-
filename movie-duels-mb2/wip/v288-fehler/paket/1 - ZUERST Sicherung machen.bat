@echo off
setlocal
title Movie Duels - Sicherung
echo.
echo  SICHERUNG: Einstellungen, Tasten, Spielstand und Open-World-Dateien
echo  Bitte das Spiel vorher SCHLIESSEN.
echo.
pause
for /f "usebackq delims=" %%D in (`powershell -NoProfile -Command "[Environment]::GetFolderPath('MyDocuments')"`) do set "DOCS=%%D"
set "SRC=%DOCS%\My Games\MovieDuels\MD"
if not exist "%SRC%\" set "SRC=%USERPROFILE%\Documents\My Games\MovieDuels\MD"
if not exist "%SRC%\" (
  echo.
  echo  FEHLER: Ordner "My Games\MovieDuels\MD" nicht gefunden. Es wurde NICHTS veraendert.
  echo  Bitte ein Foto von diesem Fenster an Claude schicken.
  pause
  exit /b 1
)
for /f "usebackq delims=" %%T in (`powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd_HH-mm-ss"`) do set "STAMP=%%T"
set "DEST=%DOCS%\MovieDuels-Sicherungen\%STAMP%"
mkdir "%DEST%\MD" >nul 2>&1
robocopy "%SRC%" "%DEST%\MD" *.cfg /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
if exist "%SRC%\openworld\" robocopy "%SRC%\openworld" "%DEST%\MD\openworld" /E /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
set "GAME=C:\Games\Star Wars Jedi Knight - Jedi Academy Single Player\GameData\MD"
if exist "C:\Games\SW GAME\Star Wars Jedi Knight - Jedi Academy Single Player\GameData\MD\MovieDuels-gamex86_64.dll" set "GAME=C:\Games\SW GAME\Star Wars Jedi Knight - Jedi Academy Single Player\GameData\MD"
if exist "%GAME%\MovieDuels-gamex86_64.dll" (
  mkdir "%DEST%\Spielordner" >nul 2>&1
  copy /y "%GAME%\MovieDuels-gamex86_64.dll" "%DEST%\Spielordner\" >nul
  if exist "%GAME%\zzz_OpenWorld.pk3" copy /y "%GAME%\zzz_OpenWorld.pk3" "%DEST%\Spielordner\" >nul
  if exist "%GAME%\zzz_MB2_Menue.pk3" copy /y "%GAME%\zzz_MB2_Menue.pk3" "%DEST%\Spielordner\" >nul
  if exist "%GAME%\zzz_OpenWorld_Coruscant.pk3" copy /y "%GAME%\zzz_OpenWorld_Coruscant.pk3" "%DEST%\Spielordner\" >nul
  if exist "%GAME%\autoexec_sp.cfg" copy /y "%GAME%\autoexec_sp.cfg" "%DEST%\Spielordner\" >nul
  if exist "%GAME%\openworld\" robocopy "%GAME%\openworld" "%DEST%\Spielordner\openworld" /E /R:1 /W:1 /NFL /NDL /NJH /NJS >nul
)
echo %SRC%> "%DEST%\Herkunft.txt"
echo %GAME%>> "%DEST%\Herkunft.txt"
if not exist "%DEST%\MD\MovieDuels-SP.cfg" (
  echo.
  echo  FEHLER: MovieDuels-SP.cfg wurde nicht gesichert. Bitte NICHT installieren.
  echo  Bitte ein Foto von diesem Fenster an Claude schicken.
  pause
  exit /b 1
)
echo.
echo  FERTIG. Sicherung liegt hier:
echo  %DEST%
if exist "%DEST%\MD\openworld\" (echo  - Spielstand openworld: gesichert) else (echo  - Spielstand openworld: kein Ordner gefunden)
if exist "%DEST%\Spielordner\MovieDuels-gamex86_64.dll" (echo  - Alte DLL und Dialoge: gesichert) else (echo  - Spielordner nicht gefunden, alte DLL NICHT gesichert)
echo.
rem v2.41b: Taste H = Holonetz (nur wenn noch nicht da, nur eine Zeile dazu, nichts wird ueberschrieben)
if exist "%GAME%\autoexec_sp.cfg" (
  findstr /i /c:"ow_holo" "%GAME%\autoexec_sp.cfg" >nul
  if errorlevel 1 (
    (echo.& echo bind h "ow_holo")>> "%GAME%\autoexec_sp.cfg"
    echo  - Taste H = Holonetz: eingerichtet
  ) else (
    echo  - Taste H = Holonetz: war schon eingerichtet
  )
) else (
  echo  - autoexec_sp.cfg nicht gefunden: Taste H bitte im Spiel per Konsole setzen lassen
)
echo.
echo  Jetzt darfst du installieren (siehe LIESMICH.txt).
pause
