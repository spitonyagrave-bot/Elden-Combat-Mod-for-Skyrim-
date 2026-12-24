# Übergabe v2.68 "Deine Crew" (24.12.2026)

Branch `claude/project-thread-8fgyss` (enthält v2.67b mit Ossus). Paket `pakete/OpenWorld-v2.68-Deine-Crew.zip`, Daten `spieldateien/zzz_OpenWorld-v2.68.pk3`, Karte `spieldateien/zzz_OpenWorld_NarShaddaa.pk3`.
Bauen: `wip/v268/tools/mach.sh` (Daten, prüft mit check68.py; 10 alte Fehler x_tanz/x_band/z_bith sind bekannt), `wip/narshaddaa/bau.sh` (Karte), `wip/narshaddaa/paket.sh BASE DLL DATEN` (Paket).
Vor dem Push: `wip/v266/testspiel/patch.sh`, dann `wip/v267/tools/patchwindows.sh` muss "passt" sagen.

## Was drin ist
- **Crew** (g_openworld_begleiter.inc, _crew.inc, _dejarik.inc): Werkbank-Reiter Crew mit vier Slots, eigene Lehrer und je drei Fähigkeiten, gemeinsame Angriffe, Treue mit Warnung, Weggang und einer Rückholung, Einwürfe in Gesprächen, Dejarik und Sabacc, Streit an Bord. Zwei kommen mit, Ila zählt als eine. Freie Kojen melden sich per Funk.
- **Nar Shaddaa** (g_openworld_narshaddaa.inc, wip/narshaddaa): Karte `ow_narshaddaa`. `ow_ns_art` 0 Besuch, 1 Abend (Crewmitglied wird entführt), 2 Auftrag (Senatorin). `OWNS_Karte()` sagt, ob die pk3 da ist. Eigene Musik aus klang/musik.py. Teilt sich die Wachen-Engine (OWX) mit Station und Ossus: beim Ändern alle drei prüfen.
- **Ausrüstungsfenster** (g_openworld_werkbank.inc): Waffen über `tag_weapon`, Figur nach Kopf- und Fussknochen eingepasst, Liste aller Schwertklänge aus den sabers-Dateien, Kleidung/Gürtel/Relikt je Figur gemerkt (`wm_...`).
- **Meldungen links** einzeln in einer Warteschlange.
- **Kamino Order 66**: Elite Squad (bb_shadowclone, kein Klon) und Kamino Guards getrennt, je zwei Klonkommandos.
- **Schiff** (g_openworld_leben.inc): zwölf gemessene Plätze (`owle_orte`), sechs Kojen (`owle_bett`, z 16), Cockpitplatz (64,744). `owle_besuch` zählt Besuche, weil der Zufall nach manchen Kartenwechseln gleich fällt. Karte liegt in spieldateien/karten/yt2000e.
- **Palpatine**: Ursache im Code: im Kanzlerbüro gab es ihn nur als Questfigur (o66_anakin Schritt 1 bis 2, o66_sith Schritt 1). Jetzt `held kanzler` bzw. `kaiser` in duel_office, md_ch_palp und auf dem Dach in jeder Ära. Setzt die Karte einen eigenen Palpatine, geht unserer. "Palpatine hierher" verschiebt auch ihn (`OW_FigurHeisst`).

## Im Testspiel geprüft (Ersatzfiguren, ohne Originaltexturen)
Beide Entführungen bis zur Endkarte, Reise hin und zurück, Rückkehr der Crew, Abbruch, nur mit Ila, Ära 2, Sabacc und Automat, Ossus und Station, Ausrüstungsfenster, elf Schiffsbesuche mit Ila auf der echten Karte, Palpatine in allen drei Ären (auf einer Ersatzkarte).
Nicht zu sehen im Testspiel: echte Figuren und Haut, wie die Musik klingt, ob die Schlafpose genau auf der Matratze liegt, wo Palpatine auf duel_office automatisch landet.

## Offen
- Neue Sternkarte (Branch ffrgr6), Tisch und Hyperraum (Thread "Features bündeln...") mergen diesen Branch ein.
- Danach v2.69 "Dienst": whiteboard/Plan-Fraktionen-und-Verzahnung.md.
