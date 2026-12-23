# Übergabe v2.67b: Die Kammer unter Ossus (23.12.2026)
Branch `claude/project-thread-r61alk` (enthält v2.67). Paket: `pakete/OpenWorld-v2.67b-Die-Kammer-unter-Ossus.zip`, Karte: `spieldateien/zzz_OpenWorld_Ossus.pk3` (eigene, löschbare Datei). Daten-pk3 unverändert `zzz_OpenWorld-v2.67.pk3`.

## Was es ist
Satz: "Unter der verbrannten Bibliothek der Jedi liegen die Klingen der Toten, und jemand ist vor dir da." Rund 15 Minuten. Hof, Portal, Bibliothek um ein Loch, zwei Siegel (Holocron-Frage, Lichtstrahl über Linsen), Treppe, Halle (Lichtschwerter sind das einzige Licht, löschbar), Kammer mit Ood Bnar als schlafendem Baum, Sethra Vane. Drei Enden für sie, zwei für die freie Klinge, zweiter Besuch, Gast auf anderen Karten.

## Technik
- Karte: `wip/ossus` (`bau.sh`, `karte.py`, `raeume/`). Endlicht: `FEIN=1 HELL=4.1 SAMPLE=8 VIS=" " ./bau.sh BASE -fast -samples 3 -bounce 2` (rund 10 Minuten, mit setsid starten, eine Pause des Rechners tötet den Lauf).
- Spielcode: `g_openworld_ossus.inc` (Präfix OWOS_), hängt an der Wachen-Engine der Station (`g_openworld_schwarzerstern.inc`). Die Tabellen sind dort Zeiger (`OWX_Tabellen`). Wer die Station ändert, prüft Ossus mit und umgekehrt.
- Gespräche: `daten/openworld/dialoge_ossus.txt`, prüfen mit `dialogpruefung.py`. Griff: `daten/ext_data/sabers/ow_ossus.sab` (Modell aus dem Spiel, nichts weitergegeben).
- Wegenetz: `walk.txt` misst `ow_twalk` im Testspiel, seit heute mit zwei Spalten mehr (passt die 40 breite Box der Navigation, welche Nachbarn erreicht sie). `nav.sh BASE INST` lässt das Spiel jede Verbindung prüfen (Konsole `developer 1`: "Nav connect failed") und lässt abgelehnte weg (`nav_kaputt.txt`). Das ist die richtige Methode für jede neue Karte: Eine Verbindung, die das Spiel ablehnt, heißt Gegner, die stehen bleiben. Nach jeder Änderung an Wänden oder Möbeln: walk.txt neu messen, `nav_kaputt.txt` löschen, `nav.sh`.
- `inst.sh BASE INST` legt alles ins Testspiel, `bilder.sh` macht Bilder, `paket.sh BASE DLL ZIEL` baut das Paket, `wegpruefung.py` prüft Wachen und Punkte. Testbefehle: `wip/v267/testspiel/testspiel.patch`.
- Konsole: `ow_ossus`, `ow_ossus kammer`, `ow_stern status|wachen|tu N|treffer N|sterben` (gilt auf beiden Karten).
- Wache 3 (Welle) kommt auf Ossus ohne Alarm als Streife vom Portal, nicht sofort im Kampf.
- Der Hof ist frei, solange die Waffe weg ist und kein Alarm war.

## Geprüft im Testspiel (Platzhalter für Figuren, Bewegungen, Töne)
Hof, Brokk (Alarm, Bezahlen), beide Siegel richtig und falsch, Tor, Halle mit gelöschten Klingen, Kampfphasen, beide Enden der Klinge, Tod und Rückkehr, Speichern und Laden, zweiter Besuch, Holonetz-Eintrag, Löschen der Datei, Station am Schlund bis Phase 2.
Alle drei Entscheidungen über Sethra liefen durch. Nicht nachgestellt: Gast auf Nar Shaddaa (Karten liegen hier nicht), Kristall im Kanal.
