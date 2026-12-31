# MODLOG: optionales Schau-Paket

## Intake
- Spiel: Star Wars Jedi Academy Einzelspieler, Movie Duels Update 8, Open-World-Mod v2.91b.
- Idee: kleines, loeschbares Zusatzpaket. Fuenf Schau-Planeten im Selbstflug, dazu stille Droiden- und Haendlerszenen.
- Fertig heisst: eigene pk3, Loeschen stellt den alten Stand her, kein DLL-Bau, kein Spielstand.

## Recon (universal-modder)
- `um kb search "jedi academy"`, `"id tech"`, `"pk3"`: keine Feldnotiz zu Jedi Academy oder pk3.
- `um scan --list`: auf diesem Rechner kein Spiel installiert.
- Route: nur Daten. Spaeter ladende `zzz_OpenWorld_Schau.pk3` legt sich ueber gleiche Pfade. Grund: Planeten sind MD3 `models/ow/weltall/ball_<key>.md3`, Szenen stehen in `openworld/ensembles_zivil.txt`.
- fal: `um fal key status` meldet keinen Schluessel. ComfyUI laeuft nicht. Texturen deshalb prozedural, wie die vorhandenen Planeten in `wip/weltall/planeten.py`.
- Spielstand nicht angefasst. Kein `um backup`, weil nichts im Spielordner geaendert wird.

## Quelle der Wahrheit
- Planeten zeichnet `WWH_Modell("ball_<key>")` in `g_openworld_weltall`. Das ganze MD3 wird gezeichnet, also duerfen Wolken, Rand und Mond im selben Modell sitzen.
- Shader-Namen `models/ow/weltall/p_<key>` bleiben gleich.
- Szenen: 1 bis 4 Figuren, vorhandene Posen, vorhandene Dialoge `ens_droide`, `dienst_mechaniker`, `dienst_medi`, `dienst_informant`.
- Grenzen aus der Zivilisten-Uebergabe: 128 Typzeilen, 176 Prefabs. Zusatz bleibt klein.

## Nicht im Repo
- Die installierten pk3 (`zzz_OpenWorld_Weltall.pk3`, `zzz_OpenWorld_Zivilisten.pk3`) liegen hier nicht.
- `ensembles_zivil.txt` im Paket ist aus den Quellen im Repo zusammengesetzt (Zivilisten v1/v2 und v2.63). Fehlt spaeter etwas aus einer neueren Zivilisten-pk3, Datei loeschen und den Projektleiter die aktuelle Datei geben lassen.

## Werkzeuge, getrennt geklont, nicht im Mod-Repo
- universal-modder: Recon, Wissensbasis, publish check.
- MovieDuels-SJE-SP-Rend2: Shader-Parser, `tcMod scroll` und `alphaGen lightingSpecular` sind da.
- OpenJK: Vergleichsquelle.
- NetRadiant-custom: q3map2 fuer spaetere Karten, dieses Paket baut keine BSP.
- Blender-Jedi-Academy-Tools: GLM/MD3 fuer spaetere Figuren. MD3 hier selbst geschrieben und zurueckgelesen.
- ModView: Windows-Betrachter, hier nicht gestartet.
- fal, ComfyUI und andere bezahlte Dienste: nicht benutzt.

## Pruefung
- Zweierpotenz mit `tools/pow2check.py`: 16 Bilder, 0 Fehler.
- MD3 zurueckgelesen, Schutz-Shader letzte Datei im pk3.
- `um publish check`: 0 Fehler.
- Echtes Spiel hier nicht startbar. Vorschau ist kein Spielbild.
