# Übergabe v2.87 „Unter dem Tempel“ (Jedi-Tempel Teil 2, 30.12.2026)
Branch claude/project-thread-zliefa, enthält v2.82 bis v2.86. Wer danach liefert, mergt diesen Branch vorher (es gibt nur eine DLL). Paket braucht v2.86. God-Prompts: level, rockstar, unslop. Noten und Vergleich: whiteboard/Whiteboard-12. Regeln für Aussehen und Text: `style-bible/`.

## Expertenrunde
**Funde und Quellen**
- Unter dem Jedi-Tempel liegt ein Sith-Schrein in der Tiefe: starwars.archivum.wiki/article/Shrine_in_the_Depths
- Bogan-Sammlung, verbotene Artefakte im Archiv: starwars.com/news/star-wars-inside-intel-the-bogan-collection
- Sith-Holocron: starwars.com/databank/sith-holocron. Holocron-Kammer: starwars.fandom.com/wiki/Holocron_Vault
- Kelleran Beq: starwars.com/databank/kelleran-beq. Cin Drallig: archivum
- Räume erzählen durch Spuren: Worch und Smith, „What Happened Here?“, GDC 2010

**Unsicherheiten**: Das riesige Holocron unter dem Tempel steht in keiner Quelle, es ist Joels Idee. Dass Beq vor Order 66 mit Grogu übt, ist unsere Annahme. Der Kristall im Fels ist unsere Annahme.

**Mindmap**
```
              Tempel = Deckel
   Archiv ------+------ Dach
     |          |         |
  Artefakte   Kammer    Jäger -- Rennen, Post, Taxi, Aussicht
  (5 Einsätze)  |         |
  Reim der   Kristall   Senat, Strassen, Schacht -> 1313
  Jünglinge     |
     |        Wahl  --> Garten
   Dralligs Kreis     Ratssaal, Beq und Grogu --> Order 66
```
**Perspektiven**: Level (eng, weit, eng; Wahrzeichen immer sichtbar). Lore (Schrein ja, Riesen-Holocron als Legende erzählt). Spielgefühl (eine Regel je Teil: Nische schliessen, solange er kniet; nah fliegen ist schnell fliegen). Gegner der Runde: „Ein Flug ohne Gefahr langweilt nach drei Minuten.“ Antwort: Antrieb nur durch Nähe, Zeiten, eine Sache, die von selbst passiert. Ob das reicht, zeigt erst Joels Test.

**Grundriss Kammer (Süden unten)**
```
          Garten  <- Rückweg
             |
        +---------+
       /  Nischen  \
      |  [Altar]    |   Pyramide hängt darüber
       \  Relikte  /
        +--Tor----+
             |  Treppe
  Zellen --- Gang --- Grabung
             |
           Höhlen
             |  Abstieg
          Archiv === Tür zur Bibliothek
```

## Bauen und prüfen
- Daten: `wip/v287-tempel/tools/mach.sh` (A = Vorgänger-pk3, VER = Versionsnummer). Hängt sich an jede Neuheiten-Seite.
- Karten: `wip/schrein/bau.sh BASIS -samples 3 -filter`, `wip/coruscant/bau.sh`. Bilder: `wip/schrein/bilder.sh`.
- Karten-pk3: `tools/karten.py` nimmt nur, was die Shader brauchen, und schreibt den Schutz-Shader als letzte Datei. Danach IMMER in einem Testordner ohne lose Dateien ansehen (beim ersten Mal fehlte der Himmel).
- Paket: `tools/paket.sh DLL`.
- Testspiel: `testspiel/sync.sh`. Konsole: `ow_schrein tu N | akt N | treffer N | tod | hunger X`, `ow_cf pruef | auto N BOOST | hin X Y Z YAW PITCH | taste VOR SCHUB USE | platz | taxi`, `ow_sitz ID`, `ow_tuer geh ID`.
- Falle: Kartenwechsel wartet, bis das cfg zu Ende ist. Danach laufen ts0.cfg, ts1.cfg (`+set ts_an 1`).

## Code
g_openworld_schrein.inc, g_openworld_coruscant.inc/.h/_hud.inc, g_openworld_sitz.inc. Haken in g_openworld.cpp, _dialog.cpp, _laden.inc, _tueren.inc, cg_view.cpp, cg_draw.cpp. Türen, Sitze und Stadt sind Daten (tueren.txt, coruscant.txt). Neue Dialogfiguren in OW_HoloKeepOpen.
Grenzen: 382 Aufträge, das Prüfskript warnt ab 384 (im Code sind 448 erlaubt).

## Im Testspiel gesehen (Ersatzfiguren, nicht Joels Spiel)
Kammer von Anfang bis Ende mit der dunklen Wahl, tödlicher Treffer und Wiedereinstieg, zweiter Besuch, Rückweg; alle drei Rennen, eine Eilsendung, das Taxi; Türen Vorplatz <-> Stadt, Bibliothek <-> Archiv, Schacht <-> 1313 (letzteres vor dem Einbau von v2.86); Sitzen und Yodas Gespräch; fünf Artefakt-Kämpfe und die Rettung.
Nicht gesehen: Landung am Senat und in den Strassen (Karten fehlen hier), echte Figuren und Haltungen, Stimmen (es gibt keine neuen), rend2, Start der Artefakt-Missionen über das Gespräch.

## Offen
M07 Möbel der Haupthalle, Stimmen, danach Paket C (Venator und Order 66, God-Prompt level, dann raven).
