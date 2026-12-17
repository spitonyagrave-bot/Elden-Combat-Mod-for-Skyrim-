// ======================================================================
// v2.54 Sternkarte v29 (Joel 17.12., Vorlage-Bild): the galaxy map (menu "sternkarte") reads these cvars.
// The menu can only test cvars, and the game pauses while it is open, so everything is ready before it opens:
//   ow_sk_h1..3 / ow_sk_hn   the next steps (the director's hooks) as text, "ow_haken N" starts one
//   ow_sk_m_<planet>  "1"    a hook leads to this planet (gold mark)
//   ow_sk_d_<planet>  "1"    you are here (green mark)
//   ow_sk_lv_/lw_<planet>    two live lines for the planet you are on (a rumour of this map), else ""
//   ow_sk_fahndung           your wanted level as text
//   ow_sk_wahl               the selected planet + era digit ("tatooine2"); set to your planet on each new map
// ======================================================================
// erzeugt von wip/sternkarte-v29/mach_v29.py (daten.py): Karte -> Planet der Sternkarte v29
static const char* const owsk_planeten[] = { "coruscant", "byss", "corellia", "garnison", "onderon", "jedha", "naboo", "taris", "malachor", "dantooine", "mygeeto", "yavin", "korriban", "mandalore", "narshaddaa", "geonosis", "tatooine", "mustafar", "utapau", "scarif", "kamino", "hoth", "bespin", "ilum", "rand", "flotte", "todesstern" };
static const char* const owsk_karten[][2] = {
	{ "corheights2", "coruscant" }, { "2010_16", "coruscant" }, { "2010_16a", "coruscant" }, { "CoruscantStreets", "coruscant" },
	{ "dex_club", "coruscant" }, { "EpIIIPalpatineRooftopFinalMap2", "coruscant" }, { "md_ch_palp", "coruscant" }, { "duel_jeditemple", "coruscant" },
	{ "duel_jt_garden", "coruscant" }, { "duel_jt_outside", "coruscant" }, { "duel_jt_training", "coruscant" }, { "duel_jt_tfu", "coruscant" },
	{ "duel_coruscantlp", "coruscant" }, { "duel_office", "coruscant" }, { "duel_senate", "coruscant" }, { "duel_coruscantcity", "coruscant" },
	{ "impfact", "coruscant" }, { "byss_outpost", "byss" }, { "bridgestreet_tcl", "corellia" }, { "cwtp", "corellia" },
	{ "alzoc3", "corellia" }, { "ISF", "garnison" }, { "JKG_ImperialBase", "garnison" }, { "mp/siege_imperial_b4", "garnison" },
	{ "mp/siege_imperial_facility", "garnison" }, { "duel_onderon_palace", "onderon" }, { "jedhacity", "jedha" }, { "duel_jedhacity", "jedha" },
	{ "duel_theed", "naboo" }, { "duel_taris_horizons", "taris" }, { "Taris_RP", "taris" }, { "duel_malachor_trayus_academy", "malachor" },
	{ "duel_dantooine_enclave", "dantooine" }, { "duel_mygeeto", "mygeeto" }, { "the_academy_v3", "yavin" }, { "duel_yavin", "yavin" },
	{ "mp/ffa_korac", "korriban" }, { "(x-sith)TEMPLE_v4", "korriban" }, { "korriban_holdout", "korriban" }, { "duel_korriban_sith_academy", "korriban" },
	{ "duel_mandalore", "mandalore" }, { "duel_mandalore_night", "mandalore" }, { "ffa_ns_streets", "narshaddaa" }, { "ffa_ns_hideout", "narshaddaa" },
	{ "duel_geonosis_battle", "geonosis" }, { "duel_geonosis_arena", "geonosis" }, { "duel_geonosis_hangar", "geonosis" }, { "tatooine_rpg", "tatooine" },
	{ "duel_mos_espa", "tatooine" }, { "mos_eisley_trap_v1", "tatooine" }, { "SJC_JKG_PREVIEW", "tatooine" }, { "tatooine_nights_v2", "tatooine" },
	{ "ff_tatooine_v1", "tatooine" }, { "duel_jabba", "tatooine" }, { "JKG_Jawa_Fortress", "tatooine" }, { "JKG_Mos_Eisley_Arena", "tatooine" },
	{ "duel_tusken", "tatooine" }, { "duel_lars_homestead_day", "tatooine" }, { "duel_tatooine_outpost", "tatooine" }, { "duel_mustafar", "mustafar" },
	{ "duel_mus_both", "mustafar" }, { "duel_vad_castle", "mustafar" }, { "duel_utapau", "utapau" }, { "duel_utapau_lp", "utapau" },
	{ "duel_scarif", "scarif" }, { "duel_kamino", "kamino" }, { "the_citadel", "kamino" }, { "hoth_assault", "hoth" },
	{ "duel_hoth", "hoth" }, { "duel_cloudcity", "bespin" }, { "ffa_bespin_city", "bespin" }, { "FFA_New_bespin", "bespin" },
	{ "mp/ffa_ilum", "ilum" }, { "rpg_yalara_2_5", "rand" }, { "cavrilhu", "rand" }, { "rpg_rift", "rand" },
	{ "bacrana", "rand" }, { "duel_telos_citadel_station", "rand" }, { "duel_tradefed", "flotte" }, { "mp/sith_vessel_mp", "flotte" },
	{ "ROisd1sp", "flotte" }, { "mp_ImpClass1_SD", "flotte" }, { "carrack", "flotte" }, { "mp_Imp_Exec", "flotte" },
	{ "duel_executor", "flotte" }, { "duel_profundity", "flotte" }, { "duel_tantiveiv", "flotte" }, { "ffa_44", "flotte" },
	{ "yt2000e", "flotte" }, { "ffa_sdstar", "todesstern" }, { "duel_deathstar", "todesstern" }, { "duel_emperor", "todesstern" },
	{ "ffa_deathstar", "todesstern" }, { "duel_deathstar_tfu", "todesstern" },
};

const char* OWM_KarteVon(const char* wort); // g_openworld_quest.cpp (v2.54)
const char* OWK_KarteVon(const char* key);

namespace
{
	int owsk_next = 0;
	int owsk_last_time = 0;
	bool owsk_wahl_gesetzt = false;
	constexpr int OWSK_N = sizeof owsk_planeten / sizeof owsk_planeten[0];

	const char* OWSK_PlanetVon(const char* karte)
	{
		if (!karte || !karte[0])
		{
			return "";
		}
		for (const auto& k : owsk_karten)
		{
			if (!Q_stricmp(k[0], karte))
			{
				return k[1];
			}
		}
		return "";
	}

	// only write on change: cvar writes are cheap, but this keeps the console quiet and the values stable
	void OWSK_Set(const char* name, const char* wert)
	{
		if (Q_stricmp(gi.cvar(name, "", 0)->string, wert))
		{
			gi.cvar_set(name, wert);
		}
	}

	const char* OWSK_HakenPlanet(const int i)
	{
		const char* cmd = owr_haken_cmd[i];
		if (!cmd[0])
		{
			return OWSK_PlanetVon(level.mapname); // a rumour here
		}
		char w1[32] = { 0 }, w2[48] = { 0 };
		sscanf(cmd, "%31s %47s", w1, w2);
		if (!Q_stricmp(w1, "ow_mission"))
		{
			return OWSK_PlanetVon(OWM_KarteVon(w2));
		}
		if (!Q_stricmp(w1, "ow_kartell"))
		{
			return OWSK_PlanetVon(OWK_KarteVon(w2));
		}
		return "";
	}
}

void OWSK_Frame()
{
	if (level.time < owsk_last_time)
	{
		owsk_next = 0; // new map
		owsk_wahl_gesetzt = false;
	}
	owsk_last_time = level.time;
	if (level.time < owsk_next)
	{
		return;
	}
	owsk_next = level.time + 1500;
	const char* hier = OWSK_PlanetVon(level.mapname);
	const int aera = gi.cvar("ow_aera", "1", CVAR_ARCHIVE)->integer;
	if (!owsk_wahl_gesetzt)
	{
		owsk_wahl_gesetzt = true;
		gi.cvar_set("ow_sk_wahl", va("%s%d", hier[0] ? hier : "coruscant", aera >= 1 && aera <= 3 ? aera : 1));
	}
	// the hooks of the director (point 4)
	OWR_HakenBerechnen();
	const int n = OWR_An() ? owr_haken_n : 0;
	OWSK_Set("ow_sk_hn", va("%d", n));
	bool mark[OWSK_N] = {};
	for (int i = 0; i < 3; i++)
	{
		OWSK_Set(va("ow_sk_h%d", i + 1), i < n ? va("%d) %s", i + 1, owr_haken_text[i]) : "");
		if (i < n)
		{
			const char* p = OWSK_HakenPlanet(i);
			for (int k = 0; k < OWSK_N; k++)
			{
				mark[k] = mark[k] || (p[0] && !Q_stricmp(p, owsk_planeten[k]));
			}
		}
	}
	char live[192];
	Q_strncpyz(live, OWR_HeuteHierZusatz(), sizeof live); // " Geruecht: ..." or "" (va buffer: copy it)
	// "DU BIST HIER. Geruecht: ..." in two lines of at most 31 letters (menu text does not wrap)
	char ganz[256], zeile1[40] = "", zeile2[40] = "";
	Com_sprintf(ganz, sizeof ganz, "DU BIST HIER.%s", live);
	{
		const char* p = ganz;
		int z = 0;
		while (*p && z < 2)
		{
			char* ziel = z ? zeile2 : zeile1;
			int len = static_cast<int>(strlen(p));
			if (len > 31)
			{
				len = 31;
				while (len > 10 && p[len] != ' ')
				{
					len--; // break at a space
				}
			}
			Q_strncpyz(ziel, p, len + 1);
			p += len;
			while (*p == ' ')
			{
				p++;
			}
			z++;
		}
	}
	for (int k = 0; k < OWSK_N; k++)
	{
		const bool da = hier[0] && !Q_stricmp(hier, owsk_planeten[k]);
		OWSK_Set(va("ow_sk_m_%s", owsk_planeten[k]), mark[k] ? "1" : "0");
		OWSK_Set(va("ow_sk_d_%s", owsk_planeten[k]), da ? "1" : "0");
		OWSK_Set(va("ow_sk_lv_%s", owsk_planeten[k]), da ? zeile1 : "");
		OWSK_Set(va("ow_sk_lw_%s", owsk_planeten[k]), da ? zeile2 : "");
	}
	const int st = OW_FahndungSterne();
	OWSK_Set("ow_sk_fahndung", st > 0 ? va("FAHNDUNG: %d von 5 Sternen", st) : "FAHNDUNG: keine");
}

// console "ow_haken N" (star map): start hook N like the Holonetz does
void OWSK_Haken(const int n)
{
	OWR_HakenBerechnen();
	OWR_HakenStart(n);
}
