# Übergabe v2.91 „Begegnungen und Tutaminis“ (30.12.2026)
Branch claude/project-thread-s5inhh, enthält v2.82 bis v2.87b, v2.89 (whnnf3) und v2.90 (7i2kqd, Stand 614dcf4). Hiess in der Planung v2.88. Paket pakete/OpenWorld-v2.91-Begegnungen-und-Tutaminis.zip braucht nur v2.87. God-Prompts: debug, spielgefuehl, weltszene.

## Bauen
1. Code: openworld-u8.patch, Windows-DLL über md-mb2.yml.
2. Daten: `wip/v288-fehler/tools/mach.sh` = v2.87b, dann bau89.py, bau90.py, daten.py. Ergebnis /tmp/pk und /tmp/neu.pk3.
3. Coruscant: `wip/coruscant/bau.sh BASIS -fast -samples 2`, dann `wip/v288-fehler/tools/coruscant_pk3.py`. Danach `ow_cf pruef` = 0 blockiert.
4. `wip/v288-fehler/tools/paket.sh DLL` (NURTEST=1 packt nichts).

## Fehler: Ursache und Lösung
- **Schacht 1313:** Die Innenwand sieht man nur von innen, von der Stadt aus war der Schacht eine Glasröhre. Jetzt Aussenwand mit Stockwerken, Lichtkanten und Pfeilern, der Boden ist rund ausgeschnitten.
- **Kubaz:** Dem Modell alien_merc fehlte die Standard-Skin. Eigene model_default.skin im pk3.
- **Schuss:** zwei Ursachen. Das Todesfeld (trigger_space) draussen, dort setzt der Mod niemanden mehr hin und der Spieler stirbt dort nicht. Und das Missionsziel konnte erscheinen, bevor das Level gebaut war, die Marke zeigte dann auf das Ende des Weges, die Figur stand am Anfang: `OWL_ZuFrueh` nimmt sie weg und setzt sie ans Ende.
- **Hyperraum:** Das Bild kommt nur noch bei Kartenwahl auf dem Schiff (`klick`), sonst nur der Klang.

## Tutaminis
Achte Kraft im Rad, drei Stufen, Lehrer Yodas Holocron (mktuta1 bis 3). Regler: Kampf-Werkstatt, Seite Machtkraft. Lehrstunden in wip/v288-fehler/daten/lehre.txt.

## Begegnungen
- Daten: openworld/begegnungen.txt (typ, heisst, gruppe, aera, nur, nicht, moral, wert, ohne, ruf, egal, egaltat, dialog, rennt) und `folge` für das Nachspiel. Gespräche in begegnungen_dialoge.txt. Prüfen: check88.py. Neue Begegnung = nur Text.
- Code: g_openworld_begegnung.inc. Sperren wie die Weltszenen (OWW_SperrGrund), `ow_ereignisse 0` schaltet sie aus. Konsole: `ow_bg NAME`, `ow_bg stand`.
- Fallen: Die Karten haben kein eigenes Wegenetz, die Figur läuft über das Laufnetz des Mods (höchstens 350 Einheiten je Ziel). Nach 0,7 s Stau drängt sie sich durch, ungesehen wird sie nach 3,5 s ein Stück versetzt, nach 6 s gibt sie auf.

## Geprüft im Testspiel (Ersatzfiguren, Bespin-Karte, nach dem Zusammenführen noch einmal)
Begegnung kommt an und redet, Tutaminis fängt und schlägt zurück, Ragdoll fällt, Weltraum mit Notruf, Coruscant 0 blockierte Stellen, Schachtwand in sieben Bildern, Schuss bis in die Crew, Kubaz vorher und nachher.
**Nicht gesehen:** Begegnungen in Festung, Tempel und auf Klon- und Droidenkarten (fehlen hier), der von selbst startende Zeitplan, „weitergehen“, die Lehrstunden bis zum letzten Satz, Finisher von Tutaminis, Landung nach dem stillen Hyperraum.
