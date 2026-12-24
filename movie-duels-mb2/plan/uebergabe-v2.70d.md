# Übergabe v2.70d „Der Verborgene Pfad" (24.12.2026)
Branch `claude/project-thread-ptlvhh`. Quelle: `wip/v272` (Texte), `wip/trakt` (Karte). **Alles darin ist Spoiler, nichts davon an Joel.**

## Was drin ist
- Missionen `zeit`, `pfad1` bis `pfad4` (Quests `rm_...`), Szenen, Gespräche, Funk: `wip/v272/texte/a_zeit.*`. Reihenfolge steht in `openworld/wege.txt` (v2.70c).
- Karte `ow_sterntrakt` (eigenes pk3 `zzz_OpenWorld_TraktSieben.pk3`): Bausatz `wip/trakt`, Ablauf in `g_openworld_trakt.inc`, Gespräch in `dialoge_trakt.txt`. Vor `trakt_fertig` auf keiner Reisekarte.
- Bündnis: Wert `reb_bund` (1 nach pfad3, 2 nach pfad4). Ab 2 zählt die Rolle Exil in `OW_FraktionIs` als Rebell. Mothma und Luke tauchen für das Exil vorher nicht als feste Geber auf.
- Neue Liste `openworld/duel_tantiveiv.txt`: Die Karte hatte keine, darum erschien dort niemand.

## Werte für v2.71 „Der Funke"
zeit_klinge, zeit_hilfe, pfad_preis (1/2), pfad_ruf (1 Spieler, 2 Lyra), reb_bund, luke_vater (1 bis 3), pfad_faden, pfad_suppe, trakt_fertig. Bitte wieder aufgreifen.

## Bauen und Prüfen
- Karte: `wip/trakt/bau.sh` (Endlicht `-fast -samples 2 -bounce 1`, rund 20 Minuten), dann `nav.sh` (muss 0 verweigerte Wege melden), `wegpruefung.py`, `dialogpruefung.py`, Bilder `WARTE=330 bilder.sh` (vorher läuft die Ankunftsszene).
- Daten: `A=Vorgänger.pk3 wip/v272/tools/mach.sh`. Paket: `ALT=Vorgängerpaket wip/v272/tools/paket.sh DLL BASE`.
- Testspiel: `wip/v272/testspiel` (G72.py schreibt die Abläufe, stubs.py Ersatzfiguren, akteure.py prüft Szenen). Neuer Testbefehl `ow_tab` schliesst Einsatz-Stationen ab.
- Im Testspiel gelaufen: alle fünf Missionen bis zum Ende, der Trakt samt Tod, Speichern und Laden, Mothma vor und nach dem Bündnis, Luke. Ersatzkarten für Telos, Tantive IV und Tatooine: Plätze dort nicht auf den echten Karten geprüft.
- Feste Plätze im imperialen Hauptquartier (v2.70) auf der echten Karte nachgemessen: stimmen, nichts geändert.

## Fallen
- „karte X reise" reist einmal von selbst. Ohne „reise" fliegt der Spieler.
- Eine Karte ohne Liste in openworld/ bekommt keine Figuren, auch keine aus Missionen.
- Neue Orte in `nk_ort` nur ans Ende: `nk_mission` zeigt mit Nummern darauf.
