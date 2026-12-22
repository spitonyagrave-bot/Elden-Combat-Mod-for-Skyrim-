# Uebergabe v2.56 Missionen am richtigen Ort (22.12.2026, im Spiel ungetestet)
Branch claude/project-thread-yvu484, Basis v2.55b (wutanv). Paket: /mnt/project-files/pakete/OpenWorld-v2.56-Missionsorte.zip (DLL + zzz_OpenWorld.pk3).

## Gebaut
- Laufnetz: Tueren zaehlen als Durchgang (OW_TuerenAuf/Zu), zweite Runde mit 16 Richtungen. Dantooine 614, Bespin 1956, Hondo 1356 Punkte.
- Platzguete 0-3 (OW_SpotGuete), innen/aussen (OW_SpotInnen).
- Stationsdatei openworld/QUEST_stationen.txt: station, zweit (zweiter Platz), objekt (Konsole der Karte), ziel, start. Stationstext: &innen / &aussen.
- Einsatz-Objekte (OWL_Objekt*), Duell-Ende (OW_KnienJetzt, OW_FigurGeschuetzt, OWQ_FigurZurueck), Trefferdeckel 8 Prozent (OW_DuellTreffer).
- OW_SzeneStehen, OW_KopfgeldEigene, Karten-Aufnahme (g_openworld_karte.inc, Cvar ow_kartenaufnahme).
- Werkzeuge zum Ausmessen von bsp-Karten: wip/missionen-v256 (netz, reach, sl/pic).

## Grenzen
- Nur drei Karten von Hand platziert. Laeden/Syndikate verteilen (2.3), Lore-Plaetze (2.6), Ladung nehmen/stehlen (14.1) fehlen.
- Hondo: Abkuerzung bei y -5913 ist eine Todesfalle der Karte, deshalb kein Ziel im westlichen Kommandoraum.
- Gefangenen-Pose gilt nur fuer Gefangene, die der Spieler selbst gemacht hat, im eigenen Schiff (Baustein 13).
