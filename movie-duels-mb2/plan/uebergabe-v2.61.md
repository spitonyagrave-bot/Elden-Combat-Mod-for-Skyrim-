# Uebergabe v2.61 Crew und Weg der Macht (23.12.2026)
Branch claude/project-thread-xmj8du, Basis v2.60 (p34jw4). Paket: pakete/OpenWorld-v2.61-Crew-und-Weg-der-Macht.zip, Daten: spieldateien/zzz_OpenWorld-v2.61.pk3. Neue Arbeit davon abzweigen und den Branch in .github/workflows/md-mb2.yml eintragen.

## Bewiesene Ursache: Begleiter kamen nie mit
OW_FindMemberSpot prueft die Sicht vom Mittelpunkt des Spielers aus mit MASK_NPCSOLID und ENTITYNUM_NONE. Der Spieler selbst (CONTENTS_BODY) steckt dann im Start der Spur, also war jeder Platz "besetzt". Dazu: Begleiter liefen nur auf Karten mit Wegenetz, Ila hatte einen einzigen stillen Versuch je Karte. Neu: OW_GefolgePlatz (eigene Spur des Spielers als Ausweichplatz), OW_GefolgeFrame auf jeder Karte, bis 20 Versuche. OW_FindMemberSpot blieb fuer Stadt-Gruppen unveraendert (sonst mehr NPCs).

## Gebaut
- g_openworld_crew.inc (OWCR_): bx, jarek, schuss, zamba. Werte crew_ID (1 da, 2 weg), _treue, _k (Kapitel), _story. Art 'c' in ow_begleiter, hoechstens 2 plus Ila. An Bord (yt2000e) immer alle. Dienst ab Treue 4, Rettung ab 6, will gehen ab -5. Ein Kapitel je Besuch ("braucht crew abend").
- Ila: wert ila_weg 1 dunkel, 2 licht. Befehle schueler weihe | weihelicht | umkehr. Licht: Dialoge ila, ila_schiff, ila_abschied; dunkel: schueler_*. Kapitel wert ila_k, ihre Mission wert ila_story. Die alte dunkle Missionskette nur bei ila_weg != 2.
- openworld/quests_crew.txt (10 Missionen: ila, bx, jarek, schuss, zamba je 1 und 2), Dialoge am Ende von dialoge_dienste.txt, Szenen am Ende von szenen.txt, Saetze in crew.txt.
- g_openworld_grab.inc (OWGR_): fuenf Orte, drei Echos, Frage, Duell mit zwei Phasenwechseln, Holocron. Werte grab_ID (1 dunkel, 2 hell, 3 zu), _vor, _schlaf, grab_fertig. Nutzt Geister und Orte aus g_openworld_pruefung.inc (OWMP_Aktiv ist auch im Grab wahr).
- OWMP_Spiegel: Held aus "Create your character" (Talon, Savage) kaempft gegen sein eigenes Aussehen. Joel: Diese zwei sind Spielfiguren, keine NPCs.
- Figuren aus Joels Ordner auf Kartenlisten (Jabba, impgunner, impweptech, Biker_Scout_Arc, Aliens), mit Ersatz, falls ein Paket fehlt.
- Konsole: ow_crew dazu ID | treue ID N | status; ow_schueler test licht; ow_grab_test reise ID | duell | frei.

## Geprueft (Rechner, nicht im Spiel)
Syntax der drei Dateien, Patch auf saubere Basis, wip/crew-v261/tools/check61.py 0 Fehler (im fertigen Ordner openworld starten, Argumente Joels dialoge.txt und quests.txt), Texturen Zweierpotenz.

## Annahmen
- Crew ist in jeder Aera an Bord (Joel: immer da), auch wenn ihre Geschichte nach den Klonkriegen spielt.
- Holocron-Kraft Stufe 2, Preis ueber ow_moral (+-20). Klone bekommen keine Kraft.
- Jedi-Tempel: Holocron von Cin Drallig statt Bodo Baas, weil es seine Figur im Spiel gibt.

## Als Naechstes
Eigene Version "Imperiale Basen" (whiteboard/Plan-Imperiale-Basen.md), danach "Leben je Rolle", danach die drei Whiteboards.
