# Übergabe v2.70d „Der Verborgene Pfad" (24.12.2026)
Branch `claude/project-thread-ptlvhh`. Quelle: `wip/v272d` (Texte), `wip/trakt` (Karte). **Alles darin ist Spoiler, nichts davon an Joel.**

## Was drin ist
- Missionen `zeit`, `pfad1` bis `pfad4` (Quests `rm_...`), Szenen, Gespräche, Funk: `wip/v272d/texte/a_zeit.*`. Reihenfolge steht in `openworld/wege.txt` (v2.70c).
- Karte `ow_sterntrakt` (eigenes pk3 `zzz_OpenWorld_TraktSieben.pk3`): Bausatz `wip/trakt`, Ablauf in `g_openworld_trakt.inc`, Gespräch in `dialoge_trakt.txt`. Vor `trakt_fertig` auf keiner Reisekarte.
- Bündnis: Wert `reb_bund` (1 nach pfad3, 2 nach pfad4). Ab 2 zählt die Rolle Exil in `OW_FraktionIs` als Rebell. Mothma und Luke tauchen für das Exil vorher nicht als feste Geber auf.
- Neue Liste `openworld/duel_tantiveiv.txt`: Die Karte hatte keine, darum erschien dort niemand.

## Werte für v2.71 „Der Funke"
zeit_klinge, zeit_hilfe, pfad_preis (1/2), pfad_ruf (1 Spieler, 2 Lyra), reb_bund, luke_vater (1 bis 3), pfad_faden, pfad_suppe, trakt_fertig. Bitte wieder aufgreifen.

## Bauen und Prüfen
- Karte: `wip/trakt/bau.sh` (Endlicht `-fast -samples 2 -bounce 1`, rund 20 Minuten), dann `nav.sh` (muss 0 verweigerte Wege melden), `wegpruefung.py`, `dialogpruefung.py`, Bilder `WARTE=330 bilder.sh` (vorher läuft die Ankunftsszene).
- Daten: `A=Vorgänger.pk3 wip/v272d/tools/mach.sh`. Paket: `ALT=Vorgängerpaket wip/v272d/tools/paket.sh DLL BASE`.
- Testspiel: `wip/v272d/testspiel` (G72.py schreibt die Abläufe, stubs.py Ersatzfiguren, akteure.py prüft Szenen). Neuer Testbefehl `ow_tab` schliesst Einsatz-Stationen ab.
- Im Testspiel gelaufen: alle fünf Missionen bis zum Ende, der Trakt samt Tod, Speichern und Laden, Mothma vor und nach dem Bündnis, Luke. Ersatzkarten für Telos, Tantive IV und Tatooine: Plätze dort nicht auf den echten Karten geprüft.
- Feste Plätze im imperialen Hauptquartier (v2.70) auf der echten Karte nachgemessen: stimmen, nichts geändert.

## Fallen
- „karte X reise" reist einmal von selbst. Ohne „reise" fliegt der Spieler.
- Eine Karte ohne Liste in openworld/ bekommt keine Figuren, auch keine aus Missionen.
- Neue Orte in `nk_ort` nur ans Ende: `nk_mission` zeigt mit Nummern darauf.

## Für den Zusammenbau mit v2.70b (macht der Thread zu v2.70c)
1. Branch enthält v2.70c schon, `openworld-u8.patch` und die DLL ebenfalls.
2. `g_openworld_galaxis_daten.inc`: v2.70b nimmt „Dach beim Kanzler" (Index 8 ab 0) aus `nk_ort`. Danach sind meine fünf Nummern in `nk_mission` 32, 79, 32, 19, 32 statt 33, 80, 33, 20, 33, und `NK_ORTE` ist um eins kleiner als 103. Mit den Namen in `nk_ort` gegenprüfen: Telos-, Tantive- und Dantooine-Einträge müssen zur Startkarte der Mission passen.
3. Daten neu bauen: `A=<Daten-pk3 mit v2.70b und v2.70c> bash wip/v272d/tools/mach.sh`, Ergebnis `/tmp/neu.pk3`. Vorsicht: `openworld/duel_tantiveiv.txt` ist eine ganze Datei, nicht nur ein Zusatz.
4. Ins Paket gehört `spieldateien/zzz_OpenWorld_TraktSieben.pk3` (fertig, Texturen geprüft). Karte neu packen nur bei Änderungen (`bau/trakt-base.tgz` ist der fertige Bauordner).
5. `wip/v272d/tools/paket.sh` und `wip/v272d/paket/LIESMICH-v270d.txt` als Vorlage. Der Abschnitt „So geht es los" ist spoilerfrei und soll so bleiben.
