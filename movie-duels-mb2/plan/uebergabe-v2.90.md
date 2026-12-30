# Übergabe v2.90 „Selbst fliegen“ (30.12.2026)
Branch claude/project-thread-7i2kqd, enthält v2.82 bis v2.87b und v2.89 (Branch whnnf3, Code und Daten). v2.88 fehlt noch: wer danach liefert, mergt diesen Branch ein (eine DLL). Paket pakete/OpenWorld-v2.90-Selbst-fliegen.zip braucht nur v2.87. God-Prompts: kernloop, spec, level mit rockstar.

## Was es ist
- **Kern**: ansehen, springen, landen. 10 Sekunden Flug, 1 Entscheidung (Funk), 1 Ankunft. Die Sternkarte bleibt der erste Weg.
- **Coruscant**: Jäger wartet auf jeder Coruscant-Karte neben dem Ankunftsort (`OWCF_JaegerPlatz`: freier Platz unter offenem Himmel, sonst direkt am Ankunftsort). Mehrere Türen je Plattform. Aufträge Coruscant nach Coruscant laufen über `OWCF_Reise`, Ziel am Himmel, Zweitfeuer = Autopilot. Über z 8200 „Ins All“.
- **All**: Karte ow_weltall, ein leerer Himmel. Der Spieler steht fest im Ursprung, Schiff und Dinge rechnen in double. 29 Welten und Stationen aus openworld/weltall.txt, Landeplätze aus der Sternkarte (nur installierte Karten).
- **Ereignisse** (WW_Beginnen, 1 bis 7): Notruf, Kontrolle, Eskorte, Piraten, Treibgut, Schmuggel, Schlacht. Erste Runde in fester Folge (Wert ww_erst), danach Zufall. Seiten nach Ära und eigener Seite.
- Hülle 0: Schlepper, kein Tod, kein Verlust.

## Dateien
- Code: g_openworld_weltall.h, g_openworld_weltall.inc (Spiel), g_openworld_weltall_hud.inc (Bild), Haken in coruscant.inc, tueren.inc, film.inc, galaxis.inc, heimweg.inc, quest.cpp, cg_weapons.cpp.
- Karten und Modelle: wip/weltall/bau.sh BASIS (Karte, Himmel), schiffe.py (Schiffe, Planeten), wip/coruscant/karte.py. Pakete: wip/v290-fliegen/tools/karten.py WA CO ZIEL, mach.sh (Daten), paket.sh DLL KARTEN.
- Daten: wip/v290-fliegen/quelle (tueren, weltall, neu).
- Testspiel: wip/v287-tempel/testspiel/sync.sh, dann wip/v276/tools/t.sh.

## Testbefehle
`ow_ww hin WELT [Abstand]`, `ow_ww taste VOR SCHUB FEUER USE`, `ow_ww blick WELT`, `ow_ww ereignis N`, `ow_ww auto`, `ow_ww still`, `ow_ww treffer N`, `ow_ww wo` (Karte, Ort, Türen), `ow_ww spaeter "BEFEHLE"` (nach einem Kartenwechsel). `ow_cf pruef` (Bahnen frei?).

## Geprüft im Testspiel
Flug, Schub, Hyperraum, Cockpit, alle sieben Ereignisse gestartet, Notruf, Kontrolle, Piraten, Schlacht mit Ausgang, Schlepper. Wege: Steuer im Schiff hin und zurück, Knopf „Selbst fliegen“, All nach Coruscant und in den Senat, Coruscant ins All, Unterwelt und zurück auf dieselbe Plattform, Auftrag mit Ziel und Autopilot. 85 Verkehrsbahnen frei. Endfassung der beiden Karten-pk3 in einem Ordner ohne lose Dateien gesehen.
**Nicht gesehen** (Karten fehlen hier): Landen auf Heights, oberen Ebenen, Landeplattform, Dex, Werken und auf anderen Planeten; Ausgang von Schmuggel und Treibgut; Joels echte Figuren und Texturen im Schiff.

## Fallen
- `va()` nie über andere Aufrufe hinweg halten: Der Kartenwechsel beim Landen blieb dadurch aus, das Bild wurde nur schwarz. WW_Wechsel nimmt jetzt eine Kopie.
- Q_irand höchstens 32768 breit: Sekunden würfeln, dann mal 1000.
- Planeten zeichnen bei `sort` nach Entfernung und Schale (WWH_SCHALE bis WWH_RAND), sonst verdecken sie Schiffe.
- Frachter und Jäger weichen der nächsten Welt aus, sonst endet die Eskorte im Planeten.
- Funkzeilen kürzen die vorige, sie reden nicht ineinander.

## Offen
- Modelldatei der YT-2000 von aussen von Joel, jetzt eigenes Modell (schiffe.py, kanzel.md3 fürs Cockpit).
- Nur Idee: eigenes Zuhause, Speeder-Auswahl, Order-66-Stadt, Soundpack.
