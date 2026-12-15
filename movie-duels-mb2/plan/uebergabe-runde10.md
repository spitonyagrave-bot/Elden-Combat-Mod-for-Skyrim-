# Uebergabe Runde 10/11 + Missions-Regisseur (Thread "Kampagne, Holonetz und Kartell-System planen", 15.12.2026)

## SICHERHEITSREGELN (Joel 15.12., sehr streng: "sonst kuendige ich dich")
1. Jede Textur (tga/png/jpg, auch Menue-Bilder) Breite UND Hoehe Zweierpotenz. Vor jeder Auslieferung per Skript pruefen.
   (rd-vanilla tr_image.cpp:966 Com_Error ERR_FATAL bei "not power of 2".)
2. Jedes Paket enthaelt eine Doppelklick-Sicherung (.bat), die zuerst sichert:
   Dokumente\My Games\MovieDuels\MD\MovieDuels-SP.cfg, autoexec_sp.cfg, openworld\ (spielstand, helden, nemesis)
   in einen Ordner mit Datum, plus eine Wiederherstellen-.bat.
3. Keine harten Resets: nichts darf Einstellungen/Fortschritt zuruecksetzen (kein cvar_restart, kein Ueberschreiben der cfg).
4. Ursachen nur als bewiesen melden, sonst "Vermutung". Nie in Joels Spielordner installieren. Keine Remote-Control-Karten.
Hinweis: Ordner-Auswahl "[Local: ...]" brachte in diesem Thread keine Werkzeuge; Datei-Uploads in den Chat funktionieren.

## Vorfall 15.12. 21:38-21:55
- Absturz BEWIESEN: gfx/ow/galaxis.jpg 1024x768 (Prototyp-v1). Fix: Prototyp-v1b-Fix.zip (1024x1024). img.py angepasst.
- Danach MovieDuels-SP.cfg komplett auf Werkseinstellung (BEWIESEN am Upload: ow_credits 0, ow_fraktion 0, ow_held1-8 leer,
  Kampf-cvars = Code-Standard; Tasten intakt; g_MB2Combat 1). Ausloeser NICHT bewiesen. Vermutung: UI "Defaults"
  (UI_ResetDefaults = cvar_restart + vid_restart), das vid_restart lud das kaputte Bild -> Absturz.
- Geliefert: Zurueck-auf-v2.40g.zip (Joel hat zurueckgerollt), Einstellungen-Kampfmod.zip (autoexec),
  Stand-zurueck.zip (seine cfg mit ow_*-Werten aus held2.txt: Sith f5, aera 3, 68480 Cr, Moral -100, Sidious xfc0027).
  Kampf-Feineinstellungen aus dem Menue sind verloren (keine Kopie).
- VERIFIZIERT: mb2-u8.patch identisch zwischen v2.40g-DLL (f9e4e4a) und Prototyp.
- Joels aktueller Stand: v2.40g + Sternkarte v24 (zurueckgerollt). Prototyp ist NICHT installiert.

## Code-Stand
Branch claude/project-thread-bgebm4 (aus ymx0ha c58ab67).
- Prototyp v1: Code 6f055e1, DLL ea31f15. Details plan/uebergabe-prototyp-v1.md.
  H = Holonetz-Hologramm (Protokolldroide, Holo-Shader, Kopf-Rahmen + Senderzeile Republik/Imperium/Syndikat),
  KI-Stimmen sound/ow_stimme/<dialog>_<knoten>.mp3, N = Ergeben (Waffenruhe, Offizier-Dialog, Bestechung/Taeuschung),
  Sternkarte v25 Holo-Galaxis-Test.
- v2.41 Missions-Regisseur: Code 5ad9b16, DLL 37780d8 (CI gruen, run 49642752843). UNGETESTET, NICHT geliefert.
  Enthalten (g_openworld_level.inc, g_openworld.cpp, g_openworld_dialog.cpp, cg_view.cpp):
  * Haltungen (OWH_*): sitzen (BOTH_SIT2 -> SIT2TOSTAND5), hocken, reden, Wache, umschauen, kauern; erneuert 1x/s;
    aufstehen bei Feind/Treffer/Alarm/Sicht <320; ein Ruf pro Station.
  * Regisseur: OWL_ST 6->10, alle 6 Schritte eine Station; bis 4 Zusatz-Abschnitte pro Lauf zufaellig (nie nach dem letzten
    Rezept-Abschnitt, hartmax-Karten max 1); Zielort pro Lauf zufaellig; Texte OWR_Text.
  * Wendungen: Verrat eines gekauften Helfers (nur bande/hutten/sith/keine, 20%), Falle am Ziel (25%).
  * Kamerafahrt zum Ziel beim Start (CGCam_*, 4.5 s, Benutzen ueberspringt, cvar ow_kamera 0 = aus, nie im Kampf).
  * Missions-Ruhe (OWL_Ruhe): keine Zufallsereignisse, Kopfgeldjaeger, Nemesis, Festnahme-Szenen waehrend des Levels.
  * Leuchtfeuer: pulsierendes Licht am Ziel (cgi_R_AddLightToScene) + goldene Bildschirm-Marke mit Distanz (nicht bei Kopfgeld).
  Vor Auslieferung: Bildpruefung (keine neuen Bilder), Sicherungs-.bat, LIESMICH mit Test-Checkliste.
  Patch neu erzeugen: /home/user/md (Branch work) git diff --cached 42e2e74 -- code; pruefen mit git apply --check auf
  frischem Worktree 42e2e74. CI: workflow md-mb2.yml dispatch ref=branch.

## Joels Entscheidungen
- 15.12. 21:36: Claude schreibt die Missionen (Joel will sie nicht kennen), Regisseur setzt sie pro Start neu zusammen. OK.
- 15.12. 21:55: will den Regisseur, aber nur mit "lock in" und ohne harte Resets. Neuer Thread.
- Frueher: Taste H OK, KI-Stimme mit Untertiteln.

## Offene Fragen an Joel
1. Reihenfolge der Builds: A (Holonetz + Sternkarte + Senatoren) -> B (Unterwelt/Gefaengnis) -> C (Macht + Kampagne)?
2. Kartell-Liste (10 Bosse) bestaetigen (plan/experten-runde-10-kampagne-holonetz-kartelle.md).
3. Klon mit Macht: Lore-Flag (Jango-Klone nicht machtsensitiv); Vorschlag "Schlummernde Gabe" fuer Nicht-Klone.
4. Wohin kommt der Bauplan L1-L5 (plan/experten-runde-11-leveldesign-wie-raven.md)? v2.41 deckt L1/L2/L3 teilweise ab.
5. Prototyp-Test steht aus (Holo-Kopf, N-Taste sendet "surrender" = Vermutung, Karten-Uebergang) - erst mit v1b-Fix + Sicherung.

## Dateien
plan/experten-runde-10-kampagne-holonetz-kartelle.md, plan/umsetzungsplan-runde10.md, plan/gameplay-loop-verbessert-runde10.md,
plan/bau-prompt-schritt0.md, plan/experten-runde-11-leveldesign-wie-raven.md, plan/uebergabe-prototyp-v1.md,
Mindmap-Runde10-*.png, Mindmap-Runde10b-*.png, Mindmap-Runde11-Raven-Level.png, Prototyp-v1.zip, Prototyp-v1b-Fix.zip,
wip-prototyp/ (pk3-Daten, gen.py, img.py), Zurueck-auf-v2.40g.zip, Einstellungen-Kampfmod.zip, Stand-zurueck.zip.
