# Uebergabe v2.58 Lebendige Welt (22.12.2026)
Branch claude/project-thread-7v562j, Basis v2.57 (yvu484). Paket: /mnt/project-files/pakete/OpenWorld-v2.58-Lebendige-Welt.zip

## Gebaut
- Kamera: CGCam_SetPosition liess eine alte Fahrt weiterlaufen und ueberschrieb den Schnitt. Jetzt CGCam_Move(pos, 0) ueberall, dazu Selbstkontrolle (OWZ_Frame, Protokoll "KAMERA FALSCH").
- g_openworld_zeit.inc (OWU_): Uhr, Tag = 15 Min Spielzeit (Cvar ow_tag_minuten), Warten im Holonetz, "braucht zeit nacht", $uhr, nachts weniger Leute, lebenslinien.txt.
- g_openworld_ensemble.inc + _ensemble_welt.inc (OWES_): ensembles_welt.txt mit film/gehen/tod/wenn/nicht/zeit, Befehle "ws ...", eine Kamera-Szene pro Besuch, Folge-Szenen beim naechsten Besuch.
- Szenen: C-U1 bis 6, N1 bis 7, T1 bis 7 plus Folge-Szenen, 8 stille Vorfaelle. Geruecht-Kette (Werte ger, ger_art, ger_w).
- Festung der Inquisitoren (wbsc): Plaetze gemessen. Uebungsduell (ws training), Totenkampf mit 3 Runden (ws totenkampf). Benannte Inquisitoren nur order66, einmal besiegt = weg.
- Pyke-HQ: Vorgabe duel_tatooine_outpost, im Holonetz umstellbar (Zeile "hq pyke KARTE" in ensemble_eigene.txt).
- Posen aufnehmen: Holonetz, Eigene Posen (OWES_PoseBefehl), schreibt prefab eigen_N in ensemble_eigene.txt.
- Schiff yt2000e: Ila an Bord, Werkbank, Tisch, Trophaeen (koepfe, rivalen_besiegt), Fracht (schmuggel). Plaetze automatisch, die Karte lag nicht vor.

## Geprueft (Rechner, nicht im Spiel)
wip/welt-v258/tools: check58.py (Dialoge, Prefabs, Szenen, Ausloeser), ens.cpp (Plaetze auf wbsc und Bespin). ens.cpp braucht netz.inc (cut.sh), leeres both.inc und ens_geo.inc (Ensemble-Include bis "---- figures ----", dann "}").

## Offen
- Kinder nutzen Juengling-Modelle. Himmel aendert sich nicht mit der Uhr. Hutt in N3 nur als Funkstimme (Text). Keine Sprachausgabe fuer neue Szenen.
- Genaue Pyke-Karte und yt2000e-Karte von Joel.
