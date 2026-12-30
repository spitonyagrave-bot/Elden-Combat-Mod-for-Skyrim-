# Übergabe v2.81 "Lebendige Galaxis" (Paket A, 30.12.2026)
Branch claude/project-thread-hbaf3h, enthält v2.80b (und v2.80). Im Code steht als Marke noch `v2.82` (Planname), geliefert als v2.81.
Offen nebenher: Jedi-Tempel Teil 2 (zliefa) und Machtkräfte (foc6ui). Beide müssen diesen Stand einmergen.

## Bauen und prüfen
`wip/v284/tools/mach.sh` (NUR=1 nur bauen), Paket `wip/v284/tools/paket.sh DLL`, Testspiel `wip/v284/testspiel/sync.sh`, dann `wip/v276/tools/t.sh`.
Vorgänger-Daten: spieldateien/zzz_OpenWorld-v2.80b.pk3. Neue Daten: zzz_OpenWorld-v2.81.pk3.

## Neue Dateien
- Code: `g_openworld_galaxisleben_szene.inc` (Gäste, kurze Wege), `g_openworld_galaxisleben.inc` (Gerüchte, Brett, Gitter, Zellen).
- Daten (erzeugt von `tools/galaxis.py` aus `quelle/`, NIE von Hand ändern): ensembles_galaxis.txt, quests_galaxis.txt, dialoge, druck, szenen. netz.txt = Gerüchte.
- Eine neue wiederkehrende Person = ein Block in `quelle/personen2.py`. Ein Gerücht = eine Zeile in `quelle/geruechte.py` oder netz_welt.txt.

## Neue Wörter in den Daten
- ensembles: `person NAME [beruehmt]`, Figur-Schlüssel `geht=x,y;x,y` (kurzer Weg, hält am Spieler an).
- Dialog: `braucht gx gast NAME | insassen | verhoert`, `gx insasse frei|verhoer`, Platzhalter `$netz`, `$gx_tat`.
- netz.txt: `netz [braucht ...] | gruppen | Text`, `neu VERSION | Text` (Meldung einmal nach dem Update: bei jeder Lieferung anpassen, samt Holonetz-Seite gx_neu).
- Bleibende Werte: `bk_NAME` (0 unbekannt, 1 Auftrag läuft, 2 geholfen, 3 verraten), `ow_st_g1..3` (Zellen), `ow_neu_gesehen`.
- Konsole: `ow_galaxis [satz | geh N | gast [SZENE] | stell SZENE]`.

## Regeln im Code
- Höchstens ein Gast je Besuch. Eine berühmte Figur nie zusammen mit der gesuchten Legende des Tages oder einem bekannten Kopfgeldjäger.
- Gerüchte ändern nichts (Joel: nur Gerede). Sie kommen nur von Leuten, die auf dem Bildschirm zu sehen sind.
- Brett und Gitter hängen nur an freier, glatter Wand. Kein Platz: dann keines, kein neuer Versuch.

## Im Testspiel gesehen (Ersatzfiguren, nicht Joels Spiel)
Alle 16 Nebenaufträge ohne Absturz; 13 bis zum Ende, 3 bis in den letzten Abschnitt oder kurz davor, dann war die Testzeit um. Brett, Gitter mit Durchkriechen,
Zelle mit Verhör und Freilassen, Gast mit Gespräch, Spaziergänger, Gerede im Gespräch und als Sprechblase, Holonetz-Seite.
Dabei gefunden und behoben: Zellen blieben leer (Station hat eine eigene Schleife), Gespräch in der Zelle ging sofort zu (OW_HoloKeepOpen),
zwei berühmte Figuren zugleich (Legende des Tages), Sprechblasen über drei Zeilen verloren den letzten Satz, Gerüchte kamen von Leuten hinter dem Spieler.
Nicht gesehen: echte Figurenmodelle und Posen, die 14 Kamerafilme mit echten Figuren, Stimmen (für die neuen Texte gibt es noch keine).

## Annahmen
- 14 Szenen = C-O1 bis 5, I1 bis 5, R1 bis 4 aus Lebendige-Welt-Szenen.md.
- Erfundene Figuren: Finder, Nela Sint, Dorn Keval, Tamsin Reo, Weeko. Bekannte Figuren gegen starwars.com/databank geprüft, Bib Fortuna gegen Wikipedia.
- Höchstens drei Gefangene im Schwarzen Stern, der älteste macht Platz.
