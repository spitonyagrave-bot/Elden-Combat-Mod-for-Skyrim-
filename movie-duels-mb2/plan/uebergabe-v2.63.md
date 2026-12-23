# Übergabe v2.63 "Lebendige Szenen" (23.12.2026)
Branch claude/project-thread-767iu4, enthält v2.62b und Projekt Schwarzer Stern (89fw9t). Neue Arbeit davon abzweigen, Branch in md-mb2.yml eintragen. Paket: pakete/OpenWorld-v2.63-Lebendige-Szenen.zip. Daten: spieldateien/zzz_OpenWorld-v2.63.pk3 und zzz_OpenWorld_Zivilisten.pk3.

## Neue Bausteine im Code
- g_openworld_leben.inc (OWLE_): Leute mit Wortketten (openworld/leben.txt), Einsatzbrücke mit Anmeldung, Beschäftigungen auf dem Schiff (tat_<id>), Ilas Laune und Erinnerungen (wert ila_band 0..10), Herausforderungen (ila_kampf), Spuren aus Begegnungen. Konsole: ow_leben status | fordern N | laune N | band N.
- g_openworld_gedanken.inc (OWGD_, OWCH_): Charaktere und Gedanken (openworld/gedanken.txt). Methoden an den Marken [Bestechen] [Drohen] [Ueberreden] [Bluff] [Machttrick] erkannt.
- g_openworld_meister.inc (OWMS_): Meister Ordan Veyl, crew-id "meister", nur Orden/Exil in Ära 1, Platz auf the_academy_v3 (Yavin). Missionen rm_meister1 bis 4.
- g_openworld_ensemble.inc: `ensemble zurueck` (letzte eigene Szene weg, wiederholbar), `ensemble nochmal`. Eigene Szenen ohne unsere Platzregeln, jede Ära, Tag und Nacht, fehlende Figuren werden bis zu 12 mal nachgeholt. Pose `musik`. Prefab-Wörter `exakt`, `nahe PREFIX MIN MAX`. Grenze etwa 60 Leute in der Nähe (OWES_NAH_MAX).
- cg_players.cpp CG_OwTanz: zweite Tabelle für die Band (wippen, Hände unten).
## Belegte Ursache: Jabba erschien nicht
"platz" misst dort, wo der Spieler selbst steht. Sein eigener Körper machte die Stelle besetzt, Jabba (0,0) fiel für diesen Besuch weg, die Figuren daneben standen. Jetzt zählt der Spieler beim Messen nicht mit und Fehlende werden nachgeholt. Im Probelauf hier nachgestellt: erscheint, sobald der Spieler zur Seite geht.
## Daten
- Neu: leben.txt, gedanken.txt, quests_meister.txt, quests_spuren.txt (spur_* und jg_*). Texte einzeln in wip/v263/texte, zusammen.py baut daraus pk/ und zv/ (aus v2.62b).
- Szenen für das Holonetz-Menü: Präfix c_ (Cantina), g_ (Gasse), l_ (Laden, Strasse) in ensembles_welt.txt, x_ (Tänzerinnen, Band) in ensembles_zivil.txt. Menü: menue.py. Jede Szene höchstens 4 Figuren.
- Prüfen: wip/v263/tools/check63.py (im Ordner openworld, Argumente dialoge.txt quests.txt), check_zivil63.py (15 Meldungen zu Weequay-Listen sind alt).
## Testspiel (sehr nützlich)
Unter wip/v263/testspiel: Befehle ow_tens WORT NAME und ow_tlist (Szenen mit Figuren und Animation), Skripte t1 bis t9, run.sh. Aufbau wie testspiel vom Schwarzen Stern. Baufallen unter Linux: -fpermissive, in Ratl/vector_vs.h den assert in capacity() streichen, in Ravl/CVec.cpp std::isfinite. Dazu leere base/ext_data/weapons.dat und items.dat, ui/menus.txt, ui/ingame.txt, ui/jahud.txt, MovieDuels-SP-default.cfg.
Geprüft: Jabba, Band, Tänzerinnen mehrfach, Löschen, Wiederkommen nach dem Laden, Brücke mit allen Leuten, Schiff mit Crew und Ordan. Nicht prüfbar: echte Animationen, Aussehen, die Karten duel_jabba, yt2000e und the_academy_v3 selbst.
## Annahmen
- Ila fordert nach 3, 7 und 12 Stunden gemeinsamer Spielzeit.
- Ordans Tod ist keine Kanonfigur. Er erwähnt "die Laute, Kleine" als Brücke zu Padawan Nima Sool (v2.64).
- Musikinstrumente gibt es nicht im Bestand.
## Offen
v2.64 "Leben je Rolle" (Branch claude/project-thread-4159ic, wip/leben-v264).
