# Übergabe v2.69b "Kostüm und Plätze" (24.12.2026)

Branch `claude/project-thread-j6ogsc` (v2.69 + dies + Gesichter der Macht Teil 2). Paket `pakete/OpenWorld-v2.69b-Kostuem-und-Plaetze.zip` (nur DLL, zzz_OpenWorld.pk3, zwei .bat, LIESMICH; setzt v2.69 voraus). Daten `spieldateien/zzz_OpenWorld-v2.69b.pk3`. `OpenWorld-v2.69-Dienst.zip` ist unverändert.
Bauen: `wip/v269b/tools/mach.sh` (setzt auf zzz_OpenWorld-v2.69.pk3 auf, "GESAMT 10" = bekannte alte Meldungen), dann `tools/paket.sh DLL`. Ab jetzt gilt `spieldateien/zzz_OpenWorld_Gesichter.pk3` mit 77 MB. Karten: `spieldateien/karten/`, Messwerkzeuge: `wip/v269b/werkzeug-karten/`.

## Kostüm (g_openworld_kostuem.inc, g_openworld_werkbank.inc)
- Fünfter Platz auf Seite Charakter, Art `WB_KOSTUEM`. Ohne eigenen Zustand: Besitz `wb_o_KEY` (1 hat er, 2 trägt er), alle 700 ms neu angelegt, je Figur gemerkt.
- werkbank.txt: `teil kostuem KEY | Name |  | Satz` und `figur KEY NPC|NPC SEITE AEREN [uN]`. `uN` = Uniform aus Gesichter der Macht, gilt für jeden Baukasten-Körper mit torso_uN/lower_uN (OWWB_UniformDa), sonst das ganze NPC-Modell.
- Geben: Dialog `werkbank gib kostuem KEY`, `werkbank fund kostuem`. Im Code OWWB_KostuemGeben, OWWB_KostuemFuer(Seite). Tarnung fragt man mit OWWB_Getarnt(Seite) ab.
- Woher: Beute (Träger der Uniform, 8 % und mehr), Fund, Händler, Rang, Dienstkleidung des Imperiums.

## Senat (senat.txt)
`lift NAME` (Mover), `buehne X Y Z YAW` (erste Zeile Redner, zweite Zuhörer), `loge X Y Z`, `unten X Y Z YAW`. Hinauf: Tore des Saals auf, Bühne fährt, Rede. Hinunter: erst Bühne, dann Tore zu. Prüfen: `ow_senat`.

## Razzia (razzia_orte.txt)
`start X Y Z YAW`, `tuer X Y Z YAW` (ab 5 Zeilen gilt nur die Datei), `raus X Y Z` (3), `weg X Y Z VOR` (Baum, VOR = Zeile, an der der Punkt hängt; zwischen verbundenen Punkten muss die Linie frei sein). Türen nahe den Plätzen stehen während der Razzia offen, Passanten in einem Türrahmen treten zur Seite (OWRZ_PlatzMachen), der Gesuchte läuft geführt mit OWRZ_TEMPO und durch Leute hindurch. Prüfen: `ow_imperium`.

## Hauptquartier und Missionen
Plätze in quests_dienst.txt, dienst.txt, JKG_ImperialBase.txt, gesetzt von `wip/v269b/tools/daten.py`.

## Im Testspiel auf den echten Karten gesehen
Kostüm an, aus, Speichern, Kartenwechsel, Tarnung und Verrat, Twi'lek mit eigenem Kopf. Senat hinauf, Rede, Fahrt hinunter. Hauptquartier mit Figuren am Platz. Razzia auf 2010_16 und 2010_16a: fünf Türen, Flucht vom fernsten Zimmer durch den Gang, Ankunft und Bericht. Figurenmodelle waren teilweise Ersatz.

## Fallen
- NPCs ohne Wegenetz: Steuerung bremst vor jedem Ziel und gibt über 400 Einheiten auf. Ein Feind im Kopf der Figur löscht das Ziel. Darum die geführte Flucht.
- bridgestreet_tcl steht weiter auf Automatik.
- Nächstes Paket v2.70 "Akte Nachbar" erst nach Joels Rückmeldung. Joels Testnotizen zu v2.69 baut ein eigener Thread auf diesem Branch auf.
