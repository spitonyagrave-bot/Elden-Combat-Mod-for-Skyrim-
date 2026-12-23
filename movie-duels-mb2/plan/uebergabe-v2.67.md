# Übergabe v2.67 „Klinge und Erbe“
Stand 23.12.2026. Branch claude/project-thread-r61alk, enthält v2.66b. Neue Arbeit davon abzweigen.
Paket: pakete/OpenWorld-v2.67-Klinge-und-Erbe.zip. Daten: spieldateien/zzz_OpenWorld-v2.67.pk3. Plan: whiteboard/Plan-v2.67-Klinge-und-Erbe.md.

## Was neu ist
- g_openworld_werkbank.inc + openworld/werkbank.txt: Fenster mit drei Seiten (Schwert, Blaster, Charakter), Teile, Boni, Baupläne, Echo der Klinge. Dialog: `werkbank auf|fund ART|gib ART KEY|bauplan KEY|zufall|nimm|lass`, Konsole ow_werkbank. Werte im Spielstand: wb_*.
- g_openworld_uebung.inc + openworld/uebung.txt: Übungsduelle (owe_duell_art 18, 19), Orte, Verstecke (eins je Karte, ue_v_*), Meditation, Schlummernde Gabe (gabe 0 bis 5). Konsole ow_uebung.
- g_openworld_triumph.inc (OWTR_Gross, höchstens 5 s), g_openworld_musik.inc (Duell, Vader, Triumph aus vorhandenen Stücken).
- Neun Szenen s1 s2 s4 s5 j1 bis j5: ensembles_welt.txt, szenen.txt (sz_), dialoge_dienste.txt (ws_). Folgen über `ws folge KEY N` und `wenn KEY N`. j4 und j5 gehen in den unteren Ebenen von Coruscant weiter.
- Teile, Kleidung und Baupläne bei Händlern (dienst_waffen, dienst_schwarzmarkt, la_daten, la_gemischt) und in den fünf Gräbern (grab_*_holo).
- Eigene Kleinmodelle: wip/v267/tools/dinge.py (Meditationsstein, Holocron, Bündel).

## Alter Fehler, gemessen und behoben
Weltszenen seit v2.58: `kamera w1..w4` prüfte mit OWL_Lebt, das nur Missionsfiguren kennt. Jede Einstellung fiel auf den Spieler zurück (szenen_protokoll.txt: „Figur fehlt“). Jetzt eigene Prüfung in OWZ_Ent.

## Prüfen
- wip/v267/tools/check67.py DIALOGE QUESTS (im Ordner openworld). Die 10 Meldungen zu x_tanz, x_band, z_bith, z_band sind keine Fehler: Sie stehen im Zivilisten-Paket, der Repo-Stand davon ist älter.
- wip/v267/tools/packen.py ALT NEU, wip/v264/tools/check_shader.py.
- Testspiel: wip/v267/testspiel (testspiel.patch auf den Mod-Code). Eine lose Textdatei verliert gegen dieselbe Datei in einer pk3: nach jeder Datenänderung pk.sh laufen lassen. dialoge.txt muss lose in MD/openworld liegen. Kein `give` benutzen (bricht den Lauf ab).

## Annahmen (von Joel nicht einzeln beantwortet)
4 Slots je Fenster, kein Helm-Slot. Vader kniet nicht, er senkt die Klinge. Ein Versteck je Karte. Schwerter bekannter Figuren nur einmal, Legenden nur über Baupläne. Versteck enthält in 1 von 4 Fällen einen Bauplan.

## Lore Ossus (nachgeschlagen, starwars.archivum.wiki)
Ood Bnar (Neti) versteckte vor der Supernova alte Lichtschwerter unter dem Fliesenboden einer Nische der Archive, kämpfte kurz gegen Exar Kun und dessen Massassi und wurde zum Baum, der sie bewacht. Kun ging ohne die Schwerter. Bnar schlief bis 10 NSY. In unseren Ären lebt der Baum also und schläft; er darf nicht erwachen. Die Ysanna leben dort und verehren den Baum.

## Offen
Level „Die Kammer unter Ossus“ als eigene löschbare Datei (v2.67b).

## Falle beim Bau der DLL
Ein Patch-Stueck, das die letzte Zeile einer Datei ohne Zeilenende beruehrt, passt hier, aber nicht bei GitHub (Windows, CRLF). Vor dem Push: wip/v267/tools/patchwindows.sh QUELLE mb2base PATCH muss "passt" melden.
