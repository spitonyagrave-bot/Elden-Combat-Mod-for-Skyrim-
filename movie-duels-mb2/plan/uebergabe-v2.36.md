# Uebergabe v2.36 (Thread "Gameplay-Luecken mit Expertenteam finden", 9.12.2026)

## Stand
- Branch claude/project-thread-qdl07w (Basis t2aqez c65412e). Code-Commit bc1b490, DLL-Build 18fec39.
- Geliefert, UNGETESTET: OpenWorld-v2.36.zip, Sternkarte-v21.zip (Seite 10 "Helden").
- Daten: movie-duels-openworld/wip-v2.36/ (dialoge.txt, pk3/, sternkarte-gen.py v21, sternkarte.menu).
- Plaene: plan/experten-runde-7-gameplay-luecken.md, 7b (Order 66, Loadouts, Wirtschaft, Kopfgeldjaeger-Kapitel), 7c (Regel der Zwei).

## v2.36 im Code
- quest.cpp Ende: OWH_Speichern/OWH_Laden/OWH_Neu/OWH_InfoAlle. Dateien openworld/helden/heldN.txt (cvar-Zeilen + "spielstand" + Kopie spielstand.txt), heldN_nemesis.txt, letzter.txt (Sicherung vor jedem Laden/Neu). Lizenz (Ding lizenz + Quest lizenz) bleibt immer (OWH_LizenzKeep). Laden = maptransition zur gespeicherten Karte.
- g_openworld.cpp: Konsole ow_held_speichern N / ow_held_laden N (0 = letzter) / ow_held_neu; OW_KopfgeldFrei (Fraktion 1 und 6: Summe 0, kein Zuwachs); OW_KyberEinsetzen (MD-Befehl saberColor 1/2, setzt g_saber_color selbst); OW_KyberBeute (Ilum, 20 %, Ding Kyber_FARBE).
- dialog.cpp: Befehl "kyber FARBE".
- dialoge.txt: Knoten w_hutten/w_pykes/w_blacksun/w_crimsondawn/w_deathwatch/w_nachtfalken (Waffen nach syndikatsrang), qm_imp (Imperium + Inquisitor, braucht ruf imperium 20/40/60), qm_reb, Werkbank im Versteck (Kristalle einsetzen, roher Kyberkristall einstimmen/bluten), Figuren kyberhaendler (jedhacity, duel_jedhacity) und kyberhaendler_ns (ffa_ns_streets) per "held"-Zeile.

## Vermutungen / offen
- Ob das Editfeld (Name tippen) in der Sternkarte so funktioniert, nur im Spiel pruefbar.
- Kein Separatisten-Quartiermeister (keine passende Dialoggruppe fuer Droiden).
- Lichtschwert-Griffe: nicht gebaut (MD-Menue kann das schon).

## Naechste Schritte (Joel hat "so bauen" gesagt, 9.12. 19:19)
- v2.37 Order 66 als Ereignis (alle Sichten laut 7b/7c, Tempel-Karten auf Sternkarte, duestere Dialoge, Coruscant feiert, Anakin Mustafar allein ODER mit Klonen, Rat in einem Raum).
- v2.38 Regel der Zwei (Texte erst ausschreiben und Joel zeigen).
- v2.39 Inquisition (Jagdbrett, imperiale Jedi-Kopfgelder fuer Inquisitor/Imperium/Jaeger, Grossinquisitor faellt in der Exil-Kampagne) + Kopfgeldjaeger-Kapitel "Der grosse Fang".
- Danach Alte Republik (2 neue Fraktionen).
- Offene Fragen an Joel: Klasse Klon? mb2_schlaglog.txt.
