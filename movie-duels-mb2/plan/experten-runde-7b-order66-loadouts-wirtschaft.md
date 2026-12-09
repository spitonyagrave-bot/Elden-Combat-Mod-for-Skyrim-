# Expertenrunde 7b: Helden-Loadouts, Order 66 aus jeder Sicht, Inquisition, Credits und Inventar

Stand 9.12.2026, 19:00. Grundlage: Joels Antwort auf Runde 7 (18:51), Code v2.35c, Movie-Duels-Quellcode (Update 8, 2ee6492).
Rollen: Spieler-Anwalt, Story-Autor, Lore-Prüfer, System-Designer, Technik.
**Geprüft** = im Code nachgesehen. **Vermutung** = noch nicht bewiesen.

## Joels Entscheidungen (9.12. 18:51)
- Die Mod bleibt eine **Sandbox**. Fraktion und Ära stellt man weiter selbst ein, auch "Luke als Inquisitor". Geschichten aus jeder Sicht nachspielen ist der Sinn der Mod.
- Sterben bleibt ohne Folge. Das Spiel ist hart genug.
- Separatisten enden vorerst auf Mustafar. Joel will dort mindestens einmal die Sicht von Anakin und einmal die Sicht eines "CAC" (Begriff noch klären).
- Gewünscht: Helden-Loadouts, Order 66 als echtes Welt-Ereignis aus jeder sinnvollen Sicht, Inquisitions-Karriere bis zum Großinquisitor, Nutzen für Credits und Inventar (Blaster bei Syndikaten).

---

## 1. Helden-Loadouts (Joels Lösung, ausgebaut)

**So fühlt es sich an:** Sternkarte, Seite 8, Bereich "HELDEN". Knopf **"Held speichern"**: Der Held bekommt einen Platz (1 bis 8) mit Name, Figur, Fraktion und Ära. Knopf **"Held laden"**: Alles wird auf diesen Helden umgestellt, und du stehst auf der Karte, auf der er zuletzt war.

**Was gespeichert wird (geprüft, alles existiert schon):**
- Movie-Duels-Figur (die Mod merkt sie sich schon heute und setzt sie auf jeder Karte wieder ein)
- Lichtschwerter: Griff 1 und 2 und beide Farben (Movie-Duels-Einstellungen g_saber, g_saber2, g_saber_color, g_saber2_color)
- Fraktion, Seite der Macht, Ära, Klasse, Legion
- Der ganze Open-World-Fortschritt: Credits, Ruf, Moral pro Fraktion, Dinge, Aufträge, Kapitel, Begleiter, Informanten, Nemesis-Chronik, Versteck
- **Für alle Helden gleich:** die Kopfgeld-Lizenz (Joels Regel: einmal geholt, für immer) und die Meldungen

**Vermutung:** Machtkräfte und Haltungen kommen bei Movie Duels aus der Figur selbst. Dann reicht es, die Figur zu speichern. Das prüfen wir beim Bau.

---

## 2. Order 66: "Die Nacht der Säuberung"

### Wie das Ereignis startet
- **Story-Weg:** Am Ende der Klonkriege-Kapitel (Jedi-Orden, Klon, Sith, Separatisten) kommt der Befehl.
- **Sandbox-Weg:** Ein Knopf "Order 66 erleben" auf Seite 8 startet das Ereignis für deine aktuelle Rolle sofort.
- Danach stellt sich die Ära auf "nach Order 66". Der Menüknopf für die Ära bleibt wie bisher.

### Karten und Figuren, die Movie Duels dafür hat (geprüft im Menü-Code)
- Jedi-Tempel auf Coruscant: duel_jeditemple, duel_jt_garden, duel_jt_outside, duel_jt_training. Alle vier stehen noch **nicht** auf der Sternkarte.
- Senat (duel_senate), Palpatines Büro (duel_office), Coruscant Stadt und Landeplattform (duel_coruscantcity, duel_coruscantlp), Mygeeto (duel_mygeeto), Mustafar (duel_mustafar, duel_mus_both).
- Figuren: Anakin Ep3 und Vader-Varianten (md_ani_ep3, md_ani_sith, md_vader_ep3), Rex, Cody, Fives, Gregor, Neyo, 501./212./327./332. Klone, Ki-Adi-Mundi, Aayla, Plo Koon, Obi-Wan Ep3, Yoda.

### Die Welt danach (für alle Rollen)
- **Coruscant feiert:** In den Straßen jubeln Bürger (Movie Duels hat die Geste "Jubeln"), Klon-Paraden marschieren in Reihe, und die Bürger sagen Sätze wie "Lang lebe das Imperium!" oder "Die Verräter haben bekommen, was sie verdienen."
- **Am Rand der Galaxis ist die Stimmung düster:** Leute flüstern, haben Angst und verraten einander. Es gibt Sperrstunde, Kontrollen und Fahndungsplakate für Jedi.
- **Holonetz-Meldungen** im Questlog: "Der Kanzler ruft das Erste Galaktische Imperium aus", "Belohnung für Hinweise auf flüchtige Jedi".
- Technisch: Jeder Dialog bekommt Zeilen für die Ära "nach Order 66". Es ist dasselbe Gespräch in düsterem Ton.

### Die Sichten

**a) Jedi-Orden: "Der Verrat"**
1. Du kämpfst mit deinem Klon-Trupp an der Front, zum Beispiel auf Mygeeto an der Seite von Ki-Adi-Mundi (Kanon: Er fiel dort durch Order 66).
2. **Der Twist (lore-genau, Klonkriege Staffel 6):** Die Klone haben einen Hemmchip. Wer in den Klonkriegen den Nebenauftrag "Fives' Warnung" gemacht hat, konnte den Chip seines Kommandanten entfernen lassen. Dann zögert er, reißt sich den Helm ab und hilft dir, wie Rex bei Ahsoka. Ohne entfernten Chip schießt er.
3. **Das Leuchtfeuer:** Der Tempel ruft alle Jedi nach Hause. Du entscheidest, ob du hingehst. Wenn ja, kämpfst du dich durch den brennenden Tempel gegen die 501. und siehst Anakin von weitem. Wenn nein, folgst du Kenobis Warnung (Kanon: Kenobi und Yoda haben das Signal umgeschrieben).
4. **Vorschlag:** Du bleibst derselbe Held und wirst nahtlos zum Jedi im Exil. Die Exil-Geschichte beginnt mit "Die erste Nacht" in der Unterwelt von Coruscant. So hat ein Held einen Bogen über alle Ären (Lücke L8 aus Runde 7).

**b) Klon: "Führe den Befehl aus"**
1. Das Hologramm von Sidious: "Die Zeit ist gekommen. Führe Order 66 aus."
2. Du gibst deinem Trupp den Befehl und stellst deinen Jedi-General.
3. Mit entferntem Chip kannst du dich weigern (Kanon: Rex, Gregor). Dann bist du Deserteur, und die Armee jagt dich.
4. Danach: Operation Knightfall mit der 501. am Tempel, oder als Deserteur untertauchen.

**c) Anakin: "Operation Knightfall" und Mustafar**
1. Du führst die 501. in den Tempel (Tempel-Karten oben).
2. Danach Mustafar: der Separatistenrat.
   **Lore-Hinweis:** Im Film fliegt Anakin **allein** nach Mustafar. Vorschlag: Die Klone sichern draußen die Landeplattform, und du gehst allein in den Bunker. Joel entscheidet.
3. Das ist dieselbe Karte wie Separatisten-Kapitel 8. So gibt es auf Mustafar beide Seiten.

**d) Separatist: Mustafar von innen** (schon gebaut, Kapitel 8). Neu: Du hörst Anakins Schritte im Gang und kannst dich verstecken, fliehen oder dich stellen.

**e) Du führst Order 66 selbst (Sith oder Imperium)**
1. Sidious übergibt dir per Holo die Liste.
2. Ein Befehlsfenster öffnet sich, ähnlich wie das Informanten-Fenster: Du teilst 3 bis 5 Klon-Einheiten auf Jedi-Ziele auf verschiedenen Planeten auf.
3. In den Meldungen siehst du, wer fällt. Mindestens einer entkommt immer (lore-genau: Kenobi, Yoda, Kanan, Ahsoka, Cere). Er wird dein erster Jagd-Auftrag.
4. Den schwierigsten Jedi gehst du selbst holen.

**f) Kopfgeldjäger:** Das Imperium zahlt für Jedi. Neue Kopfgeld-Ziele sind flüchtige Padawane. Du kannst sie ausliefern oder heimlich laufen lassen (Moral).

### Missionen, die das Ereignis freischaltet
- **Säuberung eines Sektors** (Imperium, Inquisitor, Klon): Eine Karte wird Viertel für Viertel durchsucht. Verstecke ausheben, Sympathisanten verhaften. Das ist die Gruppen-Druck-Idee aus Runde 6.
- **Die Belagerung** (Exil, Rebellen, Jedi): Machtsensitive Gefangene in einem imperialen Lager befreien, bevor die Inquisitoren sie abholen (Kanon-Vorbild: Kinder-Entführungen im Inquisitorius).
- **Die Gegenseite** (Inquisitor, Imperium): den Gefangenentransport halten.
- **Der Tempel nach dem Brand:** Holocrons bergen (Exil) oder Archive sichern (Inquisitor).

---

## 3. Die Inquisition nach Order 66: "Der Weg zum Großinquisitor"

1. **Jagdbrett** in Vaders Festung, wie das Kopfgeld-Brett: Es zeigt flüchtige Jedi mit Rang (Padawan, Ritter, Meister), letztem Ort und Belohnung. Die Liste ist ära-richtig: bekannte Überlebende plus zufällige Jedi mit verschiedenen Gesichtern.
2. **Jagd:** Du nutzt die Machtspur, Informanten, Verhöre und die Angst-Werte, die es schon gibt.
3. **Ruhm und Ränge:** Inquisitor, dann Großinquisitor. Eine eigene Nummer (Bruder/Schwester) gibt es nicht, weil dein Held sowieso jedes Mal ein anderer ist (Joel 19:18).
   **Lore-Prüfer:** Der echte Großinquisitor stirbt in Rebels, etwa 5 Jahre vor Episode IV. Vorschlag: In der Ära Imperium wird der Titel danach frei. Joel entscheidet, ob es in der Sandbox auch früher gehen darf.
4. **Als Großinquisitor** führst du große Einsätze: Du schickst andere Inquisitoren los, bekommst einen eigenen Purge-Trupp, hast eine Ecke in Vaders Festung und berichtest Vader persönlich.
5. **Rivalen:** Andere Inquisitoren konkurrieren um denselben Rang (die Rivalen gibt es schon seit v2.35). Lore: Die Inquisitoren waren untereinander verfeindet.

---

## 3b. Kein Kopfgeld für Inquisition und Imperium (Joel 19:18)
- Als Inquisitor oder im Imperium kann **kein Kopfgeld auf dich** ausgesetzt werden. Geprüft: Heute zählt der Code das Kopfgeld für jede Fraktion gleich, auch für diese beiden. Das wird in v2.36 korrigiert.
- **Imperiale Jedi-Kopfgelder** (neu): flüchtige Jedi als Kopfgeld-Ziele. Folgen können ihnen Inquisitoren, das Imperium und Kopfgeldjäger.

## 4. Ideen pro Fraktion (Expertenteam)

| Fraktion | Idee | Lore |
|---|---|---|
| Jedi-Orden | Vorahnungen vor Order 66 ("Die dunkle Seite trübt alles"), Nebenauftrag "Fives' Warnung" (Chip), Padawan ausbilden | Klonkriege Staffel 6 |
| Jedi im Exil | Versteck-Netz, Kinder vor Inquisitoren retten, neues Lichtschwert bauen (Kyber ohne Ilum) | Rebels, Fallen Order |
| Klon | Treue oder Chip, nach Order 66 werden Klone durch Rekruten ersetzt, Deserteur-Weg | Bad Batch |
| Sith | Kein Schüler von Sidious (Regel der Zwei), aber die "Hand des Imperators", ein geheimer Agent | Legends (Mara Jade) |
| Imperium | Order 66 befehligen, Imperiale Parade, Aufstieg vom Offizier zum Moff, ISB | Kanon |
| Rebellen | Erste Zellen nach dem Fall der Republik (Saw Gerrera von Onderon, das passt zu CIS-Kapitel 6) | Rogue One, Klonkriege |
| Separatisten | Nach Mustafar: letzte Droiden-Stellungen, Wahl zwischen Weiterkämpfen und Untertauchen | Bad Batch |
| Kopfgeldjäger | Imperiale Jedi-Kopfgelder, ausliefern oder laufen lassen | Kanon |

---

## 4b. Kopfgeldjäger mit Kapiteln (Joel 18:54: "einbauen")

Heute hat "Keine Fraktion (Kopfgeldjäger)" keinen Story-Faden (geprüft: leere Planetenfolge im Code). Neu: Kapitel wie bei den anderen Fraktionen, 5 Aufträge pro Planet. Auftraggeber ist **Jabbas Vermittler**, der Ort deiner Lizenz. Das Finale berichtest du persönlich.

**Faden "Der große Fang"** (Planeten: Tatooine, Nar Shaddaa, Corellia, Bespin, Mandalore). Der Auftraggeber im Finale wechselt mit der Ära:
| Ära | Finale-Auftraggeber | Lore |
|---|---|---|
| Klonkriege | Jabba. Rivale: Cad Bane (Wettlauf um denselben Fang) | Kanon (Klonkriege) |
| Nach Order 66 | Imperiale Jedi-Kopfgelder: ausliefern oder laufen lassen | Kanon (Bad Batch) |
| Imperium | Vader ruft die Jäger auf die Executor (duel_executor, geprüft in Movie Duels). Mit dir stehen dort Boba, Bossk und IG-88 | Kanon (Episode V) |

- **Gilden-Rang** steigt mit jedem Kapitel. Ab einem bestimmten Rang bekommst du bessere Aufträge vom Brett und stärkere Söldner im Funkruf.
- **Eigener Ruf statt Fraktion:** Wer dich bezahlt, mag dich. Wen du verrätst, setzt Kopfgeld auf dich aus (das System gibt es schon).

---

## 5. Credits und Inventar: Wofür sammle ich?

**Grundsatz (Spieler-Anwalt):** Jedes Ding muss eins von drei Dingen tun: dich stärker machen, dir eine Tür öffnen oder dir Ruf bringen.

**Läden:**
- **Syndikate verkaufen Waffen** (Joels Wunsch): Pyke, Hutten und Black Sun haben je einen Waffenhändler. Je höher dein Rang im Syndikat, desto bessere Waffen (Blaster, Gewehr, Repetierer, Flechette, Thermaldetonatoren, Raketenwerfer). Geprüft: Waffen geben kann die Mod schon ("waffe").
- **Quartiermeister** beim Imperium, bei den Rebellen und den Separatisten: Waffen nach Rang.

**Dinge mit Nutzen:**
| Ding | Nutzen | Woher |
|---|---|---|
| Kyber-Kristall | Lichtschwert-Farbe ändern (dunkle Seite: bluten lassen = rot) | Ilum, Händler, besiegte Jedi |
| Lichtschwert-Griff | anderer Griff (Inquisitor-Ring ab Rang) | Werkbank im Versteck |
| Bacta | heilen | Händler (gibt es schon) |
| Ausweiskarte, Uniform | bei Kontrollen durchkommen, Fahndung sinkt langsamer | Beute, Fälscher auf Nar Shaddaa |
| Holocron | Machtspur, Ruf beim Jedi-Rat oder bei Sith, Belohnung | Story und Bergungs-Aufträge |
| Trophäen | Ruf, Trophäenwand | Jagden, Nemesis |
| Söldner-Vertrag | Funkruf mit stärkeren Leuten | Kopfgeldjäger-Gilde |

**Große Ziele für viele Credits:** Versteck-Ausbau (gibt es schon), eigenes Schiff ausbauen (später), Kopfgeld auf dich abbezahlen (gibt es schon), Bestechung, Informanten.

**Vermutung:** Die Lichtschwert-Farbe lässt sich im laufenden Spiel über die Movie-Duels-Einstellung ändern. Das wird vor dem Bau geprüft.

---

## 6. Bauvorschlag (erst nach Joels OK)
- **v2.36:** Kein Kopfgeld auf Inquisition und Imperium, Helden-Loadouts, Waffenhändler bei Syndikaten und Quartiermeister, Kyber-Kristalle und Griffe.
  Das ist die Grundlage: Danach kannst du Order 66 mit mehreren Helden aus mehreren Sichten spielen.
- **v2.37:** Order 66 als Ereignis: Jedi, Klon, Anakin, Separatist, "Du führst den Befehl". Tempel-Karten auf die Sternkarte. Düstere Dialoge und Jubel auf Coruscant.
- **v2.38:** Inquisitions-Karriere (Jagdbrett, Ränge, Großinquisitor) mit den Folge-Missionen (Säuberung, Belagerung).
- **v2.39:** Kopfgeldjäger-Kapitel "Der große Fang" (Punkt 4b).
- Danach: die Fraktions-Ideen aus Punkt 4.

## 7. Fragen an Joel
1. Was meinst du mit "CAC"? Vermutung: einen Separatisten-Anführer oder einen Klon-Kommandanten.
2. Soll der Jedi nach Order 66 als derselbe Held zum Jedi im Exil werden (Vorschlag)? Oder sollen es zwei getrennte Geschichten sein?
3. Anakin auf Mustafar: allein wie im Film, mit Klonen draußen auf der Plattform (Vorschlag)? Oder mit Klonen im Bunker?
4. Großinquisitor: erst nach dem Tod des echten in der Ära Imperium, oder in der Sandbox jederzeit?
