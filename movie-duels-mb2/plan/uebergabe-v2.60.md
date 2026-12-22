# Uebergabe v2.60 Festung der Inquisitoren als Hub (22.12.2026) - IN ARBEIT, NICHT AUSGELIEFERT
Branch claude/project-thread-p34jw4, Basis v2.59 (jmkl3m). Joel will v2.60 groesser ("groebere Funktionen, neues Feel"), seine Auswahl kommt ueber den Projekt-Chat. Dieser Stand ist nur der beschlossene Hub.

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

## Annahmen
- Klonkriege: keine Rueckkehr. rm_inq1 wird nur in der Aera nach Order 66 angeboten.
- Rueckkehr nur fuer Spieler der Fraktion Inquisitorius, auch nach Sith-Missionen und Ila-Missionen.

## Geprueft (Rechner, nicht im Spiel)
tools/check60.py 0 Fehler (im Ordner openworld der fertigen Daten starten), Plaetze gegen die BSP, Syntax der drei Dateien, Patch auf saubere Basis.

## Offen
- Joels Auswahl der grossen Funktionen, danach Paket mit Sicherungs-.bat, LIESMICH, wbsc.pk3.
- Joels dialoge.txt sagt beim Imperator noch "in Lord Vaders Festung" (knoten k_knien).
