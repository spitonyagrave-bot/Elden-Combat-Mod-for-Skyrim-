# Orte der neuen Sternkarte: Viertel, Zeichen und ein Satz je Karte. Die Reihenfolge hier gibt die Nummern auf der Karte.
# Planeten, Namen und Missionen kommen aus daten.py. Zeichen: L Laden oder Dienste, G Gefahr, B Bar, S Schiff (zu Hause)
# (Viertel, [(Karte, Zeichen, Satz)])
O = {
"coruscant": [
 ("Obere Stadt", [
  ("spice", "L", "Hochhaeuser, Laeden und Speeder. Hier beginnt man, wenn man frisch gelandet ist."),
  ("bacrana", "L B", "Bars und Neonlicht auf den mittleren Ebenen. Nachts am schoensten."),
  ("duel_coruscantcity", "", "Dachterrassen ueber dem Verkehr. Gute Sicht, wenig Zeugen."),
  ("dex_club", "L B", "Dex kennt jeden und kocht fuer jeden. Fuer ein Geruecht reicht ein Kaf."),
  ("duel_coruscantlp", "", "Landeplattform fuer Leute, die nicht durch die Kontrolle wollen."),
 ]),
 ("Senat und Kanzler", [
  ("duel_senate", "", "Tausende Logen, eine Stimme in der Mitte."),
  ("duel_office", "", "Das Buero des Kanzlers. Rote Teppiche, wenig Antworten."),
  ("md_ch_palp", "", "Palpatines private Raeume im Senatsgebaeude."),
  ("EpIIIPalpatineRooftopFinalMap2", "", "Dach und Fenstersims beim Kanzler. Tief unten der Verkehr."),
 ]),
 ("Jedi-Tempel", [
  ("duel_jeditemple", "", "Die grossen Hallen des Ordens."),
  ("duel_jt_garden", "", "Baeume, Wasser und Stille mitten in der Stadt."),
  ("duel_jt_outside", "", "Die breite Treppe vor dem Tempel."),
  ("duel_jt_training", "", "Hier ueben Juenglinge den ersten Hieb."),
  ("duel_jt_tfu", "", "Das Archiv. Was hier fehlt, gibt es angeblich nicht."),
 ]),
 ("Unterwelt", [
  ("2010_16", "L G B", "Cantinas, Schmuggler und Schlaeger. Nachts gehoert die Ebene den Kartellen."),
  ("2010_16a", "L B", "Dieselben Gassen bei Tag. Haendler, Bettler, neugierige Augen."),
  ("CoruscantStreets", "L", "Enge Strassen weit unter der Sonne."),
  ("impfact", "G", "The Works: verlassene Fabriken, in denen doch jemand arbeitet."),
 ])],
"byss": [("Landeplaetze", [("byss_outpost", "G", "Aussenposten im Tiefkern. Die Garde des Imperators fragt nicht zweimal.")])],
"corellia": [("Coronet", [
  ("bridgestreet_tcl", "L", "Einkaufsstrasse unter den Bruecken von Coronet."),
  ("cwtp", "G", "Altes Wasserwerk. Unten klopft mehr als nur die Pumpe."),
  ("alzoc3", "", "Raumhafen von Coronet. Frachter, Zoll und offene Haende."),
 ])],
"garnison": [("Stuetzpunkte", [
  ("ISF", "G", "Lager der Sturmtruppen mit Mauern, Wachen und Hangar."),
  ("JKG_ImperialBase", "G", "Grosse Basis mit Kasernen und Kommandoraum."),
  ("mp/siege_imperial_b4", "G", "Festung auf Fels. Wer hinein will, braucht einen Plan."),
  ("mp/siege_imperial_facility", "G", "Versiegelte Anlage. Im Register steht nur eine Nummer."),
 ])],
"onderon": [("Iziz", [("duel_onderon_palace", "", "Der Palast ueber der ummauerten Stadt. Draussen beginnt der Dschungel.")])],
"jedha": [("Heilige Stadt", [
  ("jedhacity", "L", "Maerkte und Pilger auf dem Tafelberg."),
  ("duel_jedhacity", "", "Die Gassen rund um den Tempel der Whills."),
 ])],
"naboo": [("Theed", [("duel_theed", "", "Kuppeln, Wasserfaelle und der Hangar unter dem Palast.")])],
"taris": [("Ruinenstadt", [
  ("duel_taris_horizons", "", "Zerbrochene Tuerme unter gelbem Himmel."),
  ("Taris_RP", "L G", "Die Unterstadt. Wer hier lebt, lebt vom Fund."),
 ])],
"malachor": [("Unter der Oberflaeche", [("duel_malachor_trayus_academy", "G", "Die alte Sith-Akademie von Trayus. Die Steine hoeren zu.")])],
"dantooine": [("Grasland", [("duel_dantooine_enclave", "", "Die verfallene Jedi-Enklave zwischen den Feldern.")])],
"mygeeto": [("Kristallstaedte", [("duel_mygeeto", "G", "Eisige Bruecken zwischen den Tuermen des Bankenclans.")])],
"yavin": [("Dschungel", [
  ("the_academy_v3", "L", "Der grosse Tempel der Massassi. Hier wird gelernt und gehandelt."),
  ("duel_yavin", "", "Lichtung vor den Ruinen im Dschungel."),
 ])],
"korriban": [("Tal der Dunklen Lords", [
  ("mp/ffa_korac", "G", "Die Akademie der Sith im roten Fels."),
  ("(x-sith)TEMPLE_v4", "G", "Ein Tempel, der mehr nimmt als er gibt."),
  ("korriban_holdout", "G", "Verlassene Festung am Rand des Tals."),
  ("duel_korriban_sith_academy", "G", "Vorhof der Akademie, bewacht von Statuen."),
 ])],
"mandalore": [("Sundari", [
  ("duel_mandalore", "", "Die Kuppelstadt aus Glas und Stahl."),
  ("duel_mandalore_night", "G", "Sundari nach der Sperrstunde. Death Watch auch."),
 ])],
"narshaddaa": [("Mond der Schmuggler", [
  ("ow_narshaddaa", "L G B", "Neon, Dreck und Casino. Hier verliert man Geld oder mehr."),
  ("ffa_ns_streets", "L G", "Strassen zwischen Tuermen, die niemand fertig gebaut hat."),
  ("ffa_ns_hideout", "G", "Ein Versteck. Wessen, erfaehrt man meist zu spaet."),
 ])],
"geonosis": [("Rote Wueste", [
  ("duel_geonosis_battle", "G", "Staub, Wracks und Kanonen vom ersten Tag des Krieges."),
  ("duel_geonosis_arena", "G", "Die Arena von Petranaki. Die Raenge sind nie leer."),
  ("duel_geonosis_hangar", "G", "Droidenfabrik und Hangar tief im Fels."),
 ])],
"tatooine": [
 ("Mos Eisley", [
  ("mos_eisley_trap_v1", "L B", "Raumhafen und Cantina. Man sollte vorsichtig sein."),
  ("JKG_Mos_Eisley_Arena", "G", "Eine Grube, Wetten und jemand, der sie eintreibt."),
  ("tatooine_nights_v2", "L", "Die Stadt nach Sonnenuntergang, beide Sonnen."),
 ]),
 ("Andere Staedte", [
  ("duel_mos_espa", "L", "Heimat der Podrenner und der Haendler."),
  ("SJC_JKG_PREVIEW", "", "Mos Kreetle, klein, heiss und vergessen."),
  ("ff_tatooine_v1", "L", "Eine Siedlung am Rand der Duenen."),
  ("tatooine_rpg", "L", "Grosse Stadt mit Laeden, Werkstatt und Umland."),
 ]),
 ("Hutten und Jawas", [
  ("duel_jabba", "G", "Jabbas Palast. Bitte nicht auf das Gitter treten."),
  ("JKG_Jawa_Fortress", "", "Eine Festung aus Schrott. Alles ist zu verkaufen."),
 ]),
 ("Duenenmeer", [
  ("duel_tusken", "G", "Zelte der Tusken. Sie kommen wieder, und in groesserer Zahl."),
  ("duel_lars_homestead_day", "", "Eine Feuchtfarm, zwei Sonnen, viel Horizont."),
  ("duel_tatooine_outpost", "L", "Aussenposten fuer Wasser, Teile und Neuigkeiten."),
 ])],
"mustafar": [("Lavawelt", [
  ("duel_mustafar", "G", "Bunker ueber dem Lavastrom."),
  ("duel_mus_both", "G", "Der Lavafluss selbst. Hoeher stehen hilft."),
  ("duel_vad_castle", "G", "Vaders Festung aus schwarzem Stein."),
 ])],
"nur": [("Unter dem Meer", [("wbsc", "G", "Die Festung der Inquisitoren. Fuer Jedi ohne Rueckweg.")])],
"utapau": [("Dolinen", [
  ("duel_utapau", "", "Pau City, gebaut in die Wand eines Schlundes."),
  ("duel_utapau_lp", "G", "Plattform auf der zehnten Ebene."),
 ])],
"scarif": [("Inselwelt", [("duel_scarif", "G", "Die Zitadelle mit dem Archiv, unter Palmen und Schild.")])],
"kamino": [("Tipoca City", [
  ("duel_kamino", "", "Weisse Gaenge, Regen und Klone in Reihen."),
  ("the_citadel", "", "Trainingsanlage. Hier wird jede Truppe geprueft."),
 ])],
"hoth": [("Echo-Basis", [
  ("hoth_assault", "G", "Graeben, Geschuetze und Schildgenerator im Schnee."),
  ("duel_hoth", "", "Die Gaenge der Basis unter dem Eis."),
 ])],
"bespin": [("Wolkenstadt", [
  ("duel_cloudcity", "", "Frostkammer und Schacht im Bauch der Stadt."),
  ("ffa_bespin_city", "L B", "Promenade, Laeden und Lounge ueber den Wolken."),
  ("FFA_New_bespin", "", "Landeplattformen im Abendlicht."),
 ])],
"ilum": [("Eiswelt", [("mp/ffa_ilum", "", "Hoehle der Kristalle. Jeder findet, was er fuerchtet.")])],
"rand": [("Abseits der Routen", [
  ("rpg_yalara_2_5", "L", "Yalara, eine Stadt mit Maerkten und eigenen Regeln."),
  ("cavrilhu", "G B", "Piratennest. Hondo nennt es Gastfreundschaft."),
  ("rpg_rift", "", "Die Rift-Enklave, versteckt vor Orden und Imperium."),
  ("chasm", "G", "Velan Core, eine Schlucht mit langer Erinnerung."),
  ("duel_telos_citadel_station", "", "Station ueber dem verwundeten Telos."),
 ])],
"flotte": [
 ("Dein Schiff", [("yt2000e", "S L", "Zu Hause. Crew, Werkbank und Koje warten.")]),
 ("Republik und Separatisten", [
  ("venator", "", "Ein Venator der Republik, mit Hangar und Bruecke."),
  ("acclamator_bridge", "", "Einsatzbruecke eines Truppentransporters."),
  ("duel_tradefed", "G", "Flaggschiff der Separatisten."),
  ("mp/sith_vessel_mp", "G", "Count Dookus privates Schiff."),
 ]),
 ("Imperiale Flotte", [
  ("ROisd1sp", "G", "Die Executrix, Sternzerstoerer der ersten Reihe."),
  ("mp_ImpClass1_SD", "G", "Bruecke eines Sternzerstoerers."),
  ("mp_Imp_Exec", "G", "Vaders Station. Niemand kommt zufaellig her."),
  ("duel_executor", "G", "Die Executor, laenger als manche Stadt."),
  ("carrack", "G", "Kreuzer eines Moffs."),
  ("ffa_44", "G", "Dunkle Spirale. In keinem Flottenregister."),
 ]),
 ("Rebellen und Verlorene", [
  ("duel_profundity", "", "Admiral Raddus' Flaggschiff."),
  ("duel_tantiveiv", "", "Weisse Gaenge und eine Botschaft, die hinaus muss."),
  ("ffa_45", "G", "Star Trap. Der Funkspruch laeuft in Schleife."),
 ])],
"todesstern": [("Kampfstation", [
  ("ffa_sdstar", "G", "Gaenge, Hangar und Haftblock."),
  ("duel_deathstar", "G", "Nahe am Reaktorschacht."),
  ("duel_emperor", "G", "Der Thronsaal mit Blick auf die Schlacht."),
  ("ffa_deathstar", "G", "Die Station aus den alten Legenden."),
  ("duel_deathstar_tfu", "G", "Beobachtungsraum ueber dem Superlaser."),
 ])],
"schlund": [("Ohne Eintrag", [("ow_schwarzerstern", "G", "Eine Station ohne Kennung zwischen schwarzen Loechern.")])],
"ossus": [("Alte Bibliothek", [("ow_ossus", "G", "Ein Riss im Fels, darunter eine Kammer, die niemand oeffnen sollte.")])],
}
