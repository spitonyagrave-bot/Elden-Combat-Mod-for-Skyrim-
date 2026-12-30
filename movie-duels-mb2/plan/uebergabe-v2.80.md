# Übergabe v2.80 „Missionen“ (30.12.2026)
Branch claude/project-thread-xzv9n2, enthält v2.79b (Commit 01ccf6e: Rüstungs-Korrektur, Stimmen, Sternkarten-Fix). Mega-Notiz: M22, M23, M55, M61, M66, M74 bis M77, M92 bis M94, M96. Inhalte der Missionen stehen nur in der Spoiler-Datei auf dem Whiteboard.

## Was neu ist
- **Druck-System** (`g_openworld_druck.inc`, Daten `openworld/druck.txt`, Kopf der Datei erklärt das Format). Ein „druck“ hängt an einem Ziel einer Quest und besteht aus Takten: sturm, vor, halten, sprengen, flucht, boss, retten, wahl. Höchstens 4 Gegner kämpfen gleichzeitig, sie kommen ausser Sicht, auch von hinten. Nach jedem Takt ein Kontrollpunkt. Wer fällt, beginnt nur diesen Takt neu, mit einem Viertel weniger Gegnern.
- **Trupp**: bis zu drei Kameraden mit Namen. Sie gehen in die Knie statt zu sterben, BENUTZEN halten hilft ihnen auf. BENUTZEN eine halbe Sekunde ohne etwas davor = Truppbefehl.
- **Bosse** in drei Phasen, jede mit einer Regel (schild, helfer, dunkel, jagd, beschuss, doppel, wut).
- **Wahl durch die Tat**: angreifen, hingehen oder warten, statt Antwortliste.
- 96 Einsätze: 36 in Elite Squad, Imperium, Scouts, Flotte, ISB, Moff, Golf, Separatisten, Jedi, Sith, Exil und Ordan, 60 bei den zehn Häusern der Unterwelt (Rang 1 bis 5 und 7, von `daten.py` erzeugt).
- **Rishi-Station** (`duel_rishi2`, Karte von Reepray, eigene pk3) ist Sitz der Elite Squad. Fehlt die Karte, gilt weiter das alte Lager.
- Regieanweisungen verschwinden aus Gesprächen und Szenen, wenn daneben gesprochen wird. `ow_klammern 1` holt sie zurück.
- Beute öffnet im Einsatz kein Fenster mehr, sie steht in der Meldezeile.

## Neue Einsätze bauen
1. Zeile `druck rm_X ZIEL DANACH KARTE [leer] | Titel | Feinde | Seite | Szene danach`. DANACH 0: Die Figur des Ziels kommt nach dem Kampf in seine Nähe. DANACH > 0: Das Ziel muss `text` sein.
2. `wip/v282/tools/mach.sh` baut und prüft (`check82.py` muss 0 Fehler melden).
3. Testspiel: `testspiel/G82.py KARTE [NAME_ZIEL]`, dann `testspiel/lauf.sh KARTE NAME...`. Konsole: `ow_druck hier QUEST ZIEL`, `hin`, `tot`, `boss 200`, `fall`, `weiter`, `wahl 1`.

## Expertenrunde (kurz)
**Recherche und Quellen**
1. Republic Commando, Designer Diary 1 (GameSpot): ein Knopf für alle Truppbefehle, vier Kameraden mit klarer Rolle. https://www.gamespot.com/articles/star-wars-republic-commando-designer-diary-1-building-the-squad/1100-6112330/
2. Republic Commando, Rückblick (GamesRadar): gegenseitig aufhelfen und unterscheidbare Kameraden tragen das Spiel. https://gamesradar.com/star-wars-republic-commando-retrospective
3. Mike Booth, The AI Systems of Left 4 Dead (Valve, 2009): Anspannung aufbauen, Spitze 3 bis 5 Sekunden, dann 30 bis 45 Sekunden Ruhe. Gegner ausser Sicht, die Mehrheit von hinten. https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf
4. Elite Squad, Databank: ES-01 bis ES-04, Nummern statt Namen, ausgebildet unter Projekt Kriegsmantel. https://www.starwars.com/databank/elite-squad
5. Reste der Separatisten nach dem Krieg (Desix, Agamar). https://starwars.archivum.wiki/article/Separatist_holdouts
6. Rishi-Station: im Klonkrieg von Hevy gesprengt. https://starwars.archivum.wiki/article/Rishi_Station

**Unsicherheiten**: Eine wieder aufgebaute imperiale Station auf Rishi ist die Idee des Kartenautors, nicht Kanon. Kommandodroiden als Reste nach dem Krieg sind dort nicht belegt, nur gewöhnliche Droiden. Die Ruhephase ist bei uns kürzer als bei Valve (höchstens 9,5 Sekunden), weil Joel nie länger als 20 Sekunden ohne Druck sein will. Ob das auf Dauer anstrengt, zeigt erst sein Spielen.

**Mindmap**
```
Schwache Mission
 ├─ Einstieg: mitten drin, Funk statt Einweisung
 ├─ Druck: kleine Gruppen, Wechsel der Lage je Minute
 │    ├─ Ort: hinten, dunkel, unter Beschuss
 │    └─ Aufgabe: halten, sprengen, retten, fliehen
 ├─ Trupp: Namen, Aufhelfen, ein Knopf
 ├─ Boss: drei Phasen, drei Regeln
 └─ Schluss: Entscheidung durch die Tat, Preis, ein Teil als Lohn
```

**Perspektiven**
- Leveldesign: Der Wechsel der Aufgabe trägt mehr als mehr Gegner (Quelle 3). Deshalb höchstens sechs Lebende.
- Truppspiel: Ein Knopf reicht, wenn jeder Kamerad genau eine Sache kann (Quelle 1).
- Lore: Elite Squad heisst Nummern und ein Klon als Ausbilder (Quelle 4). Deshalb tragen alle ES-Nummern.
- Gegenstimme: Dauerdruck stumpft ab. Deshalb bleiben die guten Gespräche, aber erst nach dem Kampf und kürzer.
- Technik: Eine Datei statt 96 Sonderfälle. Was nicht platzierbar ist, wird übersprungen statt endlos versucht.

## Prüfstand (30.12.2026)
- `mach.sh`: 96 Einsätze, 303 Takte, 0 Fehler. Texturen falsch 0, Balance 0 Befunde, WEGE 0 Fehler. check76 GESAMT 71: der bekannte Bestand plus sechs Szenen, die nur `druck.txt` ruft (gewollt).
- Testspiel (nicht Joels Spiel): alle 36 Haupteinsätze und 10 von 60 der Unterwelt bis zum Ende, Karte ffa_bespin_city. Elite 1 und 4 dazu auf der echten Karte duel_rishi2. Rückfall nach einer Niederlage geprüft: gleicher Takt, weniger Gegner. Im Testspiel fehlen Joels Karten, darum liefen die übrigen Einsätze nicht auf ihren eigenen Karten. Gegner wurden per Testbefehl besiegt, die Schwierigkeit ist also nicht erspielt.
- M94 (`OWLO_Dank`, lohn.inc): ab fünf Gesprächsseiten an Bord gibt es einmal je Person ein Teil. Gebaut, im Testspiel nicht eigens durchgespielt.

## Fallen
- Zwei Schalter, ein Name: `ow_regie` gehört zur Regie der Gegner. Klammertexte heissen `ow_klammern`.
- Ladungen können an unerreichbaren Stellen stehen: `OWDR_DingNah` lässt auch den Platz davor gelten, nach 60 Sekunden ohne Fortschritt zieht das Ding um, ohne Platz entfällt es.
- Die weisse Fläche in dunklen Takten auf Testbildern kommt von der fehlenden weissen Textur des Testspiels.

## Paket
`V=OpenWorld-v2.79-Ruestung wip/v282/tools/paket.sh DLL` baut pakete/OpenWorld-v2.80-Missionen.zip (77 MB, sieben Spieldateien, setzt v2.79b oder mindestens v2.74 voraus). Daten: spieldateien/zzz_OpenWorld-v2.80.pk3 und zzz_OpenWorld_Rishi.pk3 (Rechte bei Reepray, nicht ins Repo).
Offen: Elite-Ideen A bis E aus der Spoiler-Datei, neue Texte haben noch keine Stimmen.
