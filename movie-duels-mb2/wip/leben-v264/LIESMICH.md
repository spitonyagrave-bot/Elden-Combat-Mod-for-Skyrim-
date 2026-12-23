# Leben je Rolle: angefangener Stand (pausiert 23.12.2026)
Basis: v2.62 (Branch claude/project-thread-bvro31, eac3173). NICHT eingebaut: openworld-u8.patch ist unverändert, es gibt keine DLL davon.
- `g_openworld_leben.inc`: neue Datei (OWLE_), Kopfkommentar erklärt alles. `leben-angefangen.patch`: diese Datei plus die Anschlüsse,
  auf den Quellcode von v2.62 (2ee6492 + mb2-u8.patch + openworld-u8.patch) anzuwenden.
- NOCH NICHT KOMPILIERT. Der lokale Prüflauf brach ab, weil der Include-Pfad auf code/cgame und code/game fehlte; er sagt nichts über den Code.
- Bekannt: OWLE_Eigene und OWLE_QuestFertig erwarten die Missionen als rm_ROLLE7 und rm_ROLLE8 (rm_exil1 bis 5 gibt es schon).
  OWLE_Bewohner passt in dieser Form nur auf duel_jt_garden, duel_dantooine_enclave, ffa_ns_hideout, duel_korriban_sith_academy.
- Es fehlen: leben.txt, quests_leben.txt, Dialoge (lb_*, lbw_*, Holonetz-Menü), Szenen, Nima in der Crew, Crew erkennt die Rolle.
- Plan und Missionsentwürfe: /mnt/project-files/whiteboard/Plan-Leben-je-Rolle.md
