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

## Offen
Bastila, Twi'lek-, Zabrak- und Menschen-Frauen, Rodianer, Kel Dor, deren Uniformen. `bat-probe.yml` am Ende entfernen.
