# Übergabe v2.73 „Ersatz und Kurs“ (25.12.2026)
Branch `claude/project-thread-8k1a4o` (enthält v2.72, v2.71, v2.70b, c, d und die Technik für die Stimmen je Satz, `uebergabe-stimmen.md`), neue Arbeit davon abzweigen. Paket `pakete/OpenWorld-v2.73-Ersatz-und-Kurs.zip`, Daten `spieldateien/zzz_OpenWorld-v2.73.pk3`. Quelle `wip/v275/`. **Die Texte dort enthalten Wendungen, nichts davon an Joel oder in den Projekt-Chat.**

## Was drin ist
- 13 Missionen: `rm_scout1-4` (`texte/b_scout.*`), `rm_elite1-4` (`b_elite.*`), `rm_flotte1-4` und `rm_moff1` (`b_flotte.*`). Reihenfolge und Bedingungen in `openworld/wege.txt` (schreibt `tools/daten.py`). Zeit: `missionsaera eigene`.
- `g_openworld_zweige.inc` + `openworld/zweige.txt`: Spähposten (Scouts), Zugriff (Elite Squad, nutzt den Bruch aus rebellen.inc mit Häusern der Seite „imp“), Befehl von der Brücke (Flotte, Moff), Sektor mit Steuern, Stimmung und Audienz (Moff), eine Karte je Zweig und Tag.
- Sitze: byss_outpost (Scouts), ISF (Elite Squad), ROisd1sp (Flotte), carrack (nur als Moff). Leute in `dienst.txt`, Gespräche `texte/c_zweige.dlg`.
- 19 Tagespunkte (`rollen_dazu.txt`), 12 Rangszenen (`lr_sco/eli/flo`), 24 Karten, Funkrufe (`c_zweige.fnk`).
- Schlacht in Scouts 4: `front_dazu.txt`; Raumschlacht in Flotte 2: `raumschlacht_dazu.txt` (Auftrag `geleit`).
- Moff: `OWZW_MoffReif` = höchster Rang und 6 Welten (5, wenn `fl_moff` 1), oder wie früher über `frang_1`.

## Werte für später
`sc_suppe sc_schweigen sc_bericht sc_warn sc_dorf` (1 steht, 2 leer, 3 zerstört), `el_schuss el_haus el_halt` (1 frei, 2 Haft, 3 tot), `fl_wahl fl_buch fl_kurs fl_ende fl_moff`, `mo_kast mo_stuhl`. Laufend: `zw_*`, `sp_*`, `zg_*`; `zw_vor_WELT` (1 wahr, 2 größer, 3 nichts) wirkt auf die nächste Schlacht dort.

## Fallen
- Eine Antwort darf direkt auf einen anderen Knoten zeigen und dabei die Mission weiterschalten (`antwort ziel3 | Text | quest rm_X 3`).
- Die Beförderung zum Moff kommt frühestens 20 Sekunden nach dem Laden einer Karte und nie bei offenem Holonetz.
- Neuer Tag und Sektorkasse warten ebenfalls, bis das Holonetz zu ist.
- Figuren mit mehreren Ersatztypen (`a|b|c`) brauchen je Typ, der fehlt, einige Sekunden bis zum nächsten Versuch.

## Prüfen
`wip/v275/tools/mach.sh` (50 „GESAMT“ sind bekannt, „WEGE 0 Fehler“ muss stehen). Testspiel: `testspiel/G75.py` (Missionen) und `testspiel/leben75.py` (Sitze, Seiten, Ränge, Moff, Tage), alles mit `testspiel/alle.sh`. Neuer Testbefehl `ow_tzw` (stellt den Spieler mit Sicht vor den Posten).
Im Testspiel gelaufen: alle 13 Missionen bis zum Ende (Scouts 4 mit zwei verschiedenen Berichten), Spähposten mit Bericht, Zugriff auf Bespin, Schlacht auf Bespin nach Blockade, Steuern über drei Tage, Audienz, Beförderung zum Moff, alle vier Rangszenen der Flotte. Nicht gelaufen: die Raumschlacht in Flotte 2 (wurde übersprungen), jede einzelne Antwort (ihre Ziele prüft check75.py). Taris_RP, ff_tatooine_v1, venator, jedhacity, duel_theed und duel_onderon_palace waren Ersatzkarten, Texturen und viele Figuren Platzhalter.
Paket: `wip/v275/tools/paket.sh DLL`.

## Expertenrunde (in einer Antwort)
- Autor: jeder Zweig hat eine Frage, die man mit einer Tat beantwortet, nicht mit einer Rede.
- Lore: Clone Trooper werden in dieser Zeit durch Rekruten ersetzt; keine benannte Filmfigur außer Tarkin, und er nur einmal.
- Level: beobachten, einbrechen, befehlen; keine Laufbahn spielt sich wie die andere.
- System: Bericht, Zugriff und Befehl verändern dieselbe Frontkarte, aus der der Moff seinen Sektor bekommt.
