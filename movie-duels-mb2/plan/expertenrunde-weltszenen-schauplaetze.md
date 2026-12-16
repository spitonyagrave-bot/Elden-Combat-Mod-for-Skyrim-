# Expertenrunde: Weltszenen an festen Schauplätzen (16.12.2026, nach Joels Einwand)

Joel: "Weltszenen müssen fest auf Maps getriggert werden. Durch die Map laufen und plötzlich ist eine Szene da killt die Immersion."

## Befund
- v2.43 setzte die Leute zufällig vor den Spieler (um die Ecke). Das wirkt wie "für mich gespawnt".
- Der Plan aus der ersten Expertenrunde hatte schon feste Szenenpunkte pro Karte vorgesehen. Das hatte ich nicht umgesetzt (mein Fehler).

## Stimmen
- **Level Designer:** Szenen gehören an Orte mit Geschichte: Kneipe, Zollschranke am Raumhafen, Gasse am Dock. Der Ort erzählt mit.
  Der Spieler kommt um die Ecke und die Welt war schon da.
- **Cinematic Designer:** Der Auslöser ist der Raum und nicht die Uhr. Wer den Platz betritt und ihn sieht, bekommt die Szene.
  Wer vorbeigeht, sieht nur Leben im Hintergrund.
- **Systems Designer:** Nicht alle Plätze jedes Mal: pro Kartenbesuch nur 1 bis 3 "scharf". Ein gespielter Platz ruht 2 Reisen.
  So bleibt die Karte überraschend, ohne zu wiederholen.
- **Techniker:** Die Leute werden gesetzt, solange der Spieler 900 bis 2600 Einheiten entfernt ist und den Platz nicht sieht.
  Kein Pop-in. Geht er weg (über 3400 und außer Sicht), verschwinden sie still, und der Platz bleibt scharf.
  Kein Wiederholungs-Loop: Passt kein Platz, ist er für diesen Besuch aus.
- **Lore:** Wer festnimmt, hängt von Ära und Karte ab: Klone, Imperiale, Droiden oder Hutten-Schläger. Nar Shaddaa gehört immer den Hutten.
- **Joels Hand:** Mit `ow_schauplatz fest|raub|ruhig` stellt er neue Plätze dort hin, wo er steht (Datei schauplaetze_eigene.txt).

## Umgesetzt (v2.43c)
- `openworld/schauplaetze.txt`: 20 Plätze auf 7 Karten, alle an gemessenen Orten (Kneipen, Plätze, Docks).
- Festnahme: startet beim Betreten (Radius) mit Sicht oder nach 1,5 s Hinsehen. Raub: der Dieb lehnt an seiner Ecke und kommt erst, wenn du vorbeigehst.
  Ruhiger Moment: Gespräch, sobald du nah bist.
- Keine Zufallsorte mehr. Nach einer gespielten Szene sind 2 Minuten Ruhe.

## Offen / nächster Baustein
- Feste Kamera pro Platz (Kamera-Punkt in der Datei), Requisiten (Kisten, Gepäck).
- Mehr Plätze auf CoruscantStreets und den Raven-Missionskarten (braucht Messung oder Joels `ow_schauplatz`).
- Stimmen für die Weltszenen (Tageslimit des Stimmen-Dienstes).
