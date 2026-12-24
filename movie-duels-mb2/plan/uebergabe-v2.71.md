# Übergabe v2.71 „Der Funke“ (24.12.2026)
Branch `claude/project-thread-f8dna5` = NEUESTER STAND (enthält v2.70b, c, d), neue Arbeit davon abzweigen. Paket `pakete/OpenWorld-v2.71-Der-Funke.zip`, Daten `spieldateien/zzz_OpenWorld-v2.71.pk3`. Quelle `wip/v273/`. **Die Texte dort enthalten Wendungen, nichts davon an Joel oder in den Projekt-Chat.**

## Was drin ist
- Kampagne `rm_funke1` bis `rm_funke8` (`texte/b_funke.*`), Einstieg `geber_mothma` auf the_academy_v3, Reihenfolge in `openworld/wege.txt`. Offen für Rolle Rebell und für den Jedi im Exil als Verbündeten (`reb_bund` ab 2). ISB-Ende: `isb8_bleibt`.
- Rolle Rebell (`OWRL_REB`) mit 4 Rängen und 16 Tagespunkten, Sitz `keller` (cwtp) bis funke7, danach `yavin`.
- `g_openworld_rebellen.inc` + `openworld/rebellen.txt`: Bruch, Losung, Topf, Razzia, toter Briefkasten, Spitzel, Freie Welle, leihweise Fahrzeuge. Format steht im Kopf von rebellen.txt.
- Neue Zeilen: `rb_haus` (ein Haus für den Bruch), `rb_start KARTE | X Y Z BLICK` (Start im Haus, wenn die Ankunft draußen liegt), in `*_stationen.txt` die Zeile `teil N` (gilt nur für Ziel N).
- Szenenbefehl `senat auf` / `senat ab` (duel_senate): Bühne mit Sprecherin und Spieler hoch und herunter.

## Werte für später
`funke_ende` 1 bis 3, `funke_name funke_rohr funke_ueber funke_satz funke_tor funke_platz funke_amar funke_rede funke_unter funke_liste`, `rb_weg_NAME` (wer nicht mehr da ist), `rb_brueche`, `rb_topf`, `rb_sp_KEY` ab 4 = gewonnen, `fw_name fw_stil fw_hoerer fw_peil fw_falsch`.

## Fallen
- Senat: Die Bühne ist eine Tür. Wer oben im Pult steckt oder sie jeden Frame ruft, hält sie für immer fest. Plätze immer mit `OWSN_SpielerPlatz` suchen.
- Eine Figur, die schon steht, geht nicht zum gemessenen Ziel: ihr `bei X Y Z BLICK` geben oder eine zweite Figur nehmen.
- ROisd1sp ist nur ein einzelner Raum, darum mp_ImpClass1_SD. Diese Karte liegt hier nicht, Plätze dort macht die Automatik (hier mit byss_outpost als Ersatz gelaufen).
- `wert NAME N` heisst „mindestens N“, ungesetzt ist 0.

## Prüfen
`wip/v273/tools/mach.sh` (50 „GESAMT“ sind bekannt, „WEGE 0 Fehler“ muss stehen). Testspiel: `testspiel/G73.py` (Missionen), `brueche.py` (vier Häuser), `leben.py` (Holonetz, Keller, Tür, Sender, Razzia, Briefkasten, Mothma), je mit `run.sh INST NAME SEK`. `wait` im Testspiel zählt 25 ms.
Im Testspiel hier gelaufen: alle acht Missionen je einmal bis zum Ende, alle vier Brüche, alle Seiten von „Leben als Rebell“, Mothmas Einstieg. Nicht jede Antwort-Möglichkeit ist einzeln gelaufen; ihre Ziele prüft check73.py. Texturen und viele Figuren sind dort Platzhalter, das Aussehen sieht erst Joel.
Paket: `wip/v273/tools/paket.sh DLL`.

## Expertenrunde (in einer Antwort)
- Autor: Rebellion von unten, fünf Leute mit Macken, jede Mission hat eine eigene Spielidee. Humor und Ernst wechseln sich ab.
- Lore: Mothma im Senat und danach nach Rebels S3; keine Handlung aus Andor.
- Level: Plätze gemessen, wenige Gegner, nie zwei gleiche Räume hintereinander.
- System: Der Bruch ist jedes Mal anders (Weg, Begleitung, Panne), Gier ist die eigentliche Entscheidung.
