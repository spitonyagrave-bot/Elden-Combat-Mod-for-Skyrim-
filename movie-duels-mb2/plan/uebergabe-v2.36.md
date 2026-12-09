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

## Alle Entscheidungen von Joel (9.12., 18:51 bis 20:07)
- Die Mod bleibt eine SANDBOX: Fraktion und Aera stellt man frei ein, auch "Luke als Inquisitor" ist gewollt. Joel will Star-Wars-Geschichten aus jeder Sicht nachspielen.
- Sterben bleibt ohne Folge.
- Helden-Loadouts wie im MB2-Fenster: gebaut in v2.36.
- Order 66 als spuerbares Welt-Ereignis aus jeder sinnvollen Sicht:
  - Jedi mit Twist. Die Jedi-Kampagne endet mit Order 66 im Exil: derselbe Held wird Jedi im Exil.
  - Klon.
  - CIS / "CAC" = Created Character, also der eigene Held.
  - Anakin-Sicht (spielbar aus der Sith-Kampagne). Mustafar in BEIDEN Varianten: allein wie im Film und mit Klonen. Der ganze Separatistenrat steht in EINEM Raum (Gunray, Wat Tambor, Shu Mai; San Hill, Poggle und Haako haben kein Modell).
  - Die Sith-Sicht fuehrt den Befehl. Sith und Jedi tauschen die Plaetze, die Klone hoeren jetzt auf die Sith, und Palpatine wird der nahe Mentor.
- Nach Order 66: duestere Dialoge, Coruscant feiert, neue Missionen (Saeuberung eines Sektors, Belagerung mit Machtsensitiven). Die Inquisition folgt direkt danach.
- Neue Fraktionen "Sith der Alten Republik" und "Jedi der Alten Republik", getrennt von den heutigen.
- Die Sith-Kampagne "Regel der Zwei" soll mit Liebe geschrieben werden (Plan 7c). Palpatine prueft dich mit Attentaten, Hinterhalten, falschen Beförderungen und Bosskaempfen gegen ihn, die man nicht gewinnen soll. Dazu ein eigener Schueler mit dem Aussehen md_sith_eradicator.
- Inquisition: keine eigene Bruder- oder Schwester-Nummer (der Held ist sowieso immer ein anderer). Der Weg fuehrt zum Grossinquisitor. Der echte Grossinquisitor FAELLT in der Kampagne der Jedi im Exil.
- Inquisition und Imperium bekommen NIE Kopfgeld auf sich (gebaut in v2.36). Neue imperiale Jedi-Kopfgelder koennen Inquisitor, Imperium und Kopfgeldjaeger annehmen.
- Kopfgeldjaeger bekommt Kapitel ("Der grosse Fang", Plan 7b 4b).
- Credits und Inventar sollen einen Nutzen haben: Syndikate verkaufen Waffen, Kyber gibt es in Shops oder als Drop in der Ilum-Mine (gebaut in v2.36). Der Farbwechsel im MD-Menue geht ohnehin schon.
- 20:07: v2.37 baut ein NEUER Thread, mit allen Notizen. Dieser Thread wird geschlossen.
