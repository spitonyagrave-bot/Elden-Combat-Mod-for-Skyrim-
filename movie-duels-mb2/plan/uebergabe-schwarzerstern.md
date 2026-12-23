# Uebergabe "Projekt Schwarzer Stern" (Probe Opus 5.6, 23.12.2026)
Branch claude/project-thread-89fw9t, enthaelt v2.62b (713f3ff). Paket: pakete/OpenWorld-Schwarzer-Stern.zip. Eigene pk3: spieldateien/zzz_OpenWorld_SchwarzerStern.pk3.
JOEL NICHT VERRATEN, was in der Station passiert (Ueberraschung), bis er sie gespielt hat.

## Was es ist
- Karte ow_schwarzerstern (Schlund, Kessel), nur eigene Texturen (Schalter ow_ss), eigener Himmel, 13 Raeume. Modelle sind in die bsp gebacken.
- Spielcode nur in code/game/g_openworld_schwarzerstern.inc/.h (OWX_), HUD-Teil in cgame. Rest sind kleine Haken (Schaden, Dialogbefehle, Holonetz, Reise, Sternkarte).
- Dialoge: wip/schwarzerstern/daten/openworld/dialoge_stern.txt, pruefen mit dialogpruefung.py.
- Dauerwerte in OWS_GetWert: stern_auge (3 = Station gehoert dem Spieler), stern_rekord. ow_stern_erinnern 1 = Station noch einmal von vorn.
- Fehlt die pk3, verschwinden Holonetz-Eintrag und Ort auf der Sternkarte (v33, wip/sternkarte-v33).

## In einen neueren Stand uebernehmen (v2.63)
- git merge claude/project-thread-89fw9t. Konflikte nur in openworld-u8.patch und den gebauten DLLs. Am einfachsten: beide Patches je auf die Update-8-Quelle legen, dort als Commits rebasen, Patch neu schreiben (testspiel/neu.sh macht genau das).
- Sternkarte: Tabelle g_openworld_sternkarte.inc hat den Ort "schlund" (v33). Neue Karte aus daten.py bauen.

## Bauen
- bau.sh = Karte (q3map2 aus netradiant-custom, -game ja). Beste Fassung: SAMPLE=16, vis voll, light -fast -samples 2 -bounce 1 -shade -patchshadows, etwa 4 Minuten. Nur Entities geaendert: q3map2 -onlyents.
- bilder.sh + testspiel/bilderpunkte = Bilder aller Raeume. paket.sh BASE DLL DATEN.pk3 ZIEL = Paket mit Zweierpotenz-Pruefung.

## Testspiel ohne Joels Spieldateien (sehr nuetzlich)
- testspiel/: echte Engine und echter Mod-Code unter Linux mit Platzhalter-Figuren (stub.py, font.py). lauf.sh SEKUNDEN SKRIPT spielt ein Konsolen-Skript ab und macht Bilder. testlauf.patch nur fuer den Test, nie ausliefern.
- Testbefehle auf der Karte: ow_stern status | wachen | tu N | wort WORT | treffer N | sterben | key | auge.

## Regeln fuer Wegpunkte (alle hier gemessen)
- Verbindungen nur ueber target, target2, target3, target4. Spawnflag 1, sonst fliegt ein Punkt in einer geschlossenen Tuer raus.
- Tueren: je ein Punkt davor und dahinter (52 vom Blatt), direkt verbunden, keiner im Tuerblatt. Beide Blaetter brauchen dasselbe "team".
- Kein Punkt direkt an der Wand oder an einem Pfeiler: das Spiel findet ihn zu eng, er bleibt allein und die Wache steht.
- point_combat sparsam, je mit drei Wegpunkten verbunden.

## Geprueft
Im echten Mod-Code hier: Ankunft, Tueren, Runden, Entdecken, Alarm, Nachruecken, Uniform, Freigaben, Zellen, Aufzug, Endkampf, Flucht, beide Enden, Tod und Wiedereinstieg, Endkarte, zweiter Besuch, Speichern und Laden. Nicht hier pruefbar: echte Figuren, Animationen, Originalklaenge.
