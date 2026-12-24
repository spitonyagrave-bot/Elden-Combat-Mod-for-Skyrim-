# Übergabe v2.69 "Dienst" (24.12.2026)

Branch `claude/project-thread-j6ogsc` (enthält v2.68b, Gesichter der Macht Teil 1, v2.68). Paket `pakete/OpenWorld-v2.69-Dienst.zip`, Daten `spieldateien/zzz_OpenWorld-v2.69.pk3`.
Bauen: `wip/v269/tools/mach.sh` (Daten nach /tmp/pk und /tmp/neu.pk3, prüft mit check69.py; 10 alte Meldungen x_tanz/x_band/z_bith sind bekannt), dann `tools/paket.sh DLL`. `/tmp/pk68b` = entpacktes zzz_OpenWorld-v2.68b.pk3.
Vor dem Push: `wip/v266/testspiel/patch.sh QUELLE`, dann `wip/v267/tools/patchwindows.sh` muss "passt" sagen. Neuen Branch in `.github/workflows/md-mb2.yml` eintragen.

## Was drin ist
- **Bündel** (g_openworld_dienst.inc, openworld/dienst.txt): Holonetz [Dienst] ersetzt m_auftrag/leben/laufbahn als Einstieg (alles noch da). Sitze, Kontakte (`dienst kontakt KEY STAND`: 1 dankbar, 2 mag dich, 3 verärgert, 4 Feind), Spuren zu Orten, Gerüchte, Hinweise (3 = ein Name), Trupp-Befehle. `ow_sk_front` 1 zeigt den letzten versteckten Knopf "Front" (v2.70).
- **Schleichen** (g_openworld_schleichen.inc): Tore sind G_SetEnemy und FireWeapon. Prüfen: `ow_wachen` listet Wachen mit Verdacht und Zustand. Droiden sind keine Wachen. Station, Ossus, Nar Shaddaa behalten ihre eigene Wachen-Engine (OWX), der Schuss geht über OWX_Schuss.
- **Senat** (g_openworld_senat.inc, openworld/senat.txt, sz_rede_*): 12 Reden, Lift, Publikum, Holo, Aufgabe je Rolle, Folgen.
- **Imperium** (g_openworld_imperium.inc, openworld/imperium.txt): Rolle `imp`, Zweige 1 ISB, 2 Sturmtruppen, 3 Scouts, 4 Elite Squad, 5 Flotte (`imperium zweig N`), Quartier mit Andenken, Protokoll, Lauschposten, Razzia, hoher Besuch, Alarm, Schulterklappen.
- **Missionen** (openworld/quests_dienst.txt): impaus, isb1 bis isb3. Werte für v2.70: isb_fall1..3, isb_schuld, isb_ohr, isb_ehrlich, isb2_wahl, nachbar_marrin 1/2/3, nachbar_echt, isb_lampe, impaus_wahl. Wie es weitergeht: SPOILER-Datei, nichts davon an Joel.
- **Je Leben eine Sache:** Jedi Vermitteln, Exil zweites Leben, Kopfgeldjäger Beschatten, Sith Fäden, Inquisitor Machtspur, Klon Trupp ansprechen.

## Im Testspiel geprüft (Ersatzfiguren; statt JKG_ImperialBase, 2010_16a, bridgestreet_tcl, duel_senate lief eine Kopie von ffa_44)
Menüs, Rede mit Untertiteln, Lauschposten, Protokoll, Quartier, Besuch, Razzia vom Auftrag bis zum Zugriff und Bericht, Anfangsszenen und Gespräche der Missionen, Schuss aus der Hocke gegen Schuss im Stehen, Start von Station, Ossus, Nar Shaddaa, Sternkarte mit den neuen Knöpfen.
Nicht zu sehen: echte Karten. Dort sind Plätze Automatik.

## Offen
- **Karten von Joel (Ordner maps):** Senat (Name des Lifts, Logen), Hauptquartier, Gang über der Cantina. Dann `openworld/razzia_orte.txt` (`tuer X Y Z YAW`, ab 5 Zeilen gilt nur die Datei) und die Plätze in senat.txt eintragen.
- Kostüm-Platz im Charakterfenster (Joels Freigabe 24.12. 00:07) ist nicht gebaut.
- Geschichten für Sturmtruppen (v2.70), Scouts, Elite Squad, Flotte (v2.73).
- Nächstes Paket: v2.70 "Akte Nachbar".

## Fallen
- `nur wert N M` heisst genau gleich. `ruf` kennt nur republik separatisten imperium rebellen jedi sith hutten bande. In funk.txt trennt ein Komma die Typen.
- Testspiel: leere cfg-/ui-Dateien brechen den Start ab, ohne Shader `white` sind alle Kästen weiss (nur Testumgebung).
