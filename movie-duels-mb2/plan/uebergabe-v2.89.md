# Übergabe v2.89 "Ragdolls, Runde 2" (30.12.2026)
Branch claude/project-thread-whnnf3, enthält v2.87b (3y7cz5). Paket braucht nur v2.87. Bauen: `wip/v288-ragdoll/runde2/mach89.sh`, `paket89.sh DLL`.

## Was wie gelöst ist (g_openworld_ragdoll.inc)
- **Bodengriff:** `RD_GriffBoden` rechnet mit dem Blick des Greifenden (Augenhöhe + viewangles, nicht Handpunkt). Zielt er auf den Boden, wird `flach` gesetzt: Brust folgt dem Blickpunkt, `RD_Ausgebreitet` spreizt die Glieder, `RD_Flachdruck` hält unten. Blick hoch = wieder heben.
- **Tod im Stehen:** `RD_Steht`. Start aus der Pose beim tödlichen Treffer (`rd_sterben`), nicht aus dem ersten Bild der Todesanimation. Beine halten (Klinge 260 bis 460 ms, Schuss 110 bis 230 ms, mal Regler), dann sinkt er.
- **Tödliche Schüsse:** der Stoss des Spiels wird verworfen, er behält sein altes Tempo plus kleinen Schub (Regler MW_RDSCHUSS).
- **Abtrennen fehlte oft:** Ursache war die Trefferbox der Leiche, sie lag nicht dort, wo der Körper liegt. `OWRD_Kasten` legt sie um den echten Körper. Vergleich im Testspiel: alte Box 13 von 18 Strichen getroffen und 5 Teile ab, neue Box 18 von 18 und 6 bis 8 ab. Dazu lockerere Winkel in g_combat und mehrere Schnitte je Körper (cg_ents).
- **Hand ab:** `RD_Kniet` lässt die JKA-Animation laufen, bis er kippt. **Fall-Animation:** `RD_Fallend`, 20 % (Konsole `ow_ragdoll fallchance N`).
- **Tote verschwanden:** drei Ursachen: Aufräumer nach Zeit, `dismembered` nach 3 s, und Szenenfiguren (`ow_leaving`), die beim Weggehen starben und dann freigegeben wurden. Jetzt `OWRD_Bleibt`: 90 s, oder näher als 700, oder im Bild, höchstens 24.
- **Harte Landung:** `benommen` 800 ms ohne Muskeln, sonst federt er von den eigenen Armen hoch. **Entfalten:** `RD_Entfalten` öffnet die Hüfte, damit niemand mit dem Kopf auf den Knien sitzen bleibt.
- **Laden:** nach dem Laden beginnt die DLL neu und die Zeit springt von 1000 auf die gespeicherte. `OWRD_Frame` erkennt den Sprung, Tote bekommen wieder einen Körper.

## Prüfstand
`wip/v288-ragdoll/testspiel`: `figuren.py` (echtes Skelett und Figur, Ersatz-animation.cfg), `sync.sh`, `szenen.py`, `helfer/` (vier Szenen gleichzeitig, Bildbogen). Falle: `ow_tblick` gab es im Testspiel schon mit anderer Bedeutung (Kamera versetzen), der neue Befehl heisst `ow_tschau`.
Die Animationsnummern im Testspiel sind Ersatz. Wie lange die echte Hand-ab-Animation läuft, sieht man nur im echten Spiel.
