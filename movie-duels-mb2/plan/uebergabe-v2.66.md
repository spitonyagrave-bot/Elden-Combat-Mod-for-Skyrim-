# Übergabe v2.66 „Reisen, Kopfgeld, Funk“ (Paket 4)
Stand 23.12.2026. Branch claude/project-thread-2ptv84, enthält alles bis v2.65b und v2.65c. Neue Arbeit davon abzweigen.
Paket: pakete/OpenWorld-v2.66-Reisen-Kopfgeld-Funk.zip. Daten: spieldateien/zzz_OpenWorld-v2.66.pk3. Sternkarte v34 (wip/sternkarte-v34).

## v2.65c (nur DLL, schon vorher geliefert)
Zielen nur rechte Maustaste (OW_RechteMaus fragt Windows direkt). Zweitangriff ist wieder der alternative Feuermodus, Zoom nur beim Scharfschützengewehr.

## Neue Dateien im Code (Kopf jeder Datei erklärt alles)
- g_openworld_funk.inc: Anrufe (Warteschlange 8), Nachrichten des Tages mit Wirkung, Legenden-Sichtung. Daten: openworld/funk.txt.
- g_openworld_reise.inc: Flug auf yt2000e mit höchstens einem Ereignis (Kontrolle, Piraten, Notruf, Asteroiden, Schmuggler, Legende, Ausbruch, ruhig), Raumhafen mit 75 Sekunden und einer kleinen Szene. Schalter ow_reiseereignis, im Spiel: Holonetz, Einrichten.
- g_openworld_beute.inc: Aufgeben, Festnahme, Gefangener (immer nur einer), Platz an Bord, Wache aus der Crew, Verkauf an Gilde, Hutten, Imperium, Zygerrianer, freilassen, Spitzel. Jäger rufen vorher an.
- g_openworld_landung.inc: Abflug-Film, Held und Begleiter sind dabei an Bord (OWLD_AnBord).
- Dialogbefehle: „flug …“, „gefangener …“, „funk …“, „reisen an|aus“. Bedingungen: „braucht reise …“, „braucht gefangener …“, „braucht funk …“.
- Mission „Der grosse Fang“ (fang1, quests_fang.txt, szenen.txt): Kopfgeldjäger, Bespin, zwei Enden.
- Sternkarte: Stern = Legende (ow_sk_l_KEY), Fadenkreuz = Kopfgeld (ow_sk_z_KEY), Schalter UNTERWELT (ow_sk_uw), Kartelltext (ow_ku_KEY).

## Bauen und prüfen
1. wip/v266/tools/daten.py ORDNER erzeugt die Texte (auf die Daten von v2.65b anwenden). Fertige Fassung liegt in wip/v266/openworld.
2. check66.py im Ordner openworld ausführen, mit dialoge.txt und quests.txt aus spieldateien. Letzter Stand: 0 Fehler.
3. packen.py baut das pk3 (ow_schutz.shader als letzte Datei) und prüft Zweierpotenz-Grössen.
4. Testspiel: wip/v266/testspiel (par.sh startet drei gleichzeitig). Konsole: ow_funk, ow_flug, ow_gefangener, ow_mission fang1.

## Im Testspiel durchgespielt
Alle Ereignisse, Raumhafen-Szene, Aufgeben, Festnahme, Verkauf, Ausbruch, Jäger-Anruf, Kopfgeld mit Akte, Legende bis zum Knien, Mission ganz, Reise mit Landung, Speichern und Laden, Abflug, Schalter im Menü.
Dort sind Figuren, Texturen, Bewegungen und einige Karten Ersatz. Das echte Movie Duels wurde von uns nicht gestartet.

## Fallen
- Nach einem Laden springt die Uhr: Besucher ohne Aufgabe werden entfernt (OWRB_NachLaden), sonst stehen sie doppelt.
- „reise …“ ist ein alter Questbefehl, darum heisst der neue „flug …“.
- Eine Legende wird nur gewählt, wenn ihre Figur installiert ist.
- Karte ohne Wegpunkte: Raumhafen-Szene sucht den Platz um den Spieler.

## Annahmen (von Joel nicht beantwortet)
Ein Gefangener zur Zeit. Ausbruch möglich, aber selten. Zygerrianer zahlen am meisten und kosten Moral. Keine fahrbaren Speeder.

## Nicht gebaut
Medibucht und Chronik an Bord (W2 A4), Ausbau der Eskorte (W2 A6, die Station „Schützling“ gab es schon), Undercover (W2 A7, nur Lügen und Papiere bei der Kontrolle), feste Landeplätze je Karte (W1 15), fahrbare Speeder und Späher-System (W1 7), Gefängnis-Karte auf der Sternkarte
