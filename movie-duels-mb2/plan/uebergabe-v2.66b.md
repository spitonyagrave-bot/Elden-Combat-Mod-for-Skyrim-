# Übergabe v2.66b „Lebendige Bars, Cantinas und Läden“
Stand 23.12.2026. Branch claude/project-thread-165rjb, enthält v2.66. Neue Arbeit davon abzweigen.
Paket: pakete/OpenWorld-v2.66b-Lebendige-Bars-und-Laeden.zip. Daten: spieldateien/zzz_OpenWorld-v2.66b.pk3.

## Was neu ist
- g_openworld_theken.inc: liest openworld/theken.txt (Karte, Mitte der Vorderkante, Boden, Blickrichtung zum Gast, Länge, bar/laden), sucht die Kante mit einem Strahl, lost Szenen (ow_theken_alt = letzte 12), höchstens 5 je Karte. Zeilen „markt GRUPPE N“: Marktstände für Karten ohne Theke.
- ensembles_theken.txt: 39 Szenen (th_b_ Bar, th_l_ Laden, mk_ Markt). x = weg von der Theke, y = entlang. rolle=wirt = hinter der Theke.
- g_openworld_vorschau.inc: Hologramm-Vorschau. Shader shaders/ow_vorschau.shader (blau/rot).
- g_openworld_ensemble.inc: OWES_Stand (sichtbarer Boden, kein Möbel im Körper), OWES_RechneAlle (alle oder keiner), OWES_Ausweichen (Passant im Weg), OWES_BandWartet, Kartenszenen weichen eigenen Szenen.

## Gemessene Ursachen der alten Fehler
- 9 Versuche mit der Band: 1 abgelehnt, von 8 nur 4 mit allen drei Bith. Figuren ohne Platz wurden stumm weggelassen.
- tatooine_rpg: zwei Figuren 24 Einheiten in der Luft (unsichtbare Kollision galt als Boden).
- Fehlende Gäste: immer stand ein Passant am Platz (Protokoll ow_debug 1, „fehlt (im Weg: …)“).
- Tatooine-Aussenposten: Gäste auf Hockern und Theke, weil 40 Einheiten Höhenunterschied erlaubt waren (jetzt 20) und Hocker keine Füllung haben.
Nicht belegt: wer die „2 komischen Dudes“ bei Joel waren.

## Prüfen
- wip/v266b/tools/check66b.py (0 Fehler), packen.py ALT NEU, wip/v264/tools/check_shader.py.
- Testspiel: wip/v266b/testspiel (los.sh, szb.sh; w1/w2.cfg = setzen, speichern, laden; m.cfg = über das Menü). cg_draw2D wird gespeichert, für das HUD wieder auf 1 stellen.

## Offen
- Nicht beurteilbar (Bilder schwarz oder rot, Ersatz-Texturen): alzoc3, cavrilhu, venator, rpg_rift. Falls dort eine Theke ist: eine Zeile in theken.txt.
- SJC_JKG_PREVIEW: Fellhändler ohne klare Theke, nicht aufgenommen.

## Annahmen (von Joel nicht beantwortet)
Bis 8 Figuren je Szene, höchstens 5 Theken-Szenen je Besuch, höchstens 26 Szenen-Figuren gleichzeitig.
