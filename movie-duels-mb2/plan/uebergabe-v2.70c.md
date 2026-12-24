# GESAMTPAKET v2.70d (24.12.2026, 18:10 UTC): v2.70b + v2.70c + v2.70d
Branch `claude/project-thread-78o8o4`, NEUESTER STAND, neue Arbeit davon abzweigen. Paket `pakete/OpenWorld-v2.70d-Gesamtpaket.zip`, Daten `spieldateien/zzz_OpenWorld-v2.70d.pk3`, eigene pk3 der Karte `zzz_OpenWorld_TraktSieben.pk3`.
- Datenkette: `wip/v270c/tools/kette.sh spieldateien/zzz_OpenWorld-v2.70b.pk3` (b, dann v270c, dann v272d). Muss "WEGE 0 Fehler" melden. Die 50 "GESAMT"-Fehler sind bekannt (`charakter ...`, questlog, rueckblende, Mehrfachnamen, meister4, mp/ffa_korac).
- Paket: `wip/v270c/tools/paket.sh DLL`. Quelle v2.70b = `wip/v272`, v2.70d = `wip/v272d` (umbenannt, beide hiessen v272).
- `nk_ort` hat 101 Zeilen, `NK_ORTE` muss dazu passen (stand einmal zu hoch). Neue Orte nur ans Ende.
- Testspiel auf mp/ffa_korac: echte Karte `spieldateien/karten/ffa_korac.pk3`, fehlende Modelle durch ein kleines md3 ersetzen, sonst bricht das Laden still ab. Nach `ow_mission` mit `map` wechseln.
- Zusammen gelaufen: Charakterwechsel mit Fraktion und Missionen, zeit bis pfad4 der Reihe nach, beide Korriban-Missionen bis Abschnitt 3 und das Gespräch am Ziel, Holonetz-Seiten.

# Übergabe v2.70c „Klarer Weg" (24.12.2026)
Branch `claude/project-thread-78o8o4`. Quelle: `wip/v270c/` (Texte enthalten Wendungen, nichts davon an Joel).

## Was drin ist
- `g_openworld_wege.inc` + `openworld/wege.txt`: welche Mission nach welcher kommt, für wen, mit welcher Bedingung; Einstieg je Fraktion; Hinweise; Auftraggeber; Beobachter. Format im Kopf beider Dateien. **Jede neue Mission braucht hier eine Zeile**, sonst bleibt sie immer offen und steht in keiner Liste (Kartelle absichtlich).
- Sperre in `OWM_Start` (`OWWE_Gesperrt`) für alle Startwege; zeigt die Holonetz-Seite `wegmission` mit Fehlendem und „Zeig mir zuerst".
- Bestandsschutz: Gespieltes, Laufendes und alles davor bleibt offen. Schalter „Führung" (Wert `fuehrung_aus`).
- `quests_wege.txt`: weg_jedi, weg_sith, weg_inq, weg_imp, weg_reb, weg_kus und Mission `rm_plag1` (mp/ffa_korac).
- Dienst wechseln (Inquisitorius/Imperium): `braucht weg wechsel|wechselneu ROLLE`, `weg beitreten ROLLE`.

## Ursache der langen Textzeile
Die Missionstabelle fasste 192 Einträge, es gab 195. lebsith1, lebsith2 und fang1 fielen heraus, ihr Startbefehl druckte die Liste. Jetzt 512, mit Warnung.

## Fallen
- `einfuegen`: Alles nach einem eingefügten `knoten` gehört zu diesem Knoten. `tools/daten.py` sortiert Antworten darum vor den ersten Knoten derselben Person.
- `einfuegen` griff bis v2.70 nicht bei Dialogen mit mehreren Namen und nicht bei Leuten aus dialoge_dienste.txt. Behoben.
- Seitentexte ohne „Wort: " schreiben, die Dialogbox hält das für einen Sprecher.
- `OWR_StoryLaeuft()` ist auch wahr, wenn nur ein Dialog offen ist. In Dialog-Bedingungen `OWR_StoryArt() == 2` nehmen.
- Bedingungen nie mit verschachteltem strtok lesen, `OWD_Teil` nehmen.
- Testspiel: `npc spawn` macht Figuren ohne Rolle, ihr Dialog schliesst nach der ersten Antwort. Das pk3 im Testordner schlägt lose Dateien.

## Prüfen
`wip/v270c/tools/mach.sh` (Rest-Fehler: questlog, rueckblende, „ziel-dialog fehlt" bei Mehrfachnamen, meister4 sind keine), danach `python3 -I tools/checkwege.py` (muss 0 Fehler melden). Testspiel: `wip/v270c/testspiel`.
Im Testspiel gelaufen: alle Seiten, Einstieg Jedi, Sith (beide Wege), Inquisitor, Rebellen, Separatisten, Imperium bis zum Dienstantritt, Wechsel hin und zurück, rm_plag1 mit allen Gesprächen und Szenen, der Beobachter. Dort mit Ersatzkarten: Plätze auf den echten Karten nicht geprüft.

## Expertenrunde (24.12., in einer Antwort)
- Quest-Design: ein roter Faden oben, alles andere darunter. Sperre nennt immer das Nächste, nie nur „nein".
- Lore: Regel der Zwei, der Spieler ist nie der dritte Sith, sondern ein Diener ohne Titel. Rebellion fragt nach dem Warum.
- Technik: Reihenfolge liegt in einer Textdatei statt verstreut im Code. Unbekannte Missionen melden sich, statt still zu verschwinden.
- Spielgefühl: Erkunden, Läden, Kartelle und Schlachten bleiben frei.
