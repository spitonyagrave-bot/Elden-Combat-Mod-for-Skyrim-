# Übergabe v2.68b "Neue Sternkarte" (24.12.2026)

Branch `claude/project-thread-ffrgr6`, enthält v2.68 und "Gesichter der Macht" Teil 1 (fyd9lm). Paket `pakete/OpenWorld-v2.68b-Neue-Sternkarte.zip`, Daten `spieldateien/zzz_OpenWorld-v2.68b.pk3`.
Bauen: `wip/sternkarte-neu/mach.py CODE_GAME_ORDNER sternkarte.menu` (Tabellen im Code und das Menü), `tools/bilder.py`, `tools/schrift.py`, dann `paket.sh DLL`.

## Code (code/game)
- `g_openworld_galaxis.inc` (Karte, Eingabe, Knöpfe), `_galaxis_daten.inc` (erzeugt: Planeten, 102 Orte, Missionen), `_galaxis_welt.inc`, `_quest_karte.inc` (Ziele), `_galaxis.h`.
- `g_openworld_schrift.inc`: eigene Schrift `OWT_*`. Ein #define ersetzt in g_openworld_dialog.cpp alle Aufrufe von `cgi_R_Font_DrawString`. Neue Fenster dort bekommen sie also von selbst. ae/oe/ue/ss werden beim Zeichnen zu Umlauten, Ausnahmen stehen in einer Liste. cvar `ow_schrift 0` = alte Schrift.
- Masse: eigene Einheiten, Höhe 720, Breite mindestens 1480 (unter 1.55 Seitenverhältnis 1240 und Kästen unter der Karte). Nie wieder 640x480 benutzen, sonst wird gestreckt.
- Zeit steht über timescale 0.0123 und `OWNK_Halt()` in G_RunFrame. Ist die Karte zu und der Wert steht noch, setzt OWNK_Zeichnen ihn zurück.
- Taste M bleibt `uimenu sternkarte`: das Menü ist nur noch ein Türöffner für `ow_sternkarte`. Alte Galaxie heisst `sternkarte0`. Darum MUSS der Installer im Ordner Sternkarte-neu einmal laufen.
- Von aussen öffnen: `ow_sternkarte`, mit Ziel: `ow_sternkarte leben|m_funk|crewspur|werkbank|KNOTEN`.

## Für v2.69
- "Mein Sitz", "Front" und "Rede im Senat" sind vorbereitet und unsichtbar, bis cvar `ow_sk_front` 1 ist. Keine toten Knöpfe zeigen.
- Neue Karte: in `daten.py` beim Planeten eintragen, in `orte.py` Viertel, Zeichen (L Laden, G Gefahr) und einen Satz, dann mach.py. Orte, deren bsp fehlt, blendet das Spiel aus.

## Im Testspiel geprüft
3440x1440, 1720x720, 1280x720, 1024x768. Öffnen über das Menü, Schliessen, Neu landen per Klick, zweistellige Nummern, Ziel mit Fahne und Linie, Laden bei offener Karte, Spielmenü bei offener Karte, Mein Leben, Crew, Ausrüstung, Dialogbox mit neuer Schrift.
Falle beim Testen: `exec` aus einem Menü hängt den Befehl hinten an. In einer cfg läuft er erst nach der letzten Zeile.
Nicht zu sehen im Testspiel: Joels echtes Spielmenü (nur ein Ersatz) und die Originaltexturen.
