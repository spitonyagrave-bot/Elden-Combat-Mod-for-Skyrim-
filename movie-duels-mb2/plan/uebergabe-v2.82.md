# Übergabe v2.82 "Neue Machtkräfte" (Paket B, 30.12.2026)
Branch claude/project-thread-foc6ui, enthält v2.81 (Lebendige Galaxis) und v2.80b. God-Prompts: spec, danach spielgefuehl. Offen nebenher: Jedi-Tempel Teil 2 (zliefa), muss diesen Stand einmergen.

## Bauen und prüfen
`wip/v285/tools/mach.sh` (SCHNELL=1 nur /tmp/pk), Paket `wip/v285/tools/paket.sh DLL`, Testspiel `wip/v285/testspiel/sync.sh`, dann `zwei.sh SEK cfg...` (K=mp/ffa_korac).
Vorgänger-Daten zzz_OpenWorld-v2.81.pk3, neue zzz_OpenWorld-v2.82.pk3. check76 zeigt 43 "befehl?" mehr als v2.81: das alte Prüfskript kennt die Dialogtaten `macht` und `kampfwerkstatt` nicht.

## Code
- `ow_macht.h` (Zustand, Schnittstelle), `g_openworld_macht.inc` (Logik, Finisher, Übungsgegner), `g_openworld_macht_bild.inc` (Zeichnen, Symbole, Hinweis im Bild), Seite "Machtkraft" in g_openworld_werkstatt.inc.
- Die sieben sind KEINE Engine-Kräfte: Nummern 100 bis 106 im Auswahlrad, NUM_FORCE_POWERS und Spielstand-Aufbau unverändert, alte Spielstände laden. Stufe je Charakter als Wert `mk_<wort>` (schrei sturm mahl feld qual seuche medit).
- Werte: owmt_kraft[] plus Prozent-Regler. Neue Dialogtat `macht WORT STUFE`, neues Druck-Wort `kraft=WORT:STUFE` (leiht die Kraft für die Prüfung, bevor sie gelernt ist).
- Lehrerfarbe: Figuren `mkg_...` rotes Licht, `mkb_...` blaues Licht (OWMP_GeistFarbe). Konsole: `ow_macht WORT STUFE | alle N | los WORT | aus | status`.
- Falle: `extern void CG_...` nie im namenlosen namespace deklarieren (Linker), steht jetzt in ow_macht.h.

## Daten
- `wip/v285/daten/lehre.txt` = alle 21 Lehrstunden (SPOILER), `bau.py` macht daraus quests_macht.txt, druck, Gespräche, wege.txt, die Holonetz-Seiten m_neu und m_lehre und die Zeile `neu 2.82` in netz.txt. Nächste Lieferung: m_neu und diese Zeile anpassen.
- Bilder und Klänge werden erzeugt: `tools/bilder.py`, `tools/klang.py`.

## Im Testspiel gesehen (Ersatzfiguren, nicht Joels Spiel)
Alle sieben Kräfte, alle sieben Finisher, Werkstatt-Seite mit Übungsgegnern, alle 21 Lehrstunden bis zum Lernen beim Lehrer. Dabei standen alle auf der Korriban-Karte, die anderen Karten fehlen im Testspiel.
Nicht gesehen: echte Figurenmodelle, die Plätze auf den 11 anderen Karten, Klänge mit dem Ohr, Stimmen (für die neuen Sätze gibt es keine).

## Annahmen
- Sidious und Bastila erscheinen als blaues Licht, die Sith-Geister als rotes. Lehrerin der Qual ist die Siebte Schwester (Rebels, Ära Imperium).
- Die Zuordnung Kraft zu Lehrer ist unser Vorschlag, die Kräfte selbst sind Legends. Erfundene Figuren: Orsa, Gask, Dorbo, Tarn, Vull, Ses, Marr Osk, Dess Korro, Tevik, Teo Marsk, Brann, Sorrok, Tolk, Issa Rell, Jorra, Bran, Zeth, Senn, Ilo, Asha Vael.
- Klone nehmen die Lehrstunden nicht an.
