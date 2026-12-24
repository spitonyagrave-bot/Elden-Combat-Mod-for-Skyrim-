# Übergabe v2.70b Testnotizen zu v2.70 (24.12.2026)
Branch `claude/project-thread-fzi7ok` (enthält v2.70). Kein eigenes Paket: Der Thread "Klaren Missionsablauf je Fraktion bauen" (Branch `claude/project-thread-78o8o4`) baut das Gesamtpaket mit v2.70c und v2.70d. Daten: spieldateien/zzz_OpenWorld-v2.70b.pk3. Quelle: `wip/v272/`.

## Was drin ist
- `g_openworld_spielstaende.inc`: 12 Plätze, jeder ein ganzes Leben (Figur, Fraktion, Ära, Crew, Dinge, Missionen, Credits, Moral je Fraktion, Karte). Sichert von selbst beim Kartenstart, alle 3 Minuten und vor jedem Wechsel. Alte Dateien liegen als Kopie in helden/alt_v270. Alter Platz: einmal Frage "Heute" oder "Damals". Wert `held_platz` ist reserviert.
- `g_openworld_outfit.inc`: Kleidung für Crew und Ila, rund 50 Outfits (texte/werkbank.add).
- Gespräche: Reihenfolge in OWD_TryOpen, "dn_trupp" (Truppbefehle) zuletzt und nie im Schiff. Nicht zurückdrehen.
- Machtkorruption: Häkchen, Beine, Szene je Stufe, Ruinen mit Holocron (texte/c_ruinen.dlg, d_macht.szn), je Fraktion gemerkt (moral_f0 bis f9).
- Holonetz zweispaltig, die drei Missions-Einträge der Zusatzpakete unter [Aufträge].
- Orte: Tank in wbsc längs an der Wand, Senat fährt selbst hoch mit Leuten oben, Kanzler Büro (duel_office), Dach und duel_korriban_sith_academy weg. OW_KarteNeu leitet alte Kartennamen um. Korriban ist mp/ffa_korac.
- Truppen: OWWA_Gruppe (Klone oder Menschen, je 5), OWWA_NurKamino.

## Im Testspiel gemessen
- Charakterwechsel mit echtem Kartenladen, 1 nach 2, zurück, wieder 2: Dinge, Crew, Missionen, Credits, Moral stimmen. Fraktionswechsel und zurück ebenso.
- Bord (Ersatzkarte als yt2000e): Gefangener, Ila, BX-41, Jarek, Schuss, Zamba, Garderoben-Droide öffnen das eigene Gespräch. R5, Nima und Ordan standen dort nicht (Typ fehlt im Testspiel oder andere Rolle), sie gehen denselben Weg im Code.
- Senat: Bühne oben, Spieler und Redner auf gleicher Höhe. Büro: Palpatine, 2 Rotgardisten, Fünfertrupps, Beamte.
- Formation: 12 Sekunden, keine Drehung.
- Nicht zu sehen: das Tankmodell selbst (fehlt im Testspiel), nur der Platz des Kranken in der rechten Ecke.

## Fallen
- Zappeln hatte zwei Ursachen: Leerlauf-KI (OW_Umsehen) und OW_GestenThink (Drehen zum Nachbarn). Wer eine neue Geste baut, muss owwa_id < 0 ausnehmen.
- Test: Befehle in einer cfg laufen alle VOR dem maptransition. Einen Charakterwechsel darum in einzelnen Läufen mit KEEP=1 prüfen (testspiel/held_a.cfg, held_b.cfg).
- Nach Neustart des Rechners alte /tmp/.X11-unix/X7* löschen, sonst startet das Testspiel nicht.
- "npc A|B": B kommt, wenn A fehlt. Im Kanzler Büro darf B nie Merchant sein.
- nk_mission ist auf die kürzere Ortsliste umgerechnet. NK_ORTE steht auf diesem Branch noch auf 102 (richtig: 100), im Gesamtpaket ist es berichtigt.

## Nachtrag: Ilas Kleidung
Standard ist das Sith-Gewand (OWSCH_SITH: md_bastila_dark zuerst), als Jedi die Jedi-Robe. Die Eradicator-Rüstung ist eine Auswahl. Wer sie früher von Hand gewählt hat (ila_kleid 1), behält sie. Im Testspiel für alle drei Fälle gelaufen.
