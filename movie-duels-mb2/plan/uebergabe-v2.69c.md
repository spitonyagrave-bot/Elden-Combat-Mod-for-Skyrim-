# Übergabe v2.69c "Testnotizen zu v2.69" (24.12.2026)

Branch `claude/project-thread-cefg0v` (enthält v2.69b und Gesichter Teil 2). Arbeitsordner `wip/v270` (im Code steht "v2.70", geliefert als v2.69c, weil v2.70 "Akte Nachbar" heisst). Gesamtpaket `pakete/OpenWorld-v2.69c-Testnotizen.zip`, Daten `spieldateien/zzz_OpenWorld-v2.69c.pk3`, dazu neue `zzz_OpenWorld_Gesichter.pk3` und `zzz_OpenWorld_NarShaddaa.pk3`.
Bauen: `wip/v270/tools/mach.sh` ("GESAMT 12": 10 alte Meldungen, 2 weil check69 die Verben questlog und rueckblende nicht kennt), `zusatz.py` für die zwei Zusatz-pk3, `paket.sh DLL`.

## Was wo
- Leitfaden, Farben, Quest-Arten: g_openworld_leitfaden.inc (`owlf_art`, `$leitfaden`), Art einer Quest: `OWQ_Art` in quest.cpp. Holonetz-Seiten (auftraege, farben, news1..3, aerafrage): wip/v270/tools/daten.py. Verb `questlog`.
- Dialogbox: g_openworld_dlgtext.inc (Sprecher, Handlung, Farben), Sprecherliste aus tools/sprecher.py. Untertitel: OW_DrawSzene.
- Ären: OWM_AndereZeit in quest.cpp, Rückblende setzt die Zeit danach zurück. Ära 2 und 3 gelten als eine Zeit.
- Hyperraum: Himmel übermalte den Tunnel, Shader ow_hyperraum jetzt `sort nearest` (liegt in Gesichter.pk3).
- Festung: jeder tote Imperiale in Ilas Missionen kostete Ruf im eigenen Haus. OW_EigeneSeite, OW_SameCamp, OW_EigeneRufHeilen.
- Ila: schueler.inc, Jedi-Rolle mit Bastila-Modell, in Ära 1 nicht da.
- Nar Shaddaa: OWNS_AufHocker misst die Hüfte und schiebt die Figur auf den Hocker (`ow_ns_test 1` schreibt die Restabweichung). Gesten mit ganzem Körper. Fenster und Plakate: wip/narshaddaa/texturen.py.

## Geprüft im Testspiel (nicht in Joels Spiel)
Holonetz-Seiten, Dialogbox, Questlog, Ären-Hinweis, Tunnel vor Himmel, Festung ohne Angriff, Ila je Ära, Hüfte auf Hocker (Rest 0). Das Testskelett hat keine Animationen: Posen selbst hat hier niemand gesehen, das Zurückbiegen ist als Ursache nur vermutet.
Testspiel: wip/v270/testspiel (testspiel.patch, cfg), Lauf mit tools/t.sh. Nar Shaddaa zeigt erst nach dem Anflugfilm (700 Bilder) Leute.
