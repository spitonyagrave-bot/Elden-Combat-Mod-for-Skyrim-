# Übergabe v2.75 "Klare Fehler" (Paket 1 der Mega-Notiz, 29.12.2026)
Branch claude/project-thread-i3zcbo, enthält v2.74b (Stimmen). Paket: pakete/OpenWorld-v2.75-Klare-Fehler.zip. Daten: spieldateien/zzz_OpenWorld-v2.75.pk3, Menü: spieldateien/zzz_MB2_Menue-v2.75.pk3.

## Was wo
- M21/M91: ext_data/npcs/ow_alte.npc (ow_ordan, ow_toren), Skins auf CJP_Custom_01, gemalt mit wip/v278/tools/altemaenner.py. Braucht CJP_Jedi_Customization_01.pk3 im MD-Ordner.
- M24: g_openworld_pult.inc. M42: FxScheduler/FxTemplate (Tint, OwGasNach), g_utils (ow_gas_effekt), Bilder tools/gas.py.
- M50: cg_ego.inc, OW_LehnTasten (g_openworld_absturz.cpp), Schalter ow_lehnen. M56/57: cg_schwert.inc, ow_schwertklang 0/1/2, ow_schwertspur 0/1, tools/menue.py.
- M59: $dn_lage + Knoten liegtan. M61: OW_AlarmTon (jeder Text "^1ALARM..."). M63: "gefangener abfuehren", "braucht gefangener geht".
- M60: nur eigene Treffer zählen, Streuschüsse im Kampf nicht, Droide gegen Klon nach Order 66 kein Grund, wer heute dient, ist kein Deserteur. M68: Korruption geht zwischen dunklen/grauen Kostümen mit. M71: Anruf-Figur, die nicht laden kann, blockiert den Funk nicht mehr. M95: Senat meldet, wenn die Stunde falsch ist.
- Dialoggrenzen erhöht: 2048 Dialoge, 8192 Knoten, 16384 Antworten.

## Geprüft (eigenes Testspiel mit Ersatzfiguren, NICHT Joels Spiel)
Lehnen links/rechts, Schwertspur an, Fenn, Gefangener samt Rückkehr der Crew (Wartezeit im Test verkürzt), Funk, Senat, Konsolenblick, Figuren erscheinen, BX-41 neben Klonen und Imperialen bleibt freundlich.
Nur gebaut, nicht gesehen/gehört: Gasfarbe, Klangwechsel, Alarm hörbar, Menü im Spiel, Korruption beim Kostümwechsel, Gesichter im Spiel, M60 im echten Gefecht.
Vermutung: dass M60, M68 und M71 bei Joel genau diese Ursache hatten.

## Fallen
- Hunk an der letzten Zeile ohne Zeilenumbruch bricht den Windows-Bau (FxTemplate.cpp): patchwindows.sh muss "passt" melden, Basis = Commit aus 2ee6492 + mb2-u8.patch.
- Testspiel: cheats erst nach "helpusobi 1" mit "wait 120" davor. Waffe in die Hand: ow_waffe_test 3 (extra.py). Lehnen: ow_ziel_test 1, ow_lehn_test 1/-1.
- Schwertspur stammt aus einer Mod, die ohne Erlaubnis nicht weitergegeben werden darf.
