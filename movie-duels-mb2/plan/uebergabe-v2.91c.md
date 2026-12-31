# Uebergabe v2.91c "Avatar und Ruckler" (31.12.2026)
Branch cursor/fix-avatar-check-stutter-a316, aufgebaut auf v2.91b (claude/project-thread-foly6j).

## Was es ist
- Die Figur wird nicht mehr alle 0,7 Sekunden geprueft. Die Pruefung hat bei jedem Lauf drei Skin-Dateien geoeffnet. In dieser Engine haelt das den Ton an und ruckelt.
- Sternkarte (M), Optionen, unter ICH: "Avatar wiederherstellen". Setzt Figur, Haut, Kleidung, Ruestung und Ausruestung neu.
- Das zweite Lichtschwert bleibt unter Optionen, mit Merken, Wechseln und Ablegen.
- Gespraeche: die Dialogdateien und die Stimmenliste werden kurz nach dem Kartenstart gelesen, nicht erst beim ersten Ansprechen. Die Zusatzdateien bleiben im Speicher.

## Datei im Spielordner
- MovieDuels-gamex86_64.dll nach GameData\MD. Die anderen Pakete bleiben.

## Geprueft / nicht geprueft
- Patch neu geschrieben, Windows-Probe "passt".
- Linux-Spielbibliothek hier gebaut, soweit der Bau durchlaeuft.
- Nicht im echten Spiel von Joel gesehen.

## 10/10
- Gut: kein Dauerlauf mehr, Knopf auf Deutsch, zweites Schwert unveraendert.
- Schwach: der Knopf ist erst im echten Spiel zu sehen.
- Als Naechstes: Joel spielt Optionen, ein Gespraech und das zweite Schwert.
