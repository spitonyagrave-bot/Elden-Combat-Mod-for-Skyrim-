# Bauanleitung: Karten wie v2.87 „Unter dem Tempel“

Stand 30.12.2026. Rückblick auf den eigenen Bau, damit andere Karten genauso werden. Ohne Handlung, also ohne Spoiler.
Joel nach dem Spielen: „Das hat meine Erwartung masslos gesprengt.“

Zahlen stammen aus dem Code. Was nur meine Deutung ist, steht als **Vermutung** da. Gestaltung von Räumen, Gegnern und Bossen steht im Level-Rezept (Schwarzer Stern) und wird hier nicht wiederholt.

## 1. Das Wichtigste in sechs Sätzen

1. **Eine These pro Karte.** Kammer: „Der Tempel ist kein Haus. Er ist ein Deckel.“ Was ihr nicht dient, fliegt raus.
2. **Eine Regel pro Spielgefühl.** Flug: „Wer nah fliegt, fliegt schnell.“
3. **Ein Wahrzeichen**, das man früh sieht und an dem man sich orientiert.
4. **Der Ort ändert sich durch das, was der Spieler tut.** Licht und Schrift wachen auf, der Rückweg sieht anders aus.
5. **Hinein und hinaus ohne Menü.** Man geht durch eine Tür und steht woanders.
6. **Alles, was man oft ändert, ist eine Textzeile:** Türen, Landeplätze, Ringe, Sitzplätze, Verkehr. Neuer Ort heisst neue Zeilen, nicht neuer Code.

## 2. Arbeitsablauf, wie er wirklich war

| Schritt | Was | Woran man merkt, dass er fertig ist |
|---|---|---|
| 1 | Expertenrunde, These, Style Bible lesen | Ein Satz steht, Farben und Schriften sind festgelegt |
| 2 | Karte als Python-Programm, eine Datei je Raum, zuerst grobe Klötze | Man kann vom Anfang bis zum Ende durchlaufen |
| 3 | Licht, dann Einzelteile | Jede Ansicht ist auf dem Bilderbogen lesbar |
| 4 | Spielcode mit Tabellen (Figuren, Benutz-Punkte, Räume, sichere Plätze) | Ablauf ist im Testspiel durchgespielt, beide Entscheidungen, Tod und Wiederkommen |
| 5 | Türen in beide Richtungen | Jede Tür einmal hin und zurück gegangen |
| 6 | Fremde Zweige einmergen, danach alles noch einmal prüfen | Prüfungen grün auf dem Endstand, nicht auf dem Stand davor |
| 7 | Paket in einem sauberen Ordner ansehen | Karte hat Himmel und alle Texturen, ohne lose Dateien daneben |

**Vom ersten Klotzbau bis zum Paket:** etwa neuneinhalb Stunden (03:32 bis 13:07 UTC). Schrein zuerst, Stadt ab dem Vormittag, Flug und Rennen bis Mittag.

**Zwei Werkzeuge, die am meisten gebracht haben**
- **Bilderbogen:** ein Lauf fotografiert alle festen Blickpunkte. So fiel auf, dass der erste Bau viel zu dunkel war (Licht von 2 auf 8 Punkte, eigene Note).
- **Autopilot:** fliegt die Rennen mit derselben Physik wie der Spieler. Er beweist, dass jeder Ring erreichbar ist, und liefert die Zeit, aus der die Medaillen entstehen.

## 3. Fluggefühl (Karte über Coruscant)

Joel: Das Gefühl **nicht grob ändern**. Diese Werte sind der Bezugspunkt für jedes weitere Fluggerät.

| Was | Wert | Wirkung |
|---|---|---|
| Reisetempo / Schub | 1500 / 2700 | Schub ist fast doppelt so schnell, man spürt den Wechsel |
| Gas / Bremse | 1100 / 1700 je Sekunde | bremst schneller, als es beschleunigt, darum traut man sich |
| Wenden | 75 bis 170 Grad je Sekunde, bei Tempo langsamer | langsam wendig, schnell träge |
| Schräglage | bis 72 Grad, folgt der Kurve weich | das Schiff lehnt sich, nicht die Kamera (sie nur 14 Prozent davon) |
| Nachziehen der Richtung | 3,2, im Schub 2,4 | im Schub rutscht es leicht nach aussen |
| Schub-Vorrat | Start 60 Prozent, verbraucht 24 je Sekunde | lädt fast nur in Wandnähe, bis 34 je Sekunde |
| Nähe zählt | ab 340 Einheiten, nur über Tempo 700 | in einer Ecke schweben lädt nichts |
| Bildwinkel | 78, mit Tempo plus 12, im Schub plus 14 | Tempo sieht man am Bildrand |
| Kamera | 238 dahinter, bis 360 im vollen Schub, folgt der Maus kurz verzögert | Schiff bleibt klein genug, um die Stadt zu sehen |

**Regeln dahinter**
- Man lenkt mit dem Blick. Keine Flugsimulator-Steuerung lernen müssen.
- **Nie sterben, nie festhängen.** Anstossen heisst rutschen, Funken und Tempoverlust. Steckt man wirklich fest, geht es zurück zum letzten freien Punkt.
- Der Rand des Luftraums bremst und sagt warum, keine unsichtbare Wand.
- Der Verkehr weicht ab 460 Einheiten aus und legt sich dabei schräg. Dadurch wirkt er bewohnt statt aufgemalt.
- Anzeige: nur Schub, Ringe mit Zeit, Name des Wahrzeichens, kurze Hinweise. Leben, Macht, Fadenkreuz und Radar sind aus.
- Etwas zu tun ohne Zwang: 3 Rennen, 7 Kurierposten, 5 Aussichten, ein Zufallsereignis nach 45 Sekunden Flug.
- Medaillen aus der Autopilot-Zeit: Gold liegt gut 20 Prozent darüber.

**Stadt:** 7 Turmarten, feste Zufallszahl (gleiche Stadt bei jedem Bau), Lichtbänder statt einzelner Fenster, einfache unsichtbare Körper zum Anstossen. 88 Fahrspuren. Freie Flächen um jedes Wahrzeichen, damit man es von weit sieht. Die Tiefe leuchtet warm von unten, dadurch wirkt sie bodenlos.

## 4. Kammer (Karte unter dem Tempel)

- **Eng, weit, eng:** neun Bereiche. Der grosse Raum ist etwa 2300 × 2000 breit und 1400 hoch und kommt nach einer Treppe.
- **Ein Umriss, den man in einer Sekunde versteht:** die riesige umgedrehte Pyramide, darunter der Altar. Genau nach Joels Referenzbild. Die Spitze steht in jeder Phase über dem Altar.
- **Mitte mit zwei Aufgaben in freier Reihenfolge**, danach erst der Hauptraum.
- **Der Raum schläft.** Schriften sind dunkel und atmen langsam, bis man die erste Tat begeht. Danach wacht Stück für Stück mehr auf.
- **55 eigene Einzelstücke**, alle fest, man läuft nie durch eines hindurch.
- **Licht je Raum mit einer einzigen Zahl** nachregelbar. Schatten sind violett, nie schwarz. Jeder Ort hat eine Farbe, die etwas bedeutet: im Schrein glüht die Schrift rot, der Kristall ist blau. Über der Stadt heisst Gelb Ziel, Blau Landeplatz, Rot Gefahr oder Geheimnis.
- **Kamerafahrt nur beim ersten Betreten**, nie beim Wiederkommen.
- Benutzen dauert 0,5 bis 2,4 Sekunden. Je schwerer die Tat, desto länger hält man die Taste.
- 5 Kontrollpunkte, nach dem Tod mit 75 Leben weiter.

## 5. Verbundene Karten

Pro Tür eine Zeile: Karte, Platz, Blickrichtung, Zielkarte, Zieltür, Text. Immer **beide Richtungen** eintragen.

- Ausblenden 0,45 Sekunden, Einblenden 0,7, dazu der Ortsname. Kürzer wirkt hart, länger wirkt wie Laden (**Vermutung**).
- Bei der Ankunft prüft das Spiel, ob der Platz frei ist (Boden, Wand, Personen), und sucht sonst einen daneben.
- Man kommt mit dem Rücken zur Tür an. Die Blickrichtung so wählen, dass man etwas Wiedererkennbares sieht.
- Türen können an eine Zeit gebunden sein.
- **Türen und Landeplätze führen direkt weiter. Die Sternkarte führt immer zuerst aufs eigene Schiff** (Joels Reiseregel). Nicht vermischen.
- Eine Verbindung darf überraschen: in den Schacht hinunterfliegen und auf Ebene 1313 aussteigen.

## 6. Landeplätze

1. Platz auf der Flugkarte: eine Zeile mit Ort, Richtung und Name. Freie Fläche von oben und von mindestens einer Seite.
2. Gleichnamige Tür zur Zielkarte, und dort eine Tür zurück.
3. Landen geht ab 1000 Einheiten Abstand und unter Tempo 1300. Taste drücken, das Schiff gleitet in 1,5 Sekunden selbst hinunter.
4. Beim Zurückkommen startet man an **dem** Platz, durch dessen Tür man kam.
5. Auf der Zielkarte steht das Schiff sichtbar neben der Tür. Bisher nur vor dem Tempel gemacht, gehört an jeden Platz.

Fertig verbunden: Tempel, Schacht, Ebene 1313. Eingetragen, aber hier nicht prüfbar (Karten fehlen): Senat, Strassen.

## 7. Was gewirkt hat und was schwach blieb

**Stark**
- Der Flug. Joel sagt, so etwas kenne er aus dieser Mod-Szene nicht. Grund (**Vermutung**): Risiko und Tempo sind dieselbe Sache, und Fehler kosten nur Schwung.
- Ein Ort ohne Ladegefühl: Tempel, Dächer, Schacht, Unterwelt hängen zusammen.
- Der Umriss der Kammer, weil er genau aus Joels Bild stammt.
- Vorher und Nachher immer als Bildpaar verglichen, nicht aus dem Kopf bewertet.

**Schwach**
- **Ton, 4 von 10.** Nur Klänge des Grundspiels, keine Stimmen im Flug und in der Kammer.
- Haupthalle des Tempels noch ohne Möbel (M07).
- Der helle Ausgang und der Start der Artefakt-Aufträge über das Gespräch sind nicht ganz durchgespielt.
- Geprüft wurde nur in unserem Testspiel mit Ersatzfiguren.

**Fehler, die Zeit gekostet haben**

| Fehler | Regel daraus |
|---|---|
| Erster Bau viel zu dunkel | Licht vor den Einzelteilen, sofort Bilderbogen |
| Im Paket fehlte der Himmel | Paket immer in sauberem Ordner ansehen |
| Radar war im Flug noch zu sehen | Bei neuer Spielart alle Anzeigen einzeln durchgehen |
| Versionsnummer dreimal geändert, Ordnername doppelt | Nummer erst beim Packen vergeben, Ordner nach dem Thema nennen |
| Aufträge fast am Limit (382 von 384) | Vor neuen Aufträgen das Limit der Prüfung ansehen |

## 8. Schritte für die nächste Karte

1. **These in einem Satz.** Gelingt er nicht, noch nicht bauen.
2. **Referenzbild von Joel** nehmen und den Umriss in einer Sekunde lesbar machen.
3. **Entscheiden:** neue Karte oder vorhandene verbinden? Verbinden ist viel billiger und kam sehr gut an. Zuerst prüfen, was schon da ist.
4. **Wege zeichnen:** Türen hin und zurück, ein Wahrzeichen, eng vor weit, eine Schleife zurück.
5. **Grob bauen und ablaufen**, dann Licht, dann Einzelstücke.
6. **Eine Veränderung einbauen**, die der Spieler auslöst und auf dem Rückweg sieht.
7. **Zwei Kleinigkeiten zum Entdecken**, die nirgends angezeigt werden.
8. **Ton von Anfang an mitplanen:** Raumklang, ein eigenes Geräusch für das Wahrzeichen, zwei bis drei gesprochene Sätze. Das ist die grösste Lücke von v2.87.
9. **Prüfen:** Bilderbogen, jede Tür in beide Richtungen, Tod und Wiederkommen, zweiter Besuch, Texturen in Zweierpotenz.
10. **Sauber packen:** nur neue Dateien, mit Sicherung und Zurückholen.

## 9. Welche Orte sich anbieten (Vorschlag)

| Ort | Was übernehmen | Aufwand |
|---|---|---|
| Strassen von Coruscant, Senat | Landeplatz prüfen, Schiff sichtbar, Türen | klein |
| Theed, Mos Eisley | vorhandene Karten durch Türen verbinden, ein Wahrzeichen | mittel |
| Venator, Todesstern | Türen zwischen Decks, Hangar als Landeplatz | mittel |
| Flug über einem anderen Planeten | dieselben Flugwerte, neue Stadt oder Landschaft | gross |

Joel fand, die verbundenen Karten würden sich „bei vielen anderen auch lohnen evtl.“. Auswahl, Reihenfolge und Aufwand sind meine Einschätzung. Fehler und Ausbau des Fluges laufen in eigenen Threads.

## 10. Für den, der baut

- Technik, Prüfbefehle, offene Punkte: Repo `movie-duels-mb2/plan/uebergabe-v2.87.md`
- Kammer als Muster: `movie-duels-mb2/wip/schrein` (eine Datei je Raum, `relikte.py`, `bilder.sh`)
- Flugstadt als Muster: `movie-duels-mb2/wip/coruscant` (`karte.py`, `schiffe.py`, `coruscant.txt`)
- Packen: `movie-duels-mb2/wip/v287-tempel/tools`
- Türen: `openworld/tueren.txt`, Aufbau steht im Kopf der Datei
- Aussehen: `style-bible`, Noten und Bilder: Whiteboard 12
