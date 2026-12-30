# Übergabe v2.85 "Lebende Ragdolls" (M47, Ragdoll-Teil von Paket G, 30.12.2026)
Branch claude/project-thread-qzqt46, enthält v2.82, v2.83 (Crew) und v2.84 (Parade). Wer danach liefert, mergt diesen Branch vorher (es gibt nur eine DLL).

**Kein eigenes Paket:** v2.86 (Branch claude/project-thread-fkhmve) hat diesen Stand eingemergt und zuerst geliefert. Ein v2.85-Paket danach würde die DLL zurückdrehen. Weiterbauen auf v2.86 oder neuer.

## Bauen und prüfen
`wip/v288-ragdoll/tools/mach.sh` baut /tmp/neu.pk3 und /tmp/menue.pk3 aus v2.84 + `wip/v288-ragdoll/daten/bau.py`. `wip/v288-ragdoll/tools/paket.sh DLL` packt NUR geänderte Dateien (Joels Regel vom 30.12.). Testspiel: `wip/v288-ragdoll/testspiel/sync.sh`, Szenen aus `szenen.py` (s_*.cfg).
Falle: ein Patch-Stück an der letzten Zeile einer Datei ohne Zeilenende scheitert nur auf Windows. `wip/v267/tools/patchwindows.sh` muss "passt" sagen. Das Prüfskript check84 meldet "z_band fehlt": alt und harmlos, der Dialog liegt in Joels Dateien.

## Code
- `g_openworld_ragdoll.inc` (eigene Physik: 16 starre Teile, Gelenkgrenzen, Muskeln, Kontakte, Hände), eingebunden in g_main.cpp. Schnittstelle `ow_ragdoll.h`. Die Engine-Ragdoll wird nur noch benutzt, wenn der Schalter aus ist.
- Haken: Tod (G_RagDoll), Treffer (g_combat), Bewegung (g_active um Pmove), Bild (cg_players), jeder Tick (g_openworld).
- Schalter `ow_ragdoll_an` (1 = an): Einstellungen Seite 2 über "MB2 Combat" (zzz_MB2_Menue.pk3), Holonetz m_kampf, Dialogtat `kampfart ragdoll 0|1`.
- Regler `ow_rd_*` in mb2_werte[], Werkstatt-Seite 6 "Körper".
- Konsole: `ow_ragdoll an | aus | wirf TEMPO HOCH [ANZAHL] | liste | zeigen 0..3`.
- Fallen: Wurzelmatrix ist um 90° gedreht (schieb += f.y, -f.x). Engine-Glättung beim Messen ausschalten (rd_genau_t). Grosse Figuren werden angehoben (RD_Ort).

## Im Testspiel gesehen (Ersatzfiguren, nicht Joels Spiel)
Wurf, Flug, Landen, Aufstehen von Rücken und Bauch, Tod durch Schuss, Kopfschuss, Treffer im Stehen mit Hand zur Wunde, Griff lebend und tot, Kante mit einer und zwei Händen, andere umwerfen und packen, Treppe, Laden, 12 Körper gleichzeitig (50 bis 180 Mikrosekunden je Körper und Bild), Tod des Spielers, Schalter mitten im Flug, Holonetz-Seiten.
Nicht gesehen: die Menüzeile als Bild (Menü des Testspiels fehlt), echte Figuren und Karten, der Machtgriff aus der Hand des Spielers (nur nachgestellt), rend2.
Vorbild auf JKHub: https://jkhub.org/forums/topic/13223-wip-ragdoll-physics/ (kein Download, kein Quelltext, nichts übernommen).
