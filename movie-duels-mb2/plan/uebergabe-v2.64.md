# Übergabe v2.64 "Leben je Rolle" (23.12.2026)
Branch claude/project-thread-4159ic, enthält v2.63 samt Schwarzer Stern und Stations-Reparatur 1 (89fw9t). shaders/ow_schutz.shader liegt als letzte Datei im pk3, das muss so bleiben. Neue Arbeit davon abzweigen, Branch in md-mb2.yml eintragen. Paket: pakete/OpenWorld-v2.64-Leben-je-Rolle.zip. Daten: spieldateien/zzz_OpenWorld-v2.64.pk3 (Schwarzer Stern aus Reparatur 1; Zivilisten, wbsc, Sternkarte v33 aus v2.63).

## Neu im Code
- g_openworld_rollen.inc (OWRL_): Rolle aus Fraktion und Klasse (jedi, exil, klon, jaeger, sith, inq), Tagesplan mit vier Punkten, Ränge 0 bis 4, Verdacht (Exil), Trupp (Klon), Akte und Schulden (Jäger), Fäden, Gunst und Geheimnis (Sith), Besuche der Bewohner. Werte in lb_*.
- Dialogbefehl `tagwerk ...`, Bedingung `braucht rolle ...`, Textmarken $ltag, $lstand und weitere: siehe Kopf der Datei. Konsole zum Nachsehen: ow_rolle, ow_rolle punkte N, ow_rolle rang.
- g_openworld_crew.inc: Nima Sool, crew-id "nima". Solange rm_lebexil1 läuft, ist sie nur als Questfigur da (sonst stand sie zweimal auf der Karte).
- g_openworld_regie.inc: Missionstitel im "Einsatz abgeschlossen" war leer, weil der va()-Puffer überschrieben war (im Testspiel gesehen und behoben). Als nächster Vorschlag erscheint jetzt auch die eigene Mission der Rolle.
- Story-Duelle: ein Treffer nimmt höchstens 8 Prozent (v2.56). Im Testspiel also viele Treffer nötig, das ist kein Fehler.

## Daten
- rollen.txt: 88 Tagespunkte (Arten duell, gang, ruhe, wache, rede, schatten), 54 Sätze, 8 Akten.
- quests_leben.txt: zehn Missionen rm_leb<rolle>1/2. Szenen sz_leb*. Dialoge in dialoge_dienste.txt (Bewohner lbw_*, Tagesgespräche lt_*, Rangreden lr_*, Nima crew_nima*).
- Prüfen: wip/v264/tools/check64.py (im Ordner openworld, Argumente dialoge.txt quests.txt; braucht das entpackte Zivilisten-pk3, Pfad im Skript). Prüft jetzt auch, ob eine Figur in ihrer Szene überhaupt da ist.
- Grenze: Antworten 6011 von 8192, Knoten 2839 von 4096, Dialoge 693 von 1024.

## Testspiel
wip/v264: testbefehle.diff (ow_tcmd, ow_tkill, ow_twer, ow_treden, ow_tmenu), a7 bis a9.cfg, sync.sh. Aufbau wie wip/v263/testspiel. Mit Platzhalterfiguren gelaufen: Dantooine mit allen Rollen ausser Klon, Klon auf der Venator. Nicht gelaufen: die acht Missionen auf anderen Karten als Ganzes (nur Prüfskript), Nimas Reise auf andere Karten.

## Annahmen
- Nima ist erst nach Order 66 zu finden (Exil, Mission 1)..
- Zuhause: Tempelgarten, Enklave auf Dantooine, Venator, Jabbas Halle, Akademie auf Korriban.
- Mission 1 ab Rang 1, Mission 2 ab Rang 3; Rang 2 und 4 hängen an ihnen.
- Daro Keth kann im Exil auftauchen, stirbt dort aber nie.
- Ohne Fraktion bist du Kopfgeldjäger, wie bisher.

## Offen
Joels Eindruck. Danach die drei Whiteboards (Gesamtplan, ab v2.65).
