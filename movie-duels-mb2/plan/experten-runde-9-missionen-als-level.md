# Expertenrunde 9: Missionen wie ein Raven-Level (10.12.2026, Vorschlag, NICHT gebaut)

Joel 10.12. 01:58: Missionen sind viel zu kurz und hektisch. Ablauf heute: Infos holen, reisen, Ziel steht 15 m vor dir,
10 Sekunden Kampf, naechste Mission. Er will: Die KARTE ist die Mission. Man muss durch Raum X, Y, Z, Wellen kommen erst,
wenn die vorige weg ist (kein Horde-Modus), Geschichte wird mit der Welt erzaehlt, mehrere Wege (kaempfen, schleichen,
Dialog), die Zielperson erst am Ende. JEDE Mission soll am Ende gut sein, die alten werden alle ueberarbeitet.

Team: Leveldesigner (Raven-Stil), Erzaehler, Spieldesigner, Lore-Waechter, Technik (Leistung).

## 1. Warum es sich hektisch anfuehlt (im Code geprueft, v2.38)
- Zielfigur steht 550-1400 Einheiten von deiner Ankunft (ca. 14-35 m) und dort, wo du sie BEIM ANKOMMEN SIEHST
  (g_openworld.cpp, Auto-Platz "nur wo der Spieler sie sehen kann"). Wachen stehen 150 Einheiten daneben.
- Eine Mission = eine Gruppe (0-3 Wachen + Ziel). Kein Weg dazwischen, keine zweite Welle, kein Zwischenziel.
- Die Spur (Verhoer) ist eine eigene Reise davor. Danach sofort Bericht und der naechste Auftrag.
- Das gilt fuer alle Quellen: 40 freie Befehle, 33 geschriebene Kapitel-Finale, 12 Order-66-Missionen,
  8 Quests aus quests.txt, Kopfgeldbrett, 5 Syndikats-Jobs, Jedi-Jagd. Alle nutzen dasselbe "Figur + Wachen nahe Ankunft".

## 2. Was ein Raven-Level ausmacht (JKA-Walkthroughs)
- Vjun "Ausserhalb von Bast Castle": Unterstand (erste Wache, Waffe finden) -> Steg (2 Wachen) -> Flur mit Raeumen
  -> Rampe (Zwischenstand) -> draussen im Saeureregen (schwere Wachen verfolgen dich, man kann durchrennen)
  -> Saeurebecken (Sprung-Hindernis) -> Unterstand mit Truppen -> Halle -> zwei Jedi -> Geschuetz-Plattform
  (erst alle Truppen weg, dann Geschuetz bedienen) -> Ziel: Schiff zerstoeren.
- Korriban "Katakomben": Verbuendete begruessen dich -> Katakomben (Reborn) -> grosse Halle (viele Reborn, Verbuendete
  koennen sterben) -> Lift -> Raetsel-Tuer -> Saeulenraum -> Hinterhalt von beiden Seiten -> Hoehle -> Grab
  (Freund helfen) -> Lava -> optionale Jedi (umgehbar) -> Stuetzen durchschlagen -> letzter Reborn.
- Muster: 6-12 Abschnitte, jede Gruppe klein (2-4), Pausen zwischen den Kaempfen, Tore/Hindernisse zwingen den Weg,
  Zwischenziel (Geschuetz, Tuer, Raetsel), Hinterhalt, optionale Kaempfe, Verbuendete, das Ziel ganz hinten.
- Quellen: portforward.com JKA-Walkthroughs (Vjun - Outside Bast Castle, Korriban - Catacombs), jkhub.org/wiki/Vjun_(mission).

## 3. Der neue Einsatz-Motor "Passagen" (Technik)
- Grundlage gibt es schon: das Laufnetz (v2.28, 128er Raster, Gehdistanz zu jedem Punkt, offene Plaetze vs. enge Gaenge).
- Bei Ankunft auf der Missionskarte: Gehdistanz von deiner Ankunft zu allen Punkten. Die Mission legt 3-5 STATIONEN
  auf 25 / 50 / 75 / 100 % des weitesten erreichbaren Weges (Ziel = ganz hinten). Kampfstationen bevorzugt auf offenen
  Plaetzen, Schleich-/Wachposten in Gaengen. Nichts davon ist beim Ankommen sichtbar.
- Jede Station hat EINEN Baustein (siehe 4). Die Gruppe der Station erscheint erst, wenn die vorige erledigt ist UND du
  dich naeherst (ausser Sicht, wie die Verfolger heute). Nach jeder Station 20-40 s Ruhe (Atempause, Text, Funk).
- Steht eine Station schlecht: Sternkarte-Knopf "Station hier setzen" (wie ow_platz/ow_hierher). Wird je Karte
  gespeichert, gilt dann fuer immer. (Vermutung: auf den meisten Karten passt die Automatik, gezeigt hat es noch keiner.)
- Fehlt der Karte die Laenge (kleine Duell-Karten), wird die Mission kuerzer (2 Stationen) statt ueberfuellt.

### Leistung (Joels Regel: nichts sammelt sich an)
- Hoechstens EINE Einsatz-Mission aktiv. Pruefung "Station erledigt / Spieler nah" einmal pro Sekunde, eine einzige
  Stelle im Code, keine Neuversuche, kein Nachspawnen.
- Hoechstens 4 Einsatz-Gegner gleichzeitig am Leben (+ Ziel + 2 Leibwachen am Ende). Hartmax der Karte gilt weiter
  (Korriban-Graeber 4). Ist die Karte voll, wartet die Station, bis Platz ist (kein Stapeln).
- Alles wird beim Kartenwechsel geloescht. Jede Welle kommt einmal, danach nie wieder.

## 4. Bausteine (aus diesen wird jede Mission gebaut)
1. KAMPFPOSTEN: 2-4 Gegner halten einen Platz.
2. PATROUILLE + SCHLEICHEN: 2-3 laufen eine Runde. Unbemerkt vorbei = Bonus (Credits/Moral je Fraktion). Gesehen = Alarm.
3. ALARM: einmalige Verstaerkung (2), kommt nur wenn du entdeckt wurdest. Danach nie wieder.
4. HINTERHALT: Gruppe kommt von hinten/vorn, wenn du die Station betrittst (wie Korriban "Hinterhalt von beiden Seiten").
5. KONTROLLPUNKT (Dialog): Wache spricht dich an. Bluffen (falsche Papiere), Bestechen, Machttrick, Ausweis der Fraktion,
   oder kaempfen. Lore: Trick nur bei schwachem Willen, Klone kann man mit dem richtigen Befehl durchwinken lassen.
6. GEFANGENER/ZEUGE (Dialog): sagt, wo das Ziel ist, oder will befreit werden (Verhoer A/C aus v2.38 hier eingebaut,
   statt eigener Reise davor).
7. TERMINAL/DATENKARTE: Use halten (3 s), Wachen kommen. Ergibt Code fuer die naechste Station oder Story-Text.
8. FUND (Welt erzaehlt): Leiche mit Datapad, abgehoerter Funk, Holonachricht, Graffiti. Ein Satz Geschichte.
9. VERBUENDETER: 1-2 Freunde (Rebellen, Klone, Jedi) gehen mit, koennen fallen. Fallen sie, merkt es der Bericht.
10. HALTEN: 2 kleine Wellen an einem Punkt verteidigen (nicht mehr als 2, kein Horde-Modus).
11. SABOTAGE: an 2 Punkten Ladung legen (Use), danach Rueckzug unter Feuer.
12. ESKORTE: jemanden durch 2 Stationen bringen.
13. VERFOLGUNG: Ziel flieht bei 50 % zur naechsten Station (gibt es fuer Jedi schon, jetzt fuer alle).
14. ZIEL: Zielperson mit 2 Leibwachen, eigener Satz vor dem Kampf, Entscheidung (toeten/gefangen/verschonen).
15. FINALER MOMENT: Funkspruch des Auftraggebers, Fluchtweg, Rueckweg mit einer letzten Gruppe (optional).

## 5. Jede Mission (neuer Ablauf, Stationen von Ankunft bis Ziel)
Abkuerzungen = Bausteine aus 4. Verhoer davor faellt weg (steckt jetzt im Level als 6).

### Freie Befehle (40)
Imperium
- Rebellenzelle: 8 Graffiti -> 2 Patrouille Rebellen -> 7 Sprengstoff-Plan im Terminal -> 4 Hinterhalt -> 14 Anfuehrer.
- Der ISB-Maulwurf: 5 Kontrollpunkt (Schlaeger) -> 6 Kontaktmann -> 2 schleichen (Maulwurf darf dich nicht sehen, sonst 13) -> 14 lebend.
- Gestohlene Plaene: 8 toter Werftarbeiter -> 1 Schmugglerposten -> 7 Lager-Terminal -> 13 Schmuggler flieht -> 14 Datenkarte.
- Jedi-Fluechtling: 8 Machtspur (Leichen ohne Wunden) -> 6 Zeuge -> 4 Hinterhalt mit Machtstoss -> 14 Jedi.
- Ein Jedi fuer das Inquisitorius: 1 Beschuetzer -> 5 Rebellen-Wache (Bluff) -> 2 -> 14 lebend, 9 Inquisitor wartet am Rueckweg.
- Der Waffenhaendler: 5 Treffpunkt-Wache -> 6 Haendler (Daten) -> 4 Falle -> 3 Verstaerkung -> 15 Rueckzug.
Rebellen
- Der Verhoeroffizier: 2 Patrouille -> 6 gefolterter Gefangener befreien -> 7 Verhoerprotokoll -> 1 -> 14 Offizier.
- Der Ueberlaeufer: 5 Kontrollpunkt Sturmtruppen (Bluff als Offizier) -> 6 Ueberlaeufer -> 12 Eskorte -> 4 -> 15.
- Die Plaene: 8 abgehoerter Funk -> 2 -> 13 Kurier flieht -> 1 -> 14 Datenkarte.
- Der Informant: 9 Rebell als Verbuendeter -> 5 -> 6 Informant -> 4 Falle (ISB) -> 15 Rueckzug.
Jedi im Exil
- Der Jedi-Jaeger: 8 Kaefig mit leerem Jedi-Umhang -> 1 Jaeger-Leute -> 6 Gefangener -> 3 -> 14 Jaeger.
- Der verborgene Pfad: 8 Zeichen der Jedi an Waenden -> 2 Purge Trooper schleichen -> 6 Ueberlebender -> 12 Eskorte -> 10 Halten.
- Das Holocron der Juenglinge: 5 Hehler-Tuersteher -> 1 -> 7 Holocron oeffnen (Namen) -> 3 Inquisitor-Spaeher -> 14 Hehler.
- Falsche Papiere: 2 -> 6 Faelscher -> 4 Falle (Purge) -> 13 -> 15.
- Der Spaeher: 8 Spaeher-Sonde -> 2 -> 7 Sonde abschalten -> 1 -> 14 Spaeher.
Jedi-Orden (Klonkriege)
- Der verschwundene Padawan: 9 Klone -> 1 Sklavenhaendler -> 7 Kaefig-Code -> 6 Padawan -> 12 Eskorte raus.
- Kyber in falschen Haenden: 8 -> 1 -> 5 Hehler-Wache -> 4 Separatisten-Kaeufer kommen -> 14.
- Kommandotrupp: 9 Klone -> 1 Droiden -> 11 Bomben entschaerfen (2) -> 10 Halten -> 14 Kommandant.
- Der Saboteur: 8 Sprengstoffspuren -> 2 -> 11 Ladung entschaerfen -> 13 -> 14 lebend.
- Der Vermittler: 5 -> 6 Vermittler -> 4 Falle (Kopfgeldjaeger) -> 15.
Sith (Klonkriege)
- Der Jedi-Spaeher: 8 -> 2 (Jedi spuert dich bei zu viel Macht) -> 4 -> 14.
- Die Holocron-Jagd: 1 Grabraeuber -> 7 Grabsiegel (Use) -> 4 Grabwaechter -> 14 Holocron.
- Der zoegernde Senator: 5 Senatswache (Trick/Bluff) -> 2 -> 6 Assistent -> 14 lebend.
- Verrat ist der Weg: 8 -> 1 Akolythen-Diener -> 4 -> 14 Duell, Entscheidung.
Sith (nach Order 66 / Imperium)
- Der Rebellenfuehrer: 2 -> 7 -> 1 -> 14.  Der Ueberlebende: 8 -> 6 -> 4 -> 14.
- Kyber bluten lassen: 5 -> 1 -> 14 Hehler -> 15 (Kristall bluten = Sith-Moment).
Inquisitorius
- Die Machtsignatur: 8 Machtspur -> 6 Zeuge -> 2 -> 4 -> 14.
- Meister im Versteck: 1 Beschuetzer -> 3 -> 1 zweiter Ring -> 14 Meister (+2).
- Der Sympathisant: 5 -> 6 Nachbar -> 2 -> 14 lebend -> 12 zur Festung.
- Das Holocron: 5 Schwarzmarkt -> 1 -> 7 -> 14.
- Lebend fuer Lord Vader: 8 -> 2 -> 4 -> 14 lebend (nicht unter 20 % schlagen).
- Ein Angebot: 5 -> 6 -> 4 Falle (Rebellen + Jedi) -> 15.
Separatisten
- Der Jedi-General: 1 Klone -> 3 -> 9 Droiden-Verbuendete -> 1 -> 14 General.
- Die Kommando-Codes: 2 -> 13 Kurier -> 7 -> 14.
- Der wankende Senator: 5 Senatsgarde -> 6 -> 12 Eskorte (Droiden) -> 15.
- Die Plaene von Kamino: 5 -> 6 -> 4 Falle (Klone) -> 15.
- Der Klon-Kommandant: 8 zerstoerte Droiden -> 1 -> 4 -> 14.
- Der Blockadebrecher: 11 Treibstoff-Sabotage -> 1 -> 14 am Schiff.

### Kapitel-Finale (33, geschrieben, je Karte fest)
Gleicher Motor, aber 4-5 Stationen und eigene Texte. Jedes bekommt einen echten Hoehepunkt:
- Separatisten K1-8: Senator (Corheights: 5 Senatsgarde -> 6 Assistent -> 4 Klon-Falle -> 14), Droidenschmiede
  (Geonosis: 9 Droiden -> 1 -> 11 Fabrik -> 14), Buendnis (Mandalore Nacht: 5 Death Watch -> 4 -> 14 Vizsla),
  Kamino (10 Halten am Hangar -> 1 -> 7 Klon-Datenbank -> 14), Grievous (Duell nach 2 Pruefungsposten),
  Onderon (2 -> 9 Koenigsgarde -> 14), Verrat (Schiff: 2 -> 4 Ventress -> Wahl), Mustafar (1 -> 6 Rat -> 14 Schueler).
- Jedi-Orden K1-4: Padawan (Nar Shaddaa Versteck: 1 -> 7 -> 6 -> 12), Mandalore (5 Diplomatie -> 4 -> 12),
  Geonosis (9 Klone -> 1 -> 3 -> 14), Kamino-Alarm (10 Halten zwei Wellen -> 14).
- Sith K1-3 / Sith Imperium K1-2, Inquisitorius K1-4, Imperium K1-3, Rebellen K1-3 (Echo-Basis = 10 Halten zweimal,
  ISF = Gefangene befreien mit 7 + 12), Jedi im Exil K1-4: je 4-5 Stationen, Texte schreibt das Team pro Karte.
  (Volle Liste je Karte kommt in Teil 2 dieses Plans, wenn Joel das Grundgeruest gut findet.)

### Order 66 (12, quests_o66.txt)
- Haben schon mehrere Ziele. Neu: zwischen den Zielen Passagen. Beispiel Jedi/Mygeeto: 9 Ki-Adi-Mundi + Marines
  -> 1 Droiden -> 1 zweite Droidengruppe an der Bruecke -> 6 Kommandant meldet -> VERRAT als 4 Hinterhalt
  (Klone aus zwei Richtungen) -> Flucht durch 2 Stationen. Tempel: 1 -> 6 Juengling -> 4 -> 10 Halten -> Obi-Wan/Yoda.

### Quests aus quests.txt (8), Kopfgeldbrett, Syndikate (5 Jobs), Jedi-Jagd
- Kopfgelder: Ziel nicht mehr sofort sichtbar: 8 Steckbrief-Zeuge -> 2/5 -> 13 flieht -> 14 (lebend = Bonus).
- Syndikats-Jobs: Revierkampf = 1 -> 1 -> 14; Schutzgeld = 5 -> 14; Sabotage = 11 -> 3 -> 14; Verrat = 6 -> 13 -> 14;
  Schulden = 5 Dialog (zahlen lassen oder Gewalt) -> 1 -> 14.
- Lizenz des Hutten, Versteck, Klon-Laufbahn: bleiben Gespraechs-Quests, bekommen aber je 1 Passage, wo heute nur geredet wird.
- Jedi-Jagd (Machtspur): die Spur wird zu 8-Funden auf der Karte statt einer Zahl im Questlog.

## 6. Andere Gameplay-Elemente (per Dialog und Welt)
- Funk des Auftraggebers zwischen Stationen (Holonetz-Zeile, kein Fenster).
- Begleiter kommentieren Stationen (1 Satz) und koennen beim Kontrollpunkt helfen (Klon-Begleiter winkt dich durch).
- Verkleidung: imperiale Uniform aus Fund/Station = Kontrollpunkte gehen per Bluff.
- Entscheidungen im Level: Gefangene befreien oder liegen lassen (Moral), Zivilisten warnen (Angst-Wert sinkt).
- Belohnung je Spielweise: ungesehen = Schleich-Bonus, ohne Tote = Gnade-Bonus, alle Stationen = Gruendlich-Bonus.

## 7. Bau-Reihenfolge (Vorschlag)
- v2.39: Passagen-Motor + Bausteine 1-8, 13, 14 + alle 40 freien Befehle umgestellt. Test auf 3 Karten.
- v2.40: Bausteine 9-12, 15 + alle 33 Finale mit eigenen Texten.
- v2.41: Order 66, Kopfgelder, Syndikate, Jedi-Jagd, quests.txt.
- Danach wie geplant: Regel der Zwei, Inquisition-Laufbahn (die nutzen dann schon den neuen Motor).
Offene Frage an Joel: Reihenfolge so? Oder zuerst die Finale (weil die Story-Missionen sind)?
