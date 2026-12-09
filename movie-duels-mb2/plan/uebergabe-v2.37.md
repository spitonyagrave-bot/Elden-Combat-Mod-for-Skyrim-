# Uebergabe v2.37 - Order 66 aus allen Sichten (9.12.2026)

Thread "Order 66 aus allen Sichten bauen". Baut auf v2.36 (Commit 34045ae, Branch claude/project-thread-qdl07w).
Branch: claude/project-thread-yvplp7. Patch: movie-duels-mb2/openworld-u8.patch (Basis MD 2ee6492 + mb2-u8.patch).
Daten: /mnt/project-files/movie-duels-openworld/wip-v2.37/ (pk3/, dialoge.txt, sternkarte-gen.py).
Lieferung: OpenWorld-v2.37.zip + Sternkarte-v22.zip, UNGETESTET.

## Code (neu)
- g_openworld_quest.cpp: Zieltypen kampf (Gruppe besiegt), karte [reise] (Ankunft / automatische Reise), schluss hell|dunkel|neutral
  (verzweigte Enden). Zweite Questdatei openworld/quests_o66.txt im pk3 (OWQ_LoadFile). Figur-Option "nahe KURZ".
  Modul OWO_*: Sichten-Tabelle owo_sichten, OWO_Start (Konsole ow_o66 SICHT), OWO_Nacht (Aera 3, Titel, Holonet, einmal pro Held,
  wert o66_nacht), OWO_Bericht (Kanon-Ausgaenge Sith-Liste), OWO_Rolle (Leihrolle anakin|vader|klon, Backup in ow_rolle_* cvars,
  "zurueck" stellt alles her), Begleittrupp ueber cvar ow_o66_trupp, OWO_Befehl = Dialog-Befehle (o66, aera, fraktion, seite,
  reise, titel, holo, rolle, stirbt, feind, friedlich, trupp, begleittrupp, duell, duellmit).
  Haken: Jedi-Orden Kapitel>=4 in Aera 1 startet o66_jedi, Sith Kapitel>=3 startet o66_sith.
  OWQ_MapName: 11 neue Karten "[Sternkarte 11: Order 66]". CIS Kap. 8 Lore-Fix (Anakin in schwarzer Robe).
- g_openworld.cpp: ow_fix_tot (Kampf-Questfiguren tot = weg), Deserteur (wert klon_deserteur) = Seite hell, Fahndung moeglich,
  OW_AddFixedQ/OW_FixGroupLeft/OW_FixStirbt/OW_FixFriedlich/OW_TruppRuf, Funkruf Sith in Aera 3 = 501., Begleiter-Fix (kein Doppel).
- g_openworld_dialog.cpp: OWO_Befehl in OWD_RunCmds; Aera 3 anrede-Schluessel o66_<stil>, o66cor (Coruscant-Karten), o66.

## Daten
- quests_o66.txt: o66_fives, o66_jedi, o66_tempel, o66_warnung, o66_klon, o66_anakin, o66_anakin2, o66_cis, o66_sith,
  o66_saeuberung, o66_belagerung, o66_transport. Figurennamen mit Praefix (j_, t_, k_, a_, m_, c_, s_, sa_, b_), weil "obiwan" etc. schon vergeben.
- dialoge.txt: v2.37-Abschnitt am Ende (mit Befehls-Doku), duestere anrede-Zeilen bei buerger/republik/jedi, Knoten o66_news.
- Neue Kartenlisten: duel_jeditemple, duel_jt_garden/_outside/_training/_tfu, duel_office, duel_senate (Organa, Mothma als held),
  duel_coruscantcity, duel_coruscantlp, duel_mygeeto, duel_mus_both. Parade der 501. (aera order66) auf CoruscantStreets,
  corheights2, 2010_16, 2010_16a, dex_club.
- Sternkarte v22: Seite 11 "Order 66" (Sichten, Missionen danach nur Aera 3, Karten).

## Vermutungen / offen
- Figurenplatz auto (550-1400u von der Ankunft) auf den neuen Karten ungetestet.
- Ob playermodel bei der Leihrolle auch das Schwert setzt (Kyber-Farbe wird gesetzt), ungetestet.
- Offene Fragen an Joel aus v2.35c: Klasse = Klon? mb2_schlaglog.txt.

## Naechste Schritte (Joels Reihenfolge)
- v2.38 Regel der Zwei (Sith der Alten Republik, Palpatine-Pruefungen, Schueler mit md_sith_eradicator-Look):
  ERST Texte ausschreiben und Joel zeigen, dann bauen. Plan: plan/experten-runde-7c-regel-der-zwei-und-order66.md.
- v2.39 Inquisition-Laufbahn (Jagdbrett, imperiale Jedi-Kopfgelder fuer Inquisitor/Imperium/Jaeger, Grossinquisitor faellt in der
  Exil-Kampagne) + Kopfgeldjaeger-Kapitel "Der grosse Fang". Plan: plan/experten-runde-7b-order66-loadouts-wirtschaft.md.

## Joel-Test 9.12. 22:13 (fuer v2.38 / naechste Version)
- Palpatine soll in den Klonkriegen als Sith in ROTER Robe erscheinen (jetzt EP3-Outfit ohne Kapuze).
  Figuren a_sidious, s_sidious in quests_o66.txt. Kandidat md_sidious_ep3_red (Vermutung, Modell nicht angesehen; auch md_sidious_tcw existiert).
- Palpatine + Garden stehen auf duel_office unten am Empfang statt im Buero. Vermutung: Auto-Platz nahe Ankunft.
  Loesung: fester Platz im Buero (messen) oder Sternkarte-Knopf "Figuren hierher" (ow_platz) fuer Joel ohne Konsole.

## v2.37b (9.12. ~23:45, DLL commit c810016, OpenWorld-v2.37b.zip + Sternkarte-v23.zip, ungetestet)
- OWE_SCHLAEGER + OWQ_Rot (Typ-Rotation je Wache), Listen: human_merc ersetzt/gesenkt (Backup der Listen nur im Container).
- OWQ_Garde: md_clo_red_player nur auf Coruscant-Karten, sonst md_clo_212th (Auftrags-Figuren).
- Begleiter: Neuversuch alle 2 s bis 40 s nach Ankunft, Meldung + Konsole nach 30 s. Ursache des Fehlens nicht bewiesen
  (Vermutung: Platz/Erscheinen blockiert, es gab nur einen Versuch).
- Listenwort "fahrzeughaufen N" (CoruscantStreets 6): TEST, wirkt nur bei Fahrzeug-Figuren, nicht bei fest gebauten Modellen.
- Korriban: OWE_InformantTypes/OWE_KorribanTypes -> cultist/Reborn; Listen Graeber/Akademien mit Machtsuchenden.
- Palpatine md_sidious_ep3_red zuerst (Vermutung rote Robe); Konsole/Sternkarte ow_hierher NAME... (garde1/garde2 in duel_office).
- Expertenrunde 8 Verhoer (A 3 Runden, B Beschatten, C Gefallen, D Umhoeren): plan/experten-runde-8-verhoer-wege.md, wartet auf Joels OK.

## v2.37c (9.12. ~23:30, DLL commit fdfd35d, OpenWorld-v2.37c.zip, Sternkarte v23 bleibt, ungetestet)
- Listenwort "hartmax N" (OW_SpawnAt verweigert Menge/Begegnung/Ereignis ab N lebenden OW-NPCs; Questfiguren und Begleiter
  per ow_spawn_vorrang immer). Korriban Graeber/Akademien (ffa_korac, TEMPLE_v4, duel_korriban_sith_academy): max 2, hartmax 4,
  nur 1 Machtsuchender + 1 Grabraeuber, keine begegnung-Zeilen. Joel (stark): "viel zu viele Cultisten", Graeber max 4 NPCs.
- Begleiter: hoechstens 6 Neuversuche (alle 3 s) pro Karte, dann Schluss (Joel: nichts darf sich ansammeln).

## STAND FUER DEN NEUEN THREAD (Joel 9.12. 23:14)
- Repo spitonyagrave-bot/elden-combat-mod-for-skyrim-, Branch claude/project-thread-yvplp7, letzter Commit fdfd35d (DLL v2.37c).
  Code: movie-duels-mb2/openworld-u8.patch (Basis MD 2ee6492 + mb2-u8.patch). Bauen: workflow md-mb2.yml workflow_dispatch auf dem Branch.
- Daten: /mnt/project-files/movie-duels-openworld/wip-v2.37/ (pk3/openworld Listen + quests_o66.txt, dialoge.txt, sternkarte-gen.py = v23).
- Lieferungen: OpenWorld-v2.37c.zip (neueste), Sternkarte-v23.zip.
- NAECHSTE AUFGABE (Joel OK): Verhoer A (3 Runden mit Wendung) und C (Gefallen gegen Information) einbauen, beides im Dialogfenster.
  B (Beschatten) und D (Umhoeren) NICHT bauen. Plan: plan/experten-runde-8-verhoer-wege.md.
  Code-Einstieg: g_openworld_quest.cpp OWV_* (Verhoer: 5 Charaktere owv_hal_name, Druckbalken OWV_Bar, Befehl "verhoer ..."),
  dialoge.txt Knoten verhoer / v_spur / v_schweigt / v_tot (zweimal: Zeile ~209 und ~1775).
- Danach: v2.38 Regel der Zwei (Texte erst ausschreiben und Joel zeigen), v2.39 Inquisition + Kopfgeldjaeger-Kapitel.
- Offen von Joel: Palpatine rote Robe (md_sidious_ep3_red = Vermutung), Speeder-Haufen (Test), Begleiter-Fehlen (Ursache unbewiesen).
  Offene Fragen: Klasse = Klon? mb2_schlaglog.txt. Soll Klon/Separatist auch automatisch in die Order-66-Nacht? (unbeantwortet)
- Joel-Regeln: Deutsch, kurz, kein Code; Vermutungen kennzeichnen; nie in seine Spielordner installieren; Lore-genau;
  Performance zuerst (nichts darf sich ansammeln, wenige NPCs wo es passt).
