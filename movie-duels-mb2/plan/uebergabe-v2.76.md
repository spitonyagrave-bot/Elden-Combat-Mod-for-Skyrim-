# Übergabe v2.76 "Verbundene Orte: Jedi-Tempel" (29.12.2026)
Branch claude/project-thread-mgmvic, enthält v2.75 und v2.74b. Paket: pakete/OpenWorld-v2.76-Jedi-Tempel.zip. Daten: spieldateien/zzz_OpenWorld-v2.76.pk3. Menü- und Stimmen-pk3 unverändert aus v2.75.

## So geht ein neuer verbundener Ort (ohne Code)
openworld/tueren.txt: `ort`, `karte`, `tuer`, `raum` (Aufbau steht im Kopf der Datei). `auto` statt Zahlen sucht selbst eine Tür. `aera 23` öffnet eine Tür nur in diesen Ären (1 Klonkriege, 2 Imperium, 3 nach Order 66). Plätze messen: wip/tueren/tools/plan.py (Grundriss), strahl.py (Platz vor der Wand), foto.sh (Bilder), ents.py (Türen der Karte), lauf.sh (alle Türen ablaufen, Bild je Ankunft).

## Code
g_openworld_tueren.inc (Türen, Ankunft, Weg des Auftragszeigers), g_openworld_tueren_hud.inc (Schilder, Titel, Licht). Eingehängt in g_openworld.cpp, _quest.cpp (OWTU_Weg), _dialog.cpp, _crew.inc, _schueler.inc. Aus: ow_tueren 0. Konsole: ow_tuer, ow_tuer geh ID, ow_tuer hier ID.

## Geprüft (Testspiel mit Ersatzfiguren und Ersatztexturen, NICHT Joels Spiel)
Alle fünf Orte hin und zurück, Klonkriege, Imperium, nach Order 66; Benutzen-Taste; Crew (Jarek, BX-41) nach jeder Tür da; Uhr läuft weiter; Auftrag "Die Stunde der Kleinen" startet nach der Tür im Trainingsraum, Zeiger führt zur Tür; Raumname Bibliothek.
Nur gebaut: Sperre im Kampf, Ila an der Tür, Speichern direkt nach einer Tür, Spielgefühl der Ladezeit.

## Befunde
- duel_jt_library ist die ZERSTÖRTE Bibliothek ("Library Aftermath"). Die heile steckt in duel_jeditemple.
- Offen, Paket 6: Geheimarchiv, Schrein, Geschichte, Archivkarte duel_jt_tfu anschliessen.
- Weitere Kandidaten: Theed, Mos Eisley, Todesstern, Venator, Coruscant.
