// ======================================================================
// v2.43 (Joel 16.12.2026, Expertenrunde Weltszenen, Baustein A): WELTSZENEN in der offenen Welt (nicht in Missionen).
// Included at the end of g_openworld.cpp after g_openworld_szene.inc (same unit: walk net, spawner, scenes).
//
// Rule number one: it must never annoy.
// - Taktgeber (pacing director): one event every 8-12 minutes of play at most, a mini scene (stage 2) every 20
//   minutes at most, nothing in the first 3 minutes after loading, after a fight or while wanted. Quiet moments count
//   half. Never twice the same template in a row, at most two violent ones in a row.
// - Locks: fight, dialogue, mission level, authored mission, scene, wanted, low health, sprinting, tombs (hartmax).
// - The player starts it: the camera only moves when he LOOKS at the people for 1.5 s (or the thief reaches him).
// - At most 8 s of scene, Use skips. Then free play with a choice. Ignoring is always allowed.
// - Nothing is lost for good: stolen credits always come back. Every event gives something (credits, moral, reputation).
// - At most 4 event people, all gone when the event ends. No retry loops: one failed spot = wait a minute.
// Templates of Baustein A: Festnahme (arrest, every era), Raub um die Ecke (robbery), Ruhiger Moment (quiet moment).
// Console: ow_ereignisse 0 off | 1 rare | 2 normal | 3 often,  ow_ereignis fest|raub|ruhig (test now, ignores the clock)
// v2.43c: events only at FIXED places (Schauplaetze, openworld/schauplaetze.txt), ow_schauplatz ART [radius] adds one.
// Scenes in openworld/szenen.txt: welt_fest_SEITE_N, welt_raub_N, welt_ruhig_SEITE_N (SEITE klon imp droide unter),
// actors w1..w4. Dialogues in dialoge.txt: welt_fest, welt_raub.
// ======================================================================

bool OW_DialogStartMit(int ent, const char* name); // g_openworld_holo.inc

namespace
{
	enum { OWW_KEINE = 0, OWW_FEST, OWW_RAUB, OWW_RUHIG, OWW_DUELL, OWW_KONTROLLE }; // v2.50: honour duel, checkpoint

	struct oww_t
	{
		int art;      // the template running (0 none)
		int phase;    // 1 people placed, waiting for the player's look / the thief walks up, 2 scene, 3 free play
		int ent[4];   // w1..w4 (-1 none)
		vec3_t pos;
		int t0, phase_t;
		int blick;    // ms the player looked at them
		bool test;    // started by the console (no clock)
		bool dialog;  // the player talked to them (the dice waits)
		int beute;    // robbery: credits taken
		bool beute_zurueck;
		int seite;    // law side of the arrest
	};
	oww_t oww;
	int oww_last_time = 0;
	int oww_next_check = 0;
	int oww_kampf_bis = 0;  // no event until then (fight, wanted)
	int oww_hist[5] = { 0, 0, 0, 0, 0 };
	int oww_fail_bis = 0;
	// later quiet consequences (one at a time): level.time, text, commands
	int oww_folge_at = 0;
	char oww_folge_text[256];
	char oww_folge_cmd[96];
	// robbery: the stolen credits come back later if the player does not get them himself
	int oww_raub_offen = 0;
	int oww_raub_at = 0;

	// v2.43c (Joel 16.12.: "Weltszenen muessen fest auf Maps getriggert werden"): SCHAUPLAETZE. Every event has a fixed,
	// authored place on the map (openworld/schauplaetze.txt, own ones in openworld/schauplaetze_eigene.txt). The people
	// are there BEFORE the player comes (placed while he is far away and does not see the place), and the scene starts
	// when he walks into the place (radius) and sees it. Nothing pops up around him any more.
	struct owsp_t
	{
		char name[32];
		int art;
		vec3_t pos;
		float yaw;
		float r;      // trigger radius
		int aera;     // 0 every era, 1 Clone Wars, 2 Empire (order66 + imperium)
		bool scharf;  // armed on this visit
		bool gespielt;
	};
	enum { OWSP_MAX = 24 };
	owsp_t owsp[OWSP_MAX];
	int owsp_num = 0;
	int owsp_aktiv = -1;       // the place whose people stand now
	bool oww_fix_an = false;   // OWW_Platz gives the fixed place
	vec3_t oww_fix_pos;
	float oww_fix_yaw = 0.0f;

	cvar_t* OWW_Cvar(const char* name, const char* def, const int flags)
	{
		return gi.cvar(name, def, flags);
	}

	const char* OWW_SeiteWort(const int law)
	{
		return law == OW_SEITE_REPUBLIK ? "klon" : law == OW_SEITE_IMPERIUM ? "imp" : law == OW_SEITE_SEPARATISTEN ? "droide"
			: "unter";
	}

	const char* OWW_RufWort(const int law)
	{
		return law == OW_SEITE_REPUBLIK ? "republik" : law == OW_SEITE_IMPERIUM ? "imperium"
			: law == OW_SEITE_SEPARATISTEN ? "separatisten" : "hutten";
	}

	bool OWW_Lebt(const int n)
	{
		return n >= MAX_CLIENTS && n < MAX_GENTITIES && g_entities[n].inuse && g_entities[n].client && g_entities[n].health > 0;
	}

	// a random scene variant that exists: PREFIX_1 .. PREFIX_6
	bool OWW_SzeneWahl(const char* prefix, char* out, const int size)
	{
		int ok[6], n = 0;
		for (int k = 1; k <= 6; k++)
		{
			if (OWZ_Find(va("%s_%d", prefix, k)) >= 0)
			{
				ok[n++] = k;
			}
		}
		if (!n)
		{
			return false;
		}
		Q_strncpyz(out, va("%s_%d", prefix, ok[Q_irand(0, n - 1)]), size);
		return true;
	}

	// play seconds (kept in a cvar: map loads do not reset the clock)
	int OWW_Uhr()
	{
		return OWW_Cvar("ow_welt_uhr", "0", 0)->integer;
	}

	void OWW_Ende(const bool weg)
	{
		for (int k = 0; k < 4; k++)
		{
			const int n = oww.ent[k];
			if (weg && OWW_Lebt(n))
			{
				gentity_t* e = &g_entities[n];
				if (!e->enemy && !OW_PlayerCanSee(&g_entities[0], e->currentOrigin))
				{
					if (e->NPC && e->NPC->tempGoal)
					{
						G_FreeEntity(e->NPC->tempGoal);
						e->NPC->tempGoal = nullptr;
					}
					G_FreeEntity(e);
				}
				else if (!e->enemy)
				{
					OW_SendAway(n);
				}
			}
			ow_welt_ent[k] = -1;
		}
		if (oww.art)
		{
			gi.Printf("[Weltszene] Ende (%d)\n", oww.art);
		}
		if (oww.art && owsp_aktiv >= 0 && owsp[owsp_aktiv].gespielt)
		{
			oww_fail_bis = level.time + 120000; // two minutes of rest after a played place
		}
		memset(&oww, 0, sizeof oww);
		owsp_aktiv = -1;
		for (int& k : oww.ent)
		{
			k = -1;
		}
	}

	// the clock after an event: next one in 8-12 min (rare x1.6, often x0.5), stage 2 not before 20 min
	void OWW_TaktNach(const int art, const bool stufe2)
	{
		const int stufe = OWW_Cvar("ow_ereignisse", "2", CVAR_ARCHIVE)->integer;
		const float f = stufe <= 1 ? 1.6f : stufe >= 3 ? 0.5f : 1.0f;
		int gap = static_cast<int>(static_cast<float>(Q_irand(480, 720)) * f);
		if (art == OWW_RUHIG)
		{
			gap /= 2; // quiet moments count half
		}
		const int uhr = OWW_Uhr();
		gi.cvar_set("ow_welt_naechst", va("%d", uhr + gap));
		if (stufe2)
		{
			gi.cvar_set("ow_welt_naechst2", va("%d", uhr + static_cast<int>(1200.0f * f)));
		}
		for (int k = 4; k > 0; k--)
		{
			oww_hist[k] = oww_hist[k - 1];
		}
		oww_hist[0] = art;
	}

	// a place ahead of the player, around a corner (he does not see it yet), 5-9 steps of walking away
	bool OWW_Platz(const gentity_t* player, vec3_t out, const int dmin, const int dmax)
	{
		if (oww_fix_an)
		{
			VectorCopy(oww_fix_pos, out);
			return true;
		}
		if (ow_player_spot < 0 || ow_num_spots <= 0)
		{
			return false;
		}
		vec3_t fwd;
		const vec3_t yaw = { 0, player->client->ps.viewangles[YAW], 0 };
		AngleVectors(yaw, fwd, nullptr, nullptr);
		int cand[64], nc = 0;
		for (int si = 0; si < ow_num_spots && nc < 64; si++)
		{
			const int fd = ow_fdist[si];
			if (fd < dmin || fd > dmax || ow_spot_open[si] < 3 || !OW_SpotFits(ow_spots[si]))
			{
				continue;
			}
			vec3_t d;
			VectorSubtract(ow_spots[si], player->currentOrigin, d);
			d[2] = 0;
			if (VectorNormalize(d) < 300.0f || DotProduct(d, fwd) < 0.5f)
			{
				continue; // ahead of him (60 degrees), never behind his back
			}
			if (fabs(ow_spots[si][2] - player->currentOrigin[2]) > 160.0f || OW_PlayerCanSee(player, ow_spots[si]))
			{
				continue;
			}
			cand[nc++] = si;
		}
		if (!nc)
		{
			return false;
		}
		VectorCopy(ow_spots[cand[Q_irand(0, nc - 1)]], out);
		return true;
	}

	gentity_t* OWW_Spawn(const char* types, const int role, const char* seite, const vec3_t at, const float yaw,
		const float vor, const float seit)
	{
		vec3_t fwd, right, p, fl;
		const vec3_t ang = { 0, yaw, 0 };
		AngleVectors(ang, fwd, right, nullptr);
		VectorMA(at, vor, fwd, p);
		VectorMA(p, seit, right, p);
		p[2] += 24.0f;
		if (!OW_SpotFits(p) || !OW_DropToFloor(p, fl))
		{
			VectorCopy(at, fl);
		}
		char nm[48];
		if (!OWL_Pick(types, Q_irand(0, 7), nm, sizeof nm))
		{
			return nullptr;
		}
		const int s = OW_SeiteFromWord(seite) > 0 ? OW_SeiteFromWord(seite) : OW_SEITE_KEINE;
		const int ti = OWL_Type(nm, role, s);
		if (ti < 0)
		{
			return nullptr;
		}
		gentity_t* e = OW_SpawnAt(&ow_types[ti], fl, yaw);
		if (!e)
		{
			return nullptr;
		}
		ow_next_roam[e->s.number] = 0x7fffffff; // they stay
		ow_event_npc[e->s.number] = 0;
		e->NPC->desiredYaw = yaw;
		return e;
	}

	int OWW_Add(gentity_t* e)
	{
		for (int k = 0; k < 4; k++)
		{
			if (oww.ent[k] < 0)
			{
				oww.ent[k] = e->s.number;
				ow_welt_ent[k] = e->s.number;
				return k;
			}
		}
		return -1;
	}

	// the type of a civilian of this map
	const char* OWW_Buerger()
	{
		int civ[32], nc = 0;
		for (int i = 0; i < ow_num_types && nc < 32; i++)
		{
			if (!ow_types[i].hidden && !ow_types[i].unique && ow_types[i].role == OW_BUERGER && OW_TypeAvailable(i))
			{
				civ[nc++] = i;
			}
		}
		return nc ? ow_types[civ[Q_irand(0, nc - 1)]].name : "Prisoner|human_merc_key|Rodian|Merchant";
	}

	void OWW_Halte(const int n, const int anim, const int ms)
	{
		if (!OWW_Lebt(n))
		{
			return;
		}
		gentity_t* e = &g_entities[n];
		if (!PM_HasAnimation(e, anim))
		{
			return;
		}
		NPC_SetAnim(e, SETANIM_BOTH, anim, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
		e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = ms;
		VectorClear(e->client->ps.velocity);
	}

	void OWW_Blicke(const int n, const vec3_t at)
	{
		if (!OWW_Lebt(n))
		{
			return;
		}
		vec3_t d;
		VectorSubtract(at, g_entities[n].currentOrigin, d);
		g_entities[n].NPC->desiredYaw = vectoyaw(d);
	}

	// ---------------- the three templates: set up ----------------
	bool OWW_StartFest(const gentity_t* player)
	{
		vec3_t at;
		if (!OWW_Platz(player, at, 5, 9))
		{
			return false;
		}
		const int lt = OW_LawType();
		const int law = lt >= 0 ? OW_LawSeite() : -1;
		const char* wache = lt >= 0 ? ow_types[lt].name : "Weequay|Trandoshan";
		const char* seite = lt >= 0 ? OWW_RufWort(law) : "bande";
		const float yaw = oww_fix_an ? oww_fix_yaw : Q_flrand(0, 360);
		gentity_t* c = OWW_Spawn(OWW_Buerger(), OW_BUERGER, "keine", at, yaw, 0, 0);
		if (!c)
		{
			return false;
		}
		gentity_t* a = OWW_Spawn(wache, OW_WACHE, seite, at, yaw + 180.0f, -100.0f, 30.0f);
		gentity_t* b = OWW_Spawn(wache, OW_WACHE, seite, at, yaw + 180.0f, -95.0f, -45.0f);
		if (!a)
		{
			G_FreeEntity(c);
			if (b)
			{
				G_FreeEntity(b);
			}
			return false;
		}
		OWW_Add(a); // w1 the officer / leader
		OWW_Add(c); // w2 the civilian
		if (b)
		{
			OWW_Add(b); // w3
		}
		a->fullName = G_NewString(law == OW_SEITE_REPUBLIK ? "Klon-Sergeant" : law == OW_SEITE_IMPERIUM ? "Sturmtruppen-Sergeant"
			: law == OW_SEITE_SEPARATISTEN ? "Kampfdroide" : "Hutt-Vollstrecker");
		c->fullName = G_NewString("Zivilist");
		OWW_Blicke(a->s.number, c->currentOrigin);
		if (b)
		{
			OWW_Blicke(b->s.number, c->currentOrigin);
		}
		OWW_Blicke(c->s.number, a->currentOrigin);
		VectorCopy(at, oww.pos);
		oww.seite = law;
		return true;
	}

	bool OWW_StartRaub(const gentity_t* player)
	{
		vec3_t at;
		if (!OWW_Platz(player, at, 4, 7))
		{
			return false;
		}
		vec3_t d;
		VectorSubtract(player->currentOrigin, at, d);
		gentity_t* t = OWW_Spawn("human_merc|Rodian|Weequay|human_merc_key", OW_BUERGER, "keine", at,
			oww_fix_an ? oww_fix_yaw : vectoyaw(d), 0, 0);
		if (!t)
		{
			return false;
		}
		OWW_Add(t);
		t->fullName = G_NewString("Taschendieb");
		t->NPC->scriptFlags &= ~SCF_RUNNING;
		t->NPC->scriptFlags |= SCF_WALKING;
		VectorCopy(at, oww.pos);
		return true;
	}

	bool OWW_StartRuhig(const gentity_t* player)
	{
		vec3_t at;
		if (!OWW_Platz(player, at, 4, 9))
		{
			return false;
		}
		const int lt = OW_LawType();
		const bool truppe = lt >= 0 && Q_irand(0, 1);
		const char* typ = truppe ? ow_types[lt].name : OWW_Buerger();
		const char* seite = truppe ? OWW_RufWort(OW_LawSeite()) : "keine";
		const float yaw = oww_fix_an ? oww_fix_yaw : Q_flrand(0, 360);
		gentity_t* a = OWW_Spawn(typ, truppe ? OW_WACHE : OW_BUERGER, seite, at, yaw, 0, 0);
		gentity_t* b = OWW_Spawn(typ, truppe ? OW_WACHE : OW_BUERGER, seite, at, yaw + 180.0f, 70.0f, 0);
		if (!a || !b)
		{
			if (a)
			{
				G_FreeEntity(a);
			}
			if (b)
			{
				G_FreeEntity(b);
			}
			return false;
		}
		OWW_Add(a);
		OWW_Add(b);
		OWW_Blicke(a->s.number, b->currentOrigin);
		OWW_Blicke(b->s.number, a->currentOrigin);
		VectorCopy(at, oww.pos);
		oww.seite = truppe ? OW_LawSeite() : -1;
		return true;
	}

	// v2.50 (Expertenrunde 14, P2 #9): EHRENDUELL. A lone fighter waits at a fixed place. Who it is depends on the
	// player's path: a dark player meets a Jedi (or a survivor of the purge), a light one a dark warrior, the grey one a
	// wandering duellist. He salutes (bow), asks, and fights to the knee. Then the player spares or kills him.
	bool OWW_StartDuell(const gentity_t* player)
	{
		vec3_t at;
		if (!OWW_Platz(player, at, 4, 9))
		{
			return false;
		}
		const int moral = gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer;
		const bool kk = gi.cvar("ow_aera", "1", CVAR_ARCHIVE)->integer == 1;
		const char* typ = "RebornMaster|Reborn";
		const char* name = "Wandernder Duellant";
		if (moral <= -30)
		{
			typ = "md_jedimaster3_jt|md_jedimaster5_jt|md_jed15|Jedi";
			name = kk ? "Jedi-Ritter" : "Ueberlebender Jedi";
		}
		else if (moral >= 30)
		{
			typ = kk ? "md_darkjedi|Reborn" : "md_inquisitor_rebels|inquisitor|Reborn";
			name = kk ? "Dunkler Akolyth" : "Inquisitor";
		}
		gentity_t* d = OWW_Spawn(typ, OW_BUERGER, "keine", at, oww_fix_an ? oww_fix_yaw : Q_flrand(0, 360), 0, 0);
		if (!d)
		{
			return false;
		}
		OWW_Add(d);
		d->fullName = G_NewString(name);
		if (d->client->ps.weapon == WP_SABER)
		{
			d->client->ps.SaberDeactivate();
		}
		VectorCopy(at, oww.pos);
		return true;
	}

	// v2.50 (P3 #15): KONTROLLE. Two guards of the law of this map block a passage. Papers, a bribe, a mind trick, or the
	// blade. Who carries Spice is scanned and caught (smuggling run).
	bool OWW_StartKontrolle(const gentity_t* player)
	{
		vec3_t at;
		const int lt = OW_LawType();
		if (lt < 0 || !OWW_Platz(player, at, 4, 9))
		{
			return false;
		}
		const int law = OW_LawSeite();
		const char* seite = OWW_RufWort(law);
		const float yaw = oww_fix_an ? oww_fix_yaw : Q_flrand(0, 360);
		gentity_t* a = OWW_Spawn(ow_types[lt].name, OW_WACHE, seite, at, yaw, 0, -40.0f);
		gentity_t* b = OWW_Spawn(ow_types[lt].name, OW_WACHE, seite, at, yaw, 0, 40.0f);
		if (!a)
		{
			if (b)
			{
				G_FreeEntity(b);
			}
			return false;
		}
		OWW_Add(a);
		if (b)
		{
			OWW_Add(b);
		}
		a->fullName = G_NewString(law == OW_SEITE_REPUBLIK ? "Klon-Wachposten" : law == OW_SEITE_IMPERIUM ? "Kontrollposten"
			: law == OW_SEITE_SEPARATISTEN ? "Droiden-Kontrolle" : "Hutt-Zoellner");
		VectorCopy(at, oww.pos);
		oww.seite = law;
		return true;
	}

	bool OWW_Start(const int art, const gentity_t* player)
	{
		OWW_Ende(false);
		bool ok = false;
		switch (art)
		{
		case OWW_FEST: ok = OWW_StartFest(player); break;
		case OWW_RAUB: ok = OWW_StartRaub(player); break;
		case OWW_RUHIG: ok = OWW_StartRuhig(player); break;
		case OWW_DUELL: ok = OWW_StartDuell(player); break;
		case OWW_KONTROLLE: ok = OWW_StartKontrolle(player); break;
		default: break;
		}
		if (!ok)
		{
			OWW_Ende(true);
			return false;
		}
		oww.art = art;
		oww.phase = 1;
		oww.t0 = oww.phase_t = level.time;
		gi.Printf("[Weltszene] %s bei %.0f %.0f\n", art == OWW_FEST ? "Festnahme" : art == OWW_RAUB ? "Raub" : art == OWW_DUELL ? "Ehrenduell" :
			art == OWW_KONTROLLE ? "Kontrolle" : "Ruhiger Moment",
			oww.pos[0], oww.pos[1]);
		return true;
	}

	// ---------------- the director ----------------
	bool OWW_Gesperrt(const gentity_t* player)
	{
		if (OW_DialogOffen() || OWZ_Laeuft() || OWL_Laeuft() || OWL_AutorHier() || ow_hartmax > 0)
		{
			return true;
		}
		if (OW_Sterne() > 0 || player->health < player->max_health / 2)
		{
			return true;
		}
		vec3_t v;
		VectorCopy(player->client->ps.velocity, v);
		v[2] = 0;
		return VectorLength(v) > 330.0f; // sprinting or speeding
	}

	int OWW_Wahl()
	{
		// never the same template twice in a row; after two violent ones a quiet moment
		const bool zwei_gewalt = (oww_hist[0] == OWW_FEST || oww_hist[0] == OWW_RAUB) &&
			(oww_hist[1] == OWW_FEST || oww_hist[1] == OWW_RAUB);
		if (zwei_gewalt)
		{
			return OWW_RUHIG;
		}
		const bool stufe2 = OWW_Uhr() >= OWW_Cvar("ow_welt_naechst2", "0", 0)->integer;
		int pool[6], n = 0;
		if (stufe2 && oww_hist[0] != OWW_FEST)
		{
			pool[n++] = OWW_FEST;
			pool[n++] = OWW_FEST; // Joel's favourite
		}
		if (stufe2 && oww_hist[0] != OWW_RAUB)
		{
			pool[n++] = OWW_RAUB;
		}
		if (oww_hist[0] != OWW_RUHIG)
		{
			pool[n++] = OWW_RUHIG;
		}
		return n ? pool[Q_irand(0, n - 1)] : OWW_RUHIG;
	}

	// a fight near the player, or wanted: 3 minutes of rest afterwards
	void OWW_KampfUhr(const gentity_t* player)
	{
		if (OW_Sterne() > 0)
		{
			oww_kampf_bis = level.time + 180000;
			return;
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && e->client && e->health > 0 && e->enemy == player && Distance(e->currentOrigin, player->currentOrigin) < 2500.0f)
			{
				oww_kampf_bis = level.time + 180000;
				return;
			}
		}
	}

	// ---------------- running ----------------
	bool OWW_Sieht(const gentity_t* player, const int n, const float maxd)
	{
		if (!OWW_Lebt(n))
		{
			return false;
		}
		const gentity_t* e = &g_entities[n];
		vec3_t eye, d, fwd;
		VectorCopy(player->currentOrigin, eye);
		eye[2] += player->client->ps.viewheight;
		VectorCopy(e->currentOrigin, d);
		d[2] += 32.0f;
		VectorSubtract(d, eye, d);
		if (VectorNormalize(d) > maxd)
		{
			return false;
		}
		AngleVectors(player->client->ps.viewangles, fwd, nullptr, nullptr);
		return DotProduct(fwd, d) > 0.96f && OW_PlayerCanSee(player, e->currentOrigin); // about 15 degrees
	}

	void OWW_Folge(const int ms, const char* text, const char* cmd)
	{
		oww_folge_at = level.time + ms;
		Q_strncpyz(oww_folge_text, text, sizeof oww_folge_text);
		Q_strncpyz(oww_folge_cmd, cmd ? cmd : "", sizeof oww_folge_cmd);
	}

	// the arrest goes on by itself (the player watched or walked on): 60 % led away, 25 % resists, 15 % flees
	void OWW_FestWuerfel()
	{
		const int a = oww.ent[0], c = oww.ent[1], b = oww.ent[2];
		const int w = Q_irand(1, 100);
		if (w <= 60 || !OWW_Lebt(c))
		{
			OWW_Halte(c, PLAYER_SURRENDER_START, 0);
			OW_SendAway(c);
			OW_SendAway(a);
			if (OWW_Lebt(b))
			{
				OW_SendAway(b);
			}
			OWW_Folge(Q_irand(120000, 240000), oww.seite == OW_SEITE_IMPERIUM
				? "^3HOLONETZ:^7 Das ISB meldet eine Festnahme wegen \"Unterstuetzung von Aufstaendischen\". Der Name wird nicht genannt."
				: oww.seite == OW_SEITE_REPUBLIK ? "^3HOLONETZ:^7 Die Sicherheitskraefte melden eine Festnahme. Verdacht auf Spionage fuer die Separatisten."
				: "^3HOLONETZ:^7 In der Unterwelt erzaehlt man sich, dass wieder jemand seine Schulden nicht bezahlen konnte.", "");
		}
		else if (w <= 85)
		{
			// he resists: a fight between him and them (the player may help either side)
			if (OWW_Lebt(c) && OWW_Lebt(a))
			{
				gentity_t* ce = &g_entities[c];
				OW_SetTeam(ce, TEAM_ENEMY, false);
				ce->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
				G_SetEnemy(ce, &g_entities[a]);
				G_SetEnemy(&g_entities[a], ce);
				if (OWW_Lebt(b))
				{
					G_SetEnemy(&g_entities[b], ce);
				}
				gi.SendServerCommand(0, "cp \"^1Er wehrt sich!\"");
			}
		}
		else
		{
			// he runs, they run after him
			if (OWW_Lebt(c))
			{
				g_entities[c].NPC->scriptFlags |= SCF_RUNNING;
				OW_SendAway(c);
			}
			OW_SendAway(a);
			if (OWW_Lebt(b))
			{
				OW_SendAway(b);
			}
			gi.SendServerCommand(0, "cp \"^3Er reisst sich los und rennt!\"");
		}
	}

	// the fixed place was used on this visit: it rests for the next 2 journeys
	void OWW_SpotGespielt()
	{
		if (owsp_aktiv >= 0 && !owsp[owsp_aktiv].gespielt)
		{
			owsp[owsp_aktiv].gespielt = true;
			OWS_PutWert(va("sp_%s", owsp[owsp_aktiv].name), OWS_GetWert("reisen") + 1);
		}
	}

	// openworld/schauplaetze.txt (+ _eigene): "schauplatz KARTE fest|raub|ruhig X Y Z BLICK [radius R] [aera klonkriege|imperium|alle] [name NAME]"
	void OWSP_Laden()
	{
		owsp_num = 0;
		owsp_aktiv = -1;
		const int aera = gi.cvar("ow_aera", "1", CVAR_ARCHIVE)->integer; // 1 Clone Wars, 2 Empire (3 = Order 66 counts as Empire)
		const int reisen = OWS_GetWert("reisen");
		for (const char* datei : { "openworld/schauplaetze.txt", "openworld/schauplaetze_eigene.txt" })
		{
			char* buf = nullptr;
			const long len = gi.FS_ReadFile(datei, reinterpret_cast<void**>(&buf));
			if (len <= 0 || !buf)
			{
				continue;
			}
			const char* p = buf;
			while (*p && owsp_num < OWSP_MAX)
			{
				char line[256];
				int n = 0;
				while (*p && *p != '\n' && *p != '\r' && n < 255)
				{
					line[n++] = *p++;
				}
				line[n] = 0;
				while (*p == '\n' || *p == '\r')
				{
					p++;
				}
				char w[12][40] = {};
				const int nw = sscanf(line, "%39s %39s %39s %39s %39s %39s %39s %39s %39s %39s %39s %39s", w[0], w[1], w[2], w[3],
					w[4], w[5], w[6], w[7], w[8], w[9], w[10], w[11]);
				if (nw < 7 || Q_stricmp(w[0], "schauplatz") || Q_stricmp(w[1], level.mapname))
				{
					continue;
				}
				owsp_t& sp = owsp[owsp_num];
				memset(&sp, 0, sizeof sp);
				sp.art = !Q_stricmp(w[2], "raub") ? OWW_RAUB : !Q_stricmp(w[2], "ruhig") ? OWW_RUHIG
					: !Q_stricmp(w[2], "duell") ? OWW_DUELL : !Q_stricmp(w[2], "kontrolle") ? OWW_KONTROLLE : OWW_FEST;
				sp.pos[0] = static_cast<float>(atof(w[3]));
				sp.pos[1] = static_cast<float>(atof(w[4]));
				sp.pos[2] = static_cast<float>(atof(w[5]));
				sp.yaw = static_cast<float>(atof(w[6]));
				sp.r = sp.art == OWW_RAUB ? 300.0f : 450.0f;
				Q_strncpyz(sp.name, va("%s_%d", level.mapname, owsp_num), sizeof sp.name);
				for (int k = 7; k + 1 < nw; k += 2)
				{
					if (!Q_stricmp(w[k], "radius"))
					{
						sp.r = static_cast<float>(atof(w[k + 1]));
					}
					else if (!Q_stricmp(w[k], "aera"))
					{
						sp.aera = !Q_stricmp(w[k + 1], "klonkriege") ? 1 : !Q_stricmp(w[k + 1], "imperium") ? 2 : 0;
					}
					else if (!Q_stricmp(w[k], "name"))
					{
						Q_strncpyz(sp.name, w[k + 1], sizeof sp.name);
					}
				}
				if (sp.aera == 1 && aera != 1)
				{
					continue;
				}
				if (sp.aera == 2 && aera == 1)
				{
					continue;
				}
				const int zuletzt = OWS_GetWert(va("sp_%s", sp.name));
				sp.gespielt = zuletzt > 0 && reisen - zuletzt < 2; // rests 2 journeys after it was played
				owsp_num++;
			}
			gi.FS_FreeFile(buf);
		}
		// arm a few places on this visit (rare 1, normal 2, often 3), never all: the map stays a surprise
		const int stufe = OWW_Cvar("ow_ereignisse", "2", CVAR_ARCHIVE)->integer;
		int frei[OWSP_MAX], nf = 0;
		for (int i = 0; i < owsp_num; i++)
		{
			if (!owsp[i].gespielt)
			{
				frei[nf++] = i;
			}
		}
		for (int k = 0; k < stufe && nf > 0; k++)
		{
			const int j = Q_irand(0, nf - 1);
			owsp[frei[j]].scharf = true;
			frei[j] = frei[--nf];
		}
		if (owsp_num)
		{
			gi.Printf("[Weltszene] %d Schauplaetze auf dieser Karte\n", owsp_num);
		}
	}

	// the people of an armed place take their places while the player is far and does not see it
	void OWSP_Frame(const gentity_t* player)
	{
		for (int i = 0; i < owsp_num; i++)
		{
			owsp_t& sp = owsp[i];
			if (!sp.scharf || sp.gespielt)
			{
				continue;
			}
			const float d = Distance(player->currentOrigin, sp.pos);
			if (d < 900.0f || d > 2600.0f || OW_PlayerCanSee(player, sp.pos))
			{
				continue;
			}
			oww_fix_an = true;
			VectorCopy(sp.pos, oww_fix_pos);
			oww_fix_yaw = sp.yaw;
			const bool ok = OWW_Start(sp.art, player);
			oww_fix_an = false;
			if (ok)
			{
				owsp_aktiv = i;
				return;
			}
			sp.scharf = false; // no room there now: not on this visit, never a retry loop
		}
	}

	void OWW_Befehl_Schonen(const int a)
	{
		if (!OWW_Lebt(a))
		{
			return;
		}
		gentity_t* ae = &g_entities[a];
		if (OW_BesiegtEnt() == a)
		{
			OW_BesiegtLos();
		}
		ae->flags &= ~(FL_GODMODE | FL_NOTARGET | FL_UNDYING);
		ae->svFlags &= ~SVF_ICARUS_FREEZE;
		OWW_Halte(a, BOTH_BOW, 1500);
		OW_SendAway(a);
		oww.phase = 6;
		oww.phase_t = level.time;
	}

	// v2.50: honour duel and checkpoint. Phases: 1 waiting at the place, 2 he walks up / they call out, 3 dialogue,
	// 4 duel running, 5 duel over (spare or kill), 6 done
	void OWW_LaufP2(gentity_t* player)
	{
		const int a = oww.ent[0];
		if (!OWW_Lebt(a))
		{
			return;
		}
		gentity_t* ae = &g_entities[a];
		const float r = owsp_aktiv >= 0 ? owsp[owsp_aktiv].r : 500.0f;
		const float d = Distance(player->currentOrigin, ae->currentOrigin);
		switch (oww.phase)
		{
		case 1:
			if (oww.art == OWW_DUELL)
			{
				OWW_Halte(a, BOTH_STAND4, 1200); // he waits, arms crossed (when the model has it)
			}
			if (Distance(player->currentOrigin, oww.pos) < r && OW_PlayerCanSee(player, ae->currentOrigin))
			{
				OWW_SpotGespielt();
				oww.phase = 2;
				oww.phase_t = oww.t0 = level.time;
				if (oww.art == OWW_KONTROLLE)
				{
					gi.SendServerCommand(0, va("cp \"^3%s:^7 Halt! Kontrolle. Stehen bleiben.\"", ae->fullName ? ae->fullName : "Wache"));
					G_AddVoiceEvent(ae, Q_irand(EV_DETECTED1, EV_DETECTED5), 3000);
				}
			}
			else if (owsp_aktiv >= 0 && Distance(player->currentOrigin, oww.pos) > 1400.0f)
			{
				oww.phase_t = level.time;
			}
			return;
		case 2:
			if (level.time - oww.phase_t > 40000)
			{
				OWW_TaktNach(oww.art, false);
				OWW_Ende(true); // he walked away: nothing happened
				return;
			}
			if (d > 170.0f)
			{
				NPC_SetMoveGoal(ae, const_cast<float*>(player->currentOrigin), 96, qfalse);
				ae->NPC->goalEntity = ae->NPC->tempGoal;
				ae->NPC->goalRadius = 96;
				return;
			}
			ae->NPC->goalEntity = nullptr;
			OWW_Blicke(a, player->currentOrigin);
			if (oww.art == OWW_DUELL)
			{
				OWW_Halte(a, BOTH_BOW, 1800); // the salute
				gi.SendServerCommand(0, va("cp \"^3EHRENDUELL:^7 %s gruesst dich mit der Klinge.\"", ae->fullName ? ae->fullName : "Ein Fremder"));
			}
			oww.phase = 3;
			oww.phase_t = level.time;
			OWW_TaktNach(oww.art, true);
			oww.dialog = OW_DialogStartMit(a, oww.art == OWW_DUELL ? "welt_duell" : "welt_kontrolle");
			return;
		case 3:
			if (oww.art == OWW_KONTROLLE && !OW_DialogOffen() && level.time - oww.phase_t > 20000)
			{
				// he just walked on: they let him pass with a warning
				gi.SendServerCommand(0, "cp \"^3Na gut. Weitergehen.\"");
				oww.phase = 6;
			}
			if (oww.art == OWW_DUELL && !OW_DialogOffen() && level.time - oww.phase_t > 60000)
			{
				OW_SendAway(a);
				oww.phase = 6;
			}
			return;
		case 4:
			if (OW_DuellLaeuft())
			{
				return;
			}
			if (OW_BesiegtEnt() == a)
			{
				oww.phase = 5;
				oww.phase_t = level.time;
				OW_DialogStartMit(a, "welt_duell_sieg");
			}
			else
			{
				// the player is down: the stranger lowers his blade and goes
				OW_BesiegtLos();
				ae->flags &= ~(FL_GODMODE | FL_NOTARGET | FL_UNDYING);
				gi.SendServerCommand(0, va("cp \"^3%s:^7 (senkt die Klinge) Nicht heute. Werde staerker.\"", ae->fullName ? ae->fullName : "Er"));
				OW_SendAway(a);
				oww.phase = 6;
			}
			return;
		case 5:
			if (!OW_DialogOffen() && level.time - oww.phase_t > 90000)
			{
				OWW_Befehl_Schonen(a);
			}
			return;
		default:
			if (level.time - oww.phase_t > 60000 || d > 2600.0f)
			{
				OWW_Ende(true);
			}
			return;
		}
	}

	void OWW_Lauf(gentity_t* player)
	{
		const int ttl = level.time - oww.t0;
		bool alle_weg = true;
		for (const int n : oww.ent)
		{
			alle_weg &= !OWW_Lebt(n);
		}
		const float weg_d = owsp_aktiv >= 0 ? 3400.0f : 2600.0f;
		if (alle_weg || (ttl > 240000 && owsp_aktiv < 0) || (oww.phase > 1 && ttl > 240000) ||
			(oww.phase == 1 && Distance(player->currentOrigin, oww.pos) > weg_d && !OW_PlayerCanSee(player, oww.pos)))
		{
			if (oww.art == OWW_RAUB && oww.beute > 0 && !oww.beute_zurueck && !OWW_Lebt(oww.ent[0]))
			{
				// the thief fell: the credits lie on the ground
				OW_RunCommandString(va("credits +%d", oww.beute), -1);
				OW_Holonetz(va("^3DIEB:^7 Du holst dir deine %d Credits zurueck.", oww.beute));
				oww.beute_zurueck = true;
				oww_raub_offen = 0;
			}
			OWW_Ende(true);
			return;
		}
		if (oww.art == OWW_DUELL || oww.art == OWW_KONTROLLE)
		{
			OWW_LaufP2(player);
			return;
		}
		switch (oww.phase)
		{
		case 1:
		{
			if (oww.art == OWW_RUHIG)
			{
				// people are talking (stage 0): when he is close and sees them, they say something (subtitles only)
				OWW_Halte(oww.ent[0], Q_irand(0, 1) ? BOTH_TALK1 : BOTH_TALKGESTURE1, 2200);
				OWW_Halte(oww.ent[1], BOTH_STAND4, 2200);
				if (Distance(player->currentOrigin, oww.pos) < (owsp_aktiv >= 0 ? owsp[owsp_aktiv].r : 520.0f) &&
					OW_PlayerCanSee(player, oww.pos))
				{
					OWW_SpotGespielt();
					char nm[48];
					if (OWW_SzeneWahl(va("welt_ruhig_%s", OWW_SeiteWort(oww.seite)), nm, sizeof nm))
					{
						OWZ_Play(nm, -1);
					}
					oww.phase = 3;
					oww.phase_t = level.time;
					OWW_TaktNach(OWW_RUHIG, false);
				}
				return;
			}
			if (oww.art == OWW_FEST)
			{
				// hands up, the troopers aim (stage 0, the world goes on)
				OWW_Halte(oww.ent[1], PLAYER_SURRENDER_START, 2200);
				if (OWW_Sieht(player, oww.ent[0], 1000.0f) || OWW_Sieht(player, oww.ent[1], 1000.0f))
				{
					oww.blick += 100;
				}
				else if (oww.blick > 0)
				{
					oww.blick -= 50;
				}
				if (owsp_aktiv >= 0)
				{
					// a fixed place: he walks into it and sees it = the scene. While he is far, the clock waits.
					const float dd = Distance(player->currentOrigin, oww.pos);
					if (dd < owsp[owsp_aktiv].r && OW_PlayerCanSee(player, oww.pos))
					{
						oww.blick = 1500;
					}
					else if (dd > 1400.0f)
					{
						oww.phase_t = level.time;
					}
				}
				if (oww.blick >= 1500)
				{
					OWW_SpotGespielt();
					char nm[48];
					const bool ok = OWW_SzeneWahl(va("welt_fest_%s", OWW_SeiteWort(oww.seite)), nm, sizeof nm) && OWZ_Play(nm, -1);
					oww.phase = ok ? 2 : 3;
					oww.phase_t = level.time;
					OWW_TaktNach(OWW_FEST, ok);
				}
				else if (level.time - oww.phase_t > 90000)
				{
					// he never looked: it ends by itself, no scene
					OWW_SpotGespielt();
					OWW_FestWuerfel();
					oww.phase = 3;
					oww.phase_t = level.time;
					OWW_TaktNach(OWW_FEST, false);
				}
				return;
			}
			// robbery: the thief walks up to the player
			const int t = oww.ent[0];
			if (!OWW_Lebt(t))
			{
				return;
			}
			gentity_t* te = &g_entities[t];
			const float d = Distance(te->currentOrigin, player->currentOrigin);
			if (owsp_aktiv >= 0 && !owsp[owsp_aktiv].gespielt)
			{
				// the thief leans at his corner until the player walks past (fixed place)
				if (Distance(player->currentOrigin, oww.pos) < owsp[owsp_aktiv].r && OW_PlayerCanSee(player, te->currentOrigin))
				{
					OWW_SpotGespielt();
					oww.phase_t = level.time;
				}
				else
				{
					oww.phase_t = level.time;
					return;
				}
			}
			if (d > 140.0f)
			{
				if (level.time - oww.phase_t > 45000)
				{
					OWW_TaktNach(OWW_RAUB, false);
					OWW_Ende(true); // he never got there: nothing happened
					return;
				}
				NPC_SetMoveGoal(te, const_cast<float*>(player->currentOrigin), 64, qfalse);
				te->NPC->goalEntity = te->NPC->tempGoal;
				te->NPC->goalRadius = 64;
				return;
			}
			OWW_Blicke(t, player->currentOrigin);
			te->NPC->goalEntity = nullptr;
			char nm[48];
			const bool sieht = OW_PlayerCanSee(player, te->currentOrigin);
			const bool ok = sieht && OWW_SzeneWahl("welt_raub", nm, sizeof nm) && OWZ_Play(nm, -1);
			oww.phase = ok ? 2 : 3;
			oww.phase_t = level.time;
			OWW_TaktNach(OWW_RAUB, ok);
			if (!ok)
			{
				oww.dialog = OW_DialogStartMit(t, "welt_raub");
			}
			return;
		}
		case 2:
			if (OWZ_Laeuft())
			{
				return;
			}
			oww.phase = 3;
			oww.phase_t = level.time;
			if (oww.art == OWW_RAUB && OWW_Lebt(oww.ent[0]))
			{
				oww.dialog = OW_DialogStartMit(oww.ent[0], "welt_raub");
			}
			return;
		case 3:
		default:
			if (oww.art == OWW_FEST && !oww.dialog && level.time - oww.phase_t > 12000 && oww.phase_t)
			{
				// the player had 12 s to step in (talk to the sergeant). Now it goes on by itself
				OWW_FestWuerfel();
				oww.phase = 4;
				oww.phase_t = level.time;
			}
			else if (oww.art == OWW_FEST && oww.phase == 3 && !OW_DialogOffen())
			{
				OWW_Halte(oww.ent[1], PLAYER_SURRENDER_START, 2200);
			}
			if (oww.art == OWW_RUHIG && level.time - oww.phase_t > 30000)
			{
				OWW_Ende(true);
			}
			return;
		}
	}
}

// ---------------- public ----------------

// every frame (cheap: works ten times a second)
void OWW_Frame(gentity_t* player)
{
	if (level.time < oww_last_time)
	{
		OWW_Ende(false); // new map: the entities are gone already
		oww_next_check = 0;
		oww_kampf_bis = 0;
		oww_fail_bis = 0;
		oww_folge_at = 0;
	}
	oww_last_time = level.time;
	{
		static char karte[MAX_QPATH] = "";
		static int geladen_um = -1;
		if (Q_stricmp(karte, level.mapname) || level.time < geladen_um)
		{
			Q_strncpyz(karte, level.mapname, sizeof karte);
			OWSP_Laden(); // v2.43c: the fixed places of this map
		}
		geladen_um = level.time;
	}
	if (!player || !player->client || player->health <= 0)
	{
		return;
	}
	if (level.time < oww_next_check)
	{
		return;
	}
	oww_next_check = level.time + 100;
	static int sek = 0;
	const bool tick = level.time / 1000 != sek;
	sek = level.time / 1000;
	if (tick)
	{
		gi.cvar_set("ow_welt_uhr", va("%d", OWW_Uhr() + 1)); // play seconds
		OWW_KampfUhr(player);
		if (oww_folge_at && level.time >= oww_folge_at && !OW_DialogOffen() && !OWZ_Laeuft())
		{
			oww_folge_at = 0;
			OW_Holonetz(oww_folge_text);
			if (oww_folge_cmd[0])
			{
				OW_RunCommandString(oww_folge_cmd, -1);
			}
		}
		if (oww_raub_offen > 0 && level.time >= oww_raub_at && !OW_DialogOffen() && !OWZ_Laeuft() && !oww.art)
		{
			// nothing is lost for good: a bounty hunter caught the thief
			OW_RunCommandString(va("credits +%d", oww_raub_offen), -1);
			OW_Holonetz(va("^3HOLONETZ:^7 Ein Kopfgeldjaeger hat einen Taschendieb gefasst. Deine %d Credits wurden dir ueberwiesen.",
				oww_raub_offen));
			oww_raub_offen = 0;
		}
	}
	if (oww.art)
	{
		OWW_Lauf(player);
		return;
	}
	if (!tick)
	{
		return;
	}
	const int stufe = OWW_Cvar("ow_ereignisse", "2", CVAR_ARCHIVE)->integer;
	// v2.43c: no more events around the player at random places. Only the fixed places of the map (Schauplaetze), whose
	// people stand there before he comes. The clock only keeps them apart (no two right after each other).
	if (stufe <= 0 || level.time < 20000 || level.time < oww_kampf_bis || level.time < oww_fail_bis || OWW_Gesperrt(player))
	{
		return;
	}
	OWSP_Frame(player);
}

// v2.43: the dialogue of an event person (dialog chooser in g_openworld_dialog.cpp), nullptr = none
const char* OWW_DialogName(const int ent)
{
	if (!oww.art || ent < MAX_CLIENTS)
	{
		return nullptr;
	}
	if (oww.art == OWW_FEST && (ent == oww.ent[0] || ent == oww.ent[2]))
	{
		oww.dialog = true;
		return "welt_fest";
	}
	if (oww.art == OWW_FEST && ent == oww.ent[1])
	{
		oww.dialog = true;
		return "welt_fest_zivil";
	}
	if (oww.art == OWW_RAUB && ent == oww.ent[0])
	{
		return "welt_raub";
	}
	if (oww.art == OWW_DUELL && ent == oww.ent[0])
	{
		return oww.phase == 5 ? "welt_duell_sieg" : oww.phase <= 3 ? "welt_duell" : nullptr;
	}
	if (oww.art == OWW_KONTROLLE && (ent == oww.ent[0] || ent == oww.ent[1]) && oww.phase <= 3)
	{
		oww.dialog = true;
		return "welt_kontrolle";
	}
	return nullptr;
}

// v2.43 dialogue command "welt WORT" (welt_fest / welt_raub)
void OWW_Befehl(const char* w)
{
	gentity_t* pl = &g_entities[0];
	if (!oww.art || !w)
	{
		return;
	}
	const int a = oww.ent[0], c = oww.ent[1], b = oww.ent[2];
	if (oww.art == OWW_DUELL)
	{
		// welt duell_an | duell_ab | schonen | toeten
		if (!Q_stricmp(w, "duell_an") && OWW_Lebt(a) && oww.phase <= 3)
		{
			if (OW_DuellStartEnt(a, 1200, 25, false) >= 0)
			{
				OW_DuellKnien();
				oww.phase = 4;
				oww.phase_t = oww.t0 = level.time;
			}
		}
		else if (!Q_stricmp(w, "duell_ab") && OWW_Lebt(a))
		{
			OWW_Halte(a, BOTH_BOW, 1200);
			OW_SendAway(a);
			oww.phase = 6;
			oww.phase_t = level.time;
		}
		else if (!Q_stricmp(w, "schonen"))
		{
			OWW_Befehl_Schonen(a);
		}
		else if (!Q_stricmp(w, "toeten") && OWW_Lebt(a))
		{
			gentity_t* ae = &g_entities[a];
			if (OW_BesiegtEnt() == a)
			{
				OW_BesiegtLos();
			}
			ae->flags &= ~(FL_GODMODE | FL_NOTARGET | FL_UNDYING);
			ae->svFlags &= ~SVF_ICARUS_FREEZE;
			G_Damage(ae, pl, pl, nullptr, ae->currentOrigin, ae->health + 100, DAMAGE_NO_PROTECTION | DAMAGE_NO_KNOCKBACK, MOD_SABER);
			oww.phase = 6;
			oww.phase_t = level.time;
		}
		return;
	}
	if (oww.art == OWW_KONTROLLE)
	{
		// welt k_frei | k_scan | k_trick | k_kampf
		oww.phase = 6;
		oww.phase_t = level.time;
		auto weg = [&]()
		{
			for (const int n : { a, c })
			{
				if (OWW_Lebt(n))
				{
					OW_SendAway(n);
				}
			}
		};
		auto kampf = [&]()
		{
			for (const int n : { a, c })
			{
				if (OWW_Lebt(n))
				{
					OW_MakeHostile(n);
					G_SetEnemy(&g_entities[n], pl);
				}
			}
		};
		if (!Q_stricmp(w, "k_frei"))
		{
			weg();
		}
		else if (!Q_stricmp(w, "k_scan"))
		{
			if (OWS_Ding("Spice") > 0)
			{
				gi.SendServerCommand(0, "cp \"^1Der Scanner piept. Spice! Festnehmen!\"");
				kampf();
			}
			else
			{
				gi.SendServerCommand(0, "cp \"^3Sauber. Weitergehen.\"");
				weg();
			}
		}
		else if (!Q_stricmp(w, "k_trick"))
		{
			const bool kann = pl->client && pl->client->ps.forcePowerLevel[FP_TELEPATHY] > 0;
			if (kann)
			{
				gi.SendServerCommand(0, "cp \"^3(glasiger Blick) Das sind nicht die... Weitergehen.\"");
				weg();
			}
			else
			{
				gi.SendServerCommand(0, "cp \"^1(lacht) Netter Versuch. Haende hoch!\"");
				kampf();
			}
		}
		else if (!Q_stricmp(w, "k_kampf"))
		{
			kampf();
		}
		return;
	}
	if (oww.art == OWW_FEST)
	{
		oww.phase = 4;
		if (!Q_stricmp(w, "frei"))
		{
			// they let him go (talked, bribed, mind trick)
			if (OWW_Lebt(c))
			{
				OW_SendAway(c);
			}
			if (OWW_Lebt(a))
			{
				OW_SendAway(a);
			}
			if (OWW_Lebt(b))
			{
				OW_SendAway(b);
			}
			OWW_Folge(Q_irand(150000, 270000), "^3NACHRICHT:^7 Der Mann, den du bei der Festnahme befreit hast, hat dich gefunden. Er schickt dir 150 Credits und dankt dir.",
				"credits +150");
		}
		else if (!Q_stricmp(w, "helfen"))
		{
			if (OWW_Lebt(c))
			{
				OWW_Halte(c, PLAYER_SURRENDER_START, 0);
				OW_SendAway(c);
			}
			if (OWW_Lebt(a))
			{
				OW_SendAway(a);
			}
			if (OWW_Lebt(b))
			{
				OW_SendAway(b);
			}
			OW_RufWortAdd(OWW_RufWort(oww.seite), 3);
		}
		else if (!Q_stricmp(w, "kampf"))
		{
			for (const int n : { a, b })
			{
				if (OWW_Lebt(n))
				{
					gentity_t* e = &g_entities[n];
					OW_SetTeam(e, TEAM_ENEMY, false);
					e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
					G_SetEnemy(e, pl);
				}
			}
			if (OWW_Lebt(c))
			{
				g_entities[c].NPC->scriptFlags |= SCF_RUNNING;
				OW_SendAway(c);
			}
		}
		else if (!Q_stricmp(w, "weiter"))
		{
			oww.dialog = false;
			oww.phase = 3;
			oww.phase_t = level.time - 9000; // 3 more seconds, then it goes on by itself
		}
		return;
	}
	if (oww.art == OWW_RAUB)
	{
		if (!Q_stricmp(w, "zahlen"))
		{
			const int cr = gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer;
			const int n = cr < 200 ? cr : 200;
			if (n > 0)
			{
				OW_RunCommandString(va("credits -%d", n), -1);
			}
			oww.beute = n;
			oww_raub_offen = n;
			oww_raub_at = level.time + 300000; // 5 minutes: then a bounty hunter brings it back
			if (OWW_Lebt(a))
			{
				g_entities[a].NPC->scriptFlags |= SCF_RUNNING;
				OW_SendAway(a);
			}
			OW_Holonetz(va("^3RAUB:^7 %d Credits weg. Er rennt. Wenn du ihn erwischst, gehoeren sie wieder dir.", n));
		}
		else if (!Q_stricmp(w, "kampf"))
		{
			if (OWW_Lebt(a))
			{
				gentity_t* e = &g_entities[a];
				OW_SetTeam(e, TEAM_ENEMY, false);
				e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
				G_SetEnemy(e, pl);
			}
		}
		else if (!Q_stricmp(w, "trick") || !Q_stricmp(w, "weg"))
		{
			if (OWW_Lebt(a))
			{
				OW_SendAway(a);
			}
		}
		else if (!Q_stricmp(w, "drohen"))
		{
			OW_RunCommandString("credits +50", -1);
			if (OWW_Lebt(a))
			{
				g_entities[a].NPC->scriptFlags |= SCF_RUNNING;
				OW_SendAway(a);
			}
			OW_Holonetz("^3RAUB:^7 Er laesst seinen eigenen Beutel fallen und rennt. 50 Credits.");
		}
	}
}

// console: ow_ereignis fest|raub|ruhig (test now), ow_ereignis aus (end the running one)
bool OWW_Konsole(const char* cmd)
{
	if (!Q_stricmp(cmd, "ow_schauplatz"))
	{
		// ow_schauplatz fest|raub|ruhig [RADIUS]: a new fixed place where you stand, the people look where you look
		gentity_t* pl = &g_entities[0];
		if (!pl->inuse || !pl->client || gi.argc() < 2)
		{
			gi.Printf("[Weltszene] ow_schauplatz fest|raub|ruhig [radius]  (stell dich dorthin, wo die Leute stehen sollen)\n");
			return true;
		}
		const char* art = !Q_stricmp(gi.argv(1), "raub") ? "raub" : !Q_stricmp(gi.argv(1), "ruhig") ? "ruhig"
			: !Q_stricmp(gi.argv(1), "duell") ? "duell" : !Q_stricmp(gi.argv(1), "kontrolle") ? "kontrolle" : "fest";
		const char* line = va("schauplatz %s %s %.0f %.0f %.0f %.0f%s\r\n", level.mapname, art, pl->currentOrigin[0],
			pl->currentOrigin[1], pl->currentOrigin[2], pl->client->ps.viewangles[YAW],
			gi.argc() > 2 ? va(" radius %d", atoi(gi.argv(2))) : "");
		fileHandle_t f = 0;
		gi.FS_FOpenFile("openworld/schauplaetze_eigene.txt", &f, FS_APPEND);
		if (!f)
		{
			gi.Printf(S_COLOR_RED "[Weltszene] Konnte openworld/schauplaetze_eigene.txt nicht schreiben\n");
			return true;
		}
		gi.FS_Write(line, strlen(line), f);
		gi.FS_FCloseFile(f);
		gi.Printf("[Weltszene] Schauplatz gespeichert: %s", line);
		OWSP_Laden();
		return true;
	}
	if (Q_stricmp(cmd, "ow_ereignis"))
	{
		return false;
	}
	gentity_t* pl = &g_entities[0];
	const char* w = gi.argc() > 1 ? gi.argv(1) : "";
	if (!Q_stricmp(w, "aus"))
	{
		OWW_Ende(true);
		return true;
	}
	const int art = !Q_stricmp(w, "raub") ? OWW_RAUB : !Q_stricmp(w, "ruhig") ? OWW_RUHIG : !Q_stricmp(w, "duell") ? OWW_DUELL
		: !Q_stricmp(w, "kontrolle") ? OWW_KONTROLLE : OWW_FEST;
	if (!pl->inuse || !pl->client)
	{
		return true;
	}
	if (!OWW_Start(art, pl))
	{
		gi.Printf("[Weltszene] Kein passender Platz vor dir (geh auf einen Platz mit Ecken und Gassen, Laufnetz noetig)\n");
	}
	else
	{
		oww.test = true;
	}
	return true;
}
