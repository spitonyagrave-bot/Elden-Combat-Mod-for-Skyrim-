# Uebergabe v2.57 Stille Szenen (22.12.2026, im Spiel ungetestet)
Branch claude/project-thread-yvu484, Basis v2.56. Paket: /mnt/project-files/pakete/OpenWorld-v2.57-Stille-Szenen.zip (DLL + zzz_OpenWorld.pk3).

## Gebaut (Whiteboard 3, Gruppen 3, 4, 7)
- g_openworld_ensemble.inc (Praefix OWES_): Szenen mit 1-4 Figuren, Posen, Sprecherwechsel 3-6 s, Zurufe unter 270 Einheiten, Benutzen = Dialog, Aufloesen bei Schuss/Kampf, Aera-Filter. Cvar ow_stille_szenen.
- Daten im pk3: openworld/ensembles.txt (Figurengruppen, 38 Prefabs, Kartengruppen, Plaene), ensemble_plaetze.txt (Raumhafen von Hand), dialoge_dienste.txt (34 Dialoge, Preise).
- Zweite Dialogdatei: OWD_Load liest dialoge_dienste.txt nach dialoge.txt. "einfuegen DIALOG KNOTEN Zeile" haengt Antworten an, Joels dialoge.txt bleibt unveraendert. Alter und neuer Leser verglichen: 0 Unterschiede.
- Holonetz-Menue "[Karte] Stille Szene aufstellen oder entfernen" (Befehl "ensemble hier|weg|an|aus"), gespeichert in MD\openworld\ensemble_eigene.txt.
- Protokoll je Karte: MD\openworld\ensemble_protokoll.txt (was steht wo, was fand keinen Platz).
- Hoechstens 12 Szenen-Figuren gleichzeitig (Raumhafen 18); sie zaehlen in das max der Karte. In Autoren-Missionen pausiert alles.

## Pruefwerkzeug
wip/ensembles-v257/tools: ens.cpp rechnet die Platzsuche auf echten bsp-Karten nach (braucht netz.inc aus cut.sh), check.py prueft Dialoge und Prefabs.
Geprueft: Raumhafen 14 Szenen, automatische Suche auf den Geometrien von Bespin, Hondo und Dantooine.

## Grenzen / offen
- Posen und Moebel im Spiel nie gesehen. Fehlt eine Animation, greift die naechste der Liste; fehlt ein Modell, steht nichts da.
- Alle Karten ausser Raumhafen: automatische Plaetze. Gute Plaetze von Hand in ensemble_plaetze.txt nachtragen, sobald Joels Karten-Aufnahmen da sind.
- Fehlt: HQs (7.14, 7.15), Posen-Recorder (4.8), Schiff fest einrichten (3.11), Uebungsplatz (3.22), Unterwelt-Polizei-Modell (7.6).
