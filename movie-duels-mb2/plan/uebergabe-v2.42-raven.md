# Uebergabe v2.42: Drei Sith-Missionen wie Raven (16.12.2026)

Alter Thread: "Drei Sith-Missionen wie Raven bauen". Branch claude/project-thread-y9ek3e.
Neuer Thread baut weiter: Mission 1 Korriban, dann 2 Coruscant, 3 Nar Shaddaa.

## Standing rules (Joel, sehr streng)
- Vision-First: Referenzen zuerst, Vision spiegeln, max 3-5 Fragen, ein Baustein nach dem anderen, 10/10-Check, Randnotizen.
- Jedes Paket: alle Texturen Zweierpotenz (tools/pow2check.py), Sicherungs-Bat + Notfall-Bat dabei (sicherung-vorlage/ bzw. tools/).
- Keine harten Resets (kein cvar_restart, nie cfg ueberschreiben). ow_mission darf ow_aera/ow_fraktion NICHT aendern.
- Ursachen nur als bewiesen melden, sonst "Vermutung". Nie in Joels Spielordner installieren. Keine Remote-Control-Karten.
- Antworten kurz, Deutsch, kein Code. Vor jeder Aufgabe: "was wuerde ein Star-Wars-Fan-Dev ohne Grenzen tun?"

## Stand Code
- Quelle neu aufbauen: MovieDuels-SJE-SP-Rend2 @2ee6492, mb2-u8.patch committen + tag mb2base, dann openworld-u8.patch.
  Patch neu erzeugen: git add -A && git diff --cached mb2base -- code > patch; auf frischem mb2base-Worktree git apply --check.
- CI: workflow md-mb2.yml per dispatch mit ref=Branch; DLL landet in movie-duels-mb2/build-u8/ (eigener Commit).
- Lokale Pruefung: g++ -std=c++17 -fsyntax-only -w -DARCH_STRING=\"x86_64\" -DSP_GAME -D_GAME -I. -Igame -I../shared -I../shared/qcommon -I../lib [-I../lib/gsl-lite/include] DATEI (aus code/).
  Achtung: extern-Deklarationen NIE im anonymen namespace (Linkfehler nur in MSVC-CI sichtbar). Mit g++ -c + nm pruefen.
- Neu in v2.42:
  - code/game/g_openworld_szene.inc: Szenen-Motor (Format im Dateikopf; openworld/szenen.txt; ow_szene NAME testet).
  - Quest-Zeile "szene N NAME [KARTE]"; Station-Text "Text @SZENE"; "station N ziel | @SZENE" = Szene beim Ziel.
  - Quests mit Name rm_* = autorisierte Mission: keine Regisseur-Extras, keine Wendung, keine Vorschau-Kamera.
  - Stationsorte von Hand: openworld/rm_NAME_stationen.txt (zuerst), sonst openworld/KARTE_stationen.txt.
    Zeilen "station X Y Z" (Reihenfolge = Stationen) und "ziel X Y Z". Z = Boden + ~24.
  - ow_mission sith1|sith2|sith3 -> rm_sith1 duel_korriban_sith_academy, rm_sith2 2010_16, rm_sith3 ffa_ns_streets.
    Laedt openworld/quests_raven.txt (NOCH NICHT GESCHRIEBEN). Sternkarte-Knoepfe dafuer fehlen noch (Sternkarte v24 -> v25, nur Menue-Text).
  - Dialog-Kamera (OW_DialogKamera in g_openworld_dialog.cpp): ESO-Stil, gerade vor der Figur, 80 Einheiten, Kamera
    Augenhoehe+2, Blick Auge-12, 14 nach rechts versetzt (Figur leicht links), fov_y 42, Spielerfigur ausgeblendet
    (CG_Player). Joel 16.12. 08:09: "Das passt so", nur hoeher, Chatbox ab Taille, keine Beine -> diese Werte (v2.42c).
  - Szenen-Einstellung "nah" hat dieselbe Bildwirkung.
- Commits: 43c7ce9/fab9870 Baustein 1 (DLL 4b42422), 11e239b v2.42b Kamera (DLL 716e735), v2.42c Kamera hoeher c23ea28 (DLL 08dd483, CI 49750652909 erfolgreich).
- Ausgeliefert (alle ungetestet ausser Baustein 1 Szene "nicht schlecht"): raven/OpenWorld-v2.42-Baustein1.zip (DLL+pk3 mit szenen.txt+dialoge),
  raven/OpenWorld-v2.42b-Kamera.zip, raven/OpenWorld-v2.42c-Kamera.zip (nur DLL). Alle in /mnt/project-files/movie-duels-openworld/raven/.

## Karten (echt, von Joel 16.12.)
- BSPs: /mnt/project-files/movie-duels-openworld/raven/karten/*.zip (9 Karten).
- Werkzeuge: movie-duels-mb2/tools/bsp/ (bsp.py Entities, render.py Draufsicht, slice.py Hoehenscheibe mit Waenden:
  python3 slice.py KARTE.bsp out.png ZMIN ZMAX x0,x1,y0,y1). Vertex-Normale z>0.7 = Boden; immer nach Hoehe schneiden, sonst verdecken Daecher.
- duel_korriban_sith_academy (geprueft): Achteck-Halle Mitte (0,300) Boden z208, alle Spawns dort z296;
  Suedgang zur Plattform (0,-2050) z344; Nordgang mit Tuer ~y2300 zum Raum (0,3800) z200;
  Westgang zur langen Halle -5300..-2100 (Kreuz-Steg z~216, Gruben seitlich z136); Ostgang zur Plattform (2150,250) z344.
  Plan-Bild: wip/raven/Korriban-Akademie-Plan.png. Laufnetz auf dieser Duellkarte im Spiel ungeprueft.

## Mission 1 Korriban "Das Fluestern im Tal" (Annahmen, Joel sagte "was brauchst du noch?" -> mit Annahmen bauen)
- Weg: S Shuttle-Plattform Sued (Intro) -> 1 Tor-Kontrolle (Purge Trooper + ISB-Offizier) -> 2 Grosse Halle (der Graue spricht von oben)
  -> 3 Gruft-Steg West (Falle: Purge Trooper, vom Grauen geschickt) -> 4 Ostkammer (Holocron-Splitter) -> 5 versiegelte Tuer (Szene)
  -> Z Holocron-Kammer Nord (Duell + Wahl; Pruefung von Sidious).
- Der Graue = Fuenfter Bruder (Annahme). Spieler startet in der Achteck-Halle (Spawns) -> Startpunkt Sued braucht evtl.
  "start X Y Z YAW" in rm_sith1_stationen.txt (noch nicht gebaut).
- NPCs: Purge Trooper, Inquisitoren, ISB-Offizier, imperiale Sturmtruppen; auf einem Level Phase-2 Imperial Elite + Phase-2 Klone.
  KEINE Soeldner-Horden. Hartmax Korriban 4 Figuren (Joel) beachten / fuer rm_ Missionen pruefen.
- Szenen lang mit Dialog + Kamerafahrten durch Gaenge, ~15 min Mission.
- Stimmen: KI (Gemini TTS, Header x-goog-api-key: dummy, ffmpeg 22050 mono 64k mp3) fuer Menschen,
  Spiel-Alien-Laute als Platzhalter fuer Aliens (meine Lesart, unbestaetigt). Datei: sound/ow_stimme/sz_SZENE_N.mp3.
- Wahlen als wert speichern.
Mission 2 Coruscant-Unterwelt 2010_16 "Der Pass-Schmied" (ISB-Kontrolle, nervoeser Informant, chiploser Klon-Faelscher, ISB-Agent verraet).
Mission 3 Nar Shaddaa ffa_ns_streets "Die Auktion" (Trandoshaner versteigert Jedi, Maul/Crimson-Dawn-Hologramm).

## Referenz
JKA Mission 1 Yavin (YouTube pTSuI9K89AI, Playlist PLoxV-no_tlqz-MKeUArH-YViyMdINbr7F); Gemini gemini-3.8-flash kann YouTube per file_uri.
Raven-Muster: Intro-Film, Schnitt zum Boesewicht, gefuehrte Zonen + sprechender Begleiter, Erkundungs-Szene mitten drin,
Duell als Hoehepunkt, Abblende, Epilog beim Gegenspieler.

## NEU 16.12. 09:50: Weltszenen (kurze Zwischensequenzen in der Open World, NICHT in Missionen)
Nur angehaengt, nichts oben geaendert. Plan, noch nicht gebaut.
- Prompt: plan/prompt-weltereignisse.md
- Katalog (12 Vorlagen, Expertenrunde Game-Devs): plan/expertenrunde-weltszenen.md
- Bilder: plan/Mindmap-Weltszenen-Gesamt.png, plan/Konzept-Festnahme-Ablauf.png, plan/Konzept-Taktgeber-Zeitleiste.png (Kopien auch in movie-duels-openworld/)
- Joels Leitszene: Raum betreten, Autoritaeten (je Aera) nehmen Zivilisten fest, wechselnd eingeblendet; manchmal Gegenwehr = Schiesserei.
- Oberste Regel: darf nie nerven (Taktgeber, Spieler loest aus, max. 8 s, ueberspringbar).
- Reihenfolge: NACH Korriban. Baustein A = Taktgeber + Festnahme + Raub + Ruhige Momente; Baustein B = restliche 9 Vorlagen.

## STAND 16.12. 10:05 (Thread "Korriban-Mission wie Raven bauen"), Branch claude/project-thread-qqxqu2
- v2.42d Holonetz (DLL 89c9916): Droide nur auf Holo-Pad mittig ueber der Chatbox + Kopf im Rahmen, keine Dialogkamera
  fuer Holonetz, "\n" in Dialogtext, 3 Berichte je Aera mit Stimme. Shader lag in scripts/ statt shaders/ (bewiesen).
- v2.42e Korriban (Code 896a406, DLL fcaaf50, raven/OpenWorld-v2.42e-Korriban.zip, UNGETESTET):
  rm_NAME_stationen.txt kennt "start X Y Z YAW" (Teleport beim Level-Start); autorisierte Mission = keine Zufallsfiguren
  (OWL_AutorHier) und Hand-Stationen nie "vorbei"; Dialog-Knoten "zielN" vor "start" (OWQ_FigurZiel).
  Daten: wip/raven/mission1/ (quests_raven.txt, rm_sith1_stationen.txt, szenen_korriban.txt, dialog_k.txt, gen_k.py).
- Stimmen: Gemini-TTS Free-Tier = 10 Anfragen pro Tag und Modell. Fehlen noch: sz_sz_k_grau_4, sz_sz_k_epilog_1/3/4.
  Nachholen: TTS=1 python3 gen_k.py (erzeugt nur fehlende, setzt "dauer"). NIE Stil-Anweisung in den TTS-Text (wird vorgelesen).
- Warteschlange: Weltszenen Baustein A, dann 5 Kampagnen x 5 Missionen (Recherche + Expertenrunde, ein Paket).

## STAND 16.12. ~10:20 Zurich: v2.43 Weltszenen Baustein A + Spieler-in-Szene-Fix (UNGETESTET)
- Paket: raven/OpenWorld-v2.43-Weltszenen.zip (DLL 1862ad2, Code bdd72f6, Branch claude/project-thread-qqxqu2).
- Joel-Test Korriban: Intro zeigt Sidious gut, aber Spieler fehlte in der Szene. URSACHE IM CODE GEFUNDEN: cg_players.cpp
  CG_Player returnt fuer Client 0 solange in_camera. Fix: OWZ_SpielerZeigen() (owz_kamera) -> Spieler wird gezeichnet,
  cg.renderingThirdPerson erzwungen. Im Spiel ungetestet.
- Weltszenen: code/game/g_openworld_welt.inc (Kopie wip/g_openworld_welt.inc), Daten wip/welt/gen_welt.py
  (szenen_welt.txt 24 Szenen, dialog_welt.txt: welt_fest, welt_fest_zivil, welt_raub). Befehl im Dialog "welt WORT".
  Darsteller w1..w4 (ow_welt_ent in szene.inc). Altes OW_SzeneArrest abgeschaltet. Konsole ow_ereignisse 0-3, ow_ereignis fest|raub|ruhig|aus.
- Noch offen: Stimmen fuer Weltszenen + 4 Korriban-Saetze (Gemini-Limit), Sternkarte-Knopf ow_mission, Missionen 2/3,
  dann 5 Kampagnen x 5 Missionen (Recherche -> Expertenrunde -> ein Paket).

## STAND 16.12. ~11:45 Zurich: v2.43c (UNGETESTET), ersetzt v2.43
- Paket raven/OpenWorld-v2.43c-Schauplaetze.zip, DLL 05ae094, Code 2af1db6. mb2-u8.patch = MB2 v43 aus Branch oc3iic (c210757).
- Joel: Weltszenen NUR an festen Orten (Zufallsorte killen Immersion). Neu: openworld/schauplaetze.txt (20 Plaetze, 7 Karten,
  gemessene "ort"-Punkte), _eigene.txt per Konsole ow_schauplatz ART [radius]. Leute werden bei 900-2600 Abstand ausser Sicht gesetzt,
  Szene beim Betreten (Radius) + Sicht; 1-3 Plaetze scharf pro Besuch, Ruhe 2 Reisen (OWS sp_NAME). Plan: plan/expertenrunde-weltszenen-schauplaetze.md.
- Joel: Fuenfter Bruder lag tot bei "entscheide ueber sein Schicksal". Fix: duellmit -> OW_DuellKnien (FL_UNDYING im Duell,
  danach kniet BOTH_KNEES1, Godmode, eingefroren bis stirbt/abgang). Rettung: ow_mission sith1.
- Joel: NICHT mehr Threads wechseln (frisst Tokens), in diesem Thread weiterbauen.
