# Übergabe v2.78 "Kampfgefühl" (29.12.2026)
Mega-Notiz Paket 3: M27 bis M30, M45, M46, D1 bis D6. Branch claude/project-thread-7mz0j1, enthält v2.77. Paket: pakete/OpenWorld-v2.78-Kampfgefuehl.zip. Daten: spieldateien/zzz_OpenWorld-v2.78.pk3 (v2.77 + wip/v280, bauen mit wip/v280/tools/mach.sh, packen mit paket.sh). Menü- und Stimmen-pk3 unverändert. MB2 v42 bis v42d NICHT eingebaut (Joel, 11.12.).

## Code
- wp_saber_mb2.cpp: MB2_ParryMove auch aus Rückführung, Abprall, Zurückschlagen; MB2_AfterBlock hält die Pose mind. 200 ms, perfekt +120 ms. Feder MB2_Prall/Stoss/Schwung (`g_MB2Schwung` 0/1/2), gezeichnet in cg_players.cpp (Brust, Hals, Lende, in Ego 0,4). Puffer MB2_Puffer (`g_MB2Puffer` 250 ms, 0 aus). Entwaffnen `g_MB2DisarmLeicht` 1: perfekter Block + Angriff antippen, 8 s je Gegner; 0 = MB2-Tasten.
- wp_saber.cpp: Parade-Bewegung steht jetzt zuerst (vorher wählte Movie Duels seine eigene). WP_GriffUndBlitz: Griff Stufe 3 + Blitze.
- bg_pmove.cpp ow_griff_wahl: Würgen über "Macht benutzen", dann auf Blitze wechseln, beides bleibt gehalten.
- g_openworld.cpp OW_Entklemmen: Gegner werden nur noch geöffnet, wenn der Spieler in 8 Richtungen gefangen ist; bei Überlappung werden sie seitlich hinausgeschoben.
- g_openworld_schwert.inc: zweites Lichtschwert (`ow_zweitschwert`, `ow_zweit_FIGUR`), Wechselschlag 1,6-fache Blockpunkte innerhalb 1,2 s nach eigenem Block, Pause 8 s.
- Dialog: `kampfart schwung|puffer|entwaffnen N`, `zweitschwert merken|wechseln`, Seiten m_kampf, m_zweit.

## Bewiesene Ursachen
- M46: Der Griff setzt weaponTime 1000, ForceLightning verweigert bei weaponTime > 0.
- M27: OW_Entklemmen (v2.65) nahm Gegnern beim Dagegendrücken die Festigkeit.
- M28: Movie Duels wählte seine Paradebewegung vor der von MB2.
- D5 "Ghosting durch Compiler": Bau-Schalter geprüft (Standard, SSE2, kein fast-math), nichts zu ändern. D6 OpenOJP: Repo nicht gefunden, nichts übernommen.

## Geprüft (Testspiel mit Ersatzfiguren, NICHT Joels Spiel)
Block, perfekter Block, Entwaffnen, Feder klingt in etwa 0,5 s aus, Puffer an und aus, Griff + Blitze direkt und über Schnelltaste, Gegner fest und Überlappung löst sich, Schwertwechsel, beide Holonetz-Seiten samt Schalter, 25 Runden Duell gegen zwei Gegner ohne Absturz. Nicht einzeln gemessen: der Faktor 1,6 des Wechselschlags. Wie die Bewegung mit den echten Movie-Duels-Animationen aussieht, lässt sich hier nicht sehen.

## Fallen
- Windows-Bau strenger: SaberActive() geht nicht auf `const playerState_t`.
- Dialogwort "kampf" gab es schon, darum "kampfart".
- Testspiel (wip/v280/testspiel): leere cfg/menus.txt lassen es hängen; `weapon 1` wählt kein Schwert, `ow_tk waffe` benutzen; Dialoge erst nach `wait 430` und `ow_tmenu geh 45`.

## Offen
- Paket 5 schwache Lauf- und Textmissionen, Elite Squad und Imperium zuerst.
