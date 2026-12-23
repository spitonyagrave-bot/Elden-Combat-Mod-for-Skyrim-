# Uebergabe v2.62 Imperiale Basen (23.12.2026)
Branch claude/project-thread-bvro31 = v2.61 (xmj8du) + Zivilisten-Pack (7vug2v) + v2.62. Neue Arbeit davon abzweigen und den Branch in .github/workflows/md-mb2.yml eintragen.
Pakete: pakete/OpenWorld-v2.62-Imperiale-Basen.zip (mit Zivilisten-pk3 und Sternkarte v31), pakete/OpenWorld-Karten-v2.62.zip (einmalig). Daten: spieldateien/zzz_OpenWorld-v2.62.pk3.

## Joels Antworten (23.12.)
1 grosse spice = Coruscant Heights. 2 Carrack zusaetzlich zur YT-2000. 3 Im Jaeger abgeschossen: Station im Venator mit Bacta, "so auch im hospital machen". 4 Flugsteuerung testet er und meldet sich.

## Code (md/code/game)
- g_openworld_raumschlacht.inc (OWRS_): Orte venator|hangar|messe|klinik|deck|lage|carrack, Schlachten aus openworld/raumschlacht.txt (Format im Kopf), Rettung, Moff. Dialog: "ort WORT", "schlacht NAME|ende", "schiffe", "braucht flug frei|laeuft|moff|siege|verluste". Konsole: ow_ort, ow_schlacht. Cvar ow_flug_haerte (15 = Prozent Schaden am eigenen Jaeger).
- Seite der KI-Jaeger geht nur ueber den Spawner (noDamageTeam). Tuerme des Venator werden nach Hoehe der richtigen Seite zugeordnet, sonst schiessen sie auf den Spieler.
- Flugpunkte: shiproutes/venator.route (25 Punkte, alle frei gemessen).
- g_openworld_bacta.inc (OWBK_): Tank kotor/koltotank.md3 aus bacrana.pk3, ohne die Karte nur blaues Licht. cvar ow_bacta.
- Moff: Fraktion Imperium, nicht Klonkriege, wert frang_1 + 2 * basen_imp >= 12. Danach wert moff = 1.
- Listen: "wenn NAME N", "wenn nicht NAME N", "wenn alle". Der Block muss die aera-Zeile davor haben.
- Quests: Datei quests_basen.txt. corheights2 wird beim Laden und Reisen zu spice, wenn spice installiert ist. Fehlende Karte gibt eine Meldung.
- OWQ_FigurZiel: eine Figur darf in mehreren Quests stehen, die laufende zaehlt (vorher galt nur die erste).

## Inhalt
9 Missionen (rm_ven1-4, star1-2, dark1-2, golf1), Texte am Ende von dialoge_dienste.txt und szenen.txt. Folgen auf den Karten: star_basis, dark_basis, golf_basis.
Ila je Rolle: "anrede" und "braucht stil" in i_ila, ila_schiff, schueler_schiff; Harkel: Kopfgeldjaeger-Antwort (Knoten zunft). Uebrige Crew je Rolle gehoert zu v2.63.

## Geprueft (Rechner, nicht im Spiel)
Syntax, Patch auf saubere Basis, wip/basen-v262/tools/check62.py 0 Fehler (in openworld starten), Orte und Stationen frei und im Wegenetz (boden, weg.py), Texturen. Drei Originalbilder (v-19.pk3, spice.pk3) haben falsche Groessen und werden von zzz_OpenWorld_Karten_Texturen.pk3 ueberdeckt.

## Annahmen
- Die Republik-Offiziere tragen imperiale Uniform-Modelle (ImpOfficer), weil MD keine Republik-Marine hat.
- Droid_Vehicles.pk3 ist absichtlich NICHT im Paket: es macht aus protocol_gold ein Fahrzeug, wir benutzen protocol_gold als Figur.
- Karten bleiben unveraendert und behalten ihre Namen (Wunsch der Autoren).
- venator.pk3 bringt Shader-Dateien mit allgemeinen Namen mit (mb2_kamino.shader u. a.). Sieht eine andere Karte danach falsch aus, zuerst dort suchen (Vermutung, nicht beobachtet).

## Als Naechstes
v2.63 "Leben je Rolle" (Jedi, Exil, Klon, Kopfgeldjaeger, Sith; uebrige Crew erkennt die Rolle), danach die drei Whiteboards. Joels neue Notiz hat Vorrang.
