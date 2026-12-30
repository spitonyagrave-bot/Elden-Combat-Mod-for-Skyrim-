# Übergabe v2.86 "Reisen und Testfehler" (30.12.2026)
Branch claude/project-thread-fkhmve, enthält v2.82 bis v2.85 (Crew, Parade, Ragdolls). Wer danach liefert, mergt diesen Branch vorher (es gibt nur eine DLL).

## Regeln, die ab jetzt gelten
- **Reisen**: Jede Reise beginnt auf dem Schiff (yt2000e). `OWF_Reise` macht das selbst. Nur `OWF_Direkt` geht ohne Schiff (Krankenstation, Kontrollpunkt, Spielstand, Türen zwischen verbundenen Karten). Ablauf an Bord: KURS (5 s) -> Sprung -> Flug -> DA. Landen: Rampe oder Holonetz.
- **Kämpfe**: Wer auf den Tod von Gegnern wartet, ruft je Gegner `OWNZ_Weg(pl, n, bleibt, frist)` auf (g_openworld_nachzuegler.inc). Ohne Sicht und Schaden für 25 s holt es ihn heran, beim zweiten Mal zählt er nicht mehr. So kann keine Welle mehr hängen.
- **Einsatz-Dinge**: `OWL_ObjektPasst` prüft Modellkasten, Boden, Platz davor und Erreichbarkeit. Klemmende Dinge rücken nach (level.inc: klemmt/versetzt, druck.inc: DR_SPRENGEN).
- **Übung**: `OW_UebungSchutz` hält den Spieler bei 1 Leben, das Duell endet als verloren. Ausnahme: Art 19 (Kampf auf Leben und Tod) und Duelle in einer laufenden Mission.
- **Lehrstunden** (`mk...N`): starten in fremder Ära ohne Frage als Rückblende. `missionsaera eigene` wird jedes Mal neu gefragt.
- **Sidious**: `OW_SaebelGeben` ersetzt den Blaster. In den Klonkriegen (als Kanzler) trägt er das Schwert verdeckt.

## Bauen und prüfen
`wip/v289/tools/mach.sh` baut /tmp/neu.pk3 aus v2.85 + `wip/v289/daten/bau86.py`. `MENUE=... wip/v289/tools/paket.sh DLL` packt nur geänderte Dateien. Testspiel: `wip/v289/testspiel/sync.sh`, Zusatzbefehle `ow_tf steck|level|halten|dinge|schlag|leben|wer|landen|cmd`.
check76 meldet 242 "Fehler", in v2.85 genau dieselben 242 (alte Prüfregeln). check84 "z_band fehlt": alt und harmlos.

## Im Testspiel gesehen (Ersatzfiguren und Ersatzkarten, nicht Joels Spiel)
Reise mit Schiff, Sprung und Landung; "Stellung halten" mit eingemauerten Gegnern bis zur nächsten Welle; 3 von 3 Dingen abgeschaltet; 211 von 224 Probeplätzen für Dinge gefunden, keiner in einer Wand; tödlicher Treffer im Training (Leben bleibt 1, kein Bacta-Tank); echter Kampf mit tödlichem Treffer (Bacta wie bisher); Machtsturm Stufe 1 im Büro von Anfang bis Schluss, danach steht Darth Sidious mit Schwert da; Machtseuche in fremder Ära; Stufe 2 und 3 des Machtsturms abschnittsweise (Stufe 3 auf einer Ersatzkarte).
Nicht gesehen: die echte Karte ffa_ns_hideout und Mos Eisley, die Körperhaltung der echten Figuren.
