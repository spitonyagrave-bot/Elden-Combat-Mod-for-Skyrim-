// ======================================================================
// v2.52 (Joel 17.12.2026, Mega-Report der drei KI-Analysen, Whiteboard 2): WELT-REGISSEUR ("Welt-Takt").
// Included at the end of g_openworld.cpp (same unit: spawner, syndicates, world scenes).
//
// 1. Vorrang: story (dialogue, cutscene, mission on this map, duel, trial, prison) > conflict (wanted waves, bounty
//    hunters, random fights, nemesis, collectors) > daily life (world scenes). Lower layers wait, nothing is deleted.
// 2. Ruhefenster: after a mission, cutscene or duel 75 s without new pressure, after a normal dialogue 20 s.
// 3. Nach dem Einsatz: when a mission (ow_mission ...) is finished and its epilogue is over, the holo droid sends ONE
//    message with up to three next steps ("Haken"). The Holonetz (H) shows them on top and starts them with one click.
// 4. Folgezeile: when a dialogue changed reputation, moral, the apprentice's loyalty/light or a syndicate's
//    influence, one line "FOLGE: ..." says what changed.
// 5. Heute hier: on arrival one line with the turf and a rumour where something happens on this map.
// Console: ow_regie 0 switches 1-4 off (old behaviour), ow_regie_ruhe SEK (quiet window, default 75).
// ======================================================================

extern int OWQ_WertVon(const char* quest);         // g_openworld_quest.cpp (v2.52)
extern const char* OWQ_TitelVon(const char* quest); // g_openworld_quest.cpp (v2.52)
const char* OWW_GeruechtOrt(); // g_openworld_welt.inc (v2.52)

namespace
{
	int owr_last_time = 0;
	int owr_ruhe_bis = 0;
	int owr_story_art = 0;      // 0 none, 1 dialogue, 2 big (scene, mission, duel, trial, prison)
	int owr_story_seit = 0;
	int owr_next = 0;

	// dialogue snapshot for the consequence line
	bool owr_dlg_vorher = false;
	int owr_snap_moral = 0;
	int owr_snap_ruf[8];
	int owr_snap_treue = 0, owr_snap_licht = 0;
	int owr_snap_einfl[16];

	// mission end
	char owr_mission[32] = "";
	bool owr_mission_offen = false;
	int owr_meldung_at = 0;

	// the hooks
	char owr_haken_text[3][160];
	char owr_haken_cmd[3][64];
	int owr_haken_n = 0;
	int owr_haken_next = 0;

	// arrival line on maps without syndicates (with syndicates the REVIER banner carries it)
	int owr_heute_at = 0;

	bool OWR_An()
	{
		return gi.cvar("ow_regie", "1", CVAR_ARCHIVE)->integer != 0;
	}

	// 0 nothing, 1 a normal dialogue, 2 a big story moment
	int OWR_StoryArt()
	{
		if (OWZ_Laeuft() || OWL_Ruhe() || OWL_AutorHier() || OW_DuellLaeuft() || OWMP_Aktiv() || OWG_Haft())
		{
			return 2;
		}
		return OW_DialogOffen() ? 1 : 0;
	}

	// ---------------- consequence line ----------------
	void OWR_Snapshot()
	{
		owr_snap_moral = gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer;
		for (int s = 1; s <= 7; s++)
		{
			owr_snap_ruf[s] = OW_Ruf(s);
		}
		owr_snap_treue = OWS_GetWert("schueler_treue");
		owr_snap_licht = OWS_GetWert("schueler_licht");
		for (int s = 0; s < OW_SYN_N && s < 16; s++)
		{
			owr_snap_einfl[s] = OW_SynEinfluss(s);
		}
	}

	void OWR_Folge()
	{
		char t[400] = "";
		auto add = [&t](const char* x)
		{
			Q_strcat(t, sizeof t, t[0] ? va("  -  %s", x) : x);
		};
		static const char* ruf_name[8] = { "", "Republik", "Separatisten", "Imperium", "Rebellen", "Jedi", "Sith", "Hutten" };
		for (int s = 1; s <= 7; s++)
		{
			const int d = OW_Ruf(s) - owr_snap_ruf[s];
			if (d)
			{
				add(va("Ruf %s %+d", ruf_name[s], d));
			}
		}
		const int dm = gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer - owr_snap_moral;
		if (dm)
		{
			add(va("Moral %+d (%s)", dm, dm > 0 ? "heller" : "dunkler"));
		}
		const int dt = OWS_GetWert("schueler_treue") - owr_snap_treue;
		const int dl = OWS_GetWert("schueler_licht") - owr_snap_licht;
		if (dt)
		{
			add(va("Ila: Treue %+d", dt));
		}
		if (dl)
		{
			add(va("Ila: Licht %+d", dl));
		}
		for (int s = 0; s < OW_SYN_N && s < 16; s++)
		{
			const int v = OW_SynEinfluss(s);
			if (v >= 0 && owr_snap_einfl[s] >= 0 && v != owr_snap_einfl[s])
			{
				add(va("Einfluss %s %+d %%", ow_syn[s].kurz, v - owr_snap_einfl[s]));
			}
		}
		if (t[0])
		{
			OW_Holonetz(va("^3FOLGE:^7 %s", t));
		}
	}

	// ---------------- the hooks ----------------
	// the campaign of this hero: class, era and faction decide (v2.44: 5 campaigns)
	const char* OWR_Kampagne()
	{
		if (OW_KlasseKlon())
		{
			return "klon";
		}
		const int a = ow_aera ? ow_aera->integer : 1;
		const int k = OW_Fraktion();
		const bool hell = OW_PlayerSide() == 1;
		if (a == 1)
		{
			if (k == 3 || k == 4 || k == 2)
			{
				return "jedi";
			}
			if (k == 5 || k == 6 || k == 7 || k == 1)
			{
				return "sithk";
			}
			return hell ? "jedi" : "sithk";
		}
		if (k == 2 || k == 3 || k == 4)
		{
			return "exil";
		}
		if (k == 1 || k == 5 || k == 6)
		{
			return "sith";
		}
		return hell ? "exil" : "sith";
	}

	// cartel keys of g_openworld_quest.cpp (OWK) per syndicate of this map
	const char* OWR_KartellVonSyn(const int s)
	{
		if (s < 0 || s >= OW_SYN_N)
		{
			return nullptr;
		}
		const char* k = ow_syn[s].key;
		return !Q_stricmp(k, "hutten") ? "hutten" : !Q_stricmp(k, "pykes") ? "pykes" : !Q_stricmp(k, "deathwatch") ? "watch"
			: !Q_stricmp(k, "blacksun") ? "sonne" : !Q_stricmp(k, "crimsondawn") ? "dawn" : nullptr;
	}

	bool OWR_KartellAera(const char* key)
	{
		const bool kk = !ow_aera || ow_aera->integer == 1;
		static const char* kk_keys[] = { "hutten", "pykes", "watch", "hondo", "gilde", "zyg" };
		for (const char* x : kk_keys)
		{
			if (!Q_stricmp(x, key))
			{
				return kk;
			}
		}
		return !kk;
	}

	int OWR_KartellGefallen(const char* key)
	{
		int n = 0;
		for (int r = 1; r <= 10; r++)
		{
			n += OWS_GetWert(va("%s_r%d", key, r)) > 0 ? 1 : 0;
		}
		return n;
	}

	const char* OWR_KartellName(const char* key)
	{
		static const char* p[][2] = { { "hutten", "Hutten-Kartell" }, { "pykes", "Pyke-Syndikat" }, { "watch", "Death Watch" },
			{ "hondo", "Ohnakas Piraten" }, { "gilde", "Kopfgeldjaeger-Gilde" }, { "zyg", "Zygerrianer" }, { "sonne", "Schwarze Sonne" },
			{ "dawn", "Crimson Dawn" }, { "zann", "Zann-Konsortium" }, { "karrde", "Karrdes Schmuggler" } };
		for (const auto& x : p)
		{
			if (!Q_stricmp(x[0], key))
			{
				return x[1];
			}
		}
		return key;
	}

	void OWR_HakenAdd(const char* text, const char* cmd)
	{
		if (owr_haken_n >= 3)
		{
			return;
		}
		Q_strncpyz(owr_haken_text[owr_haken_n], text, sizeof owr_haken_text[0]);
		Q_strncpyz(owr_haken_cmd[owr_haken_n], cmd, sizeof owr_haken_cmd[0]);
		owr_haken_n++;
	}

	void OWR_HakenBerechnen()
	{
		owr_haken_n = 0;
		// 1. story: the next mission of this hero's campaign, else the apprentice's next mission
		{
			const char* c = OWR_Kampagne();
			for (int n = 1; n <= 5; n++)
			{
				const char* q = va("rm_%s%d", c, n);
				const char* titel = OWQ_TitelVon(q);
				if (titel[0] && OWQ_WertVon(q) < 100)
				{
					OWR_HakenAdd(va("[Kampagne] %s (Mission %d von 5)", titel, n), va("ow_mission %s%d", c, n));
					break;
				}
			}
			if (!owr_haken_n && OWS_GetWert("schueler") >= 1)
			{
				static const char* kette[10] = { "schueler1", "schueler4", "schuelere1", "schueler2", "schueler5", "schuelere2",
					"schueler6", "schueler7", "schueler8", "schueler3" };
				const int m = OWS_GetWert("schueler_missionen");
				if (m >= 0 && m < 10)
				{
					const char* titel = OWQ_TitelVon(va("rm_%s", kette[m]));
					if (titel[0])
					{
						OWR_HakenAdd(va("[Schuelerin] Ila meldet eine Spur: %s", titel), va("ow_mission %s", kette[m]));
					}
				}
			}
		}
		// 2. underworld: a cartel already under attack, else the one that rules this map, else none
		{
			const char* best = nullptr;
			static const char* alle[] = { "hutten", "pykes", "watch", "hondo", "gilde", "zyg", "sonne", "dawn", "zann", "karrde" };
			for (const char* k : alle)
			{
				const int g = OWR_KartellGefallen(k);
				if (OWR_KartellAera(k) && g > 0 && OWS_GetWert(va("%s_boss", k)) <= 0)
				{
					best = k;
					break;
				}
			}
			if (!best)
			{
				const char* k = OWR_KartellVonSyn(ow_syn_herr);
				if (k && OWR_KartellAera(k) && OWS_GetWert(va("%s_boss", k)) <= 0)
				{
					best = k;
				}
			}
			if (best)
			{
				const int g = OWR_KartellGefallen(best);
				OWR_HakenAdd(g >= 10 ? va("[Unterwelt] %s: der Boss steht allein", OWR_KartellName(best))
					: va("[Unterwelt] %s: Rang %d von 10", OWR_KartellName(best), g + 1), va("ow_kartell %s", best));
			}
		}
		// 3. the world: a rumour on this map, else the force trials when they are ready
		if (const char* g = OWW_GeruechtOrt())
		{
			OWR_HakenAdd(va("[Hier] Geruecht: %s", g), "");
		}
	}

	// ---------------- mission end ----------------
	void OWR_MissionFrame()
	{
		const char* m = gi.cvar("ow_letzte_mission", "", 0)->string;
		if (!m[0])
		{
			return;
		}
		const char* q = va("rm_%s", m);
		const int v = OWQ_WertVon(q);
		if (Q_stricmp(m, owr_mission))
		{
			Q_strncpyz(owr_mission, m, sizeof owr_mission);
			owr_mission_offen = v > 0 && v < 100;
			owr_meldung_at = 0;
			return;
		}
		if (v > 0 && v < 100)
		{
			owr_mission_offen = true;
		}
		if (owr_mission_offen && v >= 100 && !owr_meldung_at)
		{
			owr_mission_offen = false;
			owr_meldung_at = level.time + 6000; // the epilogue first
		}
		if (owr_meldung_at && level.time >= owr_meldung_at && !OWR_StoryLaeuft())
		{
			owr_meldung_at = 0;
			OWR_HakenBerechnen();
			char t[600];
			Q_strncpyz(t, va("^3HOLONETZ:^7 Einsatz abgeschlossen: %s.", OWQ_TitelVon(q)), sizeof t);
			if (owr_haken_n)
			{
				Q_strcat(t, sizeof t, " Als Naechstes:");
				for (int i = 0; i < owr_haken_n; i++)
				{
					Q_strcat(t, sizeof t, va(" %d) %s", i + 1, owr_haken_text[i]));
				}
				Q_strcat(t, sizeof t, " - Holonetz (H) startet es mit einem Klick.");
			}
			else
			{
				Q_strcat(t, sizeof t, " Die Galaxis gehoert dir: Sternkarte (M) oder Holonetz (H).");
			}
			OW_Holonetz(t);
		}
	}
}

// ---------------- public ----------------

bool OWR_StoryLaeuft()
{
	return OWR_StoryArt() != 0;
}

// story running or the quiet window after it: conflict and world scenes wait
bool OWR_Ruhe()
{
	if (!OWR_An())
	{
		return false;
	}
	return OWR_StoryArt() != 0 || level.time < owr_ruhe_bis;
}

// "Heute hier": the rumour part for the arrival banner ("" = nothing to tell)
const char* OWR_HeuteHierZusatz()
{
	if (!OWR_An())
	{
		return "";
	}
	const char* g = OWW_GeruechtOrt();
	return g ? va(" Geruecht: %s.", g) : "";
}

// the hooks for the Holonetz ($haken1..3 in dialoge.txt, wert haken1..3 = 1 while there is one)
const char* OWR_HakenText(const int n)
{
	return n >= 1 && n <= owr_haken_n ? owr_haken_text[n - 1] : "";
}

void OWR_HakenStart(const int n)
{
	if (n < 1 || n > owr_haken_n)
	{
		return;
	}
	if (owr_haken_cmd[n - 1][0])
	{
		gi.SendConsoleCommand(va("%s\n", owr_haken_cmd[n - 1]));
	}
	else
	{
		OW_Holonetz(va("^3HOLONETZ:^7 %s. Geh hin: ein sanftes blaues Licht zeigt den Ort, sobald die Leute dort bereitstehen.",
			owr_haken_text[n - 1]));
	}
}

// every new dialogue screen (g_openworld_dialog.cpp): fresh hooks; the first screen of a dialogue takes the snapshot
void OWR_DialogKnoten()
{
	if (!owr_dlg_vorher)
	{
		OWR_Snapshot();
		owr_dlg_vorher = true;
	}
	OWR_HakenBerechnen();
	for (int i = 1; i <= 3; i++)
	{
		const int soll = OWR_An() && i <= owr_haken_n ? 1 : 0;
		if (OWS_GetWert(va("haken%d", i)) != soll)
		{
			OWS_PutWert(va("haken%d", i), soll); // only on change: every write saves the file
		}
	}
}

void OWR_Frame(gentity_t* player)
{
	if (level.time < owr_last_time)
	{
		// new map
		owr_ruhe_bis = 0;
		owr_story_art = 0;
		owr_dlg_vorher = false;
		owr_heute_at = level.time + 6000;
		owr_haken_next = 0;
	}
	owr_last_time = level.time;
	if (!player || !player->client || level.time < owr_next)
	{
		return;
	}
	owr_next = level.time + 250;
	if (!OWR_An())
	{
		return;
	}
	// 1 + 2: story edges and the quiet window
	const int art = OWR_StoryArt();
	if (art && !owr_story_art)
	{
		owr_story_seit = level.time;
	}
	if (!art && owr_story_art)
	{
		const int sek = gi.cvar("ow_regie_ruhe", "75", CVAR_ARCHIVE)->integer;
		const int lang = owr_story_art == 2 ? sek * 1000 : (level.time - owr_story_seit > 8000 ? 20000 : 8000);
		if (level.time + lang > owr_ruhe_bis)
		{
			owr_ruhe_bis = level.time + lang;
		}
	}
	if (art > owr_story_art || !art)
	{
		owr_story_art = art;
	}
	// 4: consequence line of a dialogue
	const bool dlg = OW_DialogOffen();
	if (dlg && !owr_dlg_vorher)
	{
		OWR_Snapshot(); // fallback (OWR_DialogKnoten normally took it already)
	}
	if (!dlg && owr_dlg_vorher)
	{
		OWR_Folge();
	}
	owr_dlg_vorher = dlg;
	// 3: after a mission
	OWR_MissionFrame();
	// 5: arrival line on maps whose list has no syndicates (there the REVIER banner says it)
	if (owr_heute_at && level.time >= owr_heute_at)
	{
		owr_heute_at = 0;
		bool syn = false;
		for (int s = 0; s < OW_SYN_N; s++)
		{
			syn = syn || OW_SynEinfluss(s) >= 0;
		}
		const char* g = OWW_GeruechtOrt();
		if (!syn && g && !OWL_AutorHier())
		{
			OW_Holonetz(va("^3HEUTE HIER:^7 Geruecht: %s.", g));
		}
	}
}
