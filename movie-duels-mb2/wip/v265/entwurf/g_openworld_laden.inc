// ======================================================================
// v2.65 LAEDEN, DIENSTE, GEGENSTAENDE (Paket 3 of Joel's whiteboards), part 1: shops and services.
// Included at the end of g_openworld.cpp, before g_openworld_sabacc.inc and g_openworld_dinge.inc. Data: openworld/laden.txt
//
// - PREISE: every good has its own price per map and day (wanted, scarce, too much of it). Morals, wanted stars, being a regular
//   and a good haggle change what a dealer asks. Only answers of shop dialogues that hand over goods are touched.
// - FEILSCHEN: a talk with patience and temper, once per dealer and day (dialogue la_feil).
// - ZUGREIFEN: a few seconds in which the dealer looks away. Whoever is seen pays for it (stars, a day without service).
// - LEHRER, TRESOR, SCHIFF, ARENA: what credits are good for besides weapons.
// Saved numbers: la_*. Dialogue: "laden WORT [N]", "braucht laden WORT", $la... Console: ow_laden
// ======================================================================

extern int OW_RufWort(const char* seite);
extern void OWD_Wechsel(const char* dialog, bool merken); // g_openworld_dialog.cpp
extern bool OWD_DialogObjekt(int ent, const char* name);
extern void OWD_Feedback2(const char* text);

namespace
{
	struct owla_laden_t
	{
		char dialog[24], wort[16];
		bool illegal;
		int wache; // how attentive he is, 0..3
	};
	struct owla_zeile_t // a good on the shelf, an offer of the day, loot of a crate
	{
		char art, wort[16]; // r regal, a angebot, b beute
		int preis;
		char cmds[120];
		char text[140];
	};
	struct owla_lehre_t
	{
		char wort[16], typen[96];
		int preis, hp;
		char name[40], text[200];
	};
	struct owla_kaempfer_t
	{
		char typen[96];
		int hp, lohn;
		char name[40], text[200];
	};
	struct owla_satz_t
	{
		char wort[24], text[260];
	};
	constexpr int OWLA_LAEDEN = 24, OWLA_ZEILEN = 128, OWLA_LEHREN = 8, OWLA_KAEMPFER = 8, OWLA_SAETZE = 160, OWLA_WAREN = 24;
	constexpr int OWLA_DUELL_LEHRE = 16; // owe_duell_art
	constexpr int OWLA_DUELL_ARENA = 17;
	owla_laden_t owla_laden[OWLA_LAEDEN];
	owla_zeile_t owla_zeile[OWLA_ZEILEN];
	owla_lehre_t owla_lehre[OWLA_LEHREN];
	owla_kaempfer_t owla_kaempfer[OWLA_KAEMPFER];
	owla_satz_t owla_satz[OWLA_SAETZE];
	char owla_ware[OWLA_WAREN][32];
	int owla_nl = 0, owla_nz = 0, owla_nle = 0, owla_nk = 0, owla_ns = 0, owla_nw = 0;

	int owla_next = 0;
	int owla_seit = 0;
	char owla_text[520] = { 0 };      // $latext
	int owla_duell_ent = -1;
	int owla_duell_nr = -1;           // lesson or fighter
	int owla_wette = 0;
	bool owla_taste = false;          // Use is held
	int owla_dunkel_bis = 0;          // the power module is off
	int owla_verlust_um = 0;

	// ---- the theft that runs ----
	int owla_klau_ent = -1;           // the dealer, -1 = none
	int owla_klau_laden = -1;
	int owla_klau_bis = 0, owla_klau_wechsel = 0, owla_klau_ms = 0, owla_klau_gesehen = 0;
	bool owla_klau_sieht = true;

	// ---- small helpers ----
	int OWLA_Tag() // the shops change at six in the morning
	{
		const int m = OWU_Gesamt() - 360;
		return m < 0 ? 1 : m / 1440 + 2;
	}

	unsigned OWLA_Hash(const char* a, const char* b, const int n)
	{
		unsigned h = 2166136261u;
		for (const char* w : { a, b })
		{
			for (const char* c = w; *c; c++)
			{
				h = (h ^ static_cast<unsigned>(*c >= 'A' && *c <= 'Z' ? *c + 32 : *c)) * 16777619u;
			}
			h = (h ^ 31u) * 16777619u;
		}
		h = (h ^ static_cast<unsigned>(n)) * 16777619u;
		h ^= h >> 15;
		h *= 2246822519u;
		return h ^ h >> 13;
	}

	int OWLA_Credits()
	{
		return gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer;
	}

	void OWLA_Zahle(const int n) // + = he gets money
	{
		const int c = OWLA_Credits() + n;
		gi.cvar_set("ow_credits", va("%d", c < 0 ? 0 : c));
		OWD_Feedback2(va("%+d Credits", n));
	}

	bool OWLA_Kann(const int n)
	{
		if (OWLA_Credits() >= n)
		{
			return true;
		}
		OWD_Feedback2(va("%d Credits noetig", n));
		return false;
	}

	int OWLA_Moral()
	{
		return gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer;
	}

	const char* OWLA_Satz(const char* wort)
	{
		int n = 0;
		const char* t = "";
		for (int i = 0; i < owla_ns; i++)
		{
			if (!Q_stricmp(owla_satz[i].wort, wort) && Q_irand(1, ++n) == 1)
			{
				t = owla_satz[i].text;
			}
		}
		return t;
	}

	// the line of a kind for today, the same all day long. art, wort: which list, salz: which place
	const owla_zeile_t* OWLA_Wahl(const char art, const char* wort, const int n)
	{
		int k = 0;
		for (int i = 0; i < owla_nz; i++)
		{
			k += owla_zeile[i].art == art && !Q_stricmp(owla_zeile[i].wort, wort) ? 1 : 0;
		}
		if (!k)
		{
			return nullptr;
		}
		k = n % k;
		for (int i = 0; i < owla_nz; i++)
		{
			if (owla_zeile[i].art == art && !Q_stricmp(owla_zeile[i].wort, wort) && k-- == 0)
			{
				return &owla_zeile[i];
			}
		}
		return nullptr;
	}

	void OWLA_Gib(const owla_zeile_t* z, const char* kopf)
	{
		if (!z)
		{
			return;
		}
		OW_RunCommandString(z->cmds, -1);
		OW_Holonetz(va("^3%s:^7 %s", kopf, z->text));
	}

	int OWLA_LadenNr(const char* dialog)
	{
		for (int i = 0; i < owla_nl; i++)
		{
			if (!Q_stricmp(owla_laden[i].dialog, dialog))
			{
				return i;
			}
		}
		return -1;
	}

	// ------------------------------------------------------------------
	// openworld/laden.txt
	// ------------------------------------------------------------------
	void OWDI_Zeile(const char* w, const char* rest); // g_openworld_dinge.inc: objekt, fracht

	// "KOPF | A | B": cuts the line at the bars
	int OWLA_Teile(char* z, char* teil[4])
	{
		int n = 0;
		for (char* p = z; p && n < 4;)
		{
			char* bar = strchr(p, '|');
			if (bar)
			{
				*bar = 0;
			}
			while (*p == ' ')
			{
				p++;
			}
			char* e = p + strlen(p);
			while (e > p && e[-1] == ' ')
			{
				*--e = 0;
			}
			teil[n++] = p;
			p = bar ? bar + 1 : nullptr;
		}
		return n;
	}

	void OWLA_Zeile(char* z)
	{
		char w[16] = { 0 };
		sscanf(z, "%15s", w);
		char* rest = z + strlen(w);
		while (*rest == ' ')
		{
			rest++;
		}
		if (!Q_stricmp(w, "satz"))
		{
			if (owla_ns < OWLA_SAETZE)
			{
				owla_satz_t& s = owla_satz[owla_ns++];
				sscanf(rest, "%23s", s.wort);
				Q_strncpyz(s.text, OWRL_Nach(rest, 1), sizeof s.text);
			}
			return;
		}
		if (!Q_stricmp(w, "objekt") || !Q_stricmp(w, "fracht"))
		{
			OWDI_Zeile(w, rest);
			return;
		}
		if (!Q_stricmp(w, "waren"))
		{
			for (char* t = strtok(rest, " "); t && owla_nw < OWLA_WAREN; t = strtok(nullptr, " "))
			{
				Q_strncpyz(owla_ware[owla_nw++], t, sizeof owla_ware[0]);
			}
			return;
		}
		if (!Q_stricmp(w, "laden") && owla_nl < OWLA_LAEDEN)
		{
			// laden DIALOG WORT legal|illegal WACHE
			owla_laden_t& l = owla_laden[owla_nl];
			char a[16] = { 0 };
			if (sscanf(rest, "%23s %15s %15s %d", l.dialog, l.wort, a, &l.wache) == 4)
			{
				l.illegal = !Q_stricmp(a, "illegal");
				owla_nl++;
			}
			return;
		}
		char* t[4] = {};
		const int n = OWLA_Teile(rest, t);
		const char art = !Q_stricmp(w, "regal") ? 'r' : !Q_stricmp(w, "angebot") ? 'a' : !Q_stricmp(w, "beute") ? 'b' : 0;
		if (art && n >= 3 && owla_nz < OWLA_ZEILEN)
		{
			// regal WORT | cmds | Text   angebot WORT PREIS | cmds | Text   beute WORT | cmds | Text
			owla_zeile_t& e = owla_zeile[owla_nz++];
			memset(&e, 0, sizeof e);
			e.art = art;
			sscanf(t[0], "%15s %d", e.wort, &e.preis);
			Q_strncpyz(e.cmds, t[1], sizeof e.cmds);
			Q_strncpyz(e.text, t[2], sizeof e.text);
			return;
		}
		if (!Q_stricmp(w, "lehre") && n >= 3 && owla_nle < OWLA_LEHREN)
		{
			// lehre WORT PREIS HP TYPEN | Name | Text
			owla_lehre_t& e = owla_lehre[owla_nle++];
			sscanf(t[0], "%15s %d %d %95s", e.wort, &e.preis, &e.hp, e.typen);
			Q_strncpyz(e.name, t[1], sizeof e.name);
			Q_strncpyz(e.text, t[2], sizeof e.text);
			return;
		}
		if (!Q_stricmp(w, "kaempfer") && n >= 3 && owla_nk < OWLA_KAEMPFER)
		{
			// kaempfer HP LOHN TYPEN | Name | Text
			owla_kaempfer_t& e = owla_kaempfer[owla_nk++];
			sscanf(t[0], "%d %d %95s", &e.hp, &e.lohn, e.typen);
			Q_strncpyz(e.name, t[1], sizeof e.name);
			Q_strncpyz(e.text, t[2], sizeof e.text);
			return;
		}
		gi.Printf(S_COLOR_YELLOW "[Laden] Zeile nicht verstanden: %s\n", z);
	}

	void OWLA_Lade()
	{
		if (owla_nl)
		{
			return;
		}
		char* buf = nullptr;
		if (gi.FS_ReadFile("openworld/laden.txt", reinterpret_cast<void**>(&buf)) <= 0 || !buf)
		{
			return;
		}
		for (const char* p = buf; *p;)
		{
			char z[600];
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
				OWLA_Zeile(z);
			}
		}
		gi.FS_FreeFile(buf);
	}

	// ------------------------------------------------------------------
	// Prices
	// ------------------------------------------------------------------
	const char* OWLA_WareText(const int p)
	{
		return p >= 40 ? "heiss begehrt" : p >= 20 ? "gesucht" : p <= -15 ? "im Ueberfluss" : "normal";
	}

	// what this good is worth here today, percent on top
	int OWLA_WarePreis(const char* ware)
	{
		if (!ware[0])
		{
			return 0;
		}
		const int h = static_cast<int>(OWLA_Hash(level.mapname, ware, OWLA_Tag()) % 100u);
		return h < 8 ? 40 : h < 20 ? 20 : h > 84 ? -20 : 0;
	}

	bool OWLA_HeuteWert(const char* was, const int laden) // a number that is forgotten the next morning (tag * 100 + N)
	{
		return OWS_GetWert(va("la_%s_%s", was, owla_laden[laden].wort)) / 100 == OWLA_Tag();
	}

	int OWLA_Heute(const char* was, const int laden)
	{
		return OWLA_HeuteWert(was, laden) ? OWS_GetWert(va("la_%s_%s", was, owla_laden[laden].wort)) % 100 : 0;
	}

	void OWLA_SetzHeute(const char* was, const int laden, const int n)
	{
		OWS_PutWert(va("la_%s_%s", was, owla_laden[laden].wort), OWLA_Tag() * 100 + n);
	}

	// percent of the normal price this dealer asks from you. warum (may be null): the reasons
	int OWLA_Faktor(const int laden, char* warum, const int size)
	{
		const owla_laden_t& l = owla_laden[laden];
		int f = 100;
		auto dazu = [&](const int n, const char* grund)
		{
			if (!n)
			{
				return;
			}
			f += n;
			if (warum)
			{
				Q_strcat(warum, size, warum[0] ? ", " : "");
				Q_strcat(warum, size, grund);
			}
		};
		const int moral = OWLA_Moral(), st = OW_Sterne();
		dazu(moral >= 40 ? l.illegal ? 5 : -5 : 0, l.illegal ? "zu anstaendig fuer diesen Ort" : "guter Ruf");
		dazu(moral <= -40 ? l.illegal ? -5 : 8 : 0, l.illegal ? "man kennt deine Art" : "man traut dir nicht");
		dazu(st > 0 ? st * (l.illegal ? 5 : 10) : 0, "du wirst gesucht");
		if (!l.illegal && OW_FraktionIs("inquisitor"))
		{
			dazu(-10, "Angst");
		}
		if (l.illegal)
		{
			const int r = OW_RufWort("hutten") / 10;
			dazu(r > 0 ? -(r > 8 ? 8 : r) : r < -8 ? 8 : -r, r > 0 ? "Freund der Hutten" : "Aerger mit den Hutten");
		}
		const int k = OWS_GetWert(va("la_k_%s", l.wort)) / 3;
		dazu(-(k > 10 ? 10 : k), "Stammkunde");
		dazu(OWS_GetWert("la_l_zunge") ? -4 : 0, "Haendlerzunge");
		if (OWLA_HeuteWert("f", laden))
		{
			const int g = OWLA_Heute("f", laden); // 50 + percent
			dazu(50 - g, g > 50 ? "gut gefeilscht" : "beleidigt");
		}
		return f < 78 ? 78 : f > 160 ? 160 : f;
	}

	// "NAME" of the good that changes hands in these commands
	void OWLA_WareVon(const char* cmds, char* out, const int size)
	{
		out[0] = 0;
		for (const char* w : { "nimm ", "item ", "waffe " })
		{
			const char* c = Q_stristr(cmds, w);
			if (c && (c == cmds || c[-1] == ' ' || c[-1] == ';'))
			{
				c += strlen(w);
				int n = 0;
				while (c[n] && c[n] != ' ' && c[n] != ';' && n < size - 1)
				{
					out[n] = c[n];
					n++;
				}
				out[n] = 0;
				return;
			}
		}
	}
}

bool OW_FraktionIs(const char* w);

// OWD_BuildEffective: the answer of a shop gets today's price
void OWLA_Preis(const char* rolle, char* text, const int ts, char* cmds, const int cs)
{
	const int l = OWLA_LadenNr(rolle);
	if (l < 0)
	{
		return;
	}
	char ware[32];
	OWLA_WareVon(cmds, ware, sizeof ware);
	const bool kauf = Q_stristr(cmds, "credits -") != nullptr;
	char* c = const_cast<char*>(Q_stristr(cmds, kauf ? "credits -" : "credits +"));
	if (!c || (!ware[0] && !Q_stristr(cmds, "laden schild")))
	{
		return;
	}
	c += 9;
	const int alt = atoi(c);
	if (alt < 4)
	{
		return;
	}
	const int p = 100 + OWLA_WarePreis(ware);
	const int neu = kauf ? (alt * p / 100 * OWLA_Faktor(l, nullptr, 0) + 99) / 100 : alt * p / 100;
	if (neu == alt || neu < 1)
	{
		return;
	}
	auto tausche = [neu](char* ab, char* anfang, const int size) // the number at "ab" becomes "neu"
	{
		const char* nach = ab;
		while (*nach >= '0' && *nach <= '9')
		{
			nach++;
		}
		char rest[400];
		Q_strncpyz(rest, nach, sizeof rest);
		*ab = 0;
		Q_strcat(anfang, size, va("%d", neu));
		Q_strcat(anfang, size, rest);
	};
	tausche(c, cmds, cs);
	for (char* t = strchr(text, '('); t; t = strchr(t + 1, '('))
	{
		if (atoi(t + 1) == alt && Q_stristr(t, "Credits"))
		{
			tausche(t + 1, text, ts);
			if (p != 100)
			{
				char* zu = strchr(t, ')');
				if (zu && static_cast<int>(strlen(text)) < ts - 24)
				{
					char rest[80];
					Q_strncpyz(rest, zu, sizeof rest);
					*zu = 0;
					Q_strcat(text, ts, va(", %s%s", OWLA_WareText(p - 100), rest));
				}
			}
			break;
		}
	}
}

// OWD_Run: he has bought or sold something here
void OWLA_Gehandelt(const char* rolle, const char* cmds)
{
	const int l = OWLA_LadenNr(rolle);
	char ware[32];
	OWLA_WareVon(cmds, ware, sizeof ware);
	if (l >= 0 && ware[0] && Q_stristr(cmds, "credits "))
	{
		const char* k = va("la_k_%s", owla_laden[l].wort);
		char key[32];
		Q_strncpyz(key, k, sizeof key);
		const int n = OWS_GetWert(key) + 1;
		OWS_PutWert(key, n);
		if (n == 9)
		{
			OW_Holonetz("^3STAMMKUNDE:^7 Hier kennt man dich inzwischen. Je oefter du handelst, desto besser wird dein Preis.");
		}
	}
}

namespace
{
	// ------------------------------------------------------------------
	// Taking what is not yours
	// ------------------------------------------------------------------
	bool OWLA_Blick(const gentity_t* e, const vec3_t ziel, const float weite, const float winkel) // e looks at this place
	{
		vec3_t d, fwd;
		VectorSubtract(ziel, e->currentOrigin, d);
		if (VectorLength(d) > weite)
		{
			return false;
		}
		d[2] = 0;
		VectorNormalize(d);
		const vec3_t ya = { 0, e->client->renderInfo.eyeAngles[YAW] ? e->client->renderInfo.eyeAngles[YAW] : e->currentAngles[YAW], 0 };
		AngleVectors(ya, fwd, nullptr, nullptr);
		return DotProduct(d, fwd) >= winkel;
	}

	// who sees the player doing something he should not do? -1 = nobody. auge: only soldiers, guards and dealers care about small things
	int OWLA_Zeuge(const int ausser)
	{
		const gentity_t* pl = &g_entities[0];
		float weite = OWU_Phase() == 3 ? 330.0f : 520.0f;
		weite *= OWS_GetWert("la_l_sohle") ? 0.75f : 1.0f;
		weite *= level.time < owla_dunkel_bis ? 0.4f : 1.0f;
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (i == ausser || !e->inuse || !e->client || !e->NPC || e->health <= 0 || !OW_IsOurs(e) || ow_kadett[i] || ow_begl_slot[i] ||
				OW_HoloIs(i) || OWES_Tot(i) || e->client->ps.legsAnim == BOTH_SLEEP1 || (e->client->leader == pl))
			{
				continue;
			}
			const bool wache = ow_role_of[i] == OW_WACHE || ow_role_of[i] == OW_TRUPP;
			if (OWLA_Blick(e, pl->currentOrigin, wache ? weite : weite * 0.6f, wache ? 0.35f : 0.6f) && OW_PlayerCanSee(pl, e->currentOrigin))
			{
				return i;
			}
		}
		return -1;
	}

	void OWLA_Erwischt(const char* wer)
	{
		OW_FahndungDialog(100);
		OW_Holonetz(va("^1ERWISCHT!^7 %s hat alles gesehen. %s", wer && wer[0] ? wer : "Jemand", OWLA_Satz("erwischt")));
	}

	void OWLA_KlauEnde(const char* text)
	{
		owla_klau_ent = -1;
		if (text)
		{
			OW_Holonetz(text);
		}
	}

	void OWLA_KlauStart(const int npc)
	{
		const int l = npc >= MAX_CLIENTS && OWES_DialogName(npc) ? OWLA_LadenNr(OWES_DialogName(npc)) : -1;
		if (l < 0)
		{
			return;
		}
		owla_klau_ent = npc;
		owla_klau_laden = l;
		owla_klau_bis = level.time + 30000;
		owla_klau_wechsel = level.time + 1500;
		owla_klau_ms = owla_klau_gesehen = 0;
		owla_klau_sieht = true;
		OW_Holonetz("^3GELEGENHEIT:^7 Bleib in der Naehe. Halte BENUTZEN gedrueckt, solange er nicht hinsieht. Lass sofort los, wenn er sich umdreht.");
	}

	void OWLA_KlauFrame(const gentity_t* pl, const int dt)
	{
		gentity_t* e = &g_entities[owla_klau_ent];
		if (!e->inuse || !e->client || e->health <= 0 || pl->enemy || e->enemy || level.time > owla_klau_bis ||
			Distance(e->currentOrigin, pl->currentOrigin) > 260.0f)
		{
			OWLA_KlauEnde("^3GELEGENHEIT:^7 Vorbei. Vielleicht ist es besser so.");
			return;
		}
		const owla_laden_t& l = owla_laden[owla_klau_laden];
		if (level.time >= owla_klau_wechsel)
		{
			owla_klau_sieht = !owla_klau_sieht;
			const int heute = OWLA_Heute("d", owla_klau_laden);
			// the more you have taken today, the shorter he looks away
			int ms = owla_klau_sieht ? Q_irand(1500, 3000) : Q_irand(2600, 4200) - 350 * l.wache - 450 * heute;
			ms = ms < 1100 ? 1100 : ms;
			owla_klau_wechsel = level.time + ms;
			NPC_SetLookTarget(e, owla_klau_sieht ? 0 : ENTITYNUM_NONE, level.time + ms);
			if (!owla_klau_sieht && e->client->ps.torsoAnimTimer <= 0)
			{
				NPC_SetAnim(e, SETANIM_TORSO, BOTH_TALKGESTURE2, SETANIM_FLAG_NORMAL, 200);
			}
		}
		const int z = OWLA_Zeuge(owla_klau_ent);
		const bool gesehen = owla_klau_sieht || z >= 0;
		static int anzeige = 0;
		if (level.time > anzeige || anzeige > level.time + 1000)
		{
			anzeige = level.time + 350;
			gi.SendServerCommand(0, va("cp \"%s\n%s\"", owla_klau_sieht ? "^1Er sieht dich an" : z >= 0 ? va("^1%s sieht dich",
				g_entities[z].fullName ? g_entities[z].fullName : "Jemand") : "^2Keiner sieht her", owla_klau_ms > 0 ? va("%d Prozent",
				owla_klau_ms * 100 / 2600) : " "));
		}
		if (!owla_taste)
		{
			owla_klau_gesehen = 0;
			return;
		}
		if (gesehen)
		{
			owla_klau_gesehen += dt;
			if (owla_klau_gesehen > 650) // a short moment to let go
			{
				OWLA_SetzHeute("v", owla_klau_laden, 1);
				OWLA_Erwischt(owla_klau_sieht ? e->fullName : g_entities[z].fullName);
				OWLA_KlauEnde(nullptr);
			}
			return;
		}
		owla_klau_gesehen = 0;
		owla_klau_ms += dt;
		if (owla_klau_ms >= 2600)
		{
			const int n = OWLA_Heute("d", owla_klau_laden) + 1;
			OWLA_SetzHeute("d", owla_klau_laden, n);
			OWS_PutWert("la_diebe", OWS_GetWert("la_diebe") + 1);
			OWLA_Gib(OWLA_Wahl('r', l.wort, Q_irand(0, 999)), "EINGESTECKT");
			OW_RunCommandString("moral -1", -1);
			OWLA_KlauEnde(nullptr);
		}
	}

	// ------------------------------------------------------------------
	// Teacher and arena: duels that hurt only the pride
	// ------------------------------------------------------------------
	int OWLA_Duell(const char* typen, const char* name, const int hp, const int art)
	{
		if (const char* nein = OWRL_GehtNicht())
		{
			OW_Holonetz(va("^3DUELL:^7 %s", nein));
			return -1;
		}
		const int n = OW_DuellStart(nullptr, OW_Aufloesen(typen), hp, 25, false);
		if (n < 0)
		{
			OW_Holonetz("^3DUELL:^7 Hier ist zu wenig Platz. Versuch es an einem groesseren Ort.");
			return -1;
		}
		ow_duell_phase = 3;
		g_entities[n].flags |= FL_UNDYING;
		g_entities[n].fullName = G_NewString(name);
		OWLB_DuellArt(art);
		owla_duell_ent = n;
		return n;
	}

	int OWLA_LehreNr(const char* w)
	{
		for (int i = 0; i < owla_nle; i++)
		{
			if (!Q_stricmp(owla_lehre[i].wort, w))
			{
				return i;
			}
		}
		return -1;
	}

	int OWLA_Stufe() // the next fighter of the arena
	{
		const int s = OWS_GetWert("la_arena");
		return s < 0 ? 0 : s >= owla_nk ? owla_nk - 1 : s;
	}
}

// from OWE_StoryFrame: art 16 lesson, 17 arena; r 1 = he gives up, 2 = you are down
void OWLA_DuellEnde(const int art, const int r)
{
	const int nr = owla_duell_nr;
	OWRL_Weg(owla_duell_ent);
	owla_duell_nr = -1;
	if (nr < 0)
	{
		return;
	}
	if (art == OWLA_DUELL_LEHRE && nr < owla_nle)
	{
		const owla_lehre_t& e = owla_lehre[nr];
		if (r == 1)
		{
			OWS_PutWert(va("la_l_%s", e.wort), 1);
			OW_Holonetz(va("^2GELERNT:^7 %s", e.text));
		}
		else
		{
			OWS_PutWert("la_offen", nr + 1);
			OW_Holonetz("^3LEHRER:^7 Noch nicht. Bezahlt ist bezahlt: Komm wieder, dann versuchen wir es noch einmal, ohne neue Credits.");
		}
		return;
	}
	if (art != OWLA_DUELL_ARENA || nr >= owla_nk)
	{
		return;
	}
	const owla_kaempfer_t& e = owla_kaempfer[nr];
	const int wette = owla_wette;
	owla_wette = 0;
	if (r != 1)
	{
		OW_Holonetz(va("^3ARENA:^7 %s hebt die Arme, und die Menge jubelt nicht fuer dich.%s", e.name, wette ? va(" Deine %d Credits sind weg.", wette) : ""));
		return;
	}
	const bool neu = OWS_GetWert("la_arena") == nr;
	const int lohn = neu ? e.lohn : e.lohn / 3;
	OWLA_Zahle(lohn + wette * 2);
	if (neu)
	{
		OWS_PutWert("la_arena", nr + 1);
		OWRL_Punkte(1);
	}
	OW_Holonetz(va("^2ARENA:^7 %s ist geschlagen. +%d Credits.%s", e.name, lohn + wette * 2, !neu ? "" : nr + 1 >= owla_nk
		? " Es gibt niemanden mehr ueber dir. Man nennt dich jetzt den Champion." : va(" Als Naechstes wartet %s.", owla_kaempfer[nr + 1].name)));
}

// ----------------------------------------------------------------------
// The purse
// ----------------------------------------------------------------------
// OWC_Toedlich, only outside of missions: he falls. true = he gets up again (Zweiter Atem)
bool OWLA_ZweiterAtem(gentity_t* pl)
{
	if (!OWS_GetWert("la_l_atem") || OWS_GetWert("la_atem_tag") == OWLA_Tag())
	{
		return false;
	}
	OWS_PutWert("la_atem_tag", OWLA_Tag());
	const int hp = pl->client->ps.stats[STAT_MAX_HEALTH] / 2;
	pl->health = pl->client->ps.stats[STAT_HEALTH] = hp > 1 ? hp : 50;
	OW_Holonetz("^2ZWEITER ATEM:^7 Du haettest liegen bleiben koennen. Einmal am Tag tust du es nicht.");
	return true;
}

void OWLA_Gefallen()
{
	int n = OWLA_Credits() / 10;
	n = n > 300 ? 300 : n;
	n = OWS_GetWert("la_schiff_medi") ? n / 2 : n;
	if (n < 5)
	{
		return;
	}
	gi.cvar_set("ow_credits", va("%d", OWLA_Credits() - n));
	OWS_PutWert("la_verlust", n);
}

// G_Damage: what the player has learned
int OWLA_Schaden(const gentity_t* targ, const gentity_t* attacker, const int damage)
{
	if (!targ || targ->s.number != 0 || damage < 4 || !attacker || attacker == targ || !attacker->client)
	{
		return damage;
	}
	int p = 0;
	p += OWS_GetWert("la_l_haut") ? 10 : 0;
	p += OWS_GetWert("la_segen") == OWLA_Tag() ? 5 : 0;
	p += OWS_GetWert("la_rast") == OWLA_Tag() ? 5 : 0;
	return damage - damage * p / 100;
}

// the smugglers' compartment and the false code (g_openworld_landung.inc)
int OWLA_Hitze(const int chance)
{
	int c = chance;
	c -= OWS_GetWert("la_schiff_fach") ? c * 4 / 10 : 0;
	c -= OWS_GetWert("la_schiff_code") ? c * 3 / 10 : 0;
	return c;
}

namespace
{
	const char* OWLA_Koennen()
	{
		static char t[300];
		t[0] = 0;
		for (int i = 0; i < owla_nle; i++)
		{
			if (OWS_GetWert(va("la_l_%s", owla_lehre[i].wort)))
			{
				Q_strcat(t, sizeof t, t[0] ? ", " : "Du kannst: ");
				Q_strcat(t, sizeof t, owla_lehre[i].name);
			}
		}
		Q_strcat(t, sizeof t, t[0] ? "." : "Du hast bei mir noch nichts gelernt.");
		return t;
	}

	const char* OWLA_Markt() // what this place pays well today
	{
		static char t[300];
		char gut[160] = { 0 }, voll[120] = { 0 };
		for (int i = 0; i < owla_nw; i++)
		{
			const int p = OWLA_WarePreis(owla_ware[i]);
			char* z = p > 0 ? gut : p < 0 ? voll : nullptr;
			if (z)
			{
				Q_strcat(z, p > 0 ? sizeof gut : sizeof voll, z[0] ? ", " : "");
				Q_strcat(z, p > 0 ? sizeof gut : sizeof voll, va("%s (%+d)", owla_ware[i], p));
			}
		}
		Com_sprintf(t, sizeof t, "Gesucht: %s. Zu viel davon: %s.", gut[0] ? gut : "heute nichts", voll[0] ? voll : "nichts");
		return t;
	}
}

#include "g_openworld_sabacc.inc" // v2.65 haggling and Sabacc
#include "g_openworld_dinge.inc"  // v2.65 things that stand around, freight

// $la...: latext, lamarkt, lapreis, laangebot, lakoennen, lagegner, lakonto, lafeil, lasab, laauftrag, laschiff
const char* OWLA_Platzhalter(const char* p, int* l, const int npc)
{
	auto ist = [&](const char* w)
	{
		*l = static_cast<int>(strlen(w));
		return !Q_stricmpn(p, w, *l);
	};
	if (Q_stricmpn(p, "$la", 3))
	{
		*l = 0;
		return nullptr;
	}
	if (ist("$lamarkt"))
	{
		return OWLA_Markt();
	}
	if (ist("$lakoennen"))
	{
		return OWLA_Koennen();
	}
	if (ist("$lakonto"))
	{
		return va("%d", OWS_GetWert("la_konto"));
	}
	if (ist("$lafeil"))
	{
		return OWLA_FeilText();
	}
	if (ist("$lasab"))
	{
		return OWSA_Text();
	}
	if (ist("$laauftrag"))
	{
		return OWDI_Angebot();
	}
	if (ist("$latext"))
	{
		return owla_text;
	}
	if (ist("$lagegner"))
	{
		if (!owla_nk)
		{
			return "niemand";
		}
		const owla_kaempfer_t& e = owla_kaempfer[OWLA_Stufe()];
		return OWS_GetWert("la_arena") >= owla_nk ? va("%s will eine Revanche. Du bist der Champion.", e.name)
			: va("Kampf %d von %d: %s. %s Preisgeld %d.", OWLA_Stufe() + 1, owla_nk, e.name, e.text, e.lohn);
	}
	if (ist("$laschiff"))
	{
		static char t[200];
		Com_sprintf(t, sizeof t, "Geheimfach: %s. Falscher Kenncode: %s. Medibucht mit Bergungsvertrag: %s.", OWS_GetWert("la_schiff_fach") ? "eingebaut"
			: "fehlt", OWS_GetWert("la_schiff_code") ? "eingebaut" : "fehlt", OWS_GetWert("la_schiff_medi") ? "eingebaut" : "fehlt");
		return t;
	}
	const char* d = npc >= MAX_CLIENTS && npc < MAX_GENTITIES && g_entities[npc].client ? OWES_DialogName(npc) : nullptr;
	const int n = d ? OWLA_LadenNr(d) : -1;
	if (ist("$lapreis"))
	{
		char g[200] = { 0 };
		const int f = n >= 0 ? OWLA_Faktor(n, g, sizeof g) : 100;
		return f == 100 ? "Fuer dich gilt der normale Preis." : va("Fuer dich heute %d Prozent %s normal (%s).", f < 100 ? 100 - f : f - 100,
			f < 100 ? "unter" : "ueber", g);
	}
	if (ist("$laangebot"))
	{
		const owla_zeile_t* z = n >= 0 ? OWLA_Wahl('a', owla_laden[n].wort, static_cast<int>(OWLA_Hash(level.mapname, owla_laden[n].wort, OWLA_Tag()) % 97u)) : nullptr;
		return z ? va("%s (%d Credits)", z->text, z->preis) : "";
	}
	*l = 0;
	return nullptr;
}

// "braucht laden WORT"
int OWLA_Check(const char* w, const int npc)
{
	const char* d = npc >= MAX_CLIENTS && npc < MAX_GENTITIES && g_entities[npc].client ? OWES_DialogName(npc) : nullptr;
	const int n = d ? OWLA_LadenNr(d) : -1;
	if (!Q_stricmp(w, "angebot")) // not taken yet
	{
		return n >= 0 && !OWLA_HeuteWert("a", n) && OWLA_Wahl('a', owla_laden[n].wort, 0);
	}
	if (!Q_stricmp(w, "feilschen"))
	{
		return n >= 0 && !OWLA_HeuteWert("f", n);
	}
	if (!Q_stricmp(w, "verboten")) // caught here today
	{
		return n >= 0 && OWLA_HeuteWert("v", n);
	}
	if (!Q_stricmp(w, "klau"))
	{
		return n >= 0 && !OWLA_HeuteWert("v", n) && OWLA_Heute("d", n) < 3 && OWLA_Wahl('r', owla_laden[n].wort, 0) && !OWL_Laeuft();
	}
	if (!Q_stricmpn(w, "kann_", 5))
	{
		return OWS_GetWert(va("la_l_%s", w + 5)) > 0;
	}
	if (!Q_stricmp(w, "lehre_offen"))
	{
		return OWS_GetWert("la_offen") > 0;
	}
	if (!Q_stricmpn(w, "schiff_", 7))
	{
		return OWS_GetWert(va("la_%s", w)) > 0;
	}
	if (!Q_stricmp(w, "sterne"))
	{
		return OW_Sterne() > 0;
	}
	if (!Q_stricmp(w, "wette"))
	{
		return owla_wette > 0;
	}
	if (!Q_stricmpn(w, "feil", 4))
	{
		return OWLA_FeilCheck(w + 4);
	}
	if (!Q_stricmpn(w, "sab_", 4))
	{
		return OWSA_Check(w + 4);
	}
	return OWDI_Check(w);
}

// "laden WORT [ARG]"
void OWLA_Befehl(const char* w, const char* arg, const int npc)
{
	gentity_t* pl = &g_entities[0];
	const char* d = npc >= MAX_CLIENTS && npc < MAX_GENTITIES && g_entities[npc].client ? OWES_DialogName(npc) : nullptr;
	const int n = d ? OWLA_LadenNr(d) : -1;
	const int zahl = atoi(arg);
	if (!Q_stricmp(w, "wechsel"))
	{
		OWD_Wechsel(arg, true);
	}
	else if (!Q_stricmp(w, "zurueck"))
	{
		OWD_Wechsel("", false);
	}
	else if (!Q_stricmp(w, "feilschen"))
	{
		if (n >= 0)
		{
			OWLA_FeilStart(n, npc);
			OWD_Wechsel("la_feil", true);
		}
	}
	else if (!Q_stricmp(w, "feil"))
	{
		OWLA_FeilZug(arg);
	}
	else if (!Q_stricmp(w, "sabacc"))
	{
		OWSA_Zug(arg, npc);
	}
	else if (!Q_stricmp(w, "angebot"))
	{
		const owla_zeile_t* z = n >= 0 ? OWLA_Wahl('a', owla_laden[n].wort, static_cast<int>(OWLA_Hash(level.mapname, owla_laden[n].wort, OWLA_Tag()) % 97u)) : nullptr;
		if (z && OWLA_Kann(z->preis))
		{
			OWLA_Zahle(-z->preis);
			OW_RunCommandString(z->cmds, -1);
			OWLA_SetzHeute("a", n, 1);
		}
	}
	else if (!Q_stricmp(w, "klau"))
	{
		OWLA_KlauStart(npc);
	}
	else if (!Q_stricmp(w, "blind")) // the dealer is distracted for a while: the next moment is a long one
	{
		OWLA_KlauStart(npc);
		if (owla_klau_ent >= 0)
		{
			owla_klau_sieht = false;
			owla_klau_wechsel = level.time + 1000 * (zahl > 0 ? zahl : 6);
			NPC_SetLookTarget(&g_entities[npc], ENTITYNUM_NONE, owla_klau_wechsel);
		}
	}
	else if (!Q_stricmp(w, "schild"))
	{
		int a = pl->client->ps.stats[STAT_ARMOR] + zahl;
		const int max = pl->client->ps.stats[STAT_MAX_HEALTH] > 0 ? pl->client->ps.stats[STAT_MAX_HEALTH] : 100;
		a = a > max ? max : a;
		pl->client->ps.stats[STAT_ARMOR] = a;
		OWD_Feedback2(va("Schild %d", a));
	}
	else if (!Q_stricmp(w, "lehre"))
	{
		const int offen = OWS_GetWert("la_offen") - 1;
		const int k = !Q_stricmp(arg, "offen") ? offen : OWLA_LehreNr(arg);
		if (k < 0 || k >= owla_nle || (k != offen && !OWLA_Kann(owla_lehre[k].preis)))
		{
			return;
		}
		if (OWLA_Duell(owla_lehre[k].typen, "Uebungspartner", owla_lehre[k].hp, OWLA_DUELL_LEHRE) >= 0)
		{
			owla_duell_nr = k;
			OWS_PutWert("la_offen", 0);
			if (k != offen)
			{
				OWLA_Zahle(-owla_lehre[k].preis);
			}
			OW_Holonetz("^3LEHRER:^7 Besiege den Uebungspartner. Es stirbt niemand, aber es tut weh.");
		}
	}
	else if (!Q_stricmp(w, "wette"))
	{
		if (!owla_wette && zahl > 0 && OWLA_Kann(zahl))
		{
			OWLA_Zahle(-zahl);
			owla_wette = zahl;
		}
	}
	else if (!Q_stricmp(w, "kampf"))
	{
		const int k = OWLA_Stufe();
		if (owla_nk && OWLA_Duell(owla_kaempfer[k].typen, owla_kaempfer[k].name, owla_kaempfer[k].hp, OWLA_DUELL_ARENA) >= 0)
		{
			owla_duell_nr = k;
			OW_Holonetz(va("^3ARENA:^7 %s. %s", owla_kaempfer[k].name, owla_kaempfer[k].text));
		}
	}
	else if (!Q_stricmp(w, "einzahlen") || !Q_stricmp(w, "abheben"))
	{
		const bool ein = !Q_stricmp(w, "einzahlen");
		const int hat = ein ? OWLA_Credits() : OWS_GetWert("la_konto");
		const int m = zahl <= 0 || zahl > hat ? hat : zahl;
		if (m > 0)
		{
			OWS_PutWert("la_konto", OWS_GetWert("la_konto") + (ein ? m : -m));
			OWLA_Zahle(ein ? -m : m);
		}
	}
	else if (!Q_stricmp(w, "schiff")) // "laden schiff fach", price in the answer
	{
		OWS_PutWert(va("la_schiff_%s", arg), 1);
		OWD_Feedback2("Eingebaut");
	}
	else if (!Q_stricmp(w, "bett")) // a night in a real bed
	{
		if (const char* nein = OWU_Warten(arg[0] ? arg : "morgen"))
		{
			OW_Holonetz(nein);
			OWLA_Zahle(zahl);
			return;
		}
		OWS_PutWert("la_rast", OWLA_Tag() + (Q_stricmp(arg, "stunde") && OWU_Phase() >= 2 ? 1 : 0));
		OW_Holonetz("^2AUSGERUHT:^7 Heute steckst du etwas mehr weg.");
	}
	else if (!Q_stricmp(w, "segen"))
	{
		OWS_PutWert("la_segen", OWLA_Tag());
	}
	else
	{
		OWDI_Befehl(w, arg, npc);
	}
}

// ow_laden: what is what today, for tests
bool OWLA_Konsole(const char* cmd)
{
	if (Q_stricmp(cmd, "ow_laden"))
	{
		return false;
	}
	const char* a = gi.argc() > 1 ? gi.argv(1) : "";
	if (!Q_stricmp(a, "befehl"))
	{
		OWLA_Befehl(gi.argc() > 2 ? gi.argv(2) : "", gi.argc() > 3 ? gi.argv(3) : "", -1);
		return true;
	}
	gi.Printf("[Laden] %d Laeden, %d Zeilen, %d Lehren, %d Kaempfer, %d Saetze. %s\n", owla_nl, owla_nz, owla_nle, owla_nk, owla_ns, OWLA_Markt());
	OWDI_Liste();
	return true;
}

// OW_DialogInput: every command of the player. true = Use belongs to us now, nobody talks
bool OWLA_Taste(usercmd_t* ucmd, const bool gesperrt)
{
	owla_taste = (ucmd->buttons & BUTTON_USE) && !gesperrt;
	OWDI_Eingabe(ucmd, gesperrt);
	return owla_klau_ent >= 0 || OWDI_Traegt();
}

void OWLA_MapInit()
{
	OWLA_Lade();
	owla_klau_ent = owla_duell_ent = owla_duell_nr = -1;
	owla_wette = 0;
	owla_next = 0;
	owla_seit = level.time;
	owla_dunkel_bis = 0;
	owla_verlust_um = OWS_GetWert("la_verlust") > 0 ? level.time + 14000 : 0;
	OWSA_Reset();
	OWDI_MapInit();
}

void OWLA_Frame(gentity_t* pl)
{
	if (!pl || !pl->client || !owla_nl)
	{
		return;
	}
	OWDI_TragFrame(pl); // every frame: the crate in his arms
	if (level.time < owla_next)
	{
		return;
	}
	const int dt = 100;
	owla_next = level.time + dt;
	if (pl->health <= 0 || OWZ_Kino() || OWZ_Laeuft() || OW_DialogOffen())
	{
		return;
	}
	if (owla_verlust_um && level.time > owla_verlust_um)
	{
		owla_verlust_um = 0;
		OW_Holonetz(va("^3GELDBEUTEL:^7 Als du am Boden lagst, hat jemand %d Credits mitgenommen. Was im Tresor liegt, ist sicher.", OWS_GetWert("la_verlust")));
		OWS_PutWert("la_verlust", 0);
	}
	if (owla_klau_ent >= 0)
	{
		OWLA_KlauFrame(pl, dt);
		return;
	}
	OWDI_Frame(pl, dt);
}
