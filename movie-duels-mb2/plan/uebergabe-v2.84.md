# Übergabe v2.84 "Parade wie in Movie Battles" (30.12.2026)
Branch `claude/project-thread-amnbgs`, enthält v2.83 (Crew, 3y7cz5) und v2.82. Arbeitsordner `wip/v284-parade`.
**Geliefert in v2.86** (fkhmve, `pakete/OpenWorld-v2.86-Reisen-und-Testfehler.zip`). Kein eigenes v2.84-Paket, es würde die neuere DLL überschreiben. Der zusammengeführte Stand lief nochmals im Testspiel: Parade, Rückprall und Umstellung der alten Werte in Ordnung.
Joel: der Verteidiger zuckt nicht, pariert sauber, die Klinge des Gegners geht schön zurück, "nicht so ein Gehacke". Seine zwei Videos vom 30.12. sind die Vorlage.

## Gemessen im Video (60 Bilder je Sekunde, 7 Kontakte MB2, 4 Movie Duels)
- MB2 Verteidiger: Klinge nach 50 bis 83 ms in der Parade, steht bis 170 bis 215 ms, in 60 bis 100 ms zurück. Rumpf und Füsse bewegen sich nicht.
- MB2 Angreifer: Klinge schwingt in 80 bis 150 ms in einem Bogen zurück, ruht 80 bis 120 ms, nächster Zug ab 240 bis 265 ms.
- Movie Duels (Aufnahme vom 1.12., vor v2.78): Klinge springt in EINEM Bild, danach lange eingefrorene Posen.

## Code
- `mb2_werte.h`, `wp_saber_mb2.cpp`: neue Standards (Ausschlag 0, Hin 50, Halten 180, Heim 100, Offen 0, Dämpfung 85), neuer Regler MW_RUECKWEG (120 ms) am ENDE der Liste, weil die Speicherplätze nach Reihenfolge gelesen werden. Spalte `v280` = Standard von v2.80b bis v2.82.
- `MB2_WerteUmstellen`: einmalig (cvar g_MB2W_Stand 283). Joels alte Werte liegen in ow_werkstatt_platz3, Knopf "Meine davor".
- `MB2_ParryMove`: Treffer im eigenen Hieb = beide prallen ab (BLOCKED_ATK_BOUNCE), beim Ausholen normale Parade. Vorher liefen dort die Posen von Movie Duels (300 bis 900 ms Sperre). Zweiter Kontakt innert 120 ms startet die Parade nicht neu.
- `mb2_fest_ms`: diese Blende gilt genau so, auch bei rückwärts laufenden Animationen.
- Rückprall des blauen Stils: 240 statt 167 ms, damit die Klinge ruht wie im Video. Macht Blau nach einem Block minimal träger.
- `bg_panimate.cpp`, mb2_letzter_blend: Ghoul2 wirft eine laufende Blende weg, wenn eine neue beginnt. War sie unter halb fertig, startet die neue jetzt vom alten Bild. Gemessen: Sprung von rund 65 auf 10 Grad im ersten Bild. Schalter g_MB2Blendsprung 0.
- Unverändert: Zeitlupen-Parade, Entwaffnen, Klänge, Kamerawackeln.

## Holonetz
Die Zeile "[Neu in dieser Version]" lag seit v2.81 im Knoten m_zweit (einfuegen-Zeilen ohne eigenen Knoten gehen in den zuletzt genannten). `tools/daten.py` setzt sie jetzt hinter "[Optionen]" auf die erste Seite. Nächste Lieferung: dort ersetzen, nicht neu anhängen.

## Testspiel mit ECHTEN Bewegungen
- `/mnt/project-files/spieldateien/figuren/chagrians.pk3` enthält das echte Skelett `_humanoid.gla` (21376 Bilder, 53 Knochen). Die zugehörige animation.cfg fehlt überall. `messung/pose2.py` sucht zu jeder Schwert-Animation passende echte Bilder nach Klingenrichtung und schreibt eine Ersatz-animation.cfg. Die Bildfolgen sind also nachgestellt, die Übergänge und Zeiten echt.
- `testspiel/extra.py`: `ow_tkl 1` schreibt je Bild die Klinge, `messung/kurve2.py LOG` zeichnet sie. Läufe mit `+set fixedtime 10`.
- Beide pk3 v2.83 und v2.84 haben dieselbe Dateiliste, nur dialoge_dienste.txt und netz.txt sind anders.

## Nicht gesehen
Joels echte Figuren und die echten Bildfolgen. Rückweg und Ruhe sind über Zeiten belegt, nicht mit dem Auge in Joels Spiel.
