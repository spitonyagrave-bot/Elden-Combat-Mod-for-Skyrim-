# Übergabe v2.44: 5 Kampagnen x 5 Missionen (16.12.2026, ~13:50 Zürich)

Alter Thread: "Fünf Missionen pro Kampagne bauen". Joel will in einem NEUEN Thread weitermachen.

## Code und Builds
- Repo spitonyagrave-bot/elden-combat-mod-for-skyrim-, Branch **claude/project-thread-1g3wzo**.
- Code d3f19a6, DLL-Build-Commit 5912a6c (CI md-mb2.yml erfolgreich). mb2-u8.patch = MB2 v45 (aus oc3iic 2c00185).
- Quellbaum: MovieDuels-SJE-SP-Rend2 @2ee6492, mb2-u8.patch committen + Tag mb2base, openworld-u8.patch anwenden.
  Patch neu: git add -A && git diff --cached mb2base -- code. Lokal prüfen: g++ -c (kein extern im anonymen Namespace; nm prüfen).
- Paket: movie-duels-openworld/raven/OpenWorld-v2.44-Kampagnen.zip (DLL, zzz_OpenWorld.pk3, openworld/dialoge.txt,
  Sternkarte-v25, Sicherungs-Bats, LIESMICH). UNGETESTET.

## Was v2.44 kann
- 24 neue Missionen + Korriban: jedi1-5, sithk1-5, exil1-5, klon1-5, sith1-5. Plan: plan/experten-runde-12-kampagnen.md.
- Generator: repo movie-duels-mb2/wip/raven/kampagnen/kampagnen.py -> quests_kampagnen.txt (an quests_raven.txt),
  szenen_kampagnen.txt (an szenen.txt), dialog_kampagnen.txt (an dialoge.txt).
- Motor neu: "mission WORT KARTE" (ow_mission WORT), "missionsaera klonkriege|order66|imperium" (bis 5 Zivilisten der
  Missions-Ära, ow_aera bleibt), Szenenzeile "nur [nicht] wert NAME N | ZEILE", Stationstext "#TYPEN" (Zeuge/Gefangener/
  Schützling-Figur). Grenzen: 256 Szenen, 12288 Zeilen, 192 Quests, 16 Kandidaten pro Karte.
- Folgen: wert <mission>_wahl (Korriban: sith1_grau).
- Sternkarte v25: Seite 12 "Missionen" (25 Knöpfe).
- Weltszenen (v2.43c) sind drin, während Missionen absichtlich aus.
- Motor-Fallen: "alarm"-Stationen und "verbuendet" ohne freund fallen still weg; verbuendet hat kein "fig".

## NEUER BUG (Joel 16.12. 13:48, Korriban zu Ende gespielt, "sonst sehr geil")
- In der Zwischensequenz waren weder Joel (Spieler) noch der Imperator (Holo) zu sehen. Vermutlich Epilog sz_k_epilog
  (Holo Sidious + Spieler) – welche Szene genau und welche Version (v2.43c oder v2.44) ist NICHT geklärt: erst fragen/prüfen.
- Ursache NICHT gefunden. v2.43c hatte einen Fix für den Spieler (OWZ_SpielerZeigen, CG_Player zeichnet Client 0 bei
  in_camera nicht); das reicht offenbar nicht. Holo-Figur unsichtbar ist neu.
- Joel will: Fix für ALLE Szenen, auch die ungetesteten (alle 25 Missionen nutzen "holo" + "kamera spieler/holo").
  Also im Code prüfen: Zeichnen von Spieler und Holo-Figur während Kamera aktiv, Holo-Spawn-Abstand zur Kamera, Blende.

## Offen
- Stimmen für alle v2.44-Missionen + 4 Korriban-Sätze + Weltszenen (Gemini TTS 10/Tag).
- Test-Feedback zu v2.44 (Stationsabstände auf Duellkarten, Modellnamen = Vermutung ok).
- Annahme unbestätigt: "Klon" = eigene Kampagne als Klonkrieger.

## Regeln (Joel)
Kurz, Deutsch, kein Code. Nie Vermutung als Ursache. Jedes Paket mit Sicherungs-Bat, Bilder Zweierpotenz, keine harten
Resets. ow_mission ändert nie ow_aera/ow_fraktion. Max 4 Gegner, keine Söldnerhorden, lore-treu, Ära-NPCs strikt.
Durchgehend bauen, Annahmen nennen. Nach jeder Arbeit Whiteboard (whiteboard/Whiteboard-OpenWorld.md) aktualisieren.
