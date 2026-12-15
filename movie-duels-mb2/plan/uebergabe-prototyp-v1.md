# Uebergabe Prototyp v1 (15.12.2026, Thread "Kampagne, Holonetz und Kartell-System planen")
Basis v2.40g (Branch claude/project-thread-ymx0ha c58ab67). Branch: claude/project-thread-bgebm4, DLL-Commit ea31f15 (CI gruen).
Lieferung: Prototyp-v1.zip (DLL, zzz_OW_Prototyp.pk3, openworld/dialoge.txt, Sternkarte-v25). UNGETESTET.
Daten: /mnt/project-files/movie-duels-openworld/wip-prototyp/ (pk3-Inhalt, dialoge.txt, gen.py = KI-Stimmen, img.py = Bilder).

## Code (openworld-u8.patch)
- Neu g_openworld_holo.inc (am Ende von g_openworld_dialog.cpp): ow_holo [droide|mentor|offizier] (Taste H via Sternkarte-Installer),
  Holo-NPC per OW_HoloSpawnNpc (g_openworld.cpp, NICHT "ours", targetname ow_holo, SVF_ICARUS_FREEZE, Scale 0.6, kein Treffer),
  Dialog holo_* ueber OWD_FindExact, Holo-Shader gfx/ow/holo in CG_AddRefEntityWithPowerups (cg_players.cpp Hook OW_HoloRefEntity),
  Kopf-Rahmen links vom Dialog (2D-Szene RDF_NOWORLDMODEL, Kopie des refEntity), Senderzeile OW_HoloSender (Syndikat > Aera).
- Stimmen fuer JEDEN Dialog: sound/ow_stimme/<dialog>_<knoten>.mp3 wird beim Knoten abgespielt (Holo: CHAN_VOICE_GLOBAL, sonst CHAN_VOICE).
  VERIFIZIERT im Engine-Code: Sound auf CHAN_VOICE* setzt s_entityWavVol -> Gesicht FACE_TALK (Lippen) bewegt sich.
- Ergeben: g_cmds.cpp "surrender" -> OW_Ergeben. Waffenruhe = OW_ErgebenWaffenruhe() im Team-Entscheid (want bleibt NEUTRAL) +
  FL_NOTARGET am Spieler + Feinde alle 250 ms G_ClearEnemy. Offizier laeuft hin (<120u oder 12 s) -> Dialog "ergeben",
  Befehl "ergeben gefangen|frei|taeuschen". Taeuschen: G_Knockdown, +100 Fahndung, ow_erg_verboten bis Kartenwechsel.
- Schutz: OW_HoloIs in OW_ForeignTeams, OW_EntferneThink, OW_FixName. Dialog bleibt offen via OW_HoloKeepOpen (2 Stellen).
- Lehre: extern-Deklaration im Block INNERHALB des anonymen Namespace erzeugt Link-Fehler (MSVC) -> global deklarieren.
- KI-Stimmen: Gemini TTS (gemini-3.8-flash-tts), Stil-Text NICHT in den Prompt (wurde mitgesprochen), nur Text. Abschrift geprueft.

## Offen
- Joels Test (Fotos). Danach Build A. Neuer Auftrag: Expertenrunde Leveldesign wie Raven (JKA/JO).
