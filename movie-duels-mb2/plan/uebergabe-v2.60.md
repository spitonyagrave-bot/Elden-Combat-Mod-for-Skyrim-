# Uebergabe v2.60 Festung der Inquisitoren als Hub (22.12.2026) - IN ARBEIT, NICHT AUSGELIEFERT
Branch claude/project-thread-p34jw4, Basis v2.59 (jmkl3m). Joel will v2.60 groesser ("groebere Funktionen, neues Feel"), seine Auswahl kommt ueber den Projekt-Chat. Der Hub ist beschlossen. "Leben als Inquisitor" ist unsere ANNAHME (Empfehlung des Koordinators), Joel hat noch nicht gewaehlt.

## Gebaut
- g_openworld_festung.inc (OWI_): Rueckkehr nach Nur, Ankunft am inneren Tor, Auftraggeber in der Halle, Vader nur bei faelligem Bericht.
  - OWI_Fertig aus OWQ_Finish (Quest mit Zeile "heimkehr") und aus OWE_ToBericht (Befehle der Fraktion 6). Countdown 15 s laeuft nur in Ruhe (kein Kampf, Szene, Dialog, Duell).
  - Holonetz: [Shuttle ... sofort abfliegen], [Shuttle warten lassen]; Hauptquartiere: automatisch AN/AUS (cvar ow_festung_rueck).
  - Saetze: openworld/festung.txt. Zaehler fuer eine spaetere Laufbahn: wert festung_einsaetze, festung_erfolge (Missionen), frang_6 (Befehle).
- Auftraggeber Fraktion 6: geber_gi (nach Order 66) und geber_verwalter (Imperium) in wbsc, geber_vader_nur bei Finalen und jedem dritten freien Befehl. Alle Befehle werden persoenlich berichtet; ist die Rueckkehr aus, wie bisher per Holo.
- "ziel N karte wbsc reise" = Zwischenstopp (rm_schueler6, rm_schuelere2, rm_inq1). Neues Wort bei figur: "nurort" (nur Ort fuers Journal).
- rm_exil5 und rm_schueler8 spielen in wbsc, Stationen gemessen. Solange sie laufen, sind die Bewohner weg (OWI_FremdMission).
- Neue Mission rm_inq1 "Die leere Zelle" (mission inq1): Nur, Corellia (corheights2), Nur. Drei Ausgaenge, dazu Leutnant Havik.
- Banner der Karte: imperiales Rad statt Widderwappen (textures/wbsc, 256x1024).

## Leben als Inquisitor (g_openworld_laufbahn.inc, OWLB_, am Ende von g_openworld_quest.cpp eingebunden)
- Punkte = frang_6 + festung_erfolge + 2 x lauf_jagden + lauf_bonus. Raenge ab 2/5/9/14: Akolyth, Zwoelfter Bruder / Zwoelfte Schwester (Zahl 12 ist laut Recherche frei), Jaeger, Hand der Festung. Rang 2 braucht einen Jedi, Rang 4 das Ende mit dem Rivalen. Ein Rang je Einsatz, vergeben in der Halle.
- Jagd: ab Rang 1 in der Halle, bis zu drei Planeten ab 50 % Machtspur (Rang 4 ab 30 %). 100 % = direkt zum Versteck, sonst erst ein Informant. Laeuft als freier Befehl (OWF_Neu mit owlb_ziel), Kapitel bleiben unberuehrt.
- Auf der Karte: Gespuer (3 Meldungen mit Richtung, nur beim Naeherkommen), Flucht wie bisher, danach Duell (OW_DuellStart, art 12), er kniet: fangen, toeten, laufen lassen. Niederlage = er entkommt, Bericht mit Tadel. Eskorte Purge Trooper ab Rang 2, im Holonetz abschaltbar.
- Zelle neun (wbsc -150 -1040): Figur haft_N, zwei Schritte je Besuch, naechste nach dem naechsten Einsatz. Schmerz (Spur +60), Macht (+20 je Schritt), Reden (dreimal, +100), Luege (nur mit Vertrauen, +70). Danach: Inquisitorius, hinrichten, verlegen, freilassen (jedes dritte Mal faellt es auf, 2 Punkte weniger). Texte: openworld/laufbahn.txt.
- Rivale Daro Keth (erfunden): wbsc 128 -500, jagt mit, zaehlt mit (lauf_riv_p), fordert ab Rang 3 zum Duell (art 11): toeten oder leben lassen (dann +10 Spur je Einsatz). Faellt er auf der Jagd, zaehlt das.
- Holonetz: [Leben als Inquisitor] = Stand und Eskorte. Dialogwoerter: "laufbahn WORT", "braucht laufbahn WORT", $jspur1-3 $jtitel $jtext $jstand.
- Probe der Rang- und Verhoerlogik: tools/laufbahn_probe.cpp (Auszug der echten Funktionen).

## Annahmen
- Klonkriege: keine Rueckkehr. rm_inq1 wird nur in der Aera nach Order 66 angeboten.
- Rueckkehr nur fuer Spieler der Fraktion Inquisitorius, auch nach Sith-Missionen und Ila-Missionen.

## Geprueft (Rechner, nicht im Spiel)
tools/check60.py 0 Fehler (im Ordner openworld der fertigen Daten starten), Plaetze gegen die BSP, Syntax der drei Dateien, Patch auf saubere Basis.

## Offen
- Joels Auswahl der grossen Funktionen (Pruefungsgrab und andere Brocken nicht angefangen), danach Paket mit Sicherungs-.bat, LIESMICH, wbsc.pk3.
- Joels dialoge.txt sagt beim Imperator noch "in Lord Vaders Festung" (knoten k_knien).
