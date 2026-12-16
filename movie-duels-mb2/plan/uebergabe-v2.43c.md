# Übergabe v2.43c (16.12.2026, ~12:45 Zürich) – für den neuen Missions-/Kampagnen-Thread

## Code und Builds
- Repo spitonyagrave-bot/elden-combat-mod-for-skyrim-, Branch **claude/project-thread-qqxqu2**.
- Letzter geprüfter Code 2af1db6, DLL 05ae094 (im Paket v2.43c). Danach f75edda: mb2-u8.patch = MB2 v44 aus Branch oc3iic (8dbb3f6), noch NICHT mit openworld gebaut (Kampf-Thread hat geprüft: openworld-u8.patch geht drüber).
- Quellbaum neu aufbauen: MovieDuels-SJE-SP-Rend2 @2ee6492 klonen, mb2-u8.patch anwenden, committen + Tag mb2base, openworld-u8.patch anwenden. Patch neu: `git add -A && git diff --cached mb2base -- code`.
  Achtung: mb2base lokal war MB2 alt; openworld-Patch berührt wp_saber_mb2/bg_pmove/bg_panimate nicht, daher passt er auf jede MB2-Version.
- CI: workflow md-mb2.yml per dispatch auf den Branch; DLL landet in movie-duels-mb2/build-u8/. MSVC: kein `extern` in anonymen Namespaces (Linkfehler).
- Prüfwerkzeuge: tools/pow2check.py, Sicherungs-Bats (sicherung-vorlage/). Jedes Paket: Sicherung + Zweierpotenz-Prüfung.

## Geliefert heute (alle UNGETESTET außer wo vermerkt)
- v2.42d Holonetz (Taste H): Droide als Holo auf Pad mittig über der Box, Kopf im Rahmen links, Nachrichten als 3 Berichte mit KI-Stimme.
- v2.42e Mission 1 Korriban "Das Flüstern im Tal" (`ow_mission sith1`). Joel hat sie GESPIELT: "sehr geil". Zwei Fehler gemeldet, beide in v2.43c behoben:
  1. Spieler fehlte in Zwischensequenzen: Ursache im Code (CG_Player zeichnet Client 0 nicht bei in_camera). Fix OWZ_SpielerZeigen.
  2. Fünfter Bruder lag tot bei "Entscheide über sein Schicksal", danach ging nichts: jetzt FL_UNDYING im Szenen-Duell, danach kniet er (BOTH_KNEES1, Godmode, eingefroren) bis stirbt/abgang. Rettung alter Stand: `ow_mission sith1`.
- v2.43c Weltszenen NUR an festen Schauplätzen (Joel: Zufallsorte killen Immersion): openworld/schauplaetze.txt (20 Plätze auf 7 Karten an gemessenen "ort"-Punkten), Konsole `ow_schauplatz fest|raub|ruhig [radius]` schreibt schauplaetze_eigene.txt.
  Leute stehen schon da (gesetzt bei 900–2600 Abstand außer Sicht), Szene beim Betreten (Radius) + Sicht, 1–3 Plätze scharf pro Besuch, Ruhe 2 Reisen. Plan: plan/expertenrunde-weltszenen-schauplaetze.md.
  Code: code/game/g_openworld_welt.inc (Kopie wip/), Daten wip/welt/gen_welt.py (24 Szenen, Dialoge welt_fest, welt_fest_zivil, welt_raub).
- Pakete: movie-duels-openworld/raven/OpenWorld-v2.42d-Holonetz.zip, -v2.42e-Korriban.zip, -v2.43c-Schauplaetze.zip (aktuell, enthält alles).

## Offene Punkte
- Stimmen fehlen: 4 Korriban-Sätze (sz_sz_k_grau_4, sz_sz_k_epilog_1/3/4) + alle Weltszenen. Gemini TTS Free-Tier = 10 Anfragen/Tag/Modell; OpenRouter-Audio = 402 (kein Guthaben). Skript: wip/raven/mission1/gen_k.py (`TTS=1`). NIE Stil-Anweisungen in den TTS-Text.
- Dialog-Kamera bei kniendem Bruder zielt auf Stehhöhe (Vermutung, ungetestet).
- Sternkarte-Knopf für ow_mission fehlt noch (Sternkarte bleibt v24). Missionen rm_sith2/rm_sith3 nicht gebaut.
- Schauplätze: feste Kamera pro Platz, Requisiten, mehr Plätze (CoruscantStreets, Missionskarten).

## Joels Auftrag für den neuen Thread (16.12. 09:35, wörtlich im Thread "Korriban-Mission wie Raven bauen")
5 Kampagnen à 5 Missionen: Klonkriege als Jedi, Klonkriege als Sith, Jedi im Exil im Imperium, Klon, Sith im Imperium mit Sturmtruppen.
Jede Mission ohne Mängel: geiles Leveldesign, Storytelling, gute Entscheidungsmomente.
Ablauf: Internet-Recherche wie gute Quests funktionieren -> Expertenrunde (Lore, Technik, Leveldesign …) -> alle Level in EINEM Paket.
Paket nur senden, wenn wirklich sicher, dass es gut ist.
Vorlage: Korriban (quests_raven.txt, rm_sith1_stationen.txt, szenen, dialog) + Bauplan plan/uebergabe-v2.42-raven.md.

## Regeln (Joel)
- Kurz, Deutsch, kein Code. Nie Vermutung als Ursache. Jedes Paket mit Sicherung, Bilder Zweierpotenz, keine harten Resets.
- ow_mission ändert nie ow_aera/ow_fraktion. Wenige NPCs (max 4 gleichzeitig in Missionen), keine Söldnerhorden.
- Große Bausteine am Stück bauen, Annahmen nennen statt warten. 10/10-Check am Ende.
- Neuer Thread pro großem Arbeitspaket (Missionen), aber nicht für Kleinkram. Nach jeder Arbeit das Whiteboard (plan/vision-snapshot.md) aktualisieren und bei Vergessen darauf zurückkommen.
- 16.12. 00:32: mb2-u8.patch im Branch = MB2 v46 (oc3iic 1409227, enthält 9mkguq v2.46b, MB2-Parade).
