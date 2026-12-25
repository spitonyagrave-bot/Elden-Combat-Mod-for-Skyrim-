# Stimmen je Satz (v2.72s, 25.12.2026)
Branch claude/project-thread-4u0hbx, baut auf v2.72 (1hnn0l). Eingebaut mit wip/stimmen/tools/einbau.py: das Skript läuft auch auf einem neueren openworld-u8.patch, solange die Stellen dort gleich sind (statt Merge).
- Neu in g_openworld_holo.inc: OWST_Such, OWST_Sprich. Aufrufe: OWSD_Sag und Gruppenbox (Gespräche, Reaktionen, Rufe), Dialogbox (vor OW_HoloOnNode), OWCH_Nein, Gedanken im Gespräch, Crew-Sprüche mit Antwort.
- Text bleibt so lange stehen wie die Stimme, der Gesprächspartner antwortet erst danach.
- Liste und Einpacken: wip/stimmen. Im Spiel hat das noch niemand gehört.
- Aliens: einbau2.py, sound/ow_stimme/alien/ART_K_N.mp3, 60 Clips mit Lautschrift (wip/stimmen/Alien-Sprachen.txt), Vorrang vor den deutschen Clips, ausser bei Zamba.
- Nicht dabei: Szenen (haben eigene Namen sz_SZENE_N.mp3), Sprüche der Crew im Gespräch (begleiter.txt "rede"), Holonetz-Meldungen.

Joels Wahl (25.12.2026): Effekt BLECH in wip/stimmen/tools/einpacken.py (Hörprobe ab Sekunde 15) gilt fest für Protokolldroiden und Holonetz. Holonetz-Clips unter der Stimme HOLONETZ führen.

Blöcke (25.12.2026, Joels Idee): mehrere Sätze je Aufnahme mit `[pause 2s]` (Pausenzeichen von debpalash/VoiceStudio, höchstens 10 s). `bloecke.py` baut 163 Textdateien und `bloecke.csv`. Ablauf mit Joels Aufnahmen: `tools/schneiden.py bloecke.csv Aufnahmen Clips`, dann einzeln neu erzeugte Clips (KLON_012.wav) darüberkopieren, dann `tools/einpacken.py`. Unsichere Blöcke werden gemeldet und nicht geschnitten. Die Blockeinteilung nicht neu bauen, solange Aufnahmen unterwegs sind.

Rauer Klang (25.12.2026): `rau(1)` und `rau(2)` in tools/einpacken.py, je Stimme über RAUH einschalten. Hörprobe: stimmen/Hoerprobe-rau.mp3. Joel wählt noch.

Bethesda-Methode (Joel, 25.12.2026): sechs Sprecher für 51 Rollen, Tonhöhe je Rolle in `wip/stimmen/sprecher.py`, einpacken.py wendet sie an. Blockeinteilung unverändert, Paket stimmen/Stimmen-Runde-1-Sprecher.zip.

Klon-Vorlagen: `tools/vorlagen.py` (Gemini TTS, künstliche Stimmen, Tageslimit), Ergebnis stimmen/Klon-Vorlagen.zip. Joel wählt je Sprecher eine.

Erste Aufnahme (25.12.2026): PURGE-1_N01, trocken in stimmen/aufnahmen/. Purge-Helm `purge()` in einpacken.py nach Joels Vorbild eingemessen. schneiden.py entfernt die kurzen Vorlaute der geklonten Stimme (`vorlaut`). Offen: Joel wählt Fassung A (Stimme unverändert) oder B (PURGE-1 auf 0,82, so steht es in sprecher.py).

Purge Trooper fertig (25.12.2026): 31 Sätze, Joels Wahl Fassung A mit 14 dB Verzerrung, Gedanken zusätzlich mit Hall. `tools/paket.py` ergänzt das bisherige spieldateien/zzz_OpenWorld_Stimmen.pk3 um die neuen Clips (nie lose mp3 aus dem Projektordner nehmen, dort kommen Kopfdaten dazu) (braucht v2.74 oder v2.73).

Gedanken-Hall (Joels Regel, 25.12.2026): `gedanke()` in einpacken.py, automatisch für jede Zeile der Art Gedanke, nach Helm oder anderem Klang. Erste Fassung (-4 dB) war Joel viel zu stark, man verstand kaum etwas. Jetzt Stufe 1 (-15 dB, 0,8 s) oder 2 (-10 dB, 1,2 s) in HALL, eingebaut ist 1, Joels Wahl offen.
