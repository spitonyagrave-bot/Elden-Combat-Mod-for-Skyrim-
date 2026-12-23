// ======================================================================
// v2.63 (Joel 22.12.2026: "Alle muessen ihr eigenes leben fuehren"): LEBEN JE ROLLE. Included at the end of g_openworld.cpp.
//
// Jedi, Jedi im Exil, Klon, Kopfgeldjaeger, Sith: a day of four things to do, five ranks, two missions, people to care about.
// The Inquisitor (g_openworld_laufbahn.inc) gets the day as well, his ranks stay where they are.
//
// - TAG: runs from 6 to 6. One entry per time of day, chosen from openworld/leben.txt. It opens with its time of day and stays
//   open until the next morning. It happens where the player stands: a duel, a round, a rest, a watch, a talk, a shadowing.
// - PUNKTE: entry 1, full day 2, order or mission 2, own mission 4. Ranks 2 and 4 also need the first / second own mission.
// - TRUPP: brothers of the clone, escort of the others. Nobody dies, he is wounded and back the next day.
// - EXIL: Verdacht 0..100 (people see the lightsaber), then the hunter comes. Zuflucht = people he has saved.
// - JAEGER: debts with interest, a file with three clues, then the arrest: alive, dead or let go.
// - SITH: three threads (fear, greed, power), favour of the master against the secret.
// Saved numbers: lb_*. Dialogue: "leben WORT [N]", "braucht leben WORT", $ltitel $lstand $ltag $ltat1-4 $lakte $ltext. Console: ow_leben
// ======================================================================

extern bool OWQ_Check(const char* name, const char* what); // g_openworld_quest.cpp
extern void OWLB_DuellArt(int art);
extern void OW_RunCommandString(const char* cmds, int npc);

namespace
{
	enum { OWLE_NIX, OWLE_JEDI, OWLE_EXIL, OWLE_KLON, OWLE_JAEGER, OWLE_SITH, OWLE_INQ, OWLE_ROLLEN };
	enum { OWLE_DUELL, OWLE_GANG, OWLE_RUHE, OWLE_WACHE, OWLE_REDE, OWLE_SCHATTEN };
	enum { OWLE_OFFEN, OWLE_LAEUFT, OWLE_GUT, OWLE_SCHLECHT };
	constexpr int OWLE_DUELL_TAG = 13;    // owe_duell_art
	constexpr int OWLE_DUELL_SUCHER = 14;
	constexpr int OWLE_DUELL_FANG = 15;
	constexpr int OWLE_MAX_TAT = 128;
	constexpr int OWLE_MAX_SATZ = 160;
	constexpr int OWLE_MAX_AKTE = 12;
	constexpr int OWLE_TRUPP_MAX = 4;

	const char* owle_wort[OWLE_ROLLEN] = { "", "jedi", "exil", "klon", "jaeger", "sith", "inq" };
	const char* owle_leben[OWLE_ROLLEN] = { "", "Leben als Jedi", "Leben im Exil", "Leben als Klon", "Leben als Kopfgeldjaeger",
		"Leben als Sith", "Leben als Inquisitor" };
	const char* owle_titel[OWLE_ROLLEN][5] = {
		{ "", "", "", "", "" },
		{ "Jedi-Ritter", "Ritter mit Padawan", "General der Republik", "Lehrer des Tempels", "Meister" },
		{ "Niemand", "Gast der Zuflucht", "Helfer des Pfads", "Waechter der Zuflucht", "Licht im Fenster" },
		{ "Klon-Soldat", "Corporal", "Sergeant", "Captain", "Commander" },
		{ "Unbekannter", "Laeufer", "Jaeger", "Meisterjaeger", "Name, bei dem man aufsteht" },
		{ "Adept", "Akolyth", "Vollstrecker", "Hand des Meisters", "Schatten hinter dem Thron" },
		{ "", "", "", "", "" }
	};
	const char* owle_vorteil[OWLE_ROLLEN][5] = {
		{ "", "", "", "", "" },
		{ "", "Der Rat hat eine Aufgabe fuer dich: Holonetz, [Mein Leben], [Mission].", "Zwei Klone begleiten dich, wenn du sie rufst.",
			"Nima ist bereit fuer mehr: Holonetz, [Mein Leben], [Mission].", "Jeder volle Tag bringt dir jetzt Bacta aus dem Tempel." },
		{ "", "Der Pfad vertraut dir etwas an: Holonetz, [Mein Leben], [Mission].", "Du kennst die Gassen. Dein Verdacht steigt langsamer.",
			"In der Zuflucht stimmt etwas nicht: Holonetz, [Mein Leben], [Mission].", "Jeder volle Tag bringt dir jetzt Bacta aus der Zuflucht." },
		{ "", "Eine neue Einheit wartet: Holonetz, [Mein Leben], [Mission].", "Zwei Brueder kommen mit, wenn du sie rufst.",
			"Drei Brueder kommen mit. Und Zahl will dich sprechen: [Mission].", "Jeder volle Tag bringt dir jetzt Bacta von der Flotte." },
		{ "", "Ein seltsamer Auftrag liegt bereit: Holonetz, [Mein Leben], [Mission].", "Der Zins ist halbiert. Man will dich behalten.",
			"Jemand hat einen Zettel auf DICH geschrieben: [Mission].", "Jeder volle Tag bringt dir jetzt 300 Credits. Man zahlt, damit du nicht kommst." },
		{ "", "Dein Meister hat einen Auftrag: Holonetz, [Mein Leben], [Mission].", "Zwei Leibwachen folgen dir, wenn du sie rufst.",
			"Etwas ruft dich, von dem dein Meister nichts weiss: [Mission].", "Deine Faeden reissen nicht mehr." },
		{ "", "", "", "", "" }
	};
	const int owle_schwelle[5] = { 0, 4, 10, 18, 28 };
	const char* owle_tageszeit[4] = { "Morgen", "Mittag", "Abend", "Nacht" };

	struct owle_tat_t
	{
		int rolle, phase, art, zahl, menge;
		char typ[120];
		char dialog[32];
		char wer[48];
		char titel[72];
		char start[240], gut[240], schlecht[240];
		char punkt[5][200];
		int punkte;
		char danach[160];
		char bed[3][48];
		int bedn[3];      // needs at least N, negative = must stay below -N
		int beds;
		int rang;
		int aera;         // 0 any, 1 Clone Wars, 2 later
	};
	owle_tat_t owle_tat[OWLE_MAX_TAT];
	int owle_tats = 0;
	struct owle_satz_t
	{
		char wort[24];
		char text[260];
	};
	owle_satz_t owle_satz[OWLE_MAX_SATZ];
	int owle_saetze = 0;
	struct owle_akte_t
	{
		char name[48], typ[96];
		int hp, lohn;
		char spur[3][240];
		char ende[240];
	};
	owle_akte_t owle_akte[OWLE_MAX_AKTE];
	int owle_akten = 0;

	int owle_lauf = -1;       // entry that runs now (0..3)
	int owle_schritt = 0;     // stop, wave or part of it
	int owle_t0 = 0;          // since
	int owle_next = 0;
	int owle_seit = 0;
	int owle_ent = -1;        // partner, person to talk to, person to follow
	int owle_feind[6];
	int owle_feinde = 0;
	vec3_t owle_ort;
	bool owle_ort_da = false;
	int owle_ms = 0;          // time collected (rest, shadowing)
	int owle_nah_ms = 0;
	int owle_phase_alt = -1;
	int owle_erinnern = 0;    // a line about the new entry at this time
	int owle_rolle_alt = 0;
	char owle_text[420] = { 0 };
	int owle_fang_ent = -1;   // the beaten one: 14 hunter, 15 the wanted person
	int owle_fang_art = 0;
	int owle_sucher_um = 0;
	int owle_seh_um = 0;
	int owle_eintreiber_um = 0;
	int owle_trupp[OWLE_TRUPP_MAX];
	bool owle_trupp_da = false;
	int owle_trupp_um = 0;

	int OWLE_Rolle()
	{
		if (OW_Klasse())
		{
			return OWLE_KLON;
		}
		const bool kk = !ow_aera || ow_aera->integer == 1;
		switch (OW_Fraktion())
		{
		case 0: return OWLE_JAEGER;
		case 3:
		case 4: return kk ? OWLE_JEDI : OWLE_EXIL;
		case 5: return OWLE_SITH;
		case 6: return kk ? OWLE_NIX : OWLE_INQ;
		default: return OWLE_NIX;
		}
	}

	int OWLE_Wert(const char* was)
	{
		return OWS_GetWert(va("lb_%s_%s", owle_wort[OWLE_Rolle()], was));
	}

	void OWLE_Setz(const char* was, const int v)
	{
		OWS_PutWert(va("lb_%s_%s", owle_wort[OWLE_Rolle()], was), v);
	}

	int OWLE_Rang()
	{
		const int r = OWLE_Wert("rang");
		return r < 0 ? 0 : r > 4 ? 4 : r;
	}

	// the day begins at six
	int OWLE_Heute()
	{
		const int m = OWU_Gesamt() - 360;
		return m < 0 ? 1 : m / 1440 + 2;
	}

	bool OWLE_Eigene(const int nr) // his own mission 1 or 2 is done
	{
		return OWQ_Check(va("rm_%s%d", owle_wort[OWLE_Rolle()], nr + 6), "fertig");
	}

	// the rank he can be given now, 0 = none
	int OWLE_Naechster()
	{
		const int r = OWLE_Rolle(), n = OWLE_Rang() + 1;
		if (!r || r == OWLE_INQ || n > 4 || OWLE_Wert("pkt") < owle_schwelle[n] || (n == 2 && !OWLE_Eigene(1)) || (n == 4 && !OWLE_Eigene(2)))
		{
			return 0;
		}
		return n;
	}

	void OWLE_Punkte(const int n)
	{
		const int r = OWLE_Rolle();
		if (!r)
		{
			return;
		}
		if (r == OWLE_INQ)
		{
			if (n >= 2) // only a full day counts for the ranks of Nur
			{
				OWS_PutWert("lauf_bonus", OWS_GetWert("lauf_bonus") + 1);
			}
			return;
		}
		const int vor = OWLE_Naechster();
		OWLE_Setz("pkt", OWLE_Wert("pkt") + n);
		if (!vor && OWLE_Naechster())
		{
			OW_Holonetz("^3MEIN LEBEN:^7 Man spricht ueber dich. Ein neuer Rang wartet (Holonetz, [Mein Leben], [Rang]).");
		}
	}

	const char* OWLE_Satz(const char* wort)
	{
		int n = 0;
		const char* t = "";
		for (int i = 0; i < owle_saetze; i++)
		{
			if (!Q_stricmp(owle_satz[i].wort, wort) && Q_irand(1, ++n) == 1)
			{
				t = owle_satz[i].text;
			}
		}
		return t;
	}

	void OWLE_Credits(const int n)
	{
		const int c = gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer + n;
		gi.cvar_set("ow_credits", va("%d", c < 0 ? 0 : c));
	}

	bool OWLE_Zuhause()
	{
		static const char* heim[OWLE_ROLLEN] = { "", "|the_academy_v3|duel_jeditemple|duel_jt_garden|duel_jt_training|duel_jt_outside|",
			"|duel_dantooine_enclave|rpg_rift|", "|venator|acclamator_bridge|duel_kamino|", "|ffa_ns_hideout|ffa_ns_streets|",
			"|duel_korriban_sith_academy|duel_vad_castle|chasm|", "|wbsc|" };
		char karte[80];
		const char* k = strrchr(level.mapname, '/');
		Com_sprintf(karte, sizeof karte, "|%s|", k ? k + 1 : level.mapname);
		return !Q_stricmp(level.mapname, "yt2000e") || Q_stristr(heim[OWLE_Rolle()], karte) != nullptr;
	}

	// ------------------------------------------------------------------
	// openworld/leben.txt
	// ------------------------------------------------------------------
	const char* OWLE_Nach(const char* z, const int woerter) // the rest of the line after N words
	{
		for (int i = 0; i < woerter; i++)
		{
			while (*z && *z != ' ')
			{
				z++;
			}
			while (*z == ' ')
			{
				z++;
			}
		}
		return z;
	}

	int OWLE_WortNr(const char* w, const char* const* liste, const int n)
	{
		for (int i = 0; i < n; i++)
		{
			if (!Q_stricmp(w, liste[i]))
			{
				return i;
			}
		}
		return -1;
	}

	void OWLE_Zeile(const char* z)
	{
		static const char* arten[6] = { "duell", "gang", "ruhe", "wache", "rede", "schatten" };
		static const char* zeiten[4] = { "morgen", "mittag", "abend", "nacht" };
		static bool in_akte = false;
		char w[24] = { 0 };
		sscanf(z, "%23s", w);
		const char* rest = OWLE_Nach(z, 1);
		if (!Q_stricmp(w, "tat"))
		{
			// tat ROLLE ZEIT ART TYPEN|- ZAHL [MENGE] [DIALOG]
			in_akte = false;
			char r[16], p[16], a[16], typ[120], dlg[32] = { 0 };
			int zahl = 0, menge = 1;
			if (owle_tats >= OWLE_MAX_TAT || sscanf(rest, "%15s %15s %15s %119s %d %d %31s", r, p, a, typ, &zahl, &menge, dlg) < 5)
			{
				gi.Printf(S_COLOR_YELLOW "[Leben] Zeile nicht verstanden: %s\n", z);
				return;
			}
			owle_tat_t& t = owle_tat[owle_tats];
			memset(&t, 0, sizeof t);
			t.rolle = OWLE_WortNr(r, owle_wort, OWLE_ROLLEN);
			t.phase = OWLE_WortNr(p, zeiten, 4);
			t.art = OWLE_WortNr(a, arten, 6);
			if (t.rolle < 1 || t.phase < 0 || t.art < 0)
			{
				gi.Printf(S_COLOR_YELLOW "[Leben] Zeile nicht verstanden: %s\n", z);
				return;
			}
			t.zahl = zahl;
			t.menge = menge;
			Q_strncpyz(t.typ, typ, sizeof t.typ);
			Q_strncpyz(t.dialog, dlg, sizeof t.dialog);
			owle_tats++;
			return;
		}
		if (!Q_stricmp(w, "satz") && owle_saetze < OWLE_MAX_SATZ)
		{
			owle_satz_t& s = owle_satz[owle_saetze++];
			sscanf(rest, "%23s", s.wort);
			Q_strncpyz(s.text, OWLE_Nach(rest, 1), sizeof s.text);
			return;
		}
		if (!Q_stricmp(w, "akte") && owle_akten < OWLE_MAX_AKTE)
		{
			// akte TYPEN HP LOHN Name
			in_akte = true;
			owle_akte_t& a = owle_akte[owle_akten++];
			memset(&a, 0, sizeof a);
			sscanf(rest, "%95s %d %d", a.typ, &a.hp, &a.lohn);
			Q_strncpyz(a.name, OWLE_Nach(rest, 3), sizeof a.name);
			return;
		}
		if (in_akte && owle_akten)
		{
			owle_akte_t& a = owle_akte[owle_akten - 1];
			if (!Q_stricmp(w, "spur"))
			{
				for (auto& s : a.spur)
				{
					if (!s[0])
					{
						Q_strncpyz(s, rest, sizeof s);
						break;
					}
				}
			}
			else if (!Q_stricmp(w, "ende"))
			{
				Q_strncpyz(a.ende, rest, sizeof a.ende);
			}
			return;
		}
		if (!owle_tats)
		{
			return;
		}
		owle_tat_t& t = owle_tat[owle_tats - 1];
		if (!Q_stricmp(w, "titel"))
		{
			Q_strncpyz(t.titel, rest, sizeof t.titel);
		}
		else if (!Q_stricmp(w, "wer"))
		{
			Q_strncpyz(t.wer, rest, sizeof t.wer);
		}
		else if (!Q_stricmp(w, "start"))
		{
			Q_strncpyz(t.start, rest, sizeof t.start);
		}
		else if (!Q_stricmp(w, "gut"))
		{
			Q_strncpyz(t.gut, rest, sizeof t.gut);
		}
		else if (!Q_stricmp(w, "schlecht"))
		{
			Q_strncpyz(t.schlecht, rest, sizeof t.schlecht);
		}
		else if (!Q_stricmp(w, "punkt") && t.punkte < 5)
		{
			Q_strncpyz(t.punkt[t.punkte++], rest, sizeof t.punkt[0]);
		}
		else if (!Q_stricmp(w, "danach"))
		{
			Q_strncpyz(t.danach, rest, sizeof t.danach);
		}
		else if (!Q_stricmp(w, "rang"))
		{
			t.rang = atoi(rest);
		}
		else if (!Q_stricmp(w, "aera"))
		{
			t.aera = !Q_stricmpn(rest, "klonkriege", 10) ? 1 : 2;
		}
		else if ((!Q_stricmp(w, "wert") || !Q_stricmp(w, "ohnewert")) && t.beds < 3)
		{
			int n = 1;
			sscanf(rest, "%47s %d", t.bed[t.beds], &n);
			t.bedn[t.beds++] = !Q_stricmp(w, "wert") ? n : -n;
		}
	}

	void OWLE_Laden()
	{
		if (owle_tats)
		{
			return;
		}
		char* buf = nullptr;
		if (gi.FS_ReadFile("openworld/leben.txt", reinterpret_cast<void**>(&buf)) <= 0 || !buf)
		{
			return;
		}
		for (const char* p = buf; *p;)
		{
			char z[420];
			int l = 0;
			while (*p && *p != '\n')
			{
				if (*p != '\r' && l < static_cast<int>(sizeof z) - 1)
				{
					z[l++] = *p;
				}
				p++;
			}
			z[l] = 0;
			p += *p ? 1 : 0;
			if (z[0] && z[0] != '#')
			{
				OWLE_Zeile(z);
			}
		}
		gi.FS_FreeFile(buf);
	}

	// ------------------------------------------------------------------
	// The day
	// ------------------------------------------------------------------
	int OWLE_Stand(const int i)
	{
		return OWS_GetWert(va("lb_s%d", i));
	}

	owle_tat_t* OWLE_Tat(const int i)
	{
		const int n = i < 0 || i > 3 ? 0 : OWS_GetWert(va("lb_a%d", i));
		return n > 0 && n <= owle_tats && owle_tat[n - 1].rolle == OWLE_Rolle() ? &owle_tat[n - 1] : nullptr;
	}

	bool OWLE_Passt(const owle_tat_t& t)
	{
		const bool kk = !ow_aera || ow_aera->integer == 1;
		if (t.rang > (t.rolle == OWLE_INQ ? OWS_GetWert("lauf_rang") : OWLE_Rang()) || (t.aera == 1 && !kk) || (t.aera == 2 && kk))
		{
			return false;
		}
		for (int i = 0; i < t.beds; i++)
		{
			const int v = OWS_GetWert(t.bed[i]);
			if (t.bedn[i] >= 0 ? v < t.bedn[i] : v >= -t.bedn[i])
			{
				return false;
			}
		}
		return true;
	}

	void OWLE_Planen()
	{
		const int rolle = OWLE_Rolle(), tag = OWLE_Heute();
		for (int p = 0; p < 4; p++)
		{
			int c[32], n = 0;
			for (int i = 0; i < owle_tats && n < 32; i++)
			{
				if (owle_tat[i].rolle == rolle && owle_tat[i].phase == p && OWLE_Passt(owle_tat[i]))
				{
					c[n++] = i;
				}
			}
			int wahl = n ? c[(tag + p) % n] : -1; // one after the other, so nothing repeats before all were there
			if (n > 1 && OWS_GetWert(va("lb_v%s%d", owle_wort[rolle], p)) == wahl + 1)
			{
				wahl = c[(tag + p + 1) % n];
			}
			OWS_PutWert(va("lb_a%d", p), wahl + 1);
			OWS_PutWert(va("lb_v%s%d", owle_wort[rolle], p), wahl + 1);
			OWS_PutWert(va("lb_s%d", p), OWLE_OFFEN);
		}
		OWS_PutWert("lb_tag", tag);
		OWS_PutWert("lb_rolle", rolle);
	}

	void OWLE_Weg(int& ent) // the partner goes his way
	{
		if (ent >= MAX_CLIENTS && g_entities[ent].inuse && g_entities[ent].client && g_entities[ent].health > 0)
		{
			g_entities[ent].flags &= ~FL_UNDYING;
			ow_kadett[ent] = false;
			g_entities[ent].enemy = nullptr;
			OW_SetTeam(&g_entities[ent], TEAM_NEUTRAL, true);
			OW_SendAway(ent);
		}
		ent = -1;
	}

	void OWLE_Aufraeumen()
	{
		OWLE_Weg(owle_ent);
		for (int i = 0; i < owle_feinde; i++)
		{
			OWLE_Weg(owle_feind[i]);
		}
		owle_feinde = 0;
		owle_ort_da = false;
		owle_lauf = -1;
	}

	void OWLE_Fertig(const bool gut)
	{
		const int i = owle_lauf;
		owle_tat_t* t = OWLE_Tat(i);
		OWLE_Aufraeumen();
		if (!t)
		{
			return;
		}
		OWS_PutWert(va("lb_s%d", i), gut ? OWLE_GUT : OWLE_SCHLECHT);
		const char* text = gut ? t->gut : t->schlecht[0] ? t->schlecht : t->gut;
		if (text[0])
		{
			OW_Holonetz(va("^3%s:^7 %s", t->titel, text));
		}
		if (gut)
		{
			OWLE_Punkte(1);
			OWLE_Credits(50);
			if (t->danach[0])
			{
				OW_RunCommandString(t->danach, -1);
			}
		}
		int fertig = 0;
		for (int k = 0; k < 4; k++)
		{
			fertig += OWLE_Stand(k) >= OWLE_GUT ? 1 : 0;
		}
		if (fertig == 4)
		{
			const int rolle = OWLE_Rolle();
			OWLE_Setz("tage", OWLE_Wert("tage") + 1);
			const bool heim = OWLE_Zuhause();
			OWLE_Punkte(heim ? 3 : 2);
			OW_Holonetz(va("^3EIN VOLLER TAG%s:^7 %s", heim ? ", ZU HAUSE" : "", OWLE_Satz(va("tagende_%s", owle_wort[rolle]))));
			if (OWLE_Rang() >= 4)
			{
				if (rolle == OWLE_JAEGER)
				{
					OWLE_Credits(300);
				}
				else if (rolle != OWLE_SITH)
				{
					OW_RunCommandString("item bacta 1", -1);
				}
			}
		}
	}

	void OWLE_Abbruch(const char* warum)
	{
		const int i = owle_lauf;
		OWLE_Aufraeumen();
		if (i >= 0)
		{
			OWS_PutWert(va("lb_s%d", i), OWLE_OFFEN);
		}
		if (warum[0])
		{
			OW_Holonetz(va("^3MEIN TAG:^7 %s", warum));
		}
	}

	const char* OWLE_GehtNicht()
	{
		const gentity_t* pl = &g_entities[0];
		if (OWL_Laeuft() || OWL_AutorHier() || OWMP_Aktiv() || OW_DuellLaeuft() || OW_BesiegtEnt() >= 0)
		{
			return "Bring erst zu Ende, was gerade laeuft.";
		}
		if (OW_Sterne() > 0 || OWG_Haft())
		{
			return "Du wirst gesucht. Dein Tag muss warten.";
		}
		return OWCR_Kampf(pl) ? "Gegner sind in der Naehe." : nullptr;
	}

	// a figure that stands here for a talk, a duel or as a brother
	gentity_t* OWLE_Figur(const char* typen, const char* name, const vec3_t pos, const float yaw)
	{
		char liste[160];
		Q_strncpyz(liste, OW_Aufloesen(typen), sizeof liste);
		const char* typ = nullptr;
		for (char* t = strtok(liste, "|"); t && !typ; t = strtok(nullptr, "|"))
		{
			typ = OW_NpcExists(t) ? t : nullptr;
		}
		const int ti = typ ? OW_EventType(typ, false) : -1;
		if (ti < 0)
		{
			gi.Printf(S_COLOR_YELLOW "[Leben] Keine dieser Figuren ist installiert: %s\n", typen);
			return nullptr;
		}
		ow_spawn_vorrang = true;
		gentity_t* e = OW_SpawnAt(&ow_types[ti], pos, yaw);
		ow_spawn_vorrang = false;
		if (e && name && name[0])
		{
			e->fullName = G_NewString(name);
		}
		return e;
	}

	// attackers of a watch. how many came
	int OWLE_Angriff(const char* typen, const int n)
	{
		char liste[160];
		Q_strncpyz(liste, OW_Aufloesen(typen), sizeof liste);
		char typ[48] = { 0 };
		for (char* t = strtok(liste, "|"); t && !typ[0]; t = strtok(nullptr, "|"))
		{
			if (OW_NpcExists(t))
			{
				Q_strncpyz(typ, t, sizeof typ);
			}
		}
		if (!typ[0])
		{
			return 0;
		}
		static bool vorher[MAX_GENTITIES];
		for (int i = 0; i < MAX_GENTITIES; i++)
		{
			vorher[i] = g_entities[i].inuse;
		}
		OW_EventAttack(&g_entities[0], typ, n > 4 ? 4 : n, false, 4);
		owle_feinde = 0;
		for (int i = MAX_CLIENTS; i < globals.num_entities && owle_feinde < 6; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && !vorher[i] && e->client && e->NPC)
			{
				owle_feind[owle_feinde++] = i;
			}
		}
		return owle_feinde;
	}

	bool OWLE_NaechsterOrt()
	{
		const gentity_t* pl = &g_entities[0];
		owle_ort_da = OW_FlowSpot(pl, 4, 10, 2, owle_ort) || OW_FlowSpot(pl, 2, 18, 0, owle_ort);
		return owle_ort_da;
	}

	void OWLE_Los(const int i)
	{
		owle_tat_t* t = OWLE_Tat(i);
		if (!t || owle_lauf >= 0 || OWLE_Stand(i) != OWLE_OFFEN)
		{
			return;
		}
		if (const char* nein = OWLE_GehtNicht())
		{
			OW_Holonetz(va("^3MEIN TAG:^7 %s", nein));
			return;
		}
		const gentity_t* pl = &g_entities[0];
		const float yaw = pl->client->ps.viewangles[YAW];
		bool ok = true;
		owle_schritt = owle_ms = owle_nah_ms = 0;
		owle_t0 = level.time;
		owle_ent = -1;
		owle_feinde = 0;
		switch (t->art)
		{
		case OWLE_DUELL:
			owle_ent = OW_DuellStart(nullptr, OW_Aufloesen(t->typ), t->zahl, 30, false);
			ok = owle_ent >= 0;
			if (ok)
			{
				ow_duell_phase = 3; // a sparring partner does not scream about power
				g_entities[owle_ent].flags |= FL_UNDYING;
				if (t->wer[0])
				{
					g_entities[owle_ent].fullName = G_NewString(t->wer);
				}
				OWLB_DuellArt(OWLE_DUELL_TAG);
			}
			break;
		case OWLE_GANG:
			ok = OWLE_NaechsterOrt();
			break;
		case OWLE_RUHE:
			VectorCopy(pl->currentOrigin, owle_ort);
			break;
		case OWLE_WACHE:
			break;
		case OWLE_REDE:
		{
			vec3_t pos;
			gentity_t* e = OW_GefolgePlatz(pl, pos, false) ? OWLE_Figur(t->typ, t->wer, pos, yaw) : nullptr;
			ok = e != nullptr;
			if (ok)
			{
				OWCR_Stehen(e);
				e->flags |= FL_UNDYING;
				NPC_SetLookTarget(e, 0, level.time + 60000);
				owle_ent = e->s.number;
			}
			break;
		}
		default:
		{
			vec3_t pos;
			gentity_t* e = OW_FlowSpot(pl, 3, 9, 2, pos) || OW_FlowSpot(pl, 2, 16, 0, pos) ? OWLE_Figur(t->typ, t->wer, pos, yaw) : nullptr;
			ok = e != nullptr;
			if (ok)
			{
				owle_ent = e->s.number;
				ow_role_of[owle_ent] = OW_BUERGER;
				ow_event_npc[owle_ent] = 0;
				ow_hostile_until[owle_ent] = 0;
				ow_next_roam[owle_ent] = level.time + 1500;
				e->NPC->scriptFlags |= SCF_WALKING;
				OW_SetTeam(e, TEAM_NEUTRAL, true);
			}
			break;
		}
		}
		if (!ok)
		{
			owle_ent = -1;
			OW_Holonetz("^3MEIN TAG:^7 Hier ist kein guter Platz dafuer. Versuch es an einem groesseren Ort.");
			return;
		}
		owle_lauf = i;
		OWS_PutWert(va("lb_s%d", i), OWLE_LAEUFT);
		if (t->start[0])
		{
			OW_Holonetz(va("^3%s:^7 %s", t->titel, t->start));
		}
	}

	// every half second while an entry runs
	void OWLE_TatFrame(gentity_t* pl)
	{
		owle_tat_t* t = OWLE_Tat(owle_lauf);
		if (!t)
		{
			OWLE_Aufraeumen();
			return;
		}
		if (OWL_Laeuft() || OWL_AutorHier())
		{
			OWLE_Abbruch("Eine Mission geht vor. Der Punkt bleibt offen.");
			return;
		}
		if (level.time - owle_t0 > 420000)
		{
			OWLE_Abbruch("Das zieht sich. Der Punkt bleibt offen, versuch es spaeter noch einmal.");
			return;
		}
		gentity_t* e = owle_ent >= MAX_CLIENTS && g_entities[owle_ent].inuse && g_entities[owle_ent].client ? &g_entities[owle_ent] : nullptr;
		switch (t->art)
		{
		case OWLE_DUELL:
			if (!OW_DuellLaeuft() && level.time - owle_t0 > 3000)
			{
				OWLE_Abbruch("Das Duell wurde unterbrochen. Der Punkt bleibt offen.");
			}
			break;
		case OWLE_GANG:
			if (owle_ort_da && Distance(pl->currentOrigin, owle_ort) < 130.0f)
			{
				if (owle_schritt < t->punkte)
				{
					OW_Holonetz(va("^3%s (%d von %d):^7 %s", t->titel, owle_schritt + 1, t->punkte, t->punkt[owle_schritt]));
				}
				if (++owle_schritt >= t->punkte || !OWLE_NaechsterOrt())
				{
					OWLE_Fertig(true);
				}
			}
			break;
		case OWLE_RUHE:
			if (Distance(pl->currentOrigin, owle_ort) > 90.0f)
			{
				VectorCopy(pl->currentOrigin, owle_ort); // he may look for a better place, the time stands still
				break;
			}
			if (VectorLength(pl->client->ps.velocity) < 20.0f)
			{
				owle_ms += 500;
			}
			if (owle_schritt < t->punkte && owle_ms > (owle_schritt + 1) * t->zahl * 1000 / (t->punkte + 1))
			{
				OW_Holonetz(va("^3%s:^7 %s", t->titel, t->punkt[owle_schritt++]));
			}
			if (owle_ms >= t->zahl * 1000)
			{
				if (pl->health > 0 && pl->health < pl->client->ps.stats[STAT_MAX_HEALTH])
				{
					pl->health = pl->client->ps.stats[STAT_HEALTH] = pl->client->ps.stats[STAT_MAX_HEALTH];
				}
				OWLE_Fertig(true);
			}
			break;
		case OWLE_WACHE:
		{
			int leben = 0;
			for (int i = 0; i < owle_feinde; i++)
			{
				const gentity_t* f = &g_entities[owle_feind[i]];
				leben += f->inuse && f->client && f->health > 0 ? 1 : 0;
			}
			if (leben)
			{
				owle_ms = 0;
				break;
			}
			owle_ms += 500;
			if (owle_schritt >= t->menge)
			{
				if (owle_ms >= 2500)
				{
					owle_feinde = 0;
					OWLE_Fertig(true);
				}
			}
			else if (owle_ms >= (owle_schritt ? 5000 : 7000))
			{
				if (owle_schritt < t->punkte)
				{
					OW_Holonetz(va("^3%s:^7 %s", t->titel, t->punkt[owle_schritt]));
				}
				owle_ms = 0;
				owle_schritt++;
				if (!OWLE_Angriff(t->typ, t->zahl) && owle_schritt == 1)
				{
					OWLE_Abbruch("Hier bleibt es ruhig. Versuch es an einem groesseren Ort.");
				}
			}
			break;
		}
		case OWLE_REDE:
			if (!e || e->health <= 0)
			{
				OWLE_Fertig(false);
			}
			break;
		default:
		{
			if (!e || e->health <= 0)
			{
				OWLE_Fertig(false);
				break;
			}
			if (ow_next_roam[owle_ent] > level.time + 5000)
			{
				ow_next_roam[owle_ent] = level.time + 3000; // he does not linger
			}
			const float d = Distance(e->currentOrigin, pl->currentOrigin);
			if (d < 160.0f && OW_PlayerCanSee(pl, e->currentOrigin))
			{
				owle_nah_ms += 500;
				if (owle_nah_ms == 1500)
				{
					OW_Holonetz(va("^3%s:^7 Zu nah. Noch einen Schritt, und er dreht sich um.", t->titel));
				}
				if (owle_nah_ms >= 4000)
				{
					OWLE_Fertig(false);
				}
			}
			else if (d < 1100.0f)
			{
				owle_ms += 500;
				if (owle_schritt < t->punkte && owle_ms > (owle_schritt + 1) * t->zahl * 1000 / (t->punkte + 1))
				{
					OW_Holonetz(va("^3%s:^7 %s", t->titel, t->punkt[owle_schritt++]));
				}
				if (owle_ms >= t->zahl * 1000)
				{
					OWLE_Fertig(true);
				}
			}
			break;
		}
		}
	}

	// ------------------------------------------------------------------
	// The squad
	// ------------------------------------------------------------------
	struct owle_mann_t
	{
		const char* name;
		const char* typen;
	};

	int OWLE_TruppZahl()
	{
		const int rolle = OWLE_Rolle(), r = OWLE_Rang();
		return rolle == OWLE_KLON ? (OWLE_Eigene(1) ? r >= 3 ? 3 : 2 : 0) : (rolle == OWLE_JEDI || rolle == OWLE_SITH) && r >= 2 ? 2 : 0;
	}

	owle_mann_t OWLE_Mann(const int k)
	{
		static const owle_mann_t rest[OWLE_TRUPP_MAX] = { { "Kelle", "md_clo1_jt|md_clo4_rt|md_clo_212th" },
			{ "Muetze", "md_clo4_rt|md_clo1_jt|md_clo_212th" }, { "Zahl", "md_clo_212th|md_clo2_jt|md_clo1_jt" },
			{ "Flick", "md_clo2_jt|md_clonemarine|md_clo1_jt" } };
		static const owle_mann_t jedi[2] = { { "Sergeant Riff", "md_clo1_jt|md_clo4_rt" }, { "Tempo", "md_clo4_rt|md_clo1_jt" } };
		static const owle_mann_t dooku[2] = { { "Leibwache", "md_magnaguard_tcw|md_magnaguard" }, { "Leibwache", "md_magnaguard_tcw|md_magnaguard" } };
		static const owle_mann_t kaiser[2] = { { "Leibwache", "md_royalguard|md_deathtrooper" }, { "Leibwache", "md_royalguard|md_deathtrooper" } };
		const int rolle = OWLE_Rolle();
		return rolle == OWLE_KLON ? rest[k & 3] : rolle == OWLE_JEDI ? jedi[k & 1] : !ow_aera || ow_aera->integer == 1 ? dooku[k & 1] : kaiser[k & 1];
	}

	// of the four brothers one has the watch on the ship, another one every day. true = he is free to come
	bool OWLE_Bereit(const int k)
	{
		return OWS_GetWert(va("lb_bru%d", k)) < OWLE_Heute() && (OWLE_Rolle() != OWLE_KLON || OWLE_Heute() % OWLE_TRUPP_MAX != k);
	}

	void OWLE_TruppHeim()
	{
		for (int& n : owle_trupp)
		{
			OWLE_Weg(n);
		}
		owle_trupp_da = false;
	}

	void OWLE_TruppRuf()
	{
		const int zahl = OWLE_TruppZahl();
		if (!zahl || owle_trupp_da)
		{
			return;
		}
		const gentity_t* pl = &g_entities[0];
		const int alle = OWLE_Rolle() == OWLE_KLON ? OWLE_TRUPP_MAX : 2;
		int da = 0;
		for (int k = 0; k < alle && da < zahl; k++)
		{
			vec3_t pos;
			if (!OWLE_Bereit(k) || !OW_GefolgePlatz(pl, pos, true))
			{
				continue;
			}
			const owle_mann_t m = OWLE_Mann(k);
			gentity_t* e = OWLE_Figur(m.typen, m.name, pos, pl->client->ps.viewangles[YAW]);
			if (!e)
			{
				continue;
			}
			const int n = e->s.number;
			ow_kadett[n] = true;
			ow_role_of[n] = OW_TRUPP;
			ow_next_roam[n] = 0x7fffffff;
			ow_leader_of[n] = 0;
			ow_event_npc[n] = 0;
			ow_fix_of[n] = -1;
			e->flags |= FL_UNDYING;
			e->client->leader = const_cast<gentity_t*>(pl);
			OW_SetTeam(e, TEAM_PLAYER, true);
			e->NPC->scriptFlags &= ~SCF_WALKING;
			e->NPC->followDist = 130.0f + 45.0f * da;
			e->NPC->behaviorState = e->NPC->defaultBehavior = BS_FOLLOW_LEADER;
			e->NPC->goalEntity = nullptr;
			owle_trupp[k] = n;
			da++;
		}
		if (da)
		{
			owle_trupp_da = true;
			OW_Holonetz(va("^3TRUPP:^7 %s", OWLE_Satz(va("trupp_%s", owle_wort[OWLE_Rolle()]))));
		}
		else
		{
			OW_Holonetz("^3TRUPP:^7 Heute ist keiner einsatzbereit. Verwundete sind morgen wieder da.");
		}
	}

	void OWLE_TruppFrame()
	{
		if (!owle_trupp_da)
		{
			return;
		}
		for (int k = 0; k < OWLE_TRUPP_MAX; k++)
		{
			int& n = owle_trupp[k];
			if (n < MAX_CLIENTS)
			{
				continue;
			}
			const gentity_t* e = &g_entities[n];
			if (!e->inuse || !e->client || !e->NPC)
			{
				n = -1;
				continue;
			}
			if (e->health < e->max_health / 4)
			{
				OWS_PutWert(va("lb_bru%d", k), OWLE_Heute()); // back tomorrow
				const char* wer = OWLE_Mann(k).name;
				OW_Holonetz(va("^3TRUPP:^7 %s ist verwundet und wird abgeholt. %s", wer,
					OWLE_Rolle() == OWLE_KLON ? OWLE_Satz("verwundet") : "Morgen ist er wieder da."));
				OWLE_Weg(n);
			}
		}
	}

	// ------------------------------------------------------------------
	// Exile: suspicion
	// ------------------------------------------------------------------
	void OWLE_Verdacht(const int d)
	{
		const int alt = OWLE_Wert("verdacht");
		int v = alt + d;
		v = v < 0 ? 0 : v > 100 ? 100 : v;
		if (v == alt)
		{
			return;
		}
		OWLE_Setz("verdacht", v);
		for (const int g : { 30, 60, 100 })
		{
			if (alt < g && v >= g)
			{
				OW_Holonetz(va("^1VERDACHT %d:^7 %s", v, OWLE_Satz(va("verdacht%d", g))));
			}
		}
	}

	void OWLE_ExilFrame(const gentity_t* pl)
	{
		if (level.time < owle_seh_um)
		{
			return;
		}
		owle_seh_um = level.time + 3000;
		if (OWL_Laeuft() || OWL_AutorHier() || OWLE_Zuhause() || owle_lauf >= 0 || OW_DuellLaeuft())
		{
			return; // missions and the refuge are his own business
		}
		if (OWLE_Wert("verdacht") >= 100)
		{
			if (!owle_sucher_um)
			{
				owle_sucher_um = level.time + 25000;
			}
			if (level.time < owle_sucher_um || OWLE_GehtNicht() || OW_DialogOffen())
			{
				return;
			}
			const bool keth = OWS_GetWert("lauf_riv") < 8; // the same man who hunts beside the Inquisitor
			owle_fang_ent = OW_DuellStart(nullptr, "md_darkjedi|md_darkjedi2|reborn", 900 + 100 * OWLE_Rang(), 20, false);
			if (owle_fang_ent < 0)
			{
				owle_sucher_um = level.time + 30000;
				return;
			}
			owle_sucher_um = 0;
			owle_fang_art = OWLE_DUELL_SUCHER;
			g_entities[owle_fang_ent].fullName = G_NewString(keth ? "Daro Keth" : "Sucher des Inquisitorius");
			OW_DuellKnien();
			OWLB_DuellArt(OWLE_DUELL_SUCHER);
			OWS_PutWert("lb_sucher_keth", keth ? 1 : 0);
			OW_Holonetz(va("^1%s", OWLE_Satz(keth ? "sucher_keth" : "sucher")));
			return;
		}
		if (pl->client->ps.weapon != WP_SABER || !pl->client->ps.SaberActive())
		{
			return;
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && e->client && e->NPC && e->health > 0 && OW_IsOurs(e) && !ow_begl_slot[i] && !ow_kadett[i] && OW_SeesSaber(e))
			{
				OWLE_Verdacht(OWLE_Rang() >= 2 ? 2 : 3);
				return;
			}
		}
	}

	// ------------------------------------------------------------------
	// Bounty hunter: the file
	// ------------------------------------------------------------------
	const owle_akte_t* OWLE_Akte()
	{
		return owle_akten ? &owle_akte[OWS_GetWert("lb_akte") % owle_akten] : nullptr;
	}

	void OWLE_Spur()
	{
		const owle_akte_t* a = OWLE_Akte();
		const int n = OWS_GetWert("lb_spur");
		if (!a || n >= 3 || OWLE_Rolle() != OWLE_JAEGER)
		{
			return;
		}
		OWS_PutWert("lb_spur", n + 1);
		OW_Holonetz(va("^3AKTE %s, SPUR %d von 3:^7 %s", a->name, n + 1, a->spur[n]));
		if (n == 2)
		{
			OW_Holonetz("^3AKTE:^7 Drei Spuren, ein Bild. Du weisst, wo er ist. Holonetz, [Mein Leben], [Akte], [Zugriff].");
		}
	}

	void OWLE_Zugriff()
	{
		const owle_akte_t* a = OWLE_Akte();
		if (!a || OWS_GetWert("lb_spur") < 3)
		{
			return;
		}
		if (const char* nein = OWLE_GehtNicht())
		{
			OW_Holonetz(va("^3AKTE:^7 %s", nein));
			return;
		}
		owle_fang_ent = OW_DuellStart(nullptr, OW_Aufloesen(a->typ), a->hp, 20, false);
		if (owle_fang_ent < 0)
		{
			OW_Holonetz("^3AKTE:^7 Hier ist kein guter Platz fuer einen Zugriff. Such dir einen groesseren Ort.");
			return;
		}
		owle_fang_art = OWLE_DUELL_FANG;
		g_entities[owle_fang_ent].fullName = G_NewString(a->name);
		OW_DuellKnien();
		OWLB_DuellArt(OWLE_DUELL_FANG);
		OW_Holonetz(va("^3ZUGRIFF:^7 %s", a->ende));
	}

	void OWLE_FangEnde(const char* wie) // lebend, tot, frei
	{
		const owle_akte_t* a = OWLE_Akte();
		const int n = owle_fang_ent;
		owle_fang_ent = -1;
		if (!a || n < 0 || OW_BesiegtEnt() != n)
		{
			return;
		}
		const bool tot = !Q_stricmp(wie, "tot"), frei = !Q_stricmp(wie, "frei");
		if (tot)
		{
			OW_BesiegtAufstehen();
			G_Damage(&g_entities[n], &g_entities[0], &g_entities[0], vec3_origin, g_entities[n].currentOrigin, 9999, DAMAGE_NO_PROTECTION, MOD_UNKNOWN);
			OWLE_Credits(a->lohn / 2);
		}
		else
		{
			if (!frei)
			{
				OWLE_Credits(a->lohn);
				OWLE_Setz("trophaeen", OWLE_Wert("trophaeen") + 1);
			}
			else
			{
				OWLE_Setz("frei", OWLE_Wert("frei") + 1);
			}
			OW_SendAway(n);
		}
		OW_Holonetz(tot ? va("^3AKTE GESCHLOSSEN:^7 %s, tot. %d Credits, die Haelfte. Tote reden nicht, und Tote zahlen nicht.", a->name, a->lohn / 2)
			: frei ? va("^3AKTE GESCHLOSSEN:^7 %s, nicht auffindbar. Das schreibst du jedenfalls hin.", a->name)
			: va("^3AKTE GESCHLOSSEN:^7 %s, lebend. %d Credits und ein Name mehr an deiner Wand.", a->name, a->lohn));
		OWS_PutWert("lb_akte", OWS_GetWert("lb_akte") + 1);
		OWS_PutWert("lb_spur", 0);
		OWLE_Punkte(2);
	}

	void OWLE_Schuld(const int d)
	{
		const int alt = OWLE_Wert("schuld");
		const int v = alt + d < 0 ? 0 : alt + d;
		OWLE_Setz("schuld", v);
		if (alt > 0 && v == 0 && !OWLE_Wert("schuldfrei"))
		{
			OWLE_Setz("schuldfrei", 1);
			OW_Holonetz(va("^3SCHULDENFREI:^7 %s", OWLE_Satz("schuldenfrei")));
			OWLE_Punkte(3);
		}
	}

	// ------------------------------------------------------------------
	// Sith: the web
	// ------------------------------------------------------------------
	int OWLE_Faeden()
	{
		return (OWS_GetWert("lb_faden1") > 0) + (OWS_GetWert("lb_faden2") > 0) + (OWS_GetWert("lb_faden3") > 0);
	}

	const char* OWLE_FadenName(const int k)
	{
		static const char* n[4] = { "", "Ulla Brann (Angst)", "Zollmeister Hobb (Gier)", "Oberst Creel (Macht)" };
		return n[k < 0 || k > 3 ? 0 : k];
	}

	void OWLE_Gunst(const char* was, const int d)
	{
		int v = OWLE_Wert(was) + d;
		OWLE_Setz(was, v < 0 ? 0 : v > 10 ? 10 : v);
	}

	// ------------------------------------------------------------------
	// A new morning
	// ------------------------------------------------------------------
	void OWLE_NeuerTag(const bool neue_rolle)
	{
		const int rolle = OWLE_Rolle();
		const bool erster = !OWLE_Wert("da");
		OWLE_Planen();
		if (erster)
		{
			OWLE_Setz("da", 1);
			if (rolle == OWLE_JAEGER)
			{
				OWLE_Setz("schuld", 8000);
			}
			else if (rolle == OWLE_EXIL)
			{
				OWLE_Setz("leute", 3);
				OWLE_Setz("verdacht", 10);
			}
			else if (rolle == OWLE_SITH)
			{
				OWLE_Setz("gunst", 3);
			}
			OW_Holonetz(va("^3%s:^7 %s", owle_leben[rolle], OWLE_Satz(va("willkommen_%s", owle_wort[rolle]))));
			return;
		}
		if (neue_rolle)
		{
			return; // he has only changed his clothes
		}
		char t[420];
		Com_sprintf(t, sizeof t, "%s", OWLE_Satz(va("morgen_%s", owle_wort[rolle])));
		if (rolle == OWLE_EXIL)
		{
			OWLE_Verdacht(-15);
			if (OWLE_Wert("leute") >= 8)
			{
				OW_RunCommandString("item bacta 1", -1);
				Q_strcat(t, sizeof t, " Jemand hat dir Bacta vor die Tuer gestellt.");
			}
		}
		else if (rolle == OWLE_JAEGER && OWLE_Wert("schuld") > 0)
		{
			const int zins = OWLE_Rang() >= 2 ? 75 : 150;
			OWLE_Schuld(zins);
			Q_strcat(t, sizeof t, va(" Zins: %d. Du schuldest dem Hutten %d Credits.", zins, OWLE_Wert("schuld")));
			if (OWLE_Wert("schuld") > 9500)
			{
				owle_eintreiber_um = level.time + 60000;
			}
		}
		else if (rolle == OWLE_SITH && OWLE_Faeden())
		{
			const int z = OWS_GetWert("lb_zuckt");
			if (z && OWS_GetWert(va("lb_faden%d", z)) && OWLE_Rang() < 4)
			{
				OWS_PutWert(va("lb_faden%d", z), 0);
				Q_strcat(t, sizeof t, va(" ^1Der Faden zu %s ist gerissen.^7 Du hast nicht hingesehen.", OWLE_FadenName(z)));
			}
			OWS_PutWert("lb_zuckt", 0);
			if (OWS_GetWert("lb_faden1"))
			{
				OWLE_Gunst("geheim", OWLE_Heute() % 2); // she copies what he should not know
			}
			if (OWS_GetWert("lb_faden2"))
			{
				OWLE_Credits(250);
				Q_strcat(t, sizeof t, " Hobb hat 250 Credits geschickt.");
			}
			if (OWS_GetWert("lb_faden3"))
			{
				OWLE_Gunst("gunst", OWLE_Heute() % 2);
			}
			if (OWLE_Heute() % 3 == 0)
			{
				const int k = 1 + OWLE_Heute() / 3 % 3;
				if (OWS_GetWert(va("lb_faden%d", k)))
				{
					OWS_PutWert("lb_zuckt", k);
					Q_strcat(t, sizeof t, va(" ^3Der Faden zu %s zuckt.^7 Kuemmere dich heute darum ([Das Netz]).", OWLE_FadenName(k)));
				}
			}
		}
		OW_Holonetz(va("^3TAG %d:^7 %s", OWLE_Heute(), t));
	}

	const char* OWLE_Tagesplan()
	{
		static char t[420];
		static const char* zeichen[4] = { "offen", "laeuft", "erledigt", "misslungen" };
		t[0] = 0;
		for (int i = 0; i < 4; i++)
		{
			const owle_tat_t* a = OWLE_Tat(i);
			const int s = OWLE_Stand(i);
			Q_strcat(t, sizeof t, va("%s%s: %s (%s).", i ? " " : "", owle_tageszeit[i], a ? a->titel : "frei",
				s == OWLE_OFFEN && OWU_Phase() < i ? "spaeter" : zeichen[s < 0 || s > 3 ? 0 : s]));
		}
		return t;
	}

	const char* OWLE_Text()
	{
		static char t[420];
		const int rolle = OWLE_Rolle(), n = OWLE_Rang() + 1;
		if (rolle == OWLE_INQ)
		{
			return "Dein Tag auf Nur.";
		}
		Com_sprintf(t, sizeof t, "%s. ", owle_titel[rolle][OWLE_Rang()]);
		if (OWLE_Naechster())
		{
			Q_strcat(t, sizeof t, "Ein neuer Rang wartet auf dich. ");
		}
		else if (n <= 4)
		{
			const int rest = owle_schwelle[n] - OWLE_Wert("pkt");
			Q_strcat(t, sizeof t, rest > 0 ? va("Bis zum naechsten Rang: %d Punkte (Tagespunkt 1, voller Tag 2, Auftrag 2). ", rest)
				: "Zum naechsten Rang fehlt deine eigene Mission. ");
		}
		Q_strcat(t, sizeof t, va("Volle Tage: %d. ", OWLE_Wert("tage")));
		switch (rolle)
		{
		case OWLE_JEDI:
			Q_strcat(t, sizeof t, OWS_GetWert("crew_nima") == 1 ? va("Nima hat von dir gelernt: Klinge %d, Ruhe %d, Herz %d.", OWS_GetWert("nima_klinge"),
				OWS_GetWert("nima_ruhe"), OWS_GetWert("nima_herz")) : "Der Platz neben dir ist leer.");
			break;
		case OWLE_EXIL:
			Q_strcat(t, sizeof t, va("Verdacht: %d von 100. In der Zuflucht: %d Menschen.", OWLE_Wert("verdacht"), OWLE_Wert("leute")));
			break;
		case OWLE_KLON:
			Q_strcat(t, sizeof t, OWLE_Eigene(1) ? "Trupp Rest: Kelle, Muetze, Zahl, Flick." : "Du hast eine Nummer und ein Bett. Noch keinen Trupp.");
			break;
		case OWLE_JAEGER:
			Q_strcat(t, sizeof t, va("Schulden: %d. Lebend geliefert: %d. Akte: %s, Spur %d von 3.", OWLE_Wert("schuld"), OWLE_Wert("trophaeen"),
				OWLE_Akte() ? OWLE_Akte()->name : "keine", OWS_GetWert("lb_spur")));
			break;
		default:
			Q_strcat(t, sizeof t, va("Gunst des Meisters: %d von 10. Dein Geheimnis: %d von 10. Faeden: %d von 3.", OWLE_Wert("gunst"), OWLE_Wert("geheim"),
				OWLE_Faeden()));
			break;
		}
		return t;
	}

	// the people of the home map (at most two, invented, they only talk)
	void OWLE_Bewohner()
	{
		struct wohn_t
		{
			int rolle;
			const char* karte;
			const char* name;
			const char* typen;
			const char* show;
			const char* wert; // must be set
		};
		static const wohn_t w[] = {
			{ OWLE_JEDI, "duel_jt_garden", "lbw_pell", "md_jedimaster5_jt|md_jedimaster3_jt|md_jed8|Jedi", "Gaertner Pell Unn", "" },
			{ OWLE_EXIL, "duel_dantooine_enclave", "lbw_orla", "ow_z_kauffrau|Merchant|Prisoner", "Mutter Orla", "" },
			{ OWLE_EXIL, "duel_dantooine_enclave", "lbw_pip", "md_youngling_blonde|md_youngling|md_youngling_afri", "Pip", "lb_exil_leute" },
			{ OWLE_JAEGER, "ffa_ns_hideout", "lbw_mirra", "ow_z_schmugglerin|human_merc_key|human_merc", "Mirra, Wirtin", "" },
			{ OWLE_SITH, "duel_korriban_sith_academy", "lbw_ovek", "ow_z_beamter|Prisoner|human_merc", "Diener Ovek", "" }
		};
		const int rolle = OWLE_Rolle();
		const vec3_t null = { 0, 0, 0 };
		for (const auto& b : w)
		{
			if (b.rolle == rolle && !Q_stricmp(level.mapname, b.karte) && (!b.wert[0] || OWS_GetWert(b.wert) > 0))
			{
				OW_AddFixedImpl(b.typen, b.name, b.show, null, 0, true, "wache", "keine", false, -1, -1, -1);
			}
		}
	}
}

void OWLE_MapInit()
{
	OWLE_Laden();
	owle_lauf = -1;
	owle_ent = -1;
	owle_feinde = 0;
	owle_ort_da = false;
	owle_next = 0;
	owle_seit = level.time;
	owle_phase_alt = -1;
	owle_erinnern = 0;
	owle_fang_ent = -1;
	owle_sucher_um = owle_seh_um = owle_eintreiber_um = 0;
	owle_trupp_da = false;
	owle_trupp_um = level.time + 9000;
	owle_rolle_alt = 0;
	for (int& n : owle_trupp)
	{
		n = -1;
	}
	for (int i = 0; i < 4; i++)
	{
		if (OWLE_Stand(i) == OWLE_LAEUFT)
		{
			OWS_PutWert(va("lb_s%d", i), OWLE_OFFEN); // he left in the middle of it
		}
	}
	OWLE_Bewohner();
}

void OWLE_Frame(gentity_t* pl)
{
	if (!pl || !pl->client || level.time < owle_next)
	{
		return;
	}
	owle_next = level.time + 500;
	const int rolle = OWLE_Rolle();
	if (!rolle || !owle_tats || pl->health <= 0 || level.time - owle_seit < 4000 || OWZ_Kino() || OW_DialogOffen() || OWZ_Laeuft())
	{
		return;
	}
	if (owle_rolle_alt && owle_rolle_alt != rolle)
	{
		OWLE_Abbruch("");
		OWLE_TruppHeim();
	}
	owle_rolle_alt = rolle;
	OWLE_TruppFrame();
	if (owle_lauf >= 0)
	{
		OWLE_TatFrame(pl);
		return;
	}
	if (OWL_Laeuft() || OWL_AutorHier() || OWMP_Aktiv() || OWG_Haft())
	{
		return;
	}
	const bool ruhig = level.time - owle_seit > 12000 && !OWCR_Kampf(pl) && !OW_DuellLaeuft();
	if (ruhig && (OWS_GetWert("lb_tag") != OWLE_Heute() || OWS_GetWert("lb_rolle") != rolle))
	{
		OWLE_NeuerTag(OWS_GetWert("lb_rolle") != rolle);
		owle_erinnern = level.time + 15000;
		owle_phase_alt = OWU_Phase();
	}
	const int p = OWU_Phase();
	if (p != owle_phase_alt)
	{
		owle_erinnern = owle_phase_alt >= 0 ? level.time + 6000 : 0;
		owle_phase_alt = p;
	}
	if (owle_erinnern && level.time >= owle_erinnern && ruhig)
	{
		owle_erinnern = 0;
		const owle_tat_t* t = OWLE_Tat(p);
		if (t && OWLE_Stand(p) == OWLE_OFFEN && !OWS_GetWert("lb_still"))
		{
			OW_Holonetz(va("^3MEIN TAG, %s:^7 %s. (Holonetz, [Mein Leben])", owle_tageszeit[p], t->titel));
		}
	}
	if (owle_trupp_um && level.time > owle_trupp_um && ruhig)
	{
		owle_trupp_um = 0;
		if (OWS_GetWert("lb_trupp") && Q_stricmp(level.mapname, "yt2000e"))
		{
			OWLE_TruppRuf();
		}
	}
	if (rolle == OWLE_EXIL)
	{
		OWLE_ExilFrame(pl);
	}
	else if (rolle == OWLE_JAEGER && owle_eintreiber_um && level.time > owle_eintreiber_um && ruhig && !OWLE_Zuhause())
	{
		owle_eintreiber_um = 0;
		if (OWLE_Angriff("Weequay|Trandoshan|human_merc", 2))
		{
			OW_Holonetz(va("^1EINTREIBER:^7 %s", OWLE_Satz("eintreiber")));
		}
		owle_feinde = 0;
	}
}

// the marker of the HUD while a round, a talk or a shadowing runs
bool OWLE_Marker(vec3_t pos, char* text, const int size)
{
	const owle_tat_t* t = owle_lauf >= 0 ? OWLE_Tat(owle_lauf) : nullptr;
	if (!t)
	{
		return false;
	}
	if (t->art == OWLE_GANG && owle_ort_da)
	{
		VectorCopy(owle_ort, pos);
		pos[2] += 40;
		Com_sprintf(text, size, "%s (%d von %d)", t->titel, owle_schritt + 1, t->punkte);
		return true;
	}
	if ((t->art == OWLE_REDE || t->art == OWLE_SCHATTEN) && owle_ent >= MAX_CLIENTS && g_entities[owle_ent].inuse)
	{
		VectorCopy(g_entities[owle_ent].currentOrigin, pos);
		pos[2] += 60;
		if (t->art == OWLE_REDE)
		{
			Com_sprintf(text, size, "%s: Sprich mit %s", t->titel, t->wer);
		}
		else
		{
			Com_sprintf(text, size, "%s: Abstand halten, dranbleiben (%d Prozent)", t->titel, owle_ms / (t->zahl * 10));
		}
		return true;
	}
	return false;
}

// a duel of the daily life is over: r 1 = the enemy gives up, 2 = you are down (called from OWLB_DuellEnde)
void OWLE_DuellEnde(const int art, const int r)
{
	if (art == OWLE_DUELL_TAG)
	{
		if (owle_lauf >= 0)
		{
			OWLE_Fertig(r == 1);
		}
		return;
	}
	if (r == 1)
	{
		OW_Holonetz("^3DUELL:^7 Es ist vorbei. Sprich mit ihm (Benutzen) und entscheide.");
		return;
	}
	OWLE_Weg(owle_fang_ent);
	if (art == OWLE_DUELL_SUCHER)
	{
		OWLE_Setz("verdacht", 40);
		if (OWLE_Wert("leute") > 3)
		{
			OWLE_Setz("leute", OWLE_Wert("leute") - 1);
		}
		OW_Holonetz(va("^1ENTDECKT:^7 %s", OWLE_Satz("sucher_verloren")));
	}
	else
	{
		OWS_PutWert("lb_spur", 2);
		OW_Holonetz("^3AKTE:^7 Entwischt. Zwei der drei Spuren taugen noch. Die dritte musst du neu finden.");
	}
}

// OWQ_Finish: everything he does counts
void OWLE_QuestFertig(const char* name, const int ende)
{
	const int rolle = OWLE_Rolle();
	if (!rolle || rolle == OWLE_INQ)
	{
		return;
	}
	const bool eigene = !Q_stricmp(name, va("rm_%s7", owle_wort[rolle])) || !Q_stricmp(name, va("rm_%s8", owle_wort[rolle]));
	OWLE_Punkte(eigene ? 4 : 2);
	if (eigene)
	{
		return;
	}
	if (rolle == OWLE_JAEGER)
	{
		OWLE_Spur();
	}
	else if (rolle == OWLE_EXIL && ende == 0)
	{
		OWLE_Setz("leute", OWLE_Wert("leute") + 1);
	}
	else if (rolle == OWLE_SITH)
	{
		OWLE_Gunst("gunst", 1);
	}
}

const char* OWLE_DialogName(const int ent)
{
	if (ent < MAX_CLIENTS)
	{
		return nullptr;
	}
	if (ent == owle_fang_ent && OW_BesiegtEnt() == ent)
	{
		return owle_fang_art == OWLE_DUELL_FANG ? "lb_fang" : OWS_GetWert("lb_sucher_keth") ? "lb_keth" : "lb_sucher";
	}
	const owle_tat_t* t = owle_lauf >= 0 ? OWLE_Tat(owle_lauf) : nullptr;
	if (t && t->art == OWLE_REDE && ent == owle_ent)
	{
		return t->dialog;
	}
	if (OWLE_Rolle() == OWLE_KLON)
	{
		static const char* n[OWLE_TRUPP_MAX] = { "lb_kelle", "lb_muetze", "lb_zahl", "lb_flick" };
		for (int k = 0; k < OWLE_TRUPP_MAX; k++)
		{
			if (owle_trupp[k] == ent)
			{
				return n[k];
			}
		}
	}
	return nullptr;
}

// $ltitel $lstand $ltag $ltat1-4 $lakte $lnetz $ltext (l = length of the word)
const char* OWLE_Platzhalter(const char* p, int* l)
{
	auto ist = [&](const char* w)
	{
		*l = static_cast<int>(strlen(w));
		return !Q_stricmpn(p, w, *l);
	};
	if (!Q_stricmpn(p, "$ltat", 5) && p[5] >= '1' && p[5] <= '4')
	{
		*l = 6;
		const int i = p[5] - '1';
		const owle_tat_t* t = OWLE_Tat(i);
		return t ? va("%s: %s", owle_tageszeit[i], t->titel) : "";
	}
	if (ist("$ltitel"))
	{
		return owle_titel[OWLE_Rolle()][OWLE_Rang()];
	}
	if (ist("$lstand"))
	{
		return OWLE_Text();
	}
	if (ist("$ltag"))
	{
		return OWLE_Tagesplan();
	}
	if (ist("$lakte"))
	{
		const owle_akte_t* a = OWLE_Akte();
		const int n = OWS_GetWert("lb_spur");
		return !a ? "Keine Akte." : va("Gesucht: %s, %d Credits lebend. %s", a->name, a->lohn, n ? a->spur[n > 3 ? 2 : n - 1]
			: "Noch keine Spur. Auftraege, Tagespunkte und Leute, die gern reden, bringen welche.");
	}
	if (ist("$lnetz"))
	{
		static char t[300];
		t[0] = 0;
		for (int k = 1; k <= 3; k++)
		{
			Q_strcat(t, sizeof t, va("%s: %s. ", OWLE_FadenName(k), !OWS_GetWert(va("lb_faden%d", k)) ? "noch frei"
				: OWS_GetWert("lb_zuckt") == k ? "zuckt" : "haelt"));
		}
		return t;
	}
	if (ist("$ltext"))
	{
		return owle_text;
	}
	*l = 0;
	return nullptr;
}

// "braucht leben WORT": an, tag, inq, jedi|exil|klon|jaeger|sith, tat1-4, laeuft, bef_ROLLEN, rangN, m1, m2, trupp, truppda,
// zugriff, zuckt, fadenN, zuhause, still
int OWLE_Check(const char* w)
{
	const int rolle = OWLE_Rolle();
	if (!rolle || !owle_tats)
	{
		return 0;
	}
	if (!Q_stricmp(w, "an"))
	{
		return rolle != OWLE_INQ;
	}
	if (!Q_stricmp(w, "tag"))
	{
		return 1;
	}
	for (int r = 1; r < OWLE_ROLLEN; r++)
	{
		if (!Q_stricmp(w, owle_wort[r]))
		{
			return rolle == r;
		}
		if (!Q_stricmpn(w, "bef_", 4) && !Q_stricmpn(w + 4, owle_wort[r], static_cast<int>(strlen(owle_wort[r]))))
		{
			return rolle == r && OWLE_Naechster() == atoi(w + 4 + strlen(owle_wort[r]));
		}
	}
	if (!Q_stricmpn(w, "tat", 3))
	{
		const int i = atoi(w + 3) - 1;
		return owle_lauf < 0 && OWLE_Tat(i) && OWLE_Stand(i) == OWLE_OFFEN && OWU_Phase() >= i;
	}
	if (!Q_stricmp(w, "laeuft"))
	{
		return owle_lauf >= 0;
	}
	if (!Q_stricmpn(w, "rang", 4))
	{
		return OWLE_Rang() >= atoi(w + 4);
	}
	if (!Q_stricmp(w, "m1") || !Q_stricmp(w, "m2"))
	{
		const int nr = w[1] - '0';
		return OWLE_Rang() >= nr * 2 - 1 && !OWLE_Eigene(nr);
	}
	if (!Q_stricmp(w, "trupp"))
	{
		return OWLE_TruppZahl() > 0 && !owle_trupp_da;
	}
	if (!Q_stricmp(w, "truppda"))
	{
		return owle_trupp_da;
	}
	if (!Q_stricmp(w, "zugriff"))
	{
		return rolle == OWLE_JAEGER && OWS_GetWert("lb_spur") >= 3;
	}
	if (!Q_stricmp(w, "schuld"))
	{
		return rolle == OWLE_JAEGER && OWLE_Wert("schuld") > 0;
	}
	if (!Q_stricmpn(w, "zuckt", 5))
	{
		return w[5] ? OWS_GetWert("lb_zuckt") == atoi(w + 5) : OWS_GetWert("lb_zuckt") > 0;
	}
	if (!Q_stricmp(w, "zuhause"))
	{
		return OWLE_Zuhause();
	}
	return 0;
}

// "leben WORT [N]"
void OWLE_Befehl(const char* w, const char* arg, const int npc)
{
	const int rolle = OWLE_Rolle();
	const int n = atoi(arg);
	if (!rolle)
	{
		return;
	}
	if (!Q_stricmp(w, "los"))
	{
		OWLE_Los(n - 1);
	}
	else if (!Q_stricmp(w, "fertig"))
	{
		if (owle_lauf >= 0)
		{
			OWLE_Fertig(Q_stricmp(arg, "schlecht") != 0);
		}
	}
	else if (!Q_stricmp(w, "abbruch"))
	{
		OWLE_Abbruch("Gut, spaeter.");
	}
	else if (!Q_stricmp(w, "rang"))
	{
		const int r = OWLE_Naechster();
		if (r)
		{
			OWLE_Setz("rang", r);
			OW_Holonetz(va("^3NEUER RANG:^7 %s. %s", owle_titel[rolle][r], owle_vorteil[rolle][r]));
		}
	}
	else if (!Q_stricmp(w, "ruf"))
	{
		if (const char* nein = OWL_Laeuft() || OWL_AutorHier() ? nullptr : OWLE_GehtNicht())
		{
			OW_Holonetz(va("^3TRUPP:^7 %s", nein));
			return;
		}
		OWLE_TruppRuf();
	}
	else if (!Q_stricmp(w, "heim"))
	{
		OWLE_TruppHeim();
	}
	else if (!Q_stricmp(w, "punkte"))
	{
		OWLE_Punkte(n);
	}
	else if (!Q_stricmp(w, "verdacht"))
	{
		if (rolle == OWLE_EXIL)
		{
			OWLE_Verdacht(n);
		}
	}
	else if (!Q_stricmp(w, "leute"))
	{
		const int v = OWLE_Wert("leute") + n;
		OWLE_Setz("leute", v < 0 ? 0 : v);
	}
	else if (!Q_stricmp(w, "schuld"))
	{
		OWLE_Schuld(n);
	}
	else if (!Q_stricmp(w, "spur"))
	{
		OWLE_Spur();
	}
	else if (!Q_stricmp(w, "zugriff"))
	{
		OWLE_Zugriff();
	}
	else if (!Q_stricmp(w, "fang"))
	{
		OWLE_FangEnde(arg);
	}
	else if (!Q_stricmp(w, "sucher")) // tot, frei
	{
		const int e = owle_fang_ent;
		owle_fang_ent = -1;
		if (e < 0 || OW_BesiegtEnt() != e)
		{
			return;
		}
		const bool keth = OWS_GetWert("lb_sucher_keth") != 0;
		if (!Q_stricmp(arg, "tot"))
		{
			OWLE_Setz("verdacht", 25);
			if (keth)
			{
				OWS_PutWert("lauf_riv", 8); // the Inquisitor will miss him
			}
			OW_BesiegtAufstehen();
			G_Damage(&g_entities[e], &g_entities[0], &g_entities[0], vec3_origin, g_entities[e].currentOrigin, 9999, DAMAGE_NO_PROTECTION, MOD_UNKNOWN);
		}
		else
		{
			OWLE_Setz("verdacht", keth ? 0 : 35); // Keth writes another planet into his report
			OW_SendAway(e);
		}
	}
	else if (!Q_stricmp(w, "gunst") || !Q_stricmp(w, "geheim"))
	{
		if (rolle == OWLE_SITH)
		{
			OWLE_Gunst(w, n);
		}
	}
	else if (!Q_stricmp(w, "faden"))
	{
		if (n >= 1 && n <= 3)
		{
			OWS_PutWert(va("lb_faden%d", n), 1);
			OW_Holonetz(va("^3DAS NETZ:^7 Ein neuer Faden: %s.", OWLE_FadenName(n)));
		}
	}
	else if (!Q_stricmp(w, "halten")) // the thread is quiet again
	{
		OWS_PutWert("lb_zuckt", 0);
	}
	else if (!Q_stricmp(w, "kappen"))
	{
		const int k = OWS_GetWert("lb_zuckt");
		if (k)
		{
			OWS_PutWert(va("lb_faden%d", k), 0);
			OWS_PutWert("lb_zuckt", 0);
		}
	}
	else if (!Q_stricmp(w, "satz"))
	{
		Q_strncpyz(owle_text, OWLE_Satz(arg), sizeof owle_text);
	}
	else
	{
		gi.Printf(S_COLOR_YELLOW "[Leben] Unbekannter Befehl: leben %s\n", w);
	}
}

bool OWLE_Konsole(const char* cmd)
{
	if (Q_stricmp(cmd, "ow_leben"))
	{
		return false;
	}
	char a[24] = { 0 }, b[24] = { 0 };
	Q_strncpyz(a, gi.argc() > 1 ? gi.argv(1) : "", sizeof a);
	Q_strncpyz(b, gi.argc() > 2 ? gi.argv(2) : "", sizeof b);
	if (!Q_stricmp(a, "neu"))
	{
		OWLE_Planen();
	}
	else if (a[0])
	{
		OWLE_Befehl(a, b, -1);
	}
	gi.Printf("[Leben] %d Taten, %d Saetze, %d Akten geladen. Rolle: %s, Rang %d, Punkte %d, Tag %d\n%s\n", owle_tats, owle_saetze, owle_akten,
		owle_wort[OWLE_Rolle()], OWLE_Rang(), OWLE_Wert("pkt"), OWLE_Heute(), OWLE_Tagesplan());
	return true;
}
