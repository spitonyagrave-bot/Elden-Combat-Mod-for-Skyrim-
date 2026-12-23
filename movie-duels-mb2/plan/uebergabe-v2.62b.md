# Übergabe v2.62b "Testnotiz" (23.12.2026)
Branch claude/project-thread-7avzwl, enthält v2.62. Neue Arbeit davon abzweigen, Branch in md-mb2.yml eintragen. Punkte und Status: Whiteboard 4 im Projektordner.

## Neue Bausteine im Code
- g_openworld_wachen.inc: Streifen (2/4), Formationen (6), je Laden und Tageszeit neu gemischt. Listenwörter `streifen N`, `formation N`, `unterwelt`.
- g_openworld_gespraech.inc: Gespräche über Köpfen (openworld/gespraeche.txt), Gruppenbox, Crew hält still (OW_CrewStill, OW_Duellruhe), Steckt-Prüfung.
- g_openworld_hud.inc: OWHUD_Meldung (Übertitel unten, cvar ow_uebertitel_unten), OWHUD_Uhr (ow_hud_uhr), OWHUD_Echo, OWHUD_Ziel zweizeilig.
- g_openworld_ensemble.inc: Prefab-Wort `einmal` (nur einmal je Karte, Gruppe = erste 5 Buchstaben des Namens), Befehl `ensemble platz NAME` (genau am Spieler, alle Zeiten, ersetzt den alten Platz), `ensemble kleid` (wert tanz_kleid 0..5, Typen ow_z_tanz_N + b..f).
- g_openworld_schueler.inc: `schueler kleid 1|2`, `schueler klinge 1..7` (werte ila_kleid, ila_klinge), OWSch_Warteplatz (freier Platz im Raum), OWSch_Fremd (Orden/Exil: Ila nicht da, ausser OWL_AutorHier). Lektionen: wert ila_nach 1..3 = besprochen, öffnet die nächste.
- g_client.cpp SelectSpawnPoint: wbsc immer der mittlere Start.
- g_openworld_quest.cpp OWQ_Fuer: Farbe und Rolle im Questlog.
## Ursachen, die belegt sind
- Kind auf Ilum: Figuren der Gräber/Prüfungen heissen "ow_mp", das Gespräch schloss im nächsten Bild.
- Crew trotz "warten" im Kampf: SCF_LOOK_FOR_ENEMIES blieb an.
- Venator-Jäger: .npc "width 230" wird im SP zur Kiste, Start im Festen.
- Lektion 2 hing an wert schueler_missionen 1, die Antwort war unsichtbar.
## Daten
- Tatort-Jagd: quests_crew.txt tatort1..3, Start in ens_leiche/ens_gasse.
- rm_sith5 auf Karte chasm (rm_sith5_stationen.txt). Sternkarte führt die Mission weiter unter Malachor.
- Jabba: jabba_hof / band_ecke in ensembles_zivil.txt. duel_jabba.bsp liegt hier nicht, daher Platz per Klick.
- Prüfen: wip/basen-v262/tools/check62.py (im Ordner openworld, Argumente dialoge.txt quests.txt), texturen_pow2.py, wip/zivilisten-v2/tools/check_zivil.py (meldet Weequay-Typen des Spiels als Fehler, das ist nur die alte Regel).
## Offen
Alle [63]-Punkte in Whiteboard 4 = v2.63.

## Nachtrag: Besiegte ansprechen (Corin Dax, alle Missionen)
Belegt im Code: Ein Toter vor dem Knienden fing die Sichtlinie ab (MASK_SHOT enthält Leichen), dann öffnete kein Gespräch.
Ausserdem galt der Schutz "muss noch reden" nur für Missionen mit "rm_", nicht für Aufträge und andere Quests,
und ein später Treffer machte den Knienden wieder zum Feind. Welcher Weg bei Joel traf, ist nicht gemessen.
- OWD_Vorn: der Besiegte (OW_BesiegtEnt) gewinnt immer; OW_BesiegtRuhig hält ihn neutral und nimmt anderen das Ziel weg.
- OWE_FigurSchutz(quest, fig): 1 = Ziel einer Jagd (kind 6), Gefangennahme oder Gnade kniet bei 25 % statt zu sterben, 2 = Rivale r<name> zieht sich zurück.
- OWLB_Knoten: beginnt bei "besiegt", "gefangen" oder "gnade". ow_kein_knie = "Kein Erbarmen" gewählt, kämpft bis zum Ende.
- OWQ_Autor gilt jetzt für jede geschriebene Quest. Ausnahme verlorenes Duell (OWO_DuellEnde): weiter nur "rm_".
- OWL_RedeFigur/OWL_Beruhigen: Zeuge, Gefangener, Eskorte lassen sich trotz Fehltreffer ansprechen.
- Daro Keth: in einer Jagd vor v2.62b gefallen (lauf_riv_wann = 0) = lebt wieder, Bonus -2 (OWLB_Festung).
- "rival war schneller" kommt damit bei Jagden nicht mehr vor: sein Treffer zwingt den Jedi auf die Knie, du entscheidest.

## Nachtrag: Quests abbrechen, Kampagne startet nicht von vorn
Belegt im Code: OWM_Start setzte eine erledigte Mission auf 0 und vergass das alte Ende. Der Haken "[Kampagne]" (OWR_HakenBerechnen)
nimmt die erste nicht erledigte Mission, zeigte danach also wieder Mission 1.
- Wert alt_<quest> = letztes Ende, OWQ_Frueher(name) liest es. Alte Spielstände: ist eine spätere Mission derselben Kampagne erledigt, gilt die frühere auch als erledigt.
- Questlog: "Quest abbrechen", zweiter Klick innerhalb von 5 s bestätigt (OWQ_Abbrechen). Keine Strafe. Wiederholung = bleibt erledigt, sonst neu annehmbar, Auftrag = weg (Jagdspur bleibt bei 60 %).
- Liste zeigt "[Wiederholung]".
