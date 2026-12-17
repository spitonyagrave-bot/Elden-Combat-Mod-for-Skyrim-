// ======================================================================
// v2.49 (Joel 17.12.2026, Expertenrunde 14/15, P1): FILM-GEFUEHL + STABILITAET
// Included at the end of g_openworld_dialog.cpp (game + cgame are one module in single player).
//  - Wischblende: every "blende schwarz / auf" of a scene is a Star Wars wipe (cvar ow_wischblende 1, 0 = old fade)
//  - Lauftext: yellow text rolling up into the stars (openworld/lauftexte.txt, scene line "lauftext NAME")
//  - Hyperraum: travel = 2.6 s of star streaks, then the map change; on arrival the planet's name (ow_reise KARTE)
//  - Einstieg: a new hero gets the crawl and the three keys explained
//  - Mission neu starten (ow_neustart) and the Bericht (ow_bericht): all records in ONE file to send
// Only screen drawing. No figures, no effects in the world.
// ======================================================================

int OWF_Wisch(bool zu, float sek);
int OWF_Lauftext(const char* name);
void OWF_Reise(const char* karte);
void OWF_Frame();
void OWF_MapInit();
bool OWF_Konsole(const char* cmd);
void OWF_Befehl(const char* w2, const char* w3);
void OWF_Draw();

namespace
{
	// ---- wipe ----
	int owf_wisch = 0;          // 0 off, 1 covering, 2 covered, 3 uncovering
	int owf_wisch_ms = 0;
	int owf_wisch_start = -1;   // cg.time, set at the first drawn frame (-1 = new)
	// ---- crawl ----
	constexpr int OWF_ZEILEN = 28;
	char owf_lauf[OWF_ZEILEN][100];
	int owf_lauf_n = 0;
	int owf_lauf_ms = 0;
	int owf_lauf_start = -1;
	bool owf_lauf_an = false;
	int owf_lauf_ende_game = 0;  // level.time when it ends (for the scene)
	// ---- hyperspace ----
	bool owf_hyper = false;
	int owf_hyper_start = -1;
	char owf_hyper_ziel[64] = "";
	int owf_hyper_sprung = 0;    // level.time of the map change
	// ---- arrival ----
	bool owf_ankunft = false;
	int owf_ankunft_start = -1;
	char owf_ankunft_titel[80] = "";
	// ---- new hero ----
	int owf_einstieg_um = 0;
	int owf_einstieg_hilfe_um = 0;

	cvar_t* OWF_Cvar(const char* n, const char* def)
	{
		return gi.cvar(n, def, CVAR_ARCHIVE);
	}

	// a section of openworld/lauftexte.txt: "[NAME]", then the lines until the next "["
	bool OWF_LauftextLesen(const char* name)
	{
		char* buf = nullptr;
		const int len = gi.FS_ReadFile("openworld/lauftexte.txt", reinterpret_cast<void**>(&buf));
		owf_lauf_n = 0;
		if (len <= 0 || !buf)
		{
			return false;
		}
		std::string s(buf, len);
		gi.FS_FreeFile(buf);
		const std::string kopf = std::string("[") + name + "]";
		size_t p = 0;
		bool drin = false;
		while (p < s.size() && owf_lauf_n < OWF_ZEILEN)
		{
			size_t e = s.find('\n', p);
			if (e == std::string::npos)
			{
				e = s.size();
			}
			std::string z = s.substr(p, e - p);
			p = e + 1;
			while (!z.empty() && (z.back() == '\r' || z.back() == ' '))
			{
				z.pop_back();
			}
			if (!z.empty() && z[0] == '#')
			{
				continue;
			}
			if (!z.empty() && z[0] == '[')
			{
				if (drin)
				{
					break;
				}
				drin = !Q_stricmp(z.c_str(), kopf.c_str());
				continue;
			}
			if (drin)
			{
				Q_strncpyz(owf_lauf[owf_lauf_n++], z.c_str(), sizeof owf_lauf[0]);
			}
		}
		while (owf_lauf_n > 0 && !owf_lauf[owf_lauf_n - 1][0])
		{
			owf_lauf_n--;
		}
		return owf_lauf_n > 0;
	}

	constexpr float OWF_LAUF_TEMPO = 26.0f; // pixels per second (of 480)
	constexpr float OWF_LAUF_ZEILE = 22.0f;
}

// ---------------------------------------------------------------- game side
int OWF_Wisch(const bool zu, const float sek)
{
	const int ms = static_cast<int>((sek > 0.05f ? sek : 0.05f) * 1000.0f);
	if (zu)
	{
		if (owf_wisch == 1 || owf_wisch == 2)
		{
			return 0;
		}
		owf_wisch = 1;
	}
	else
	{
		owf_wisch = 3;
	}
	owf_wisch_ms = ms;
	owf_wisch_start = -1;
	return ms;
}

int OWF_Lauftext(const char* name)
{
	if (!Q_stricmp(name, "aus"))
	{
		owf_lauf_an = false;
		return 0;
	}
	if (!OWF_LauftextLesen(name))
	{
		gi.Printf(S_COLOR_YELLOW "[OpenWorld] Lauftext '%s' fehlt in openworld/lauftexte.txt\n", name);
		return 0;
	}
	owf_lauf_ms = static_cast<int>((480.0f + OWF_LAUF_ZEILE * static_cast<float>(owf_lauf_n) + 80.0f) / OWF_LAUF_TEMPO * 1000.0f);
	owf_lauf_start = -1;
	owf_lauf_an = true;
	owf_lauf_ende_game = level.time + owf_lauf_ms;
	return owf_lauf_ms;
}

void OWF_Reise(const char* karte)
{
	if (!karte || !karte[0])
	{
		return;
	}
	if (!OWF_Cvar("ow_hyperraum", "1")->integer || owf_hyper)
	{
		gi.SendConsoleCommand(va("maptransition %s\n", karte));
		return;
	}
	Q_strncpyz(owf_hyper_ziel, karte, sizeof owf_hyper_ziel);
	owf_hyper = true;
	owf_hyper_start = -1;
	owf_hyper_sprung = level.time + 2600;
	gi.cvar_set("ow_reise_ankunft", "1");
}

void OWF_MapInit()
{
	owf_hyper = false;
	owf_hyper_ziel[0] = 0;
	owf_lauf_an = false;
	owf_wisch = 0;
	owf_ankunft = false;
	if (gi.cvar("ow_reise_ankunft", "0", 0)->integer)
	{
		gi.cvar_set("ow_reise_ankunft", "0");
		const char* t = OW_KartenTitel();
		Q_strncpyz(owf_ankunft_titel, t && t[0] ? t : level.mapname, sizeof owf_ankunft_titel);
		owf_ankunft = true;
		owf_ankunft_start = -1;
	}
	owf_einstieg_um = gi.cvar("ow_einstieg", "0", 0)->integer ? level.time + 1500 : 0;
	owf_einstieg_hilfe_um = 0;
}

void OWF_Frame()
{
	if (owf_hyper && owf_hyper_ziel[0] && level.time >= owf_hyper_sprung)
	{
		const std::string k = owf_hyper_ziel;
		owf_hyper_ziel[0] = 0;
		gi.SendConsoleCommand(va("maptransition %s\n", k.c_str()));
	}
	if (owf_einstieg_um && level.time >= owf_einstieg_um)
	{
		owf_einstieg_um = 0;
		gi.cvar_set("ow_einstieg", "0");
		const int ms = OWF_Lauftext("neuer_held");
		owf_einstieg_hilfe_um = level.time + ms + 500;
	}
	if (owf_einstieg_hilfe_um && level.time >= owf_einstieg_hilfe_um)
	{
		owf_einstieg_hilfe_um = 0;
		OW_Holonetz("^3ERSTE SCHRITTE:^7 H = Holonetz (Nachrichten, Missionsbrett, Reisen). M = Sternkarte (Planeten, Kampagnen auf Seite 12). "
			"N = Haende hoch und ergeben. Dein erstes Ziel: Sternkarte, Seite 12, die erste Mission deiner Kampagne.");
	}
}

// the open-world record in one file (Joel: no guessing at bugs; send this file)
static void OWF_Bericht()
{
	std::string b;
	b += "OPEN WORLD BERICHT\r\n==================\r\n";
	b += va("Karte: %s   Spielzeit: %d s\r\n", level.mapname, level.time / 1000);
	const char* cv[] = { "ow_aera", "ow_moral", "ow_credits", "ow_verfolgt", "ow_spieler", "ow_begleiter", "ow_schueler_dabei",
		"ow_letzte_mission", "ow_wischblende", "ow_hyperraum", "ow_musik", "g_MB2ParryFlow" };
	for (const char* c : cv)
	{
		b += va("%s = %s\r\n", c, gi.cvar(c, "", 0)->string);
	}
	const gentity_t* p = &g_entities[0];
	if (p->client)
	{
		b += va("Spieler: Leben %d, Ort %.0f %.0f %.0f\r\n", p->health, p->currentOrigin[0], p->currentOrigin[1], p->currentOrigin[2]);
	}
	auto datei = [&b](const char* name, const int maxlen)
	{
		char* buf = nullptr;
		const int len = gi.FS_ReadFile(name, reinterpret_cast<void**>(&buf));
		b += va("\r\n----- %s -----\r\n", name);
		if (len <= 0 || !buf)
		{
			b += "(fehlt)\r\n";
			return;
		}
		const int von = len > maxlen ? len - maxlen : 0;
		b.append(buf + von, len - von);
		gi.FS_FreeFile(buf);
		b += "\r\n";
	};
	datei("openworld/spielstand.txt", 20000);
	datei("openworld/szenen_protokoll.txt", 12000);
	datei("openworld/npc_liste.txt", 60000);
	fileHandle_t f = 0;
	gi.FS_FOpenFile("openworld/bericht.txt", &f, FS_WRITE);
	if (!f)
	{
		OW_Holonetz("BERICHT: Konnte openworld/bericht.txt nicht schreiben.");
		return;
	}
	gi.FS_Write(b.c_str(), static_cast<int>(b.size()), f);
	gi.FS_FCloseFile(f);
	OW_Holonetz("^3BERICHT GESCHRIEBEN:^7 Dokumente\\My Games\\MovieDuels\\MD\\openworld\\bericht.txt - schick mir diese eine Datei.");
}

static void OWF_Neustart()
{
	const char* m = gi.cvar("ow_letzte_mission", "", 0)->string;
	if (!m[0])
	{
		OW_Holonetz("NEUSTART: Es laeuft keine Mission.");
		return;
	}
	const std::string w = m;
	extern void OWM_Start(const char* wort);
	const std::string vorher = level.mapname;
	OWM_Start(w.c_str());
	if (!Q_stricmp(vorher.c_str(), level.mapname))
	{
		gi.SendConsoleCommand(va("maptransition %s\n", level.mapname)); // same map: load it fresh, the level begins again
	}
	OW_Holonetz(va("^3MISSION NEU:^7 %s beginnt von vorn.", w.c_str()));
}

void OWF_Befehl(const char* w2, const char* w3)
{
	if (!Q_stricmp(w2, "bericht"))
	{
		OWF_Bericht();
	}
	else if (!Q_stricmp(w2, "neustart"))
	{
		OWF_Neustart();
	}
	else if (!Q_stricmp(w2, "lauftext"))
	{
		OWF_Lauftext(w3);
	}
	else if (!Q_stricmp(w2, "reise"))
	{
		OWF_Reise(w3);
	}
}

bool OWF_Konsole(const char* cmd)
{
	if (!Q_stricmp(cmd, "ow_reise"))
	{
		OWF_Reise(gi.argc() > 1 ? gi.argv(1) : "");
		return true;
	}
	if (!Q_stricmp(cmd, "ow_lauftext"))
	{
		OWF_Lauftext(gi.argc() > 1 ? gi.argv(1) : "aus");
		return true;
	}
	if (!Q_stricmp(cmd, "ow_bericht"))
	{
		OWF_Bericht();
		return true;
	}
	if (!Q_stricmp(cmd, "ow_neustart"))
	{
		OWF_Neustart();
		return true;
	}
	if (!Q_stricmp(cmd, "ow_wisch"))
	{
		OWF_Wisch(true, 0.6f);
		return true;
	}
	return false;
}

// ---------------------------------------------------------------- drawing (cgame)
namespace
{
	float OWF_Zufall(const int i, const int k)
	{
		unsigned h = static_cast<unsigned>(i) * 2654435761u + static_cast<unsigned>(k) * 40503u;
		h ^= h >> 13;
		h *= 0x5bd1e995u;
		h ^= h >> 15;
		return static_cast<float>(h & 0xffff) / 65535.0f;
	}

	void OWF_Sterne(const float alpha)
	{
		for (int i = 0; i < 90; i++)
		{
			const float g = 0.4f + 0.6f * OWF_Zufall(i, 3);
			const vec4_t c = { g, g, g, alpha };
			CG_FillRect(OWF_Zufall(i, 1) * 640.0f, OWF_Zufall(i, 2) * 480.0f, 1.0f + OWF_Zufall(i, 4), 1.0f + OWF_Zufall(i, 4), c);
		}
	}

	void OWF_DrawWisch()
	{
		if (!owf_wisch)
		{
			return;
		}
		if (owf_wisch_start < 0)
		{
			owf_wisch_start = cg.time;
		}
		const vec4_t schwarz = { 0.0f, 0.0f, 0.0f, 1.0f };
		float f = static_cast<float>(cg.time - owf_wisch_start) / static_cast<float>(owf_wisch_ms > 0 ? owf_wisch_ms : 1);
		if (owf_wisch == 2)
		{
			CG_FillRect(0, 0, 640, 480, schwarz);
			if (cg.time - owf_wisch_start > 10000)
			{
				owf_wisch = 3; // a scene that never opened again: open it (never stuck in black)
				owf_wisch_ms = 800;
				owf_wisch_start = cg.time;
			}
			return;
		}
		if (f >= 1.0f)
		{
			if (owf_wisch == 1)
			{
				owf_wisch = 2;
				owf_wisch_start = cg.time;
				CG_FillRect(0, 0, 640, 480, schwarz);
			}
			else
			{
				owf_wisch = 0;
			}
			return;
		}
		// a soft vertical edge moving left to right, like the films
		const float rand = 24.0f;
		const float kante = -rand + f * (640.0f + 2.0f * rand);
		if (owf_wisch == 1)
		{
			if (kante > 0)
			{
				CG_FillRect(0, 0, kante, 480, schwarz);
			}
			for (int s = 0; s < 6; s++)
			{
				const vec4_t c = { 0, 0, 0, 1.0f - (s + 1) / 7.0f };
				CG_FillRect(kante + s * rand / 6.0f, 0, rand / 6.0f, 480, c);
			}
		}
		else
		{
			if (kante + rand < 640.0f)
			{
				CG_FillRect(kante + rand, 0, 640.0f - kante - rand, 480, schwarz);
			}
			for (int s = 0; s < 6; s++)
			{
				const vec4_t c = { 0, 0, 0, (s + 1) / 7.0f };
				CG_FillRect(kante + s * rand / 6.0f, 0, rand / 6.0f, 480, c);
			}
		}
	}

	void OWF_DrawLauftext()
	{
		if (!owf_lauf_an)
		{
			return;
		}
		if (owf_lauf_start < 0)
		{
			owf_lauf_start = cg.time;
		}
		const float t = static_cast<float>(cg.time - owf_lauf_start) / 1000.0f;
		if (t * 1000.0f > owf_lauf_ms)
		{
			owf_lauf_an = false;
			return;
		}
		const float rein = t < 1.0f ? t : 1.0f;
		const float raus = (owf_lauf_ms / 1000.0f - t) < 1.0f ? (owf_lauf_ms / 1000.0f - t) : 1.0f;
		const float a = rein < raus ? rein : raus;
		const vec4_t schwarz = { 0, 0, 0, a };
		CG_FillRect(0, 0, 640, 480, schwarz);
		OWF_Sterne(a);
		const int fnt = cgs.media.qhFontMedium;
		const float y0 = 480.0f - t * OWF_LAUF_TEMPO;
		for (int i = 0; i < owf_lauf_n; i++)
		{
			const float y = y0 + i * OWF_LAUF_ZEILE;
			if (y < 40.0f || y > 480.0f)
			{
				continue;
			}
			// the higher, the smaller and dimmer: text rolls away into the stars
			const float tief = (y - 40.0f) / 440.0f;
			const float sc = (i == 0 ? 0.75f : 0.38f) * (0.45f + 0.55f * tief);
			const float al = a * (y < 140.0f ? (y - 40.0f) / 100.0f : 1.0f);
			const vec4_t gelb = { 1.0f, 0.86f, 0.2f, al };
			const int w = cgi_R_Font_StrLenPixels(owf_lauf[i], fnt, sc);
			cgi_R_Font_DrawString(320 - w / 2, static_cast<int>(y), owf_lauf[i], gelb, fnt, -1, sc);
		}
	}

	void OWF_DrawHyper()
	{
		if (!owf_hyper)
		{
			return;
		}
		if (owf_hyper_start < 0)
		{
			owf_hyper_start = cg.time;
		}
		const float t = static_cast<float>(cg.time - owf_hyper_start) / 2600.0f;
		const float ein = t < 0.15f ? t / 0.15f : 1.0f;
		const vec4_t schwarz = { 0, 0, 0.02f, ein };
		CG_FillRect(0, 0, 640, 480, schwarz);
		// star streaks from the middle, longer and faster every moment
		const float tt = t > 1.0f ? 1.0f : t;
		for (int i = 0; i < 110; i++)
		{
			const float ang = OWF_Zufall(i, 7) * 6.2831853f;
			const float r0 = 8.0f + OWF_Zufall(i, 8) * 120.0f;
			const float laenge = 4.0f + tt * tt * (60.0f + 380.0f * OWF_Zufall(i, 9));
			const float start = r0 * (1.0f + tt * 3.0f);
			const float b = 0.6f + 0.4f * OWF_Zufall(i, 10);
			const vec4_t c = { 0.75f * b, 0.85f * b, 1.0f * b, ein };
			const int stuecke = 8;
			for (int s = 0; s < stuecke; s++)
			{
				const float r = start + laenge * s / stuecke;
				const float x = 320.0f + cos(ang) * r * 1.33f;
				const float y = 240.0f + sin(ang) * r;
				if (x < 0 || x > 640 || y < 0 || y > 480)
				{
					break;
				}
				CG_FillRect(x, y, 1.6f, 1.6f, c);
			}
		}
		if (t > 0.85f)
		{
			const float w = (t - 0.85f) / 0.15f;
			const vec4_t weiss = { 1, 1, 1, w > 1.0f ? 1.0f : w };
			CG_FillRect(0, 0, 640, 480, weiss);
		}
	}

	void OWF_DrawAnkunft()
	{
		if (!owf_ankunft)
		{
			return;
		}
		if (owf_ankunft_start < 0)
		{
			owf_ankunft_start = cg.time;
		}
		const float t = static_cast<float>(cg.time - owf_ankunft_start) / 1000.0f;
		if (t > 4.0f)
		{
			owf_ankunft = false;
			return;
		}
		// out of the white flash of the jump, then the name of the place
		if (t < 1.0f)
		{
			const vec4_t weiss = { 1, 1, 1, 1.0f - t };
			CG_FillRect(0, 0, 640, 480, weiss);
		}
		const float a = t < 1.0f ? t : t > 3.0f ? 4.0f - t : 1.0f;
		const int fnt = cgs.media.qhFontMedium;
		const vec4_t gelb = { 1.0f, 0.86f, 0.2f, a };
		const int w = cgi_R_Font_StrLenPixels(owf_ankunft_titel, fnt, 0.7f);
		cgi_R_Font_DrawString(320 - w / 2, 330, owf_ankunft_titel, gelb, fnt, -1, 0.7f);
	}
}

void OWF_Draw()
{
	static int letzt = -1;
	if (letzt == cg.time)
	{
		return; // once per frame
	}
	letzt = cg.time;
	OWF_DrawAnkunft();
	OWF_DrawLauftext();
	OWF_DrawWisch();
	OWF_DrawHyper();
}
