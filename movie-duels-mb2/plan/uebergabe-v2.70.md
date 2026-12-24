# Übergabe v2.70 „Akte Nachbar" (24.12.2026)
Branch `claude/project-thread-ecoqxs` (enthält v2.69c). Daten: spieldateien/zzz_OpenWorld-v2.70.pk3. Quelle: `wip/v271/` (Wendungen stehen offen in texte/, nichts davon an Joel).

## Was drin ist
- ISB 4 bis 8 (`rm_isb4..8`), Sturmtruppen 1 bis 4 (`rm_sturm1..4`), je 3 Enden.
- `g_openworld_front.inc`: Schlachten in drei Abschnitten (Zustände WEG, KAMPF, PAUSE, KNIET, SIEG), Räume dunkel/tor/beschuss/umweg, Frontkarte mit 8 Welten. Daten: openworld/front.txt (Format im Kopf der Datei). Schlacht einer Mission: Welt mit `quest NAME AB ZU ART` (sturm4 auf cwtp).
- `g_openworld_erholung.inc`: besiegte Hub-Leute im Bacta-Tank. Daten: openworld/erholung.txt (person, tank, imtank, danach). Gespeichert er_KEY, er_KEY_s. Alte Spielstände (inqtot_N) werden beim Laden der Karte umgewandelt.
- Neuer Befehl `tagwerk punkte N`. Dunkle Szenen dürfen 40 s dunkel bleiben (sonst öffnet die Blende nach 10 s).

## Gespeicherte Werte
isb4_satz, isb4_pelk, isb5_wahl, isb6_wahl, isb7_bote, isb7_wahl, isb8_fest, isb8_bleibt, nachbar_ende (1 bis 3), teuk_weg, karsh_weg, tilla_weg; st_antwort, sturm_tuer, st_band, sturm_ende; front_KEY_k/i, frontf_KEY_SEITE, front_siege.

## Bauen und prüfen
- Daten: `wip/v271/tools/mach.sh` (12 bekannte Altfehler sind normal). `tools/verknuepfen.py` ändert dienst.txt und funk.txt.
- Testspiel: `tools/t.sh INST KARTE CFG SEK +set fixedtime 100`, Läufe je Mission mit `testspiel/G.py`. ffa_44, JKG_ImperialBase und Taris_RP waren dort Ersatzkarten (Kopie von cwtp), die Abläufe sind geprüft, die Plätze auf den echten Karten nicht.
- Patch: `wip/v266/testspiel/patch.sh`, dann `wip/v267/tools/patchwindows.sh` („passt"). Paket: `wip/v271/tools/paket.sh DLL`.

## Im Testspiel gelaufen
Schlacht cwtp Angriff mit Anführer und Urteil, rm_sturm4 von der Schlacht bis zum Ende, Epiloge aller ISB-Missionen und Sturmtruppen 1, 3, 4, Dialogbox mit Verhör, Tank in wbsc.
Auch gelaufen: Gespräch nach der Erholung (er_danach), Ende von sturm2 und das dritte Ende von ISB 8, erste Station von sturm1.
Verteidigung cwtp bis zum Sieg (Abschnitt 3 direkt gestartet).
Nicht gelaufen: die übrigen Stationen der neuen Missionen.

## Fallen
Typenlisten in front.txt mit Komma, der Code wandelt sie in `|` um. Texte: Sprecher nie doppelt nennen, die Box zeigt den Namen.

## Offen
Brücke Jedi im Exil zur Rebellion, danach v2.71 Rebellen.
