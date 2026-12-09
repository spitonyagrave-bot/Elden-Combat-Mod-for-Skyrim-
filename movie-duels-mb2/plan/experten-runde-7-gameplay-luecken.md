# Expertenrunde 7: Der ganze Spielverlauf aus Spielersicht (Stand v2.35c, 9.12.2026)

Rollen: Spieler-Anwalt (denkt nur als Endnutzer), Story-Autor, System-Designer, Lore-Prüfer, Technik.
Grundlage: Code v2.35c (Branch claude/project-thread-t2aqez, Commit c65412e), dialoge.txt, Sternkarte v20, alle plan/*.md.
**Geprüft** = im Code oder in den Dateien nachgesehen. **Vermutung** = noch nicht bewiesen.

Mindmaps:
- movie-duels-openworld/Mindmap-Spielverlauf-v2.35c.png (der Weg eines Spielers, Station für Station, mit Ampel)
- movie-duels-openworld/Mindmap-Luecken-Runde7.png (die Lücken nach Wichtigkeit)

---

## Der Spielverlauf, so wie ein Spieler ihn heute erlebt

1. **Installieren:** DLL, pk3, dialoge.txt, Sternkarte, Kartenpakete aus "Open World JK3", Figuren-Fix. Alles per Hand.
2. **Starten:** Figur im Movie-Duels-Menü wählen, irgendeine Karte laden.
3. **Wer bin ich?** Sternkarte (M), Seite 8: Fraktion, Seite der Macht, Ära, Klasse, Legion. Alles per Klick.
4. **Erster Auftrag:** Auftraggeber finden (Sternkarte nennt die Seite) oder Knopf "Story-Befehl holen".
5. **Kapitel:** 5 Befehle pro Planet, Holo-Bericht, Finale persönlich. Danach nächster Planet.
6. **Nebenbei:** freie Aufträge, Kopfgeld-Brett mit Lizenz, Syndikate, Informanten, Verhöre, Nemesis, Begleiter, Truppen, Funkruf, Versteck.
7. **Ärger:** Fahndung, Kopfgeld auf dich, Angst-Wert, Jedi-Jagd.
8. **Ende:** Nur die Separatisten haben ein echtes Ende. Alle anderen laufen endlos weiter.

---

## Die Lücken

### A. Spielstart (der erste Eindruck fehlt)
- **L1 Kein Spielanfang.** Es gibt kein "Neues Spiel", keine Begrüßung und keine erste Mission, die die Tasten erklärt (Sternkarte M, Questlog, Funkruf, Benutzen). Geprüft: Kein Einstiegs-Code vorhanden.
- **L2 Figur und Fraktion passen nicht zusammen.** Man kann mit Luke Inquisitor sein oder mit Vader Rebell. Geprüft wird nur Fraktion gegen Ära. Lore-Bruch.
- **L3 Nur ein Spielstand für alle Figuren.** Der ganze Fortschritt steht in einer Datei (openworld/spielstand.txt). Wer einen zweiten Helden will, muss alles löschen, auch die Kopfgeld-Lizenz. Geprüft.
- **L4 Installation ohne Prüfung.** Fehlt eine Karte oder Datei, merkt man es erst im Spiel.

### B. Ären und die großen Momente
- **L5 Order 66 wird nicht erlebt.** Die Ära wechselt per Menüklick. Nur das Separatisten-Ende stellt sie selbst um. Als Jedi, Klon oder Sith gibt es keine Nacht von Order 66. Geprüft. Das ist der größte Story-Moment der Klonkriege.
- **L6 Ära-Wechsel ohne Folgen.** Man springt jederzeit zwischen Klonkriegen und Imperium. Die Geschichte bricht dadurch.
- **L7 Alte Republik und Neue Republik fehlen.** Korriban, Dantooine, Malachor und Telos stehen auf der Sternkarte, haben aber keine Ära und keine Geschichte. Boba als Daimyo fehlt.
- **L8 Kein Bogen über die Ären.** Klonkriege, Order 66 und Imperium sind drei getrennte Welten. Es gibt keinen Faden, der einen Helden durch alle drei trägt.

### C. Fraktion und Fortschritt
- **L9 Beitritt nur per Menü.** Keine Aufnahme in der Welt (Prüfung, Schwur, Empfehlung). Ein Austritt hat keine Folgen.
- **L10 Ränge ohne Belohnung.** Sith-Ränge, Gilden-Ränge und Syndikat-Ränge sind meist nur Titel. Rang-Belohnungen sind noch nicht gebaut.
- **L11 Kein Ende für 6 von 7 Fraktionen.** Nach Kapitel 4 oder 5 laufen allgemeine Finales endlos weiter. Es gibt kein Finale mit Abspann und keine Wahl, wie die Geschichte ausgeht.
- **L12 Kopfgeldjäger ohne Kapitel.** "Keine Fraktion" hat keinen Story-Faden, nur Brett, Lizenz und Syndikate. Geprüft.

### D. Alltag im Spiel
- **L13 Sterben hat keine Folge in der Open World.** Es läuft der normale Movie-Duels-Tod. Danach wird ein alter Spielstand geladen, aber die Open-World-Datei bleibt auf dem neuen Stand. Geprüft: kein eigener Code für den Spielertod. Ob dadurch Quests durcheinandergeraten: Vermutung, im Test beobachten.
- **L14 Credits haben kein Ziel.** Ausgaben: Bacta 30, Pistole 60, Versteck-Ausbau zusammen etwa 3.900. Danach gibt es nichts mehr zu kaufen. Keine Ausrüstung, keine Kristalle, keine Schiffs-Ausbauten.
- **L15 Reisen fühlt sich nicht nach Reisen an.** Die Sternkarte teleportiert sofort. Das eigene Schiff (YT-2000) ist nur eine Karte von vielen.
- **L16 Begleiter ohne eigene Geschichte.** Keine Treue, keine persönlichen Aufträge. Alter Bug "Begleiter bleibt nach dem Kampf stehen": Stand unklar, ungetestet.
- **L17 Schummel-Knöpfe im normalen Menü.** Seite 9 "Werkzeuge" hat "Fahndung und Hass löschen". Das macht die Fahndung wertlos.
- **L18 Zu viele Fäden, kein "Was jetzt?".** Story, freier Auftrag, Syndikat, Kopfgeld, Informanten und Nemesis laufen gleichzeitig. Es fehlt ein Leitstern im Questlog: "Dein nächster Schritt".

### E. Noch offen aus Runde 6
- Echte Fallen des fliehenden Jedi, Gruppen-Druck durch Purge Trooper, umgekehrte Jagd für Jedi im Exil, Trainingskämpfe.

### F. Das größte Risiko
- **L19 Seit v2.22 ist nichts im Spiel bestätigt.** 14 Versionen bauen aufeinander auf. Geht etwas Grundlegendes nicht (zum Beispiel Kapitel oder Bericht), stimmt alles darüber auch nicht. Vorschlag: eine kurze Testrunde mit 6 Stationen, bevor wir wieder groß bauen.

---

## Bauvorschlag (erst nach Joels OK)

**v2.36 "Der Anfang und der große Moment"**
1. **Neues Spiel:** Ein Knopf "Neues Spiel" auf Seite 8. Du wählst Fraktion und Ära, und die Mod sagt, welche Figur passt (Liste aus der Movie-Duels-Figurentabelle). Danach startest du direkt beim Auftraggeber mit einer kurzen Begrüßung und einer ersten, leichten Mission, die die Tasten zeigt.
2. **Mehrere Spielstände:** pro Held eine eigene Open-World-Datei. Die Kopfgeld-Lizenz bleibt für alle (Joels Regel: Lizenz ist dauerhaft).
3. **Order 66 spielbar:** Nach dem letzten Klonkriege-Kapitel kommt die Nacht.
   - Jedi-Orden: Deine Klone drehen sich um. Flucht. Danach bist du Jedi im Exil.
   - Klon-Klasse: Du führst den Befehl aus (dann Imperium) oder du desertierst (dann Gejagter).
   - Sith: Du stehst neben Sidious. Danach Inquisitorius oder Imperium.
   - Separatisten: wie schon gebaut (Mustafar).
   Der Menü-Knopf für die Ära bleibt als freie Wahl für Leute, die nur herumlaufen wollen.
4. **Niederlage statt Tod (Option):** Wer im Kampf fällt, wacht woanders auf: ausgeraubt in der Cantina, im Medizentrum oder gefangen beim Gegner, mit Flucht-Auftrag. Kostet Credits statt Ladezeit.

**v2.37 "Wofür kämpfe ich?"**
- Ein echtes Ende für jede Fraktion (letztes Kapitel mit Wahl und Abspann-Text).
- Rang-Belohnungen (eigene Truppen, Titel im Dialog, Zugang zu neuen Auftraggebern).
- Dinge zum Kaufen: Kristalle, Schiffs-Ausbau, Söldner, Ausrüstung. Was Movie Duels an Modellen hat, prüfen wir vorher.
- Kopfgeldjäger bekommt einen eigenen Story-Faden.
- Leitstern "Dein nächster Schritt" im Questlog. Schummel-Knöpfe auf eine versteckte Seite.

**v2.38 und später:** Schiff als Zuhause, Begleiter-Geschichten, Rest aus Runde 6, Alte und Neue Republik.

---

## Offene Fragen an Joel
1. Steht auf Sternkarte Seite 8 bei dir die Klasse auf "Klon"? (Klone ignorieren dein Lichtschwert als Separatist. Ursache noch nicht bewiesen.)
2. Für den Sprungangriff mit zwei Schwertern fehlt die Datei mb2_schlaglog.txt (Dokumente\My Games\MovieDuels\MD), nach je einem Sprungangriff in Gelb, Blau und Cyan.
3. Womit sollen wir anfangen: v2.36 wie oben, erst die Testrunde, oder etwas anderes zuerst?
