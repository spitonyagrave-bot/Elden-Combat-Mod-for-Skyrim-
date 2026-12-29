# Stimmen je Satz (v2.72s, 25.12.2026)
Branch claude/project-thread-4u0hbx, baut auf v2.72 (1hnn0l). Eingebaut mit wip/stimmen/tools/einbau.py: das Skript läuft auch auf einem neueren openworld-u8.patch, solange die Stellen dort gleich sind (statt Merge).
- Neu in g_openworld_holo.inc: OWST_Such, OWST_Sprich. Aufrufe: OWSD_Sag und Gruppenbox (Gespräche, Reaktionen, Rufe), Dialogbox (vor OW_HoloOnNode), OWCH_Nein, Gedanken im Gespräch, Crew-Sprüche mit Antwort.
- Text bleibt so lange stehen wie die Stimme, der Gesprächspartner antwortet erst danach.
- Liste und Einpacken: wip/stimmen. Im Spiel hat das noch niemand gehört.
- Aliens: einbau2.py, sound/ow_stimme/alien/ART_K_N.mp3, 60 Clips mit Lautschrift (wip/stimmen/Alien-Sprachen.txt), Vorrang vor den deutschen Clips, ausser bei Zamba.
- Nicht dabei: Szenen (haben eigene Namen sz_SZENE_N.mp3), Sprüche der Crew im Gespräch (begleiter.txt "rede"), Holonetz-Meldungen.

Joels Wahl (25.12.2026): Effekt BLECH in wip/stimmen/tools/einpacken.py (Hörprobe ab Sekunde 15) gilt fest für Protokolldroiden und Holonetz. Holonetz-Clips unter der Stimme HOLONETZ führen.

Blöcke (25.12.2026, Joels Idee): mehrere Sätze je Aufnahme mit `[pause 2s]` (Pausenzeichen von debpalash/VoiceStudio, höchstens 10 s). `bloecke.py` baut 163 Textdateien und `bloecke.csv`. Ablauf mit Joels Aufnahmen: `tools/schneiden.py bloecke.csv Aufnahmen Clips`, dann einzeln neu erzeugte Clips (KLON_012.wav) darüberkopieren, dann `tools/einpacken.py`. Unsichere Blöcke werden gemeldet und nicht geschnitten. Die Blockeinteilung nicht neu bauen, solange Aufnahmen unterwegs sind.

Rauer Klang (25.12.2026): `rau(1)` und `rau(2)` in tools/einpacken.py, je Stimme über RAUH einschalten. Hörprobe: stimmen/Hoerprobe-rau.mp3. Joel wählt noch.

Bethesda-Methode (Joel, 25.12.2026): sechs Sprecher für 51 Rollen, Tonhöhe je Rolle in `wip/stimmen/sprecher.py`, einpacken.py wendet sie an. Blockeinteilung unverändert, Paket stimmen/Stimmen-Runde-1-Sprecher.zip.

Klon-Vorlagen: `tools/vorlagen.py` (Gemini TTS, künstliche Stimmen, Tageslimit), Ergebnis stimmen/Klon-Vorlagen.zip. Joel wählt je Sprecher eine.

Erste Aufnahme (25.12.2026): PURGE-1_N01, trocken in stimmen/aufnahmen/. Purge-Helm `purge()` in einpacken.py nach Joels Vorbild eingemessen. schneiden.py entfernt die kurzen Vorlaute der geklonten Stimme (`vorlaut`). Offen: Joel wählt Fassung A (Stimme unverändert) oder B (PURGE-1 auf 0,82, so steht es in sprecher.py).

Purge Trooper fertig (25.12.2026): 31 Sätze, Joels Wahl Fassung A mit 14 dB Verzerrung, Gedanken zusätzlich mit Hall. `tools/paket.py` ergänzt das bisherige spieldateien/zzz_OpenWorld_Stimmen.pk3 um die neuen Clips (nie lose mp3 aus dem Projektordner nehmen, dort kommen Kopfdaten dazu) (braucht v2.74 oder v2.73).

Gedanken-Hall (Joels Regel, 25.12.2026): `gedanke()` in einpacken.py, automatisch für jede Zeile der Art Gedanke, nach Helm oder anderem Klang. Erste Fassung (-4 dB) war Joel viel zu stark, man verstand kaum etwas. Jetzt Stufe 1 (-15 dB, 0,8 s) oder 2 (-10 dB, 1,2 s) in HALL, eingebaut ist 1, Joels Wahl offen.

Alle Rollen (25.12.2026, Branch claude/project-thread-9hixw8 = v2.74 + Stimmen-Werkzeuge): 106 Blöcke, 33 Rollen, 925 Sätze. Paket `OpenWorld-Stimmen-2-Alle-Rollen.zip`.
- `schneiden.py`: `VORLAUT` = Rollen, deren Stimme vor jedem Satz „SE“ oder „anee“ spricht (wird weggeschnitten). Atem und Rauschen vor und nach dem Satz erkennt `ruhe()` am stillstehenden Klangbild. `HAND` und `FEHLT` sind am Klangbild geprüfte Einzelfälle. `LAUT_RAUSCHT` wird entrauscht, `KNISTERT` (MANDO-2, PURGE-2) sucht die Stimme nur zwischen 1,5 und 3,8 kHz.
- Neue Aufnahme einer Rolle: erst die Klangbilder ansehen, dann diese Listen ergänzen. Eine Texterkennung gab es hier nicht.
- `einpacken.py`: `mando()` ist der Helm für MANDO-1, MANDO-2, MANDO-F. `EIGEN` = Rollen mit eigener Aufnahme, sie bekommen keine Tonhöhe mehr. PURGE-2 wird auf die Höhe von PURGE-1 gezogen (0,913). Gedanken-Hall Stufe 2 ist Standard.
- Die Datei „jäger 2 N01“ war dieselbe Aufnahme wie „jäger 1 g01“ und enthält JAEGER-1_G01. JAEGER-2 fehlt. In SCHUSS_S01 fehlt Satz 1.
- Venator: `wip/venator/klangliste_weg.py` nimmt die alte sound.txt aus venator.pk3 (Fehler „3 missing sound sets“).

Runde 2, Dialogbox (25.12.2026): Ila und Crew, 528 Texte, 62 Blöcke, `stimmen/Stimmen-Runde-2-Ila-und-Crew.zip`. Aufnahmen noch keine.
- `dialoge.py` liest die Dialogdateien wie das Spiel (text, zufall, anrede, einfuegen, ersetzen). `runde2.py` baut Blöcke, `zuordnung2.csv` und `bloecke2.csv`. Schneiden und Einpacken wie Runde 1, nur mit diesen zwei Tabellen. Blockeinteilung nicht neu bauen, sobald Joel aufnimmt.
- Blöcke `ROLLE_R01` ohne Spoiler, `ROLLE_X01` Spoiler (Vorgeschichten, Abschiede, Missionen). IDs ab 2001. Text in Klammern ist Regie und wird nicht gesprochen.
- Ein Schlüssel gehört zu genau einer Aufnahme: Texte, die mehrere Leute wortgleich sagen (Holotisch, „Drei sind schon bei dir“, „Wovon?“), bleiben stumm. Eine Lösung wäre ein eigener Schlüssel je Figur im Code.
- Grundlage: Joels installierte lose dialoge.txt plus dialoge_dienste.txt aus v2.74 plus die Dialogdateien der Karten-Pakete.

Kein Ton im Spiel (Joel, 25.12.2026, 05:33): Die Engine lehnt jede mp3 ab, die nicht 44100 Hz hat (`C_MP3_IsValid`, „Source file is not sampled @ 44100“), unsere waren alle 22050 Hz, auch die 24 alten Stimmen in v2.74. Behoben in `OpenWorld-Stimmen-3-Ton-Reparatur.zip`: 925 Sätze plus die 24 alten, 44100 Hz mono, 64 kbit/s. Jede mp3 vor der Lieferung mit `tools/mp3pruefer.c` (Original-Decoder der Engine) prüfen, `paket.py` bricht bei falschem Format ab.

## v2.74b (29.12.2026, Branch claude/project-thread-3peu9d)
- Ursache der falschen Stimmen: Eine Aufnahme wurde nur über den Text gefunden (KEY.mp3), und Gedanken wurden nach grober Gruppe verteilt. Jetzt heißt jede Datei KEY_SPRECHER.mp3 (Sprecher klein, ohne "-", beide Purge = `purge`), KEY_x-SPRECHER.mp3 = Satz, den nur eine Figur sagt. `OWST_Stimmen()` in `g_openworld_stimme.inc` sagt, welche Sprecher zu einer Figur passen, die erste Stimme bleibt ihr.
- IMP-1/IMP-2 gibt es doppelt: `imp1/2` mit Helm, `amt1/2` ohne Helm (Offiziere, Beamte). einpacken.py macht beides.
- Kurze Sätze: `openworld/grussworte.txt` aus `wip/v277/texte/kurz.txt` und `holo.txt`. Gedanken: `wip/v277/texte/gedanken_dazu.txt`. Bauen: `wip/v277/tools/mach.sh` (52 bekannte Fehler, "WEGE 0 Fehler"). Patch neu: `wip/v277/tools/patchneu.sh`, Basis 2ee6492 (nicht HEAD des Klons). Paket: `wip/v277/tools/paket.sh`.
- Einsprechliste: `wip/stimmen/liste3.py`, dazu zuordnung3.csv und bloecke3.csv. Blöcke ROLLE_K01 (kurz), _D01 (Gedanken), _A01 (Inquisitorin und Sith-Frau sagen, was die Männer sagen). Neue Stimmen: INQUISITORIN, SITH-F.
- Kommen Aufnahmen: schneiden.py mit bloecke3.csv (Runde 1: bloecke.csv, Runde 2: bloecke2.csv), einpacken.py mit der passenden zuordnung, dann paket.py mit dem jetzigen spieldateien/zzz_OpenWorld_Stimmen.pk3. Vertonte Sätze nie umschreiben.
- Alien-Laute kommen aus sound/chars/ART/misc des Grundspiels (`OWST_Alien`). Schalter: ow_stimmen, ow_leiser, ow_tippen.
- Falle: patchwindows.sh hat ohne gültigen Commit den Arbeitsordner überschrieben, jetzt bricht es ab.

## Stimmen 4 (29.12.2026, Branch claude/project-thread-1ssm5o, baut auf v2.78)
- 126 Aufnahmen vom 29.12., 903 Sätze, Paket `OpenWorld-Stimmen-4-Neue-Aufnahmen.zip` (nur die pk3, 1937 Dateien, keine DLL-Änderung). Trocken: stimmen/aufnahmen/Aufnahmen-trocken-29-12.zip.
- Tabellen: bloecke.csv + bloecke3.csv und zuordnung.csv + zuordnung3.csv zusammenhängen, dann ein Lauf.
- NEU: Texterkennung läuft lokal (pip sherpa-onnx, Modell sherpa-onnx-whisper-small oder -turbo aus den GitHub-Releases von k2-fsa/sherpa-onnx, Ordner `modell/`). `tools/hoeren.py` schreibt mit, `tools/vergleichen.py` vergleicht mit dem Solltext. Damit fallen falsche Texte, abgeschnittene Anfänge und Wiederholungen der KI auf. small reicht, Zweifelsfälle mit turbo. `tools/klangbild.py` malt die Schnittmarken.
- `tools/flicken.py`: sechs INQUISITOR-1-Clips, in denen die KI Sätze doppelt sprach. Nach schneiden.py laufen lassen.
- ZAMBA K01 und D01 haben keinen Vorlaut (`OHNE_VORLAUT`), NEBENROLLE hat einen.
- Verwechslungen in den Dateien: „Purge 1 N01“ vom 29.12. ist PURGE-1_D01. GANOVE-2_N02 enthielt N01, NEBENROLLE_S01 enthielt K01, REBELL-1_S01 enthielt SCHUSS_D01: nicht eingebaut. BIB_K01 hat zwei fremde Sätze am Ende, weggelassen. BX_K01 = Fassung „B besser“.
- PURGE-2 vom 29.12. ist praktisch dieselbe Stimme wie am 25.12., Angleichung an PURGE-1 bleibt.
- Es fehlen 129 Sätze in 16 Dateien: stimmen/Einsprechen-Rest.zip.
