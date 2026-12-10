# Uebergabe v2.38 - Verhoer A (3 Runden + Wendung) und C (Gefallen) (9.12.2026)

Thread "Verhoer spannender machen (A und C)". Baut auf v2.37c (Branch claude/project-thread-yvplp7, e33ed6b).
Branch: claude/project-thread-3shw7a, Code-Commit 9daeece, DLL-Commit 0ed67b0.
Daten: /mnt/project-files/movie-duels-openworld/wip-v2.38/ (dialoge.txt neu, pk3 = v2.37c unveraendert).
Lieferung: OpenWorld-v2.38.zip (pk3 aus v2.37c), Sternkarte v23 bleibt. UNGETESTET.

## Code
- g_openworld_quest.cpp OWV_*: 3 Runden, Rollen-Satz je Planet (OWV_RolleText), richtig/falsch-Ansatz je Charakter
  (owv_richtig/owv_falsch), Lesen nur einmal, Trick wirkt nicht bei mutig/fanatisch, Wuergen Moral -2.
  Luegen nur noch in der Wendung (sichtbar). OWV_Wende: 6 Wendungen (Gewichte je Charakter).
  OWV_Gefallen: Schulden/Rivale/Ding/Schutz bzw. Fahndung loeschen (Gesetzesseite nach Klonkriegen).
  OWV_Check (Dialog "braucht verhoer ..."), OWV_Tot (Todes-Hook), OWV_Reset (Kartenstart).
- g_openworld.cpp: OW_VerhoerSpawn (max 2, ueber OW_SpawnTrupp mit ow_spawn_vorrang), Aufruf OWV_Tot im Tod-Block, OWV_Reset in der Karten-Init.
- g_openworld_dialog.cpp: "braucht verhoer X".
- Keine Timer/Schleifen: alles passiert beim Antworten oder einmal beim Tod einer Figur.

## Daten (dialoge.txt, beide Verhoer-Bloecke: buerger und ibefehl*)
- Knoten v_wende, v_gefallen neu; "[Was willst du dafuer?]" in verhoer und v_schweigt; Rueckkehr-Antworten im start-Knoten.

## Vermutungen / offen
- Ob der verhoerte Buerger waehrend des Freund-Kampfs wegrennt und verschwindet (dann kein "Weiter verhoeren"): ungetestet.
- Naechste Schritte unveraendert: v2.38 Regel der Zwei (Texte erst Joel zeigen) -> wird jetzt v2.39, Inquisition -> v2.40.

## STAND FUER DEN NEUEN THREAD (Joel 10.12. 02:10 Zuerich)
- Joel: "baue das groesste zuerst", moeglichst viel vom Plan in einem Rutsch, er will spielen und live Feedback geben.
  Ansetzen bei v2.38 (Verhoer A+C, Branch claude/project-thread-3shw7a, Commit 3468d54, DLL 0ed67b0).
  Gewaehlt: Option A = Passagen-Motor + alle 40 freien Befehle zuerst, dann so viel wie moeglich von 33 Finale,
  Order 66, Kopfgelder, Syndikate, Jedi-Jagd (plan/experten-runde-9-missionen-als-level.md, Abschnitte 3-7).
- "Godmode" = Vermutung: volle Kraft/selbststaendig bauen ohne Zwischenfragen (nicht: Unverwundbarkeit). Im neuen Thread kurz bestaetigen lassen.
- Code-Einstieg: Laufnetz g_openworld.cpp (ow_spots, ow_fdist BFS ~Zeile 1288, OW_EventSpot, OW_SpawnTrupp, ow_spot_open),
  Auto-Platz der Questfiguren ~Zeile 3709 (550-1400u, sichtbar = Ursache), OWF_Build (quest.cpp) baut die Befehle,
  owe_tpl[] 40 Vorlagen, owe_finale[] 33, Verhoer OWV_* (v2.38) wird Baustein 6 im Level.
- Joel-Regeln: Deutsch, kurz, kein Code, Vermutungen kennzeichnen, nie in Spielordner installieren, Lore-genau,
  max 4 lebende Einsatz-Gegner, 1 Pruefung pro Sekunde, nichts sammelt sich an, Korriban-Graeber hartmax 4. Lieferung als ZIP.
