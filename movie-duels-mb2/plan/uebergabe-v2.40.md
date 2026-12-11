# Uebergabe v2.40 (10.12.2026, Thread "Open World v2.40 bauen")

Baut auf v2.39 (Branch claude/project-thread-u9jp36, 4758a01). Branch: claude/project-thread-ymx0ha.
Daten: /mnt/project-files/movie-duels-openworld/wip-v2.40/ (nur dialoge.txt geaendert: [Verkleidung] bei lvl_posten).
pk3 = unveraendert aus v2.39. Lieferung: OpenWorld-v2.40.zip + Sternkarte-v24.zip. UNGETESTET.

## Code (alles in openworld-u8.patch)
- g_openworld.cpp: OW_IstImperialerTruppler + OW_KlonkriegsRegel; OW_EntferneThink entfernt in ow_aera 1 karteneigene
  Sturmtruppler-Typen (nicht unsere NPCs), laeuft auch auf Karten ohne Liste. OW_FixName: fremde Figur mit Modell einer
  faelligen Quest-Figur bekommt deren Namen/Dialog (Vermutung zu Joels Sidious-Problem, Konsole meldet es).
  OW_ConsoleCommand ruft zuerst OWL_Konsole.
- g_openworld_level.inc: Stationen von Hand (openworld/KARTE_stationen.txt, "station X Y Z"/"ziel X Y Z",
  Befehle ow_station_hier, ow_ziel_hier, ow_stationen_loeschen), Begleiter-Kommentare (OWL_BeglSagt, jede 2. Station),
  Begleiter gleicher Seite winkt am Kontrollpunkt durch (OWL_BeglWinkt), Verkleidung (Uniform bei FUND, wenn spaeter
  KONTROLLE von imperium/republik/rebellen; Check "einsatz verkleidung"), Gnade-Bonus (owl.tote, +80, Moral +1 ausser
  Sith/Inquisitor), Station ueberspringen wenn vorbei oder 90 s Wartezeit.
- g_openworld_quest.cpp: owl_finrezepte[] = eigene Stationen fuer alle 32 Kapitel-Finale (mit eigenem Feind/Freund
  wo noetig, z.B. MagnaGuards, Purge Trooper, Shoretrooper), OWL_FinRezept in OWE_LevelPlan.
- Lokal pruefen: g++ -fsyntax-only (Skript /tmp/chk.sh: -I.. -I. -I../../shared -DARCH_STRING=\"x86_64\").
- CI: workflow_dispatch auf md-mb2.yml mit ref = Branch.

## Offen / naechster Thread
- Joels Live-Feedback zu v2.39/v2.40 (Order-66-Story, Sidious-Dialog pruefen).
- Nicht gebaut: Stationen in Joels quests.txt-Quests, Regel der Zwei (Texte zuerst Joel zeigen),
  Inquisition-Laufbahn, Kopfgeldjaeger-Kapitel.

## v2.40b (10.12. ~06:30 Zurich), DLL 531fee7
- VERIFIZIERT (Joels Konsole "96 Dialoge"): OWD_MAX_DIALOGS war 96, dialoge.txt hat 109 -> alle Dialoge nach dem 96.
  fehlten (Order-66-Figuren inkl. s_sidious/a_sidious, lvl_* Level-Figuren). Jetzt 256 (Knoten 1536, Antworten/Varianten 4096),
  rote Warnung bei Ueberlauf.
- OWQ_MapName: Ortsnamen = Sternkarten-Knopftexte. quests_o66.txt Zeile 57/169: Knopf genannt (pk3 neu gepackt).
- Einsatz-Level: Konsole meldet "vorgemerkt", Start, oder Grund fuer Rueckfall. Joel: in v2.39 liefen Missionen ohne Abschnitte;
  Ursache offen (Vermutung: Laufnetz zu klein / Figur-Dialoge fehlten). Konsolenfoto abwarten.

## v2.40c (10.12. ~07:00 Zurich), DLL 9f215ef
- VERIFIZIERT: OW_FixThink wartete jede Sekunde, solange der Spieler den Platz sah (<2500u) -> Ziel kam spaet (Marker zeigt hin).
  Jetzt: Level-Ziel nach letzter Station sofort (OWL_ZielJetzt), sonst max 2 s und nur <1200u (ow_fix_sicht_seit).
- OWL_Fertig Pause 6 s / 2 s (vorher 18 / 8).
- Droiden-Begleiter (droid/magnaguard/sbd) verlassen den Spieler, wenn ow_aera != 1.
- Geprueft und NICHT die Ursache: mitten auf der Karte neue Auftraege werden sofort platziert (Zeile ~506 OW_AddFixedImpl).
- Joel 06:48: erster Absturz (v2.40b), Ursache unbekannt, Details angefragt.
- v2.40d: Hutten-Syndikat typen gamorrean -> Weequay; Gamorreaner aus ffa_ns_streets/hideout Listen entfernt (Joel 07:04).

## v2.40e (10.12. ~07:20 Zurich, DLL 37956d2, OpenWorld-v2.40e.zip, UNGETESTET)
Joel 07:10: Heldenladen reiste zur Speicherkarte; selbst hinzugefuegte Kraefte/Saber gingen bei jedem Kartenstart
und im Helden verloren (VERIFIZIERT: OW_RestorePlayer -> playermodel baut Figur aus NPC-Datei neu; owh_cvars hatten keine Kraefte).
Gebaut (g_openworld.cpp, Block "v2.40e ... OWN equipment"): openworld/ausruestung.txt ("gear fuer/kraft/stil/saber/waffen/munition/inventar"),
alle 2 s gemerkt wenn geaendert (nicht bei ow_rolle, nicht bei Stormtrooper-Ersatz, erst nach Wiederherstellung);
OW_RestorePlayer -> playermodel + 500 ms spaeter OW_GearAnwenden (nur wenn "fuer" = ow_spieler).
Heldendatei hat "gear"-Zeilen; OWH_Laden/OWH_Neu ohne maptransition -> OW_HeldWechsel (Begleiter weg, ow_begl_zeit 0, OWL_Reset, Figur neu).
Rolle zurueck -> OW_GearNachModell.

## v2.40f (10.12. ~08:10 Zurich, DLL b34d934, OpenWorld-v2.40f.zip, UNGETESTET)
Joel: Kapitel 5 und 7 (Sith nach O66) immer "Kyber bluten lassen", gleiche Namen. VERIFIZIERT: Sith era 3 nur 2 Templates
(Ueberlebender braucht K_VERSTECK -> fast immer Kyber); owf_namen nur 10. Gebaut: owe_tpl Feld "neu"; 7 neue Sith-Templates
(+ Stationsrezepte); OWF_Neu waehlt Template direkt (alle passenden, letzte 2 pro Fraktion uebersprungen: OWS ftpl1_/ftpl2_<k>),
Seed mit Bit 30 traegt Template-Index ((seed>>16)&0x3fff); alte Seeds waehlen wie frueher ohne neue Templates (laufende Befehle bleiben).
Neue Seeds: owf_namen2 (40), Ziel != Informant. Achtung: Templates nie mitten einfuegen ohne Rueckwirkung auf neue Seeds zu bedenken.

## v2.40g (10.12. ~08:25 Zurich, DLL f9e4e4a, OpenWorld-v2.40g.zip, UNGETESTET)
Joel (stark, wuetend): Held laden hat Story auf Kapitel 5 4/5 zurueckgesetzt. Regel: Held = NUR Figur + Inventar + Macht, NIE Questfortschritt.
Gebaut: OWH_Laden(n>0) setzt nur ow_spieler, g_saber*, gear; kein Stand/Fraktion/Aera/Credits/Begleiter/Nemesis; kein Backup in Slot 0
mehr; OW_FigurWechsel. Slot 0 "Letzter Stand" = volle Wiederherstellung (Rettung: letzter.txt = Stand vor dem v2.40e-Laden).
- Fix nach: Letzter Stand/Neuer Held -> maptransition aktuelle Karte (VERIFIZIERT: owq wird nur in OWQ_Init aus owb gebaut). DLL f51202e.

## Nachtrag 11.12. (Thread MB2-Kampf glaetten): mb2-u8.patch = MB2 v42 von Branch claude/project-thread-zq8wg8 (8299cf6) uebernommen. Lokal: Branch mb2only = 2ee6492 + v42, work = darauf openworld-Patch. Naechster DLL-Build enthaelt die Saber-Fixes.
- 11.12.: mb2-u8.patch jetzt MB2 v42c (zq8wg8 6d35c85).
- 11.12. 13:40: mb2-u8.patch jetzt MB2 v42d (zq8wg8 e5675a8).
- 11.12. 17:10: Joel will v42-v42d NICHT; mb2-u8.patch zurueck auf Stand 70c593d (vor v42). Lokal mb2only/work wieder v41-Stand.
