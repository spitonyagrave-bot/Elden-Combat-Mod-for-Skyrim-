# Übergabe v2.79b "Gesamtpaket" (30.12.2026)
Branch claude/project-thread-ffuhkx = v2.79 (z06g56 mit Rüstungs-Korrektur 7005608) + Stimmen 4 (1ssm5o) + dies hier. Paket pakete/OpenWorld-v2.79b-Gesamtpaket.zip (447 MB, 15 Spieldateien im Ordner "IN DEN MD-ORDNER KOPIEREN"), bauen: wip/v281/tools/mach.sh, wip/sternkarte-neu/fertig.py, wip/stimmen/tools/stimmenpk.py, wip/v281b/paket.sh.
## Sternkarte
- Nachgestellt im Testspiel: alte zzz_Sternkarte.pk3 (18.12.) + neueste DLL = alte Karte, denn Taste M rief das Menü "sternkarte", und das kommt aus dieser Datei. Seit v2.75 fehlte der Installer im Paket. Ob bei Joel genau diese alte Datei liegt, ist nicht gesehen.
- Reparatur 1: fertige zzz_Sternkarte.pk3 im Paket (fertig.py, Spielmenü aus Joels Datei). NIE wieder den Installer beilegen. Spieldatei: spieldateien/zzz_Sternkarte-neu.pk3 (die ohne "-neu" ist die alte).
- Reparatur 2: OWNK_Tasten (galaxis.inc) legt jede Taste mit "uimenu sternkarte" einmal je Spielstart auf ow_sternkarte. Raumhafen und Garderobe rufen auch direkt ow_sternkarte.
- Geprüft: alte Datei + Taste M = neue Karte, zweiter Druck schliesst; neue Datei + Menü = neue Karte. NICHT in Joels Spiel.
- Testspiel: default.cfg, ui/menus.txt, ui/ingame.txt nicht leer (loadMenu ui/ingame.menu), Taste mit xdotool, Bild mit import.
## Stimmen
- schneiden.py kann das "Oh" der Droiden nicht sicher trennen: tools/droide_schnitt.py probiert mehrere Stellen und nimmt die, die die Texterkennung am besten versteht; droide_nur.py für einzelne Sätze.
- KEY_droidef.mp3 = zweite Holonetz-Stimme, cvar ow_holo_stimme (Holonetz, Optionen, [Stimme], "kampfart holostimme 0|1"). Weltdroiden bleiben droidep.
- check76 kennt "kampfart holostimme" nicht: 65 statt 63 bekannte Meldungen.
