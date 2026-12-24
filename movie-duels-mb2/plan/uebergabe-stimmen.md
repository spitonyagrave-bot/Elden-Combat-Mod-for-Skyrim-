# Stimmen je Satz (v2.72s, 25.12.2026)
Branch claude/project-thread-4u0hbx, baut auf v2.72 (1hnn0l). Eingebaut mit wip/stimmen/tools/einbau.py: das Skript läuft auch auf einem neueren openworld-u8.patch, solange die Stellen dort gleich sind (statt Merge).
- Neu in g_openworld_holo.inc: OWST_Such, OWST_Sprich. Aufrufe: OWSD_Sag und Gruppenbox (Gespräche, Reaktionen, Rufe), Dialogbox (vor OW_HoloOnNode), OWCH_Nein, Gedanken im Gespräch, Crew-Sprüche mit Antwort.
- Text bleibt so lange stehen wie die Stimme, der Gesprächspartner antwortet erst danach.
- Liste und Einpacken: wip/stimmen. Im Spiel hat das noch niemand gehört.
- Aliens: einbau2.py, sound/ow_stimme/alien/ART_K_N.mp3, 60 Clips mit Lautschrift (wip/stimmen/Alien-Sprachen.txt), Vorrang vor den deutschen Clips, ausser bei Zamba.
- Nicht dabei: Szenen (haben eigene Namen sz_SZENE_N.mp3), Sprüche der Crew im Gespräch (begleiter.txt "rede"), Holonetz-Meldungen.

Joels Wahl (25.12.2026): Effekt BLECH in wip/stimmen/tools/einpacken.py (Hörprobe ab Sekunde 15) gilt fest für Protokolldroiden und Holonetz. Holonetz-Clips unter der Stimme HOLONETZ führen.
