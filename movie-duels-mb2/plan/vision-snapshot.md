# Vision-Snapshot Movie Duels Open World (Stand 15.12.2026, 23:59 Zuerich)
Pflege: bei jeder Entscheidung von Joel aktualisieren. Kurz halten.

## Vision (Joel)
- Eine Welt, die sich wie ein Raven-Spiel anfuehlt: jede Mission ein kleiner Film (Ankunft mit Kamera, Leute tun etwas,
  klarer Weg fuers Auge, Hoehepunkt, Abgang). Kein Chaos, kein Ruckeln.
- Holonetz (Protokolldroide, Holo-Kopf mit Stimme, Taste H) als Missionsbrett + galaktisches Radio (News, Legenden).
- Unterwelt: 10 Kartell-Bosse (Legenden, kein Vader), je 10 Raenge darunter; Gang-System; Ergeben (N) + Gefaengnis.
- Macht: machtsensitiv als Status, Pruefungsgraeber, Holocron gibt neue Kraft.
- Kampagnen-Modus (JKA-Story + Open World als eine Welt) GETRENNT vom Sternkarte-Modus.
- Neue Sternkarte M: Holonetz-Look, echte Galaxis (lore), Planeten-Kugeln, Klick -> Karten, Missions-Icon, Kartell-Sektoren.
- Senatoren muessen wie Senatoren aussehen. Alles lore accurate (Legends ok).

## Stand 22.12.2026 (v2.56, geht den aelteren Abschnitten unten vor)
- Neues Projekt "Open World JKA", Fuehrung ueber Whiteboard 3 (152 Punkte). Baustein 1 (Missionsorte) gebaut, wartet auf Joels Test.
- Ziel: Missionen spielen dort, wo sie in der Lore hingehoeren. Dichte, glaubwuerdige Inseln, wenige NPCs.
- v2.57 (Baustein 2, ungetestet): "Besetzt statt simuliert". Stille Szenen auf den Karten: Bar, Gasse mit Totem, Bettler, Haendler, Mechaniker, Informant. Keine Kamera, kein Zwang, alles ueber Benutzen. Oben Wohlstand und Politik, unten Banden und Arme.
- Joel stellt Szenen selbst auf (Holonetz-Menue), ohne Konsole.
- Als Naechstes: Test von v2.56 und v2.57, danach Baustein 3 (Weltszenen, Geruechte, Tagesrhythmus).
- Bilder von Joel: Kiste mit rotem Kreis = Inventar-Kiste, Werkbank = Werkbank, Gefangener sitzt nur im eigenen Schiff.

## Regeln
Vision-First (Referenzen zuerst, Vision spiegeln, 3-5 Fragen, ein Baustein nach dem anderen, 10/10-Check).
Sicherheit: Bilder Zweierpotenz (tools/pow2check.py), Sicherungs-Bat in jedem Paket, keine harten Resets.
Vor jeder Aufgabe: Was wuerde ein Star-Wars-Fan-Dev ohne Limits machen?

## Stand
- Geliefert, UNGETESTET: OpenWorld-v2.41b (Missions-Regisseur + Holonetz H + Ergeben N). Sternkarte bleibt v24.
- Raven-Bauplan (plan/experten-runde-11-leveldesign-wie-raven.md):
  L1 Missionsruhe JA, Leuchtfeuer JA, Ziel-Einblendung Mitte NEIN (nur Textzeile), Vorladen gegen Ruckeln NEIN, Messung NEIN.
  L2 Haltungen JA (nur Missionsfiguren; kein Salutieren/Fliehen/Konsole, nicht fuer normale Open-World-Figuren).
  L3 Kamera beim Start JA; Stimmen/Musik pro Abschnitt NEIN.
  L4 Formular (Missionen als Textdatei) NEIN.  L5 40 Befehle auf 6-12 Abschnitte: teilweise (Regisseur bis 10).
- Offen aus Runde 10: Senatoren-Fix, Sternkarte v25 Holo-Galaxis (Test), Holo-News-Generator, Legenden-Sichtungen,
  Kartelle (Build B), Gefaengnis, Macht/Graeber + Kampagne (Build C), 12 Loop-Ideen (plan/gameplay-loop-verbessert-runde10.md).

## Offene Fragen an Joel (15.12.)
1. Naechster Build: Raven-Missionen fertig (L1-L3 Rest) oder Build A (Holonetz-Ausbau + Sternkarte + Senatoren)?
2. Kartell-Liste (10 Bosse) ok?  3. Klon mit Macht (Lore: Jango-Klone nicht machtsensitiv)?
4. Name und Aussehen des Droiden (Referenzbild).  5. Referenzen: Lieblings-Raven-Moment (Video) + Holonetz-Look.

## NEU 16.12. 09:50: Weltszenen (kurze Zwischensequenzen in der Open World, NICHT in Missionen)
Nur angehaengt, nichts oben geaendert. Plan, noch nicht gebaut.
- Prompt: plan/prompt-weltereignisse.md
- Katalog (12 Vorlagen, Expertenrunde Game-Devs): plan/expertenrunde-weltszenen.md
- Bilder: plan/Mindmap-Weltszenen-Gesamt.png, plan/Konzept-Festnahme-Ablauf.png, plan/Konzept-Taktgeber-Zeitleiste.png (Kopien auch in movie-duels-openworld/)
- Joels Leitszene: Raum betreten, Autoritaeten (je Aera) nehmen Zivilisten fest, wechselnd eingeblendet; manchmal Gegenwehr = Schiesserei.
- Oberste Regel: darf nie nerven (Taktgeber, Spieler loest aus, max. 8 s, ueberspringbar).
- Reihenfolge: NACH Korriban. Baustein A = Taktgeber + Festnahme + Raub + Ruhige Momente; Baustein B = restliche 9 Vorlagen.

## STAND 16.12. ~12:45 (Whiteboard, nach jeder Arbeit aktualisieren)
- Aktuelles Paket: raven/OpenWorld-v2.43c-Schauplaetze.zip (UNGETESTET). Übergabe: plan/uebergabe-v2.43c.md.
- Korriban (Mission 1): von Joel gespielt, "sehr geil". Fixes in v2.43c: Spieler in Szenen sichtbar, Fünfter Bruder kniet besiegt statt tot.
- Holonetz H: Pad mittig über der Box, Kopf im Rahmen, Berichte mit Stimme (v2.42d).
- Weltszenen: Entscheidung Joel = NUR feste Schauplätze auf den Karten, Leute schon vor Ort, Szene beim Betreten. 20 Plätze, 7 Karten; eigene per ow_schauplatz.
- Offen: Stimmen (Tageslimit), Sternkarte-Knopf Missionen, Missionen 2/3.
- NÄCHSTES (neuer Thread): 5 Kampagnen x 5 Missionen (Klonkriege Jedi, Klonkriege Sith, Jedi im Exil, Klon, Sith im Imperium) -> Recherche -> Expertenrunde -> ein Paket.

## STAND 22.12. v2.58 Lebendige Welt
- Vision: Eine Welt, die ohne den Spieler weiterlebt und sich an ihn erinnert. Zusehen ist auch eine Entscheidung.
- Tag 15 Minuten, Warten im Holonetz, Szenen mit Folge beim naechsten Besuch, Hauptquartiere, eigene Posen, Schiff als Zuhause.
- Naechstes: Paket 2 aus dem Gesamtplan (v2.59 Bessere Missionen und Bedienung). Joels neue Notiz hat Vorrang.

## STAND 22.12. v2.59 Bessere Missionen und Bedienung
- Vision: Scheitern kostet keinen Weg und keine Nerven. Der Bildschirm gehoert der Welt, nicht der Anzeige.
- Kontrollpunkte je Abschnitt, Krankenstation der Fraktion, kleines HUD nach Joels Entwuerfen, Holonetz mit einer Zeile und Ordnern.
- Naechstes: v2.60 Festung der Inquisitoren als fester Hub (jede Mission der Inquisitor-Fraktion endet dort).

## STAND 22.12. v2.60 Festung und Leben als Inquisitor (ausgeliefert)
- Vision: Jede Jagd beginnt und endet auf Nur. Du steigst auf, und jeder Schritt kostet jemanden etwas.
- Kreislauf: Spur, Jagd, Duell, Entscheidung, Zelle neun, naechste Spur. Dazu Rang und der Rivale Daro Keth.
- Noch nicht angefangen: Pruefungsgrab und die anderen grossen Brocken.

## STAND 23.12. v2.61 Crew und Weg der Macht
- Vision: Das Schiff ist kein Fahrzeug, sondern ein Zuhause mit fuenf Leuten, die etwas verschweigen. Und es gibt Orte, an die keiner von ihnen mitkommen kann.
- Kreislauf: finden, mitnehmen, zuhoeren, ihre Mission, Veraenderung. Daneben allein: Echos, Frage, Duell, Holocron, Preis.
- Naechstes: Imperiale Basen, dann Leben je Rolle.

## STAND 23.12. Zivilisten-Pack v1
- Vision: Oben Seide, unten Rost. Jeder Besuch zeigt andere Gesichter, und in der Cantina bewegt sich endlich jemand.
- Naechstes: Imperiale Basen (v2.62), baut auf diesem Stand auf.

## STAND 23.12. v2.62 Imperiale Basen
- Vision: Der Krieg hat Raeume. In jedem sitzt jemand mit einem Becher in der Hand, und irgendwo in der Akte steht auch dein Name.
- Kreislauf: Bruecke, Hangar, Raumschlacht, eine Entscheidung zu viel, zurueck in die Messe. Wer faellt, wacht im Bacta auf.
- Vier Basen, vier Gefuehle: Venator = Kameradschaft, Star Trap = falsche Hilfe, Dunkle Spirale = Papier, Velan Core = Stille.
- Naechstes: v2.63 Leben je Rolle. Joels neue Notiz hat Vorrang.

## STAND 23.12. Projekt Schwarzer Stern (Probe Opus 5.6)
- Vision: Ein Ort, den es auf keiner Karte gibt. Dunkel, wenige starke Lichter, jeder Raum erzaehlt, wer hier gerade noch sass. Und alles, was der Mod schon kann, greift hier ineinander.
- Drei Wege (schleichen, reden, kaempfen), und die Welt draussen merkt sich, was du getan hast.
- Naechstes: Joels Eindruck. Danach entscheiden, ob weitere eigene Karten so gebaut werden.

## STAND 23.12. v2.64 Leben je Rolle
- Vision: Du wachst auf, und dein Tag gehoert deiner Rolle. Morgen, Mittag, Abend und Nacht haben je etwas zu tun, das nur zu dir passt, und jemand merkt, ob du es getan hast.
- Kreislauf: Tagespunkte, Rang, eigene Mission, Zuhause mit Leuten, die sich erinnern.
- Je Rolle ein Mensch oder Druck: Ordan und die Kinder im Tempel (Jedi), Nima und der Verdacht (Exil), vier Brueder (Klon), Schulden und Akten (Jaeger), der Meister (Sith).
- Naechstes: die drei Whiteboards. Joels neue Notiz hat Vorrang.

## STAND 23.12. v2.65 Laeden, Dienste, Gegenstaende
- Vision: Credits bedeuten etwas. Wer hinter dem Tresen steht, merkt sich, ob du feilschst, zahlst oder stiehlst, und am Sabacc-Tisch hilft dir kein Lichtschwert.
- Kreislauf: Fracht oder Arena bringt Geld, Lehrer, Schiff und Werkbank kosten es, und wer unterwegs faellt, zahlt mit.
- Dienste stecken zuerst in Leuten, die schon dastehen. Keine Marktstaende voller neuer Figuren.
- Naechstes: Paket 4 (Reisen, Kopfgeld, Funk), gebaut nach dem Level-Rezept. Joels neue Notiz hat Vorrang.

## STAND 23.12. v2.65b Force Crush und Ego-Ansicht
- Vision: Du steckst in der Ruestung. Du siehst deine Haende arbeiten, und wenn du die Faust schliesst, hoert man es.
- Der Crush ist kurz und hart. Der umgedrehte Kopf ist selten, damit er jedes Mal ueberrascht.
- Iron Sight ist eine Wahl, keine Pflicht.
- Naechstes: v2.66 Paket 4 (Reisen, Kopfgeld, Funk).

## STAND 23.12. v2.66 Reisen, Kopfgeld, Funk
- Vision: Zwischen zwei Sternen liegt eine Strecke. Manchmal ist sie still, manchmal klopft jemand an. Und wer dich jagt, ruft vorher an.
- Kreislauf: Eine Nachricht bringt ein Gerücht, das Gerücht ein Ziel, das Ziel einen Gefangenen, und der sitzt danach in deinem Schiff und redet.
- Höchstens eine Sache je Flug, höchstens ein Gefangener, höchstens eine Legende.
- Nächstes: v2.66b (Bars, Cantinas und Läden beleben), dann v2.67 Klinge und Erbe. Joels neue Notiz hat Vorrang.

## STAND 24.12. v2.68 Deine Crew
- Vision: Deine Leute sind keine Leibwächter. Sie haben eine Meinung, einen Preis und eine Grenze.
- Nar Shaddaa bei Nacht: dreckig, bunt, charmant. Das Licht führt, das Casino verführt, und oben auf dem Dach wird es ernst.
- Das Schiff lebt: Bei jedem Besuch ist Ila woanders, und manchmal schläft sie einfach.
- Wer in der Welt wichtig ist, bleibt dort auch nach seiner Geschichte stehen (Palpatine).
- Nächstes: v2.69 Dienst (Imperium und ISB).

## STAND 24.12. v2.70 Akte Nachbar
- Vision: Das Imperium ist kein Monster, sondern ein Haus voller Leute, die ihre Arbeit gut machen. Das ist das Unheimliche.
- Jede Entscheidung liegt später wieder auf dem Tisch. Wer spielt, soll sich an seine eigenen Worte erinnern.
- Schlachten: drei Abschnitte, jeder Raum macht etwas anderes, am Ende steht ein Mensch und kein Balken.
- Niemand aus dem eigenen Hub ist für immer weg. Er liegt im Tank, kommt zurück und erinnert sich.
- Nächstes: Brücke vom Exil zur Rebellion, dann v2.71 Der Funke.

## STAND 24.12. v2.70d Der Verborgene Pfad
- Vision: Jahre im Verborgenen kosten etwas. Wer wieder aufsteht, tut es für einen Menschen und nicht für eine Fahne.
- Der Held bleibt Jedi im Exil. Die Rebellion bekommt einen Verbündeten, keinen Soldaten.
- Angst entsteht aus dem, was man hört und nicht sieht. Der neue Trakt zeigt nichts und verschweigt nichts.
- Nächstes: v2.71 Der Funke, greift die Entscheidungen dieser fünf Missionen auf.
## STAND 24.12. v2.70b Testnotizen
- Vision: Jeder Charakter ist ein eigenes Leben. Wer die Seite wechselt, verliert nichts, er lässt nur jemanden zurück, der auf ihn wartet.
- Die Crew redet wieder wie Menschen. Befehle sind eine Seite in diesem Gespräch, nicht sein Ersatz.
- Die dunkle Seite sieht man, wenn man will, und jede Stufe hat ihren Preis und ihren Ort.
- Uniformen haben eine Heimat: Kamino bleibt auf Kamino, im Kanzler Büro stehen nur Garden und Adel.
- Nächstes: Gesamtpaket v2.70b bis d, dann v2.71 Rebellen.

## STAND 24.12. v2.71 Der Funke
- Vision: Eine Rebellion ist kein Heer, sondern ein Keller, in dem Leute sich langsam trauen. Der Topf ist so wichtig wie der Plan.
- Mon Mothma wirbt nicht. Sie hört zu, und was der Spieler sagt, kommt wieder.
- Der Bruch lebt von Gier: Zwei Dinge reichen, das dritte liegt tiefer im Haus.
- Komik entsteht aus Menschen, nicht aus Sprüchen. Danach darf es still werden.
- Nächstes: v2.72 CIS.

## STAND 24.12. v2.72 Die Rechnung
- Vision: Eine Armee, die rechnet, und mittendrin jemand, der atmet. Der Krieg der Separatisten ist komisch, bis er es nicht mehr ist.
- Der General steht am Tisch und geht danach selbst mit. Zahlen haben Namen, sobald man ihnen welche gibt.
- Droiden steuern bleibt ein kleines Extra.
- Nächstes: v2.73 Scouts, Elite Squad, Flotte bis Moff.

## STAND 25.12. v2.73 Ersatz und Kurs
- Vision: Drei Arten, dem Imperium zu dienen: zusehen, zupacken, befehlen. Keine ist unschuldig, keine ist ohne Komik.
- Was du schreibst, wen du verschonst und welchen Kurs du hältst, verändert dieselbe Karte, auf der alle kämpfen.
- Ganz oben wird es stiller, nicht lauter: ein Schreibtisch, eine Adjutantin, ein Sektor voller Leute.
- Nächstes: v2.74 Unterwelt, eigene Gang, Level 1313.

## Vision-Snapshot v2.74 (25.12.2026)
Level 1313 ist der Hub, in dem alles zusammenläuft. Darunter der eigene Mando-Clan, gespalten in alte Lehre und Credits, Motto „friss oder stirb“. Jeder trägt eigene Rüstung. Die Welt klingt echt: Hammer auf Stahl, Gelächter, Geschrei, Musik nur dort, wo jemand spielt. Als Nächstes: Mando-Ausrüstung als Slots nach Joels Mega-Notiz.
