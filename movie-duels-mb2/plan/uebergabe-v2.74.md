# Übergabe v2.74 „Unterwelt“ (25.12.2026)
Branch `claude/project-thread-bx9xqo` (enthält v2.73 und alles davor), neue Arbeit davon abzweigen. Paket `pakete/OpenWorld-v2.74-Unterwelt.zip`, Daten `spieldateien/zzz_OpenWorld-v2.74.pk3`, Karten `spieldateien/zzz_OpenWorld_Level1313.pk3`.

## Was drin ist
- Zwei neue Karten aus Python, `wip/l1313`: `ow_1313` (Hub) und `ow_hideout`. Bauen mit `bau.sh BASIS strasse|hideout`, in die Testspiele mit `inst.sh`. Klangpunkte in `klang.py`; nur Klang geändert: `karte.py` laufen lassen, dann q3map2 mit `-onlyents` (Licht bleibt).
- `g_openworld_gang.inc` (Clan: Lager, Tageskosten, Beute, Kreis, Viertel, Rinne, Überfall, Halle), `g_openworld_ruestung.inc` (Teile je Mitglied, Beskar, Cortosis), `g_openworld_grube.inc` (Kampfgrube, Kreditbüro). Texte: `openworld/gang.txt`.
- Missionen `rm_clan1-4`, Holonetz „Nebenmissionen, Der Clan“. Quellen in `wip/v276/texte`: `b_clan.*`, Alltag `c_clan.dlg` (erzeugt `tools/clandialog.py`).
- Werkbank: 12 Teile, 5 Kostüme, 28 Anzüge (`werkbank_dazu.txt`).

## Werte
`ga_*` Clan, `gr_stufe gr_tag` Grube, `dt_schuld dt_tag dt_seit dt_holt` Kredit, `cl_tisch cl_barren cl_funk cl_brief cl_keld` Entscheidungen der Missionen.

## Wartet auf Joel
Jetpack, Flammenwerfer, Karabinerhaken, Vibroklingen als Rüstungs-Slots: erst nach Joels Mando-Notiz. Dann in `g_openworld_ruestung.inc` als weitere Teile, fehlt das Teil, fehlt die Fähigkeit.

## Fallen
- `gang.txt` trennt an jedem `|`: Typenlisten dort mit `/` schreiben.
- Prefab `wenn KEY 1 0 bleibt`: ohne `bleibt` zählt das Spiel 100 auf den Wert.
- `ow_1313.txt` braucht `keineorte`, sonst stellt das Spiel über 25 Leute zusätzlich auf und die Karte wird langsam.
- Ein Duellgegner (`FL_UNDYING`) verliert je Treffer höchstens acht Prozent.
- Sieg im Hideout zeigt kein „Auf die Knie gezwungen“ (`OW_BossTriumph`), der Kreis ist Familie.

## Prüfen
`wip/v276/tools/mach.sh` (52 „GESAMT“ sind bekannt, „WEGE 0 Fehler“ muss stehen), `v267/tools/patchwindows.sh` („passt“), Testspiel `testspiel/G76.py` + `run.sh INST NAME SEK`. Auf 1313 `r_drawentities 0` in den Ablauf, sonst rechnet das Testspiel zu langsam.
Im Testspiel gelaufen: alle vier Missionen in Teilen bis zum Ende, Kreis, Grube, Überfall, Eintreiber, Ladengespräche. Figuren und viele Texturen waren Platzhalter.
Paket: `wip/v276/tools/paket.sh DLL`.

## Klang
Nur echte CC0-Aufnahmen von freesound.org (`wip/v276/ton/quellen.txt`). Suchen `ton/suche.py`, laden `ton/hol.sh`, schneiden `ton/mischen.py ZIEL` (im Ordner mit `roh/`). Kein Klang ist erzeugt, das ist Joels ausdrücklicher Wunsch. Testspiel mit Ton: `SND=1`, dazu ein leeres `sound/sound.txt` und ein `ext_data/dms.dat`, sonst beendet es sich.
