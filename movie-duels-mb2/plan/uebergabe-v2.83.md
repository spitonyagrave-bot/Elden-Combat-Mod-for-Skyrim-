# Übergabe v2.83 / v2.87b "Crew und Kopfgeldjäger" (Paket D, 30.12.2026)
Branch claude/project-thread-3y7cz5, enthält v2.82 bis v2.87. Geliefert als v2.87b (DLL + zzz_OpenWorld.pk3, braucht v2.87). God-Prompt: companion.

## Was drin ist
- Je Crewmitglied Aufträge mit Marker am Lehrer-Ort (BX, Jarek, Schuss, Zamba, Nima je zwei, Ila und Ordan je einen), fünf Legenden (Bossk, Dengar, IG-88, Zuckuss, 4-LOM) mit je zwei Aufträgen, danach Mentor mit Vorteil und eigenem Tun an Bord.
- Krankenbucht, Chronik, Bordereignisse, zwei Duelle ohne Spieler, Rancor als Boss.

## Bauen und prüfen
- Texte: `wip/v286/quelle` -> `tools/crew.py`. Kopfgeldjäger-Figuren: `tools/modelle.py` (Modelle fremder Autoren, NIE ins Repo).
- Letzter Stand: `wip/v286/tools/mach87b.sh` (Daten v2.87 + bau87b.py), dann `tools/paket.sh DLL`.
- Kampfaufträge NIE auf mp/ffa_korac testen: die Karte hat "hartmax 4", dort erscheint kein Gegner und jeder Kampf gilt sofort als gewonnen. Bespin nehmen: `W=320 H=180 SEK=420 bash v282/testspiel/lauf.sh ffa_bespin_city NAME...`, im Log auf "Boss N" und "Feinde N" achten.

## Code
- g_openworld_legenden.inc: Legenden, Krankenbucht, Chronik. OWLG_IdVonName für eigene Grüsse.
- Tiere (Rancor, Wampa, Howler, Sandkreatur) bekommen in OW_SpawnAt keine Waffe.
- g_combat.cpp: Ein Rancor nimmt sonst höchstens 10 Schaden je Treffer und unter 10 gar keinen. Als Missionsboss (OWDR_IstBoss) zählt jeder Treffer bis 20.

## Im Testspiel gesehen (Ersatzfiguren, nicht Joels Spiel)
Alle 22 Aufträge auf Bespin mit Gegnern bis zum Ende, Rancor mit echter Klasse durch drei Phasen, alle fünf Figuren mit Texturen, Bordereignisse, Krankenbucht, Chronik, Dengar auf Bespin. Auf v2.87 vier davon wiederholt.
Nicht gesehen: die echten Zielkarten (ausser Bespin), das echte Rancor-Modell, die Duelle ohne Spieler (Szenen du1, du2).

## Offen
Stimmen für die neuen Sätze. Joel 30.12. 17:01: Bespin-Auftrag von BX "echt gut". Schuss lässt sich auf seiner Station nicht rekrutieren (Thread "Testfehler beheben").
