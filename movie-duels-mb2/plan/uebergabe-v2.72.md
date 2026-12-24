# Übergabe v2.72 „Die Rechnung“ (24.12.2026)
Branch `claude/project-thread-1hnn0l` = NEUESTER STAND (enthält v2.71 und v2.70b, c, d), neue Arbeit davon abzweigen. Paket `pakete/OpenWorld-v2.72-Die-Rechnung.zip`, Daten `spieldateien/zzz_OpenWorld-v2.72.pk3`. Quelle `wip/v274/`. **Die Texte dort enthalten Wendungen, nichts davon an Joel oder in den Projekt-Chat.**

## Was drin ist
- Kampagne `rm_rechnung1` bis `rm_rechnung6` (`texte/b_rechnung.*`), nur Klonkriege, Reihenfolge in `openworld/wege.txt` nach `weg` (Einstieg über General Grievous, `weg_kus`). Schlachten der Missionen 1, 3, 6: `texte/front_dazu.txt`. Mission 4 hat gemessene Plätze (`texte/rm_rechnung4_stationen.txt`, venator).
- Rolle Separatist (`kus`, `OWRL_KUS`) mit 5 Rängen von Agent bis General, 16 Tagespunkten (`texte/rollen_dazu.txt`), Sitz `schiff` (duel_tradefed) mit TX-44, Vierzehn, L-8, R5-X.
- `g_openworld_separatisten.inc` + `openworld/separatisten.txt`: Lagetisch mit Vorhersage und Wette, Infiltration (nutzt den Bruch aus rebellen.inc), Schiffe der Republik, Kommandodroide mit Chips, Droidengericht, Befehle, Parade, Rat, Droiden-Blick (nur Extra).
- Holonetz-Seite `kus` in `texte/c_leben.dlg`.
- Bruch (`OWRE_BruchBauen`): zweiter, weniger wählerischer Versuch auf kleinen Karten; meldet `[Bruch] kein Platz` oder `nur N Schritte`.
- `sithk5` ist gesperrt, wenn CIS-Kapitel 7 erledigt ist (doppelte Ventress-Geschichte).

## Werte für später
`re_vierzehn re_buch re_linse re_meldung re_deck re_null re_name re_ende` (1 bis 3), `ku_fehler ku_teile ku_bx ku_wette ku_tisch ku_prog`, `ku_vor_WELT` (nächste Schlacht dort leichter).

## Fallen
- In `separatisten.txt` steht eine Bedingung im eigenen letzten Feld `| ?wert X N; braucht nicht ...`.
- Gespräche der Leute am Sitz brauchen in der .dlg die Zeile `dialog figur ...`.
- Testspiel: `maptransition` und Reisen landen hinter allen Zeilen der cfg. Nach „[Los]“ darum `maptransition KARTE` selbst in die cfg schreiben. Ein offenes Holonetz hält den neuen Tag an. Karten mit Regen brauchen `gfx/world/rain.jpg`, sonst bricht das Testspiel dort ab.

## Prüfen
`wip/v274/tools/mach.sh` (50 „GESAMT“ sind bekannt, „WEGE 0 Fehler“ muss stehen). Testspiel: `testspiel/G74.py` (Missionen), `testspiel/leben74.py` (Seiten, Tisch, Häuser, Schiffe, Ränge, Tag), `extra.py` und `test.npc` für die Testbefehle und Ersatzfiguren.
Im Testspiel gelaufen: alle sechs Missionen bis zum Ende (1, 3 und 6 in zwei Hälften), eine Schlacht am Lagetisch mit Wette, Infiltration Corellia, Schiff venator, Kommandodroide, Gericht, Befehl, Parade, Rat, Ränge bis Commander, zwei Tage, Droiden-Blick. Nicht jede Antwort ist einzeln gelaufen; ihre Ziele prüft check74.py. duel_theed, duel_mygeeto, duel_utapau, venator und acclamator_bridge waren Ersatzkarten, Texturen und viele Figuren Platzhalter.
Paket: `wip/v274/tools/paket.sh DLL`.

## Expertenrunde (in einer Antwort)
- Autor: ein Satz trägt alles, Komik aus wörtlich genommenen Befehlen, danach Stille.
- Lore: Raxus nur als Holo-Rat, keine benannte Figur doppelt, keine neue Mission auf Mandalore, Mustafar oder Kamino.
- Level: drei Spielarten (Schlacht, Einbruch, stille Suche) wechseln sich ab.
- System: Tisch, Infiltration, Teile und Kommandodroide füttern sich gegenseitig.
