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
// Scenes in openworld/szenen.txt: welt_fest_SEITE_N, welt_raub_N, welt_ruhig_SEITE_N (SEITE klon imp droide unter),
// actors w1..w4. Dialogues in dialoge.txt: welt_fest, welt_raub.
// ======================================================================

bool OW_DialogStartMit(int ent, const char* name); // g_openworld_holo.inc

namespace
{
	enum { OWW_KEINE = 0, OWW_FEST, OWW_RAUB, OWW_RUHIG };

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
		memset(&oww, 0, sizeof oww);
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
		const float yaw = Q_flrand(0, 360);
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
		gentity_t* t = OWW_Spawn("human_merc|Rodian|Weequay|human_merc_key", OW_BUERGER, "keine", at, vectoyaw(d), 0, 0);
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
		const float yaw = Q_flrand(0, 360);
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

	bool OWW_Start(const int art, const gentity_t* player)
	{
		OWW_Ende(false);
		bool ok = false;
		switch (art)
		{
		case OWW_FEST: ok = OWW_StartFest(player); break;
		case OWW_RAUB: ok = OWW_StartRaub(player); break;
		case OWW_RUHIG: ok = OWW_StartRuhig(player); break;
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
		gi.Printf("[Weltszene] %s bei %.0f %.0f\n", art == OWW_FEST ? "Festnahme" : art == OWW_RAUB ? "Raub" : "Ruhiger Moment",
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

	void OWW_Lauf(gentity_t* player)
	{
		const int ttl = level.time - oww.t0;
		bool alle_weg = true;
		for (const int n : oww.ent)
		{
			alle_weg &= !OWW_Lebt(n);
		}
		if (alle_weg || ttl > 240000 || (oww.phase == 1 && Distance(player->currentOrigin, oww.pos) > 2600.0f))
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
		switch (oww.phase)
		{
		case 1:
		{
			if (oww.art == OWW_RUHIG)
			{
				// people are talking (stage 0): when he is close and sees them, they say something (subtitles only)
				OWW_Halte(oww.ent[0], Q_irand(0, 1) ? BOTH_TALK1 : BOTH_TALKGESTURE1, 2200);
				OWW_Halte(oww.ent[1], BOTH_STAND4, 2200);
				if (Distance(player->currentOrigin, oww.pos) < 520.0f && OW_PlayerCanSee(player, oww.pos))
				{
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
				if (oww.blick >= 1500)
				{
					char nm[48];
					const bool ok = OWW_SzeneWahl(va("welt_fest_%s", OWW_SeiteWort(oww.seite)), nm, sizeof nm) && OWZ_Play(nm, -1);
					oww.phase = ok ? 2 : 3;
					oww.phase_t = level.time;
					OWW_TaktNach(OWW_FEST, ok);
				}
				else if (level.time - oww.phase_t > 90000)
				{
					// he never looked: it ends by itself, no scene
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
	if (stufe <= 0 || level.time < 180000 || level.time < oww_kampf_bis || level.time < oww_fail_bis ||
		OWW_Uhr() < OWW_Cvar("ow_welt_naechst", "0", 0)->integer || OWW_Gesperrt(player))
	{
		return;
	}
	if (!OWW_Start(OWW_Wahl(), player))
	{
		oww_fail_bis = level.time + 60000; // no place now: one minute later, never a loop
	}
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
	const int art = !Q_stricmp(w, "raub") ? OWW_RAUB : !Q_stricmp(w, "ruhig") ? OWW_RUHIG : OWW_FEST;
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
