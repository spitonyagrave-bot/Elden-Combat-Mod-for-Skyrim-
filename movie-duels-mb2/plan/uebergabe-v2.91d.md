# Uebergabe v2.91d "Planetenkante, Sternkarte, Ton" (31.12.2026)
Branch cursor/fix-sternkarte-planeten-4333, aufgebaut auf v2.91c (cursor/fix-avatar-check-stutter-a316).

## Was es ist
- Selbstflug: eine nahe Welt verdeckt die Welt dahinter bis an den Rand. Ursache war die alte Schale: jede Welt wurde einzeln nach hinten geschoben, der Rand der nahen Welt lag dann hinter der fernen.
- Sternkarte (M): Kartenbilder und die Liste der installierten Karten werden schon beim Spielen geladen, nicht erst beim ersten Tastendruck. Die Laenge einer Stimme wird gemerkt, die Datei nicht bei jedem Oeffnen neu geoeffnet.
- Ton: die Pruefung, ob eine Zivilisten-Figur ihre Dateien hat, oeffnete bei jedem Spawn dieselben Skin-Dateien. In dieser Engine haelt das den Ton an. Das Ergebnis wird jetzt je Karte gemerkt. Ob genau das den Aussetzer auf Ebene 1313 macht, ist im Spiel nicht gehoert.

## Datei im Spielordner
- MovieDuels-gamex86_64.dll nach GameData\MD, sobald der Windows-Bau fertig ist.
- Das Zusatzpaket zzz_OpenWorld_Schau.pk3 bleibt, wie es ist. Die Planetenkante sitzt im Grundcode, nicht im Zusatzpaket.

## Geprueft / nicht geprueft
- Patch neu geschrieben, wendet sich an, auch mit Windows-Zeilenenden.
- Nicht im echten Spiel gesehen. Kein Ton hier gehoert.

## 10/10
- Gut: Ursache der Kante ist im Code belegt, Sternkarte laedt nicht mehr beim Tastendruck.
- Schwach: DLL kommt erst aus dem Windows-Bau. Ton auf 1313 nur eingegrenzt, nicht gehoert.
- Als Naechstes: Joel fliegt an Nur vorbei, oeffnet M mehrmals, und hoert auf 1313 eine Minute zu.
