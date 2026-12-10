# Uebergabe v2.39 - Missionen als Level (Expertenrunde 9, Option A gross) (10.12.2026)

Thread "Missionen als Raven-Level bauen". Baut auf v2.38 (Branch claude/project-thread-3shw7a, 88c7983).
Branch: claude/project-thread-u9jp36. Code-Commit 0ba3ed1, DLL-Commit a7b8ac9 (Windows-Build gruen).
Daten: /mnt/project-files/movie-duels-openworld/wip-v2.39/ (dialoge.txt + pk3 mit quests_o66.txt).
Lieferung: OpenWorld-v2.39.zip (DLL, pk3, dialoge.txt, LIESMICH). Sternkarte v23 bleibt. UNGETESTET.

## Code
- NEU g_openworld_level.h (Bausteine, owl_req_t) und g_openworld_level.inc (Motor, am Ende von g_openworld.cpp eingebunden,
  gleiche Uebersetzungseinheit -> nutzt Laufnetz/Spawner direkt).
- Ablauf: OWL_Plan (Kandidat, max 4 je Karte) -> OWL_Select 1x/s: erster Kandidat, dessen Ziel faellig ist (OWQ_FigureWanted),
  wird Level -> OWL_Build: BFS ueber ow_nb ab Spielerposition, Ziel = Punkt bei 75-100 % der Weglaenge (max 80 Schritte),
  Route zurueck ueber owl_par, Stationen bei k/(n+1), Spot je Baustein nach Offenheit gewaehlt; Zielfiguren werden neu platziert.
- Hooks in g_openworld.cpp: OW_PlaceAutoFix (OWL_FinalPos), OW_FixThink wanted (OWL_FixAllowed = Ziel erst nach letzter Station),
  owl_mine[] schuetzt vor Fern-Aufraeumen/Wegen/Herumlaufen, OWL_Think vor OW_PlaceAutoFixes, OWL_Reset in Karten-Init,
  OW_FixName liefert lvl_posten/lvl_zeuge/lvl_gefangener/lvl_eskorte/lvl_kurier.
- Quest-Seite: Rezepttabelle owl_rezepte[] (alle 40 Titel) + Rueckfall je Typ (Finale), OWE_LevelPlan in OWF_Build,
  OWL_PlanEinfach in OWS_SynBuild (5 Jobs) und OWB_Build (Kopfgeld: Zeuge -> Patrouille -> Kurier). Leibwachen am Ziel max 2
  (Falle 3). quests.txt-Woerter "einsatz N FIGUR TYPEN SEITE [FREUND FSEITE]" + "station N WORT | Text" (OWQ_LevelAnmelden).
  OWE_Command/OWE_Check fragen zuerst OWL_Command/OWL_Check. $ltext. Marker zeigt aktuelle Station (OWL_Marker).
- Dialog: OWL_UseFrame (Benutzen halten fuer Terminal/Sabotage).
- Regeln: 1 Level gleichzeitig, max 4 lebende Level-Gegner (OWL_MAXLEBEND), 1 Pruefung/s, keine Wiederholungen,
  Korriban hartmax bleibt hart (Station wird nach 30 s uebersprungen statt sich zu stauen). Nach Level-Ende kann das naechste
  Ziel derselben Karte Level werden (Order 66 Saeuberung: 3 Viertel).
- Lokal pruefen: Linux g++ ohne -fpermissive (MSVC ist bei enum-Zuweisungen streng, der erste CI-Lauf scheiterte daran).

## Daten
- dialoge.txt: Bloecke lvl_posten, lvl_zeuge, lvl_gefangener, lvl_eskorte, lvl_kurier (Ende der Datei).
- quests_o66.txt: Level fuer o66_jedi 2, o66_klon 2+7, o66_anakin 4, o66_sith 2, o66_saeuberung 2/3/4, o66_belagerung 2,
  o66_transport 2 (35 Stationen).
- quests.txt (Joels lose Datei) NICHT geaendert; Syntax steht im pk3-Kopf von quests_o66.txt.

## Vermutungen / offen (Joel testet live)
- Vermutung: Auf den meisten Karten passt der automatische Weg. Schlechte Stationen -> naechster Schritt waere
  Sternkarten-Knopf "Station hier setzen" (geplant, nicht gebaut).
- Nicht gebaut aus Runde 9: Begleiter-Kommentare je Station, Verkleidung (Uniform), Gnade-Bonus ohne Tote,
  eigene Texte je Kapitel-Finale (nutzen Typ-Rueckfall), Stationen in quests.txt-Quests.
- Danach laut Plan: Regel der Zwei (Texte erst Joel zeigen), Inquisition-Laufbahn, Kopfgeldjaeger-Kapitel.

## STAND FUER DEN NEUEN THREAD (v2.40) (Joel 10.12. 02:40 Zuerich)
- Joel: "weiter mit Build 2.40", neuer Thread. Verhoer A (3 Runden + Wendung) und C (Gefallen) aus v2.38 sind in v2.39 drin
  (Spur-Verhoer bleibt die Reise VOR dem Level). Godmode = volle Kraft, ohne Zwischenfragen durchbauen.
- Sturmtruppler in den Klonkriegen (Sith-Kampagne, Tatooine-Mission, schon vor v2.39): in Code und allen Tatooine-Listen
  NICHT gefunden (alle Sturmtruppler-Zeilen nur "aera imperium"). Vermutung (Joel: "kann sehr gut sein"): die Karte stellt
  sie selbst hin. Fix-Idee: in aera 1 (Klonkriege) alle karteneigenen NPCs der Typen stormtrooper/ST_*/sandtrooper/
  snowtrooper/ImpOfficer/purge* automatisch entfernen (wie "entferne", aber global je Aera). Kartenname noch offen.
- v2.40 Vorschlag: (1) Aera-Regel oben, (2) eigene Stationstexte fuer alle 33 Kapitel-Finale (jetzt Typ-Rueckfall),
  (3) Sternkarten-Knopf "Station hier setzen" (je Karte gespeichert), (4) Begleiter kommentieren Stationen + Klon-Begleiter
  winkt am Kontrollpunkt durch, (5) Verkleidung (Uniform aus Fund -> Bluff sicher), (6) Gnade-Bonus (Level ohne Tote),
  (7) Joels Live-Feedback zu v2.39.
- Code: Branch claude/project-thread-u9jp36, Commit edeffca (DLL a7b8ac9). Daten wip-v2.39/.
