# Übergabe: Zivilisten-Pack v1 (23.12.2026)
Branch claude/project-thread-7vug2v, enthält v2.61. Paket: pakete/OpenWorld-Zivilisten-Pack-v1.zip. Daten: spieldateien/zzz_OpenWorld_Zivilisten.pk3 (eigene pk3, zzz_OpenWorld.pk3 ist unverändert v2.61).

## Inhalt
- 66 Aliens `ow_z_KOPF_1..4|s|h` (1 Bürger, 2 Reisender, 3 Arbeiter, 4 wohlhabend, s Söldner, h Hutten-Schurke). KOPF = aqualish bith trandoshan duros gotal advozse morseerian snivvian talz arcona kubaz.
- 20 Menschen in 8 Arten: adel_m/f, beamter_m, kauffrau_f, schlaeger_m, schmugglerin_f, dock_m, unterwelt_f (Modelle jedi_hm/jedi_hf des Grundspiels, dreiteilige Skins, Kleidung über customRGBA).
- 4 Tänzerinnen `ow_z_tanz_1..4` (jedi_tf). Bekleidet, keine sexuellen Szenen: das ist eine feste Regel.

## Technik
- `openworld/zivil/KARTE.txt` wird nach der normalen Liste geladen (nicht im Raumhafen, nicht im HQ). `zufall N` = N zufällige der folgenden npc-Zeilen, bei jedem Laden neu. `zufall 0` beendet den Block.
- `openworld/ensembles_zivil.txt` = vierte Szenendatei. Mehrere `typen`-Zeilen gleichen Namens: eine wird ausgelost. Grenzen: 128 typen, 176 prefabs (71 und 137 belegt).
- `openworld/dialoge_zivil.txt` = dritte Dialogdatei (kein einfuegen/ersetzen).
- Pose `tanz`: OWES_Tanzt (g_openworld_ensemble.inc) + CG_OwTanz (cg_players.cpp) legt 16 Knochenwinkel über BOTH_STAND1, 4 Stile, blendet beim Ansprechen aus.
- OW_NpcExists prüft für `ow_z_` auch Modell und Skins, sonst greift der Ersatz nach `|`.
- Namen über dem Kopf kommen bei `ow_z_` aus fullName.
- Tanzszenen: z_tanz_cantina(_wand), z_tanz_hutt_1/2(w). Weitere: z_adel_runde, z_kauffrau, z_schlaeger_ecke, z_schmugglerin, z_dock_pause.

## Werkzeuge (wip/zivilisten-v1/tools)
mk.py schreibt GLM (Köpfe umsetzen), bake.py färbt Texturen, build.py baut Skins und Shader, daten.py schreibt NPCs, Listen, Szenen, Dialoge, check_zivil.py prüft sie, ren.py/prev.py/bild.py zeichnen Vorschaubilder ohne Spiel, tanz.py simuliert den Tanz. Pfade zeigen auf /tmp, Eingabe sind die Archive AlienHeads und Kubaz in /mnt/project-files.

## Nicht gesehen
- Wie die Kleiderteile von jedi_hm, jedi_hf, jedi_tf aussehen (Grundspiel-Dateien liegen hier nicht). Kombinationen für Tänzerinnen stammen aus der Figurentabelle von Movie Duels. Tausch nur in ow_zivil.npc, Zeile customSkin.
- Tanz nur auf einem Vorschau-Skelett geprüft, nicht im Spiel. Plätze der Szenen sucht die Automatik.
