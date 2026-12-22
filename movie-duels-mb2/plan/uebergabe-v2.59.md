# Uebergabe v2.59 Bessere Missionen und Bedienung (22.12.2026)
Branch claude/project-thread-jmkl3m, Basis v2.58 (7v562j). Paket: /mnt/project-files/pakete/OpenWorld-v2.59-Bessere-Missionen.zip

## Joels Entscheide (22.12.)
- Tod in der gerade GESPIELTEN Mission (nicht nur "aktiv im Questlog"): Kontrollpunkt. Sonst Krankenhaus.
- Holonetz kompakt, kein Textteppich. HUD nach seinen 7 Entwuerfen, "ja nicht zu gross ich will keine screentaker".

## Gebaut
- g_openworld_kontrollpunkt.inc: OWC_ (Kontrollpunkt + Krankenstation), OWN_ (bekannte Figuren).
  - OWC_Toedlich in g_combat.cpp nach OWG_Ueberwaeltigt (Gefaengnis hat Vorrang). Blende, OWC_Herstellen, 3 s unverwundbar.
  - Stand auf Platte: openworld/kontrollpunkt.dat (ganzer owl_plan_t). OWC_Laden in OWL_Select nach OWL_Build. Geloescht bei OWL_Ende und OWM_Start. Groesse der Struktur aendert sich = alter Stand wird ignoriert.
  - openworld/krankenhaus.txt (pk3), eigener Ort krankenhaus_eigen.txt. Cvars ow_kontrollpunkt, ow_krankenhaus, ow_klinik, ow_klinik_von. Protokoll tod_protokoll.txt (auch im Bericht).
  - OWN_Erlaubt in OW_SpawnAt. ow_spawn_als_t: 0 Menge (Aera + einmal), 1 feste Figur (einmal), 2 Story (immer, verdraengt Doppel).
- g_openworld_hud.inc (in g_openworld_dialog.cpp): Fahndung, Kopfgeld, Ziel, Begleiterzeile, Meldungen, Rahmen. Cvar ow_hud_groesse 0/1/2. Bilder gfx/ow/hud_*.tga aus Joels Entwuerfen (tools/hud_bilder.py), Klonkriege mit Republik-Rad.
- Dialog-Lader: "ersetzen DIALOG KNOTEN" und Entdopplung der Einfuege-Ziele. Damit wirkt auch "einfuegen astromech" aus v2.58 erstmals (die 16 Plaetze waren mit dem Holonetz voll, und die Rolle heisst "figur astromech").
- Neue Befehle: klinik zurueck|hier|weg, mission abschnitt|WORT, hud klein|gross|aus. Bedingungen: braucht mission laeuft, braucht klinik zurueck. Platzhalter $holostand.
- Hoehepunkt (owl_st_t.hoehe), Sabotage-Wirkung (owl.sabotiert), feste Kampfplaetze (OW_KampfPlaetze).
- quests_abschnitte.txt mit "zuquest NAME". Ziele mit festem Platz (bei X Y Z) sind jetzt das Ende des Weges.
- rm_start1 "Der verlorene Kurier" (ffa_ns_streets), Auftraggeber je Fraktion: Szene NAME_fN.

## Geprueft (Rechner, nicht im Spiel)
wip/missionen-v259/tools/check59.py: 0 Fehler. Texturen Zweierpotenz. Patch laesst sich sauber auf die Basis anwenden. DLL aus der Action.

## Annahmen
- Kein bekanntes Krankenhaus als Karte gefunden, darum Krankenstationen auf vorhandenen Karten.
- Einstiegsmission: zu dieser Frage kam keine Antwort, mein Vorschlag gilt.

## Offen
- Pykes 5, Crimson Dawn 5 und reine Gespraechsquests haben bewusst keine Abschnitte.
- Holonetz-Knoten "legenden" und "brett" (Platzhalter ohne Inhalt) sind nicht mehr verlinkt, bis es sie gibt (Paket 4).
- Gemeldete aeltere Fehler ohne bewiesene Ursache: in v2.59 nicht angefasst.
- NAECHSTES: Festung der Inquisitoren als Hub, /mnt/project-files/whiteboard/Plan-Festung-Hub-v2.60.md, dann Paket 3.
