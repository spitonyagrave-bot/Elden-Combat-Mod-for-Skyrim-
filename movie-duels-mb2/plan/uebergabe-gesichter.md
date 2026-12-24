# Übergabe Addon "Gesichter der Macht" (24.12.2026)

Branch `claude/project-thread-fyd9lm`, enthält v2.68. Eigene pk3 `zzz_OpenWorld_Gesichter.pk3`, dazu die DLL.

## Code
- `g_openworld_gesicht.inc`: Stufen des Spielers (Moral -20/-40/-60/-80/-95, 5 Punkte Hysterese), Schülerin (`schueler_korr` 0 bis 100, Stufen 20/40/60/80/95), Hautwechsel. Test: `ow_gesicht 0..5|auto|narben 0/1|ila 0..100`.
- `g_openworld_hyperraum.inc`: Röhre als Client-Modell, kein Entity. `OWRB_ImHyperraum()` in `_reise.inc` sagt wann. Test: `ow_hyper_test 1`, `ow_flug ruhig`, `ow_flug kontrolle`.
- Kleine Haken: `_ensemble.inc` (OWES_SchonAnBord, Tisch), `_gespraech.inc` (Rollen gelbauge, gezeichnet), `_werkbank.inc` (Balken, Uniformnamen), `g_client.cpp`.

## Daten (wip/gesichter)
- `tools/bauen.py ART` malt Köpfe und Hände, `tools/uniform.py ART` Uniformen nach Körperort, `tools/hyperraum.py daten` die Röhre. Neue Art: Eintrag in ARTEN und Layout in `layouts.py`.
- Skins: `models/players/k/hm4_a1.skin` (jedi_hm, Stufe 4), `hm2n_a1` (mit alten Narben), ganze Modelle `k/bastila3_default.skin`.
- Die gemalten Texturen (`daten/models/players/k/t`) sind nicht im Repo, sie liegen in `spieldateien/zzz_OpenWorld_Gesichter.pk3`.
- Quelldateien aus Joels Spiel: er lässt `pakete/hilfsdateien/Figuren-holen-Teil-2.zip` laufen, danach liegen teil1 bis teil6 in `GameData\MD\_Figuren_Auszug`.

## Im Testspiel gesehen
Hyperraum an und aus, Tisch laut Protokoll mittig an der Wand, Mensch in Stufe 0, 3, 5 und verheilt, Uniform am Körper und im Fenster, Balken der Schülerin. Schiff und Umgebung nur mit Platzhalter-Texturen, Figuren ohne Animation.

## Teil 2 (24.12., nur Daten, keine neue DLL)
- `tools/arten.py [tf zf hf rm kdm bastila]` malt Gesicht, Haende, Arme, Brust. Braucht Joels Figuren unter `/tmp/f/t1..t6` (teil1 bis teil6 entpackt) und die Shader daraus als `/tmp/z/shader.pkl`. Twi'lek: Original mit Spielerfarbe unten, halbdurchsichtiges PNG (Grau, Adern) darueber. Torso-Haut: `k/tf3t_a1.skin`.
- `tools/uniform.py tf zf hf rm kdm`: Frauen teilen sich die Bilder von tf, Kel Dor nutzt die von rm (Tabelle VON). kdm und die anderen einzeln starten, ein Lauf dauert ueber zwei Minuten.
- Im Testspiel gesehen: Twi'lek 0, 3, 5 und verheilt, Zabrak 4, Menschen-Frau, Rodianer und Kel Dor 5, alle mit Uniform oder eigener Kleidung. Bastila: Wechsel auf `k/bastila5_default` und `k/bastila3_default` laut Protokoll, Bild nur aus der Vorschau.
- Paket `pakete/Gesichter-der-Macht-Teil-2.zip`, pk3 `spieldateien/zzz_OpenWorld_Gesichter.pk3` (77 MB). Spaetere Pakete muessen diese pk3 nehmen, nicht die 16 MB aus v2.69.

## Offen
Huefte bleibt bei bauchfreier Kleidung ungemalt (Unterteil-Skins werden nicht getauscht). Zabrak-Maenner (jedi_zm) haben noch keine Stufen.
