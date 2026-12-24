# Sternkarte v34 (Probe Schwarzer Stern: Ort "schlund", nur sichtbar, wenn das Spiel ow_sk_da_schlund setzt = Karte vorhanden) auf v32 (v2.62b: Nur mit der Festung, Todesstern auch nach Order 66) auf v31 (v2.62: Imperiale Basen, neue Coruscant Heights) auf Basis von v29 (Galaxis nach Joels Vorlage 17.12.2026): Planeten, Karten, Missionen.
# key = Planet-Schluessel (gleich wie "planet" in openworld/<karte>.txt und ow_k_<key>), x/y = Bildschirm 640x480.
# farbe = Grundfarbe fuer das Planetenbild, art = Bildstil.
# herr = (Klonkriege, Imperium) wer herrscht; ger = (Klonkriege, Imperium) Geruecht "Heute hier".
# karten = Landeplaetze (Text, Karte) in der Reihenfolge der alten Seiten; uw = Unterwelt-Schluessel fuer ow_k_<uw>.
P = [
 dict(key="coruscant", name="CORUSCANT", reg="Kernwelten", x=228, y=252, farbe=(0.55,0.55,0.62), art="stadt",
      herr=("Galaktische Republik", "Galaktisches Imperium"), uw=["coruscant"],
      ger=("Im Senat wird ueber die Militaerreform gestritten.", "Das ISB durchsucht die unteren Ebenen nach Rebellen."),
      karten=[("Coruscant Heights","spice"),("Heights Nightlife","bacrana"),("Unterwelt (Nacht)","2010_16"),("Unterwelt (Tag)","2010_16a"),
              ("Strassen","CoruscantStreets"),("Dex' Diner","dex_club"),("Dach beim Kanzler","EpIIIPalpatineRooftopFinalMap2"),
              ("Palpatines Buero","md_ch_palp"),("Jedi-Tempel","duel_jeditemple"),("Tempelgarten","duel_jt_garden"),
              ("Vor dem Tempel","duel_jt_outside"),("Trainingshalle","duel_jt_training"),("Archiv","duel_jt_tfu"),
              ("Landeplattform","duel_coruscantlp"),("Kanzlerbuero","duel_office"),("Senatsrotunde","duel_senate"),
              ("Obere Ebenen","duel_coruscantcity"),("Forschungsanlage (The Works)","impfact")]),
 dict(key="byss", name="BYSS", reg="Tiefkern", x=183, y=222, farbe=(0.45,0.25,0.55), art="dunkel",
      herr=("Unbekannt (Tiefkern)", "Der Imperator"), uw=[],
      ger=("Kein Schiff kommt durch die Tiefkern-Routen.", "Die Imperiale Garde riegelt den Aussenposten ab."),
      karten=[("Byss Aussenposten","byss_outpost")]),
 dict(key="corellia", name="CORELLIA", reg="Kernwelten", x=268, y=292, farbe=(0.35,0.55,0.45), art="erde",
      herr=("Corellianische Sicherheit", "Imperium (Werften)"), uw=["corellia"],
      ger=("In Coronet werden Frachter ohne Fragen umgebaut.", "Die Werften bauen Sternzerstoerer, die Docks sind voll Spitzel."),
      karten=[("Bridge Street","bridgestreet_tcl"),("Wasserwerk","cwtp"),("Raumhafen Coronet","alzoc3")]),
 dict(key="garnison", name="IMPERIALE GARNISONEN", reg="Kolonien", x=262, y=200, farbe=(0.5,0.5,0.52), art="grau",
      herr=("Republik (Werften)", "Imperiale Armee"), uw=[],
      ger=("Hier entstehen neue Kasernen fuer die Klonarmee.", "Sturmtruppen ueben fuer die naechste Belagerung."),
      karten=[("Imperiales Lager","ISF"),("Imperiale Basis","JKG_ImperialBase"),("Belagerung: Festung","mp/siege_imperial_b4"),
              ("Belagerung: Anlage","mp/siege_imperial_facility")]),
 dict(key="onderon", name="ONDERON", reg="Innerer Rand", x=176, y=292, farbe=(0.3,0.5,0.3), art="erde",
      herr=("Koenig Dendup / Separatisten", "Imperium"), uw=["onderon"],
      ger=("Rebellen aus dem Dschungel greifen Iziz an.", "Saw Gerreras alte Kaempfer verstecken sich in den Bergen."),
      karten=[("Palast von Iziz","duel_onderon_palace")]),
 dict(key="jedha", name="JEDHA", reg="Mittlerer Rand", x=128, y=262, farbe=(0.75,0.68,0.55), art="mond",
      herr=("Pilger und Tempelwaechter", "Imperiale Besatzung"), uw=["jedha"],
      ger=("Pilger bringen Kyberkristalle in die Heilige Stadt.", "Das Imperium schafft Kyber aus dem Tempel fort."),
      karten=[("Heilige Stadt","jedhacity"),("Jedha (Movie Duels)","duel_jedhacity")]),
 dict(key="naboo", name="NABOO", reg="Mittlerer Rand", x=248, y=358, farbe=(0.3,0.55,0.75), art="erde",
      herr=("Koenigin von Naboo (Republik)", "Imperium (Heimat Palpatines)"), uw=[],
      ger=("In Theed bereitet man ein Fest vor.", "Imperiale Ehrengarden stehen vor dem Palast."),
      karten=[("Theed","duel_theed")]),
 dict(key="taris", name="TARIS", reg="Aeusserer Rand", x=102, y=202, farbe=(0.5,0.45,0.4), art="stadt",
      herr=("Ruinen (niemand)", "Ruinen (niemand)"), uw=["taris"],
      ger=("Pluenderer graben in den alten Ruinen.", "Schmuggler nutzen die Ruinen als Versteck."),
      karten=[("Taris","duel_taris_horizons"),("Taris Unterstadt","Taris_RP")]),
 dict(key="malachor", name="MALACHOR", reg="Aeusserer Rand", x=86, y=150, farbe=(0.35,0.33,0.35), art="dunkel",
      herr=("Niemand (verfluchte Welt)", "Niemand (verfluchte Welt)"), uw=[],
      ger=("Kein Navigator fliegt freiwillig hierher.", "Ein Inquisitor soll hier etwas suchen."),
      karten=[("Trayus-Akademie","duel_malachor_trayus_academy")]),
 dict(key="dantooine", name="DANTOOINE", reg="Aeusserer Rand", x=160, y=128, farbe=(0.5,0.62,0.35), art="erde",
      herr=("Bauern (Republik)", "Imperium (kaum Truppen)"), uw=[],
      ger=("In der alten Enklave sieht man nachts Licht.", "Eine Rebellenzelle soll hier gelandet sein."),
      karten=[("Dantooine-Enklave","duel_dantooine_enclave")]),
 dict(key="mygeeto", name="MYGEETO", reg="Aeusserer Rand", x=236, y=116, farbe=(0.75,0.85,0.95), art="eis",
      herr=("Bankenclan / Separatisten", "Imperium"), uw=[],
      ger=("Die Republik belagert die Kristallstaedte.", "In den Ruinen liegt noch Beute aus dem Krieg."),
      karten=[("Mygeeto","duel_mygeeto")]),
 dict(key="yavin", name="YAVIN 4", reg="Aeusserer Rand", x=342, y=112, farbe=(0.3,0.55,0.3), art="erde",
      herr=("Niemand (Dschungel)", "Rebellen-Allianz (geheim)"), uw=[],
      ger=("In den Tempeln sollen alte Jedi trainieren.", "Rebellenjaeger starten nachts aus dem Tempel."),
      karten=[("Jedi-Tempel (Yavin 4)","the_academy_v3"),("Yavin 4","duel_yavin")]),
 dict(key="korriban", name="KORRIBAN", reg="Aeusserer Rand", x=398, y=158, farbe=(0.75,0.35,0.2), art="wueste",
      herr=("Niemand (Sith-Welt)", "Inquisitorius"), uw=[],
      ger=("Grabraeuber verschwinden im Tal der Dunklen Lords.", "Inquisitoren bringen Gefangene in die Graeber."),
      karten=[("Sith-Akademie","mp/ffa_korac"),("Sith-Tempel","(x-sith)TEMPLE_v4"),("Verlassene Festung","korriban_holdout"),
              ("Akademie (Movie Duels)","duel_korriban_sith_academy")]),
 dict(key="mandalore", name="MANDALORE", reg="Aeusserer Rand", x=314, y=168, farbe=(0.75,0.7,0.55), art="wueste",
      herr=("Herzogin Satine (neutral)", "Imperium und Clans"), uw=["mandalore"],
      ger=("Death Watch rekrutiert in Sundari.", "Die Clans streiten, wer den Thron verdient."),
      karten=[("Sundari","duel_mandalore"),("Sundari bei Nacht","duel_mandalore_night")]),
 dict(key="narshaddaa", name="NAR SHADDAA", reg="Hutt-Raum", x=372, y=252, farbe=(0.45,0.55,0.35), art="stadt",
      herr=("Hutten", "Hutten"), uw=["narshaddaa"],
      ger=("Ein Hutte zahlt doppelt fuer einen Jedi-Kopf.", "Die Gilde sucht Jaeger fuer einen grossen Auftrag."),
      karten=[("Strassen","ffa_ns_streets"),("Versteck","ffa_ns_hideout")]),
 dict(key="geonosis", name="GEONOSIS", reg="Aeusserer Rand", x=318, y=322, farbe=(0.8,0.45,0.25), art="ring",
      herr=("Separatisten", "Imperium (Sperrgebiet)"), uw=[],
      ger=("Die Droidenfabriken laufen Tag und Nacht.", "Niemand darf landen. Man hoert von Bauarbeiten im Orbit."),
      karten=[("Schlachtfeld","duel_geonosis_battle"),("Arena","duel_geonosis_arena"),("Droidenfabrik","duel_geonosis_hangar")]),
 dict(key="tatooine", name="TATOOINE", reg="Aeusserer Rand", x=394, y=330, farbe=(0.85,0.66,0.40), art="wueste",
      herr=("Hutten (Jabba)", "Hutten (Jabba)"), uw=["tatooine"],
      ger=("Jabba sucht Jaeger fuer einen Kopfgeldauftrag.", "Sturmtruppen suchen in Mos Eisley nach zwei Droiden."),
      karten=[("Tatooine RPG","tatooine_rpg"),("Mos Espa","duel_mos_espa"),("Mos Eisley","mos_eisley_trap_v1"),
              ("Mos Kreetle","SJC_JKG_PREVIEW"),("Stadt bei Nacht","tatooine_nights_v2"),("Siedlung","ff_tatooine_v1"),
              ("Jabbas Palast","duel_jabba"),("Jawa-Festung","JKG_Jawa_Fortress"),("Arena Mos Eisley","JKG_Mos_Eisley_Arena"),
              ("Tusken-Lager","duel_tusken"),("Lars-Gehoeft","duel_lars_homestead_day"),("Aussenposten","duel_tatooine_outpost")]),
 dict(key="mustafar", name="MUSTAFAR", reg="Aeusserer Rand", x=302, y=402, farbe=(0.85,0.3,0.1), art="lava",
      herr=("Separatisten-Rat (versteckt)", "Inquisitorius / Vader"), uw=[],
      ger=("Der Rat der Separatisten soll sich hier verstecken.", "In Vaders Festung brennt die ganze Nacht Licht."),
      karten=[("Bunker","duel_mustafar"),("Lavafluss","duel_mus_both"),("Vaders Festung","duel_vad_castle")]),
 dict(key="nur", name="NUR (FESTUNG)", reg="Mustafar-System", x=342, y=436, farbe=(0.2,0.42,0.55), art="mond",
      herr=("Verlassener Wassermond", "Inquisitorius"), uw=[],
      ger=("Ein Mond aus Wasser. Niemand landet hier.", "Unter dem Ozean brennt Licht. Dort jagt man Jedi."),
      karten=[("Festung Inquisitorius","wbsc")]),
 dict(key="utapau", name="UTAPAU", reg="Aeusserer Rand", x=222, y=410, farbe=(0.7,0.65,0.45), art="mond",
      herr=("Separatisten (besetzt)", "Imperium"), uw=[],
      ger=("General Grievous soll hier gesehen worden sein.", "Klon-Veteranen bewachen die Dolinen."),
      karten=[("Pau City","duel_utapau"),("Landeplattform","duel_utapau_lp")]),
 dict(key="scarif", name="SCARIF", reg="Aeusserer Rand", x=410, y=404, farbe=(0.3,0.7,0.75), art="erde",
      herr=("Abgelegen, kaum besiedelt", "Imperium (Archiv-Zitadelle)"), uw=[],
      ger=("Kaum ein Schiff verirrt sich hierher.", "Der Schild um den Planeten ist zu, keiner kommt rein."),
      karten=[("Zitadelle","duel_scarif")]),
 dict(key="kamino", name="KAMINO", reg="Wilder Raum", x=62, y=336, farbe=(0.3,0.45,0.75), art="erde",
      herr=("Kaminoaner (Republik)", "Imperium"), uw=[],
      ger=("Eine neue Klon-Charge wird ausgeliefert.", "Die Klon-Anlagen werden geschlossen."),
      karten=[("Tipoca City","duel_kamino"),("Citadel (Training)","the_citadel")]),
 dict(key="hoth", name="HOTH", reg="Anoat-Sektor", x=118, y=412, farbe=(0.85,0.9,0.95), art="eis",
      herr=("Niemand (Eiswelt)", "Rebellen-Allianz (Echo-Basis)"), uw=[],
      ger=("Nur Wampas und Schnee.", "Ein Suchdroide ist im Eis gelandet."),
      karten=[("Echo-Basis","hoth_assault"),("Echo-Basis (MD)","duel_hoth")]),
 dict(key="bespin", name="BESPIN", reg="Anoat-Sektor", x=168, y=388, farbe=(0.85,0.6,0.45), art="gas",
      herr=("Wolkenstadt (neutral)", "Lando Calrissian (Baron)"), uw=["bespin"],
      ger=("In der Wolkenstadt wird um Tibanna-Gas gefeilscht.", "Ein Sternzerstoerer haengt ueber der Stadt."),
      karten=[("Cloud City","duel_cloudcity"),("Cloud City Stadt","ffa_bespin_city"),("Cloud City Plattform","FFA_New_bespin")]),
 dict(key="ilum", name="ILUM", reg="Unbekannte Regionen", x=38, y=240, farbe=(0.8,0.88,0.95), art="eis",
      herr=("Jedi-Orden (heilig)", "Imperium (Kyber-Abbau)"), uw=[],
      ger=("Junge Jedi suchen ihren Kristall.", "Das Imperium hoehlt den Planeten aus."),
      karten=[("Kyber-Mine","mp/ffa_ilum")]),
 dict(key="rand", name="VERBORGENE WELTEN", reg="Aeusserer Rand", x=44, y=112, farbe=(0.5,0.55,0.6), art="grau",
      herr=("Piraten und Einsiedler", "Piraten und Einsiedler"), uw=["yalara", "piraten"],
      ger=("Hondo Ohnaka verkauft alles, was nicht festgeschraubt ist.", "Piraten bieten imperiale Ware an."),
      karten=[("Yalara-Stadt","rpg_yalara_2_5"),("Piratennest","cavrilhu"),("Rift-Enklave","rpg_rift"),("Velan Core (Schlucht)","chasm"),
              ("Citadel-Station (Telos)","duel_telos_citadel_station")]),
 dict(key="flotte", name="FLOTTE UND SCHIFFE", reg="Hyperraum", x=300, y=228, farbe=(0.6,0.62,0.66), art="schiff",
      herr=("Republik und Separatisten", "Imperiale Flotte"), uw=[],
      ger=("Die Flotten sammeln sich fuer die naechste Schlacht.", "Die Todesschwadron jagt die Rebellenflotte."),
      karten=[("Separatisten-Flaggschiff","duel_tradefed"),("Dookus Schiff","mp/sith_vessel_mp"),("Executrix","ROisd1sp"),
              ("Sternzerstoerer-Bruecke","mp_ImpClass1_SD"),("Venator","venator"),("Einsatzbruecke","acclamator_bridge"),("Carrack-Kreuzer (Moff)","carrack"),("Vaders Station","mp_Imp_Exec"),
              ("Executor","duel_executor"),("Profundity","duel_profundity"),("Tantive IV","duel_tantiveiv"),
              ("Dunkle Spirale","ffa_44"),("Star Trap","ffa_45"),("YT-2000","yt2000e")]),
 dict(key="todesstern", name="TODESSTERN", reg="Tiefraum", x=420, y=204, farbe=(0.55,0.56,0.58), art="todesstern",
      herr=("Noch nicht gebaut", "Imperium"), uw=[],
      ger=("Geruechte ueber eine geheime Waffe.", "Die Kampfstation ist einsatzbereit."),
      karten=[("Todesstern","ffa_sdstar"),("Todesstern (MD)","duel_deathstar"),("Thronsaal","duel_emperor"),
              ("Todesstern (Legends)","ffa_deathstar"),("Todesstern (TFU)","duel_deathstar_tfu")]),
 dict(key="schlund", name="DER SCHLUND", reg="Kessel-Sektor", x=422, y=284, farbe=(0.9,0.5,0.2), art="loch", da="ow_sk_da_schlund",
      herr=("Niemand", "Niemand. Offiziell."), uw=[],
      ger=("Schwarze Loecher und Schweigen.", "Schiffe hoeren hier Stimmen. Eine nennt einen Namen."),
      karten=[("Ohne Kennung","ow_schwarzerstern")]),
]

# Aera-Regeln, die von den alten Seiten abweichen (v2.62b)
AERA = {"wbsc": {"2", "3"}, "ffa_sdstar": {"2", "3"}, "duel_deathstar": {"2", "3"}, "ffa_deathstar": {"2", "3"},
        "duel_deathstar_tfu": {"2", "3"}, "ow_schwarzerstern": {"2", "3"}}

# Missionen der Kampagnen (Wort, Karte, Titel, Kampagne) - aus den Questdateien von v2.52
M = [l.split("|") for l in """jedi1|duel_geonosis_hangar|Funken ueber Geonosis|Jedi
jedi2|duel_kamino|Leck in Tipoca|Jedi
jedi3|duel_theed|Der Gouverneur|Jedi
jedi4|duel_mandalore_night|Die Nacht von Sundari|Jedi
jedi5|duel_tradefed|Das Herz des Schattens|Jedi
sithk1|duel_geonosis_arena|Die Arena|Sith KK
sithk2|duel_jabba|Der Hutten-Pakt|Sith KK
sithk3|duel_mandalore|Die Todeswache|Sith KK
sithk4|duel_jeditemple|Der Holocron-Raub|Sith KK
sithk5|duel_mustafar|Der Befehl|Sith KK
exil1|mos_eisley_trap_v1|Kein Ort zum Verstecken|Exil
exil2|duel_dantooine_enclave|Das Leuchtfeuer|Exil
exil3|ffa_bespin_city|Passage nach Bespin|Exil
exil4|cavrilhu|Hondos Preis|Exil
exil5|ISF|Die Festung|Exil
klon1|the_citadel|Die letzte Pruefung|Klon
klon2|duel_geonosis_battle|Sand von Geonosis|Klon
klon3|2010_16a|Landurlaub|Klon
klon4|duel_kamino|Was Fives wusste|Klon
klon5|duel_utapau|Befehl 66|Klon
sith1|duel_korriban_sith_academy|Das Fluestern im Tal|Sith
sith2|2010_16|Der Pass-Schmied|Sith
sith3|JKG_Mos_Eisley_Arena|Die Grube von Mos Eisley|Sith
sith4|mp_Imp_Exec|Vaders Pruefung|Sith
sith5|duel_malachor_trayus_academy|Das Fluestern von Malachor|Sith
ven1|venator|Erster Alarm|Basen
ven2|venator|Deck Vier|Basen
ven3|acclamator_bridge|Die Fregatte|Basen
ven4|venator|Letzter Start|Basen
star1|ffa_45|Der Stern, der ruft|Basen
star2|ffa_45|Das falsche Wort|Imperium
dark1|ffa_44|Alle Namen|Basen
dark2|ffa_44|Inventur|Imperium
golf1|chasm|Was die Schlucht behielt|Basen""".split("\n")]

# ---------------- neue Sternkarte: Orte mit eigener pk3 (nur anklickbar, wenn die Karte da ist)
for p in P:
    if p["key"] == "narshaddaa": p["karten"].insert(0, ("Nar Shaddaa, Nachtviertel", "ow_narshaddaa"))
P.append(dict(key="ossus", name="OSSUS", reg="Aeusserer Rand", x=286, y=128, farbe=(0.62,0.50,0.34), art="wueste",
      herr=("Niemand (Ruinenwelt)", "Niemand (Ruinenwelt)"), uw=[],
      ger=("Alte Bibliothekare sollen Spuren hinterlassen haben.", "Jemand hat unter den Ruinen etwas geoeffnet."),
      karten=[("Kammer unter Ossus","ow_ossus")]))

KURZ = {"2010_16": "Unterwelt, Nacht", "2010_16a": "Unterwelt, Tag", "duel_tradefed": "Flaggschiff der CIS", "mp_ImpClass1_SD": "Sternzerstoerer", "carrack": "Carrack-Kreuzer"}
for p in P: p["karten"] = [(KURZ.get(m, t), m) for t, m in p["karten"]]
