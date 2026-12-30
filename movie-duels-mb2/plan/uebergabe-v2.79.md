# Übergabe v2.79 "Rüstung" (29.12.2026)
Mega-Notiz: M41, M43, M58, M80, M81, Rest von R9. Branch claude/project-thread-z06g56, enthält v2.78. Paket: pakete/OpenWorld-v2.79-Ruestung.zip (fünf Spieldateien, neu dabei zzz_OpenWorld_Einschlaege.pk3, neue Stimmen mit 47,6 MB). Daten: spieldateien/zzz_OpenWorld-v2.79.pk3 = v2.78 + wip/v281, bauen mit wip/v281/tools/mach.sh, packen mit paket.sh. Einschläge: tools/uw.py QUELLE ZIEL (Quelle: Joels ultimateweapons.zip, nicht im Repo, alle Rechte beim Autor).

## Code
- g_openworld_ruestteile.inc (OWRT_): Teile = eigenes ghoul2-Modell der Spenderfigur, alles andere aus, teilt die Knochen des Spielers. Slots WB_RKOPF bis WB_RUMHANG. Daten openworld/ruestungen.txt (`satz ...`, Format steht oben in der Datei; '+' in einer Haut = '|' der Baukasten-Figuren). Sätze ohne installierte Figur erscheinen nicht.
- g_openworld_waffen.inc: Waffenfach (Werte sp_N_*, im Charakter-Platz), Waffen mit Namen (`benannt` in werkbank.txt), besondere Kristalle OWKY_ (Meditation, Siege), OWLO_Leise, OWLO_Zielen, OWAU_Modell (`sicht` in werkbank.txt).
- cg_aufsatz.inc: zeichnet models/ow/aufsatz/*.md3 (Laufteil an der Mündung, Visier auf der höchsten Kante, Mitte der Öffnung 1,35 über dem Fuss = OWAU_AUGE). Modelle aus tools/aufsatz.py. Mündungsfeuer wandert nach vorn, der Schuss selbst nicht.
- Jetpack: OWRT_Kann(1); wer Machtsprung hat, behält ihn, zweiter Druck in der Luft startet das Jetpack. Flammen aus OWRT_Geraete. Flammenwerfer sitzt beim Blitz; ohne jede Macht: "Macht benutzen" halten.
- FxScheduler: ow_einschlag 1/0, effects/ow_uw/NAME.efx neben dem Original. Klang immer aus dem Original. Menü: `kampfart einschlag 1|0`.

## Balance (Prompt "balance", Kurzfassung)
tools/balance.py rechnet jeden Satz, Kristall und jede Waffe mit Namen in einem Kampfmodell: ganzer Satz 1,15 bis 1,35-fach, drei Teile 1,02 bis 1,20, Kristalle 1,04 bis 1,28, Waffen mit Namen 1,10 bis 1,30. Jeder Satz hat eine Schwäche, keiner schlägt einen anderen in allem, der beste Mischsatz höchstens 1,12-mal so stark wie der beste ganze Satz. Ergebnis: 0 Befunde. Das ist gerechnet, nicht gespielt. mach.sh ruft es bei jedem Bau auf.

## Expertenrunde
Recherche: nur Trefferlisten der Suche gelesen, nicht die ganzen Seiten. Quellen: swtorista.com (Outfitter Guide), vulkk.com (Gear und Outfits in SWTOR), starwars.com/databank/mandalorian-vambraces, starwars.fandom.com/wiki/Mandalorian_armor, starwars.archivum.wiki/article/jedi_armor, space.com/what-are-kyber-crystals, dexerto.com (How do lightsabers bleed), slashfilm.com/841138, forums.unrealengine.com 247805 und 33335.
Unsicherheiten: Movie-Duels-Figuren sind sehr verschieden zerlegt, die Zuordnung der Flächen zu den Slots ist nur an vier echten Figuren gesehen (Scout Arc, Imperial Gunner, Cereaner, CJP), dazu male_twi als Träger. Zahlen sind gerechnet.
Mindmap: Rüstung > Teile (6 Slots, mischen) > Wirkung (Werte je Teil, drei Teile, ganzer Satz) > Herkunft (Figur besiegt, Mission, Kiste) > Geräte (Jetpack, Flamme, Haken) > Besitz (je Charakter). Waffe > Fach, Aufsätze, Name > Kristall (verdient, mit Preis).
Perspektiven: Technik (Teile vom Spender statt verschmelzen, sonst passt kein fremdes Skelett). Spieldesign (Nutzen mischen, aber ganzer Satz lohnt). Lore (Kristalle werden geblutet oder gereinigt, Dunkelschwert nur mit Clan). Gegner der Idee: ein mächtiger Satz macht alle anderen wertlos, darum Schwäche je Satz und Prüfung bei jedem Bau.

## Geprüft (Testspiel, NICHT Joels Spiel)
Vier echte Figuren als Rüstung auf dem Twi'lek, gemischt und ganz, Satzwirkung bei drei Teilen und voll, Fach hinein und heraus, Charakterwechsel über zwei Karten (neuer Held leer, alter vollständig), alle Kristall-Wege ausser Tempelwache per Meditation und Dunkelschwert ohne Clan, Waffen mit Namen nur einmal, Fliegen, Aufsätze auf E-11, DH-17, Bryar, DL-44 (Modelle aus UltimateWeapons), Einschläge an und aus. Nicht gesehen: Ego-Ansicht mit Aufsatz in richtiger Haltung (hier fehlen die Animationen), Flammenwerfer-Flamme, Haken, die 35 übrigen Figuren.

## Fallen
- OWRT_Knochen: Platzhalter in der Knochenliste muss 0 sein, 9999 stürzt ab.
- Testspiel: pk3 gewinnt gegen lose Dateien; SendConsoleCommand läuft erst nach dem ganzen Skript, darum `ow_ta danach DATEI`; `playermodel` braucht vier Wörter.
- patch.sh braucht /home/user/md (Link auf work/md).
- Laden eines Spielstands dreht den Besitz nicht zurück, das ist bei allen Werkbank-Teilen so.

## Offen
- Mit pakete/hilfsdateien/Ruestungen-holen.zip kann Joel die Formen der 41 Figuren schicken, dann werden alle Sätze einzeln angesehen.
- Abgelegte Waffen sieht man nicht als Modell im Regal (Idee).

## Nachtrag 30.12.: alle 37 Rüstungen mit Joels echten Figuren geprüft (für das Gesamt-Update, kein eigenes Paket)
Geändert: `g_openworld_ruestteile.inc` (ganze Datei auch in `wip/v281/code/`), `wip/v281/openworld/ruestungen.txt`, neu `wip/v281/tools/slots.py`.
- 21 Sätze nannten Teile, die ihre Figur gar nicht hat (das Spiel hat sie schon vorher ausgeblendet, die Balance rechnete sie aber mit). Die Listen nennen jetzt nur noch vorhandene Teile, einige bekamen dafür Umhang, Mantel oder Jetpack (Verhandler, Ohne Furcht, Sith-Truppler, Bane mit Hut, Durge).
- Neue Zeile `flaeche KEY [aufgesetzt] name=slot name=aus` direkt unter dem `satz`. `aufgesetzt`: Malgus, Bane, Krayt, Grossinquisitor, Fennec sitzen auf dem eigenen Kopf statt ein fremdes Gesicht zu zeigen.
- Lücken an Schulter, Hals und Hüfte: fehlt dem Teil der Anschluss, bleibt dort die eigene Kleidung sichtbar (`zu`, `hals`, `bund` in OWRT_Zeichnen).
- Belegte Ursache "Vader zeigt immer Rumpf und Hüfte": Die Engine schneidet `_off` von den Namen ab, dadurch gibt es "hips" und "torso" doppelt und das Abschalten traf die leere Fläche. Jetzt über die Nummer (`OWRT_Schalten`). Gilt auch für Figuren des Spielers.
- Balance nach der Änderung: 0 Befunde (Sith-Truppler Schuss 2 auf 1).
- Gesehen im Testspiel: alle 37 ganz auf dem Twi'lek, dazu Einzelteile und Mischungen, ein Teil davon auf dem Menschen-Baukasten. Nur Formen, die Bilder der Figuren lagen nicht vor.
- Bekannt: Bei Vaders oder der Neo-Kreuzritter-Brust ohne ihren Helm schaut die eigene Kleidung hervor, bei langer Tunika auch über den Beinen. Der dünne Strich aus dem Auge des Twi'leks in Testbildern ist auch ohne Rüstung da, Ursache nicht untersucht.
