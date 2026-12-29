# Übergabe v2.77 "Auftragsbuch, spürbare Belohnungen, sortiertes Holonetz" (29.12.2026)
Branch claude/project-thread-bd8kud, enthält v2.76 (Türen), v2.75, v2.74b. Paket: pakete/OpenWorld-v2.77-Auftragsbuch.zip. Daten: spieldateien/zzz_OpenWorld-v2.77.pk3 (Basis v2.76 + wip/v279, bauen und prüfen mit wip/v279/tools/mach.sh). Stimmen- und Menü-pk3 unverändert.

## Code
- g_openworld_auftrag.h/.inc: Seite Auftragsbuch und Optionen auf der Sternkarte. Konsole `ow_buch [WORT]`, Taste J (nur wenn frei). ACHTUNG: `ow_auftrag` gab es schon (freier Auftrag), nicht verwechseln. Daten: OWA_* am Ende von g_openworld_wege.inc und OWA_QuestTeil in g_openworld_quest.cpp.
- g_openworld_lohn.inc + openworld/lohn.txt: 15 Wirkungen, `stueck ART KEY WIRKUNG WERT`, `lohn rm_X ART KEY`, `topf`. Neue Kampagnen-Mission: eine Zeile `lohn` dazu, daten.py meldet, wenn sie fehlt. Gespeichert als wert lohn_QUEST.
- g_openworld_heimweg.inc: Marker zum Schiff, Rampe (Holonetz-Seite m_raus), cvar ow_zuletzt.
- Alte Texte "(Sternkarte, Seite 12)" macht der Lader der Quests zu "(Auftragsbuch)", auch in Joels eigener quests.txt.

## Geprüft (Testspiel mit Ersatzfiguren und Ersatztexturen, NICHT Joels Spiel)
Buch in 16:9, 21:9 und 4:3, alle Reiter als Klon, Sith, Inquisitor und ohne Fraktion; Optionen; Holonetz Start, Reisen, Funk, Rampe; Teil übergeben und eingesetzt; alle 15 Wirkungen einmal ausgelöst (ow_tlohn), ausser Magazin (Ersatzwaffen ohne Munition); Mission fertig, Marker, an Bord, Rampe; Tempeltür hin.
Nur gebaut: Klick mit der echten Maus (im Test direkt ausgelöst), Magazin, Shuttle der Inquisitoren.

## Fallen
- Befehle, die das Spiel selbst schickt, laufen im Testspiel erst nach dem Ende der cfg: ttN.cfg mit `tt_an 1` benutzen (wip/v279/testspiel/extra.py).
- Platzhalter in Dialogen vergleichen nur den Anfang: `$weg_z` schluckte `$weg_zuletzt`.
- `extern` innerhalb eines namenlosen namespace baut, aber bindet nicht. Nach jedem Bau: nm -uC auf "anonymous".
- Missionen ohne installierte Karte stehen nicht im Buch.

## Offen
- Neue Sätze für den Droiden (M72): die neuen Seiten benutzen vorhandene Aufnahmen.
- Danach: Paket 3 Kampfgefühl, dann Paket 5 schwache Missionen.
