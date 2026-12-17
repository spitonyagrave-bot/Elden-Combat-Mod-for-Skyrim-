// ======================================================================
// v2.51 (Joel 17.12.2026): MACHT-PRUEFUNGEN (Expertenrunde 16).
// Included at the end of g_openworld.cpp (same unit: spawner helpers, werte, holonet notices).
//
// Four powers, three stages each. Sith path (Sith-Akademie, Korriban): Wuergen and Machtblitz.
// Jedi path (Jedi-Tempel): Elektrisches Urteil (the light side's green lightning of Plo Koon and Nomi Sunrider,
// Legends) and Abstossen (Movie Duels' Force Repulse). The first trial chooses the path for good.
// Model: the Force trials of Fallen Order and Survivor, but no jump and run (Joel): Sith occultism and alchemy,
// Jedi meditation and the inner demon. You are alone there: every other figure of the map is hidden and frozen.
//
// A stage has four acts:
//   1 RITUAL      Sith: three altars, hold Use 3 s, the altar asks the Sith lore (Code, alchemy, the tomb world).
//                 Jedi: three meditation stones, kneel still 6 s (crouch, do not move), then a question of the
//                 Code. From stage 2 a voice tempts you while you meditate. A wrong answer = a manifestation.
//   2 PROBE       the trained power against spirits: only the power breaks them (grip time, lightning damage,
//                 one repulse hit). Judgment: an echo of a youngling stands among them: hit it and you fail.
//   3 DAEMON      Sith: the shadow of a Sith lord. Jedi: your inner demon (your own figure, red blade). Their guard
//                 opens only for 6 s after a hit with your power. On their knees: the Sith finishes it with the power,
//                 the Jedi lets go (striking it down fails the act).
//   4 LOHN        the power rises to the stage, and you choose one of two abilities.
// Then the next stage waits: ow_mp_warten minutes of play time (default 45). Not overpowered (Joel).
// Rules (Joel): at most 4 enemies, one check every 0.25 s, nothing piles up, all gone on a map change, nobody dies:
// at the end of your strength the vision breaks and the act starts again.
// Console: ow_pruefung status | frei | reise sith|jedi | start KRAFT | stufe KRAFT N | ende
// ======================================================================

void OWMP_MapInit();
void OWMP_Frame(gentity_t* player);
bool OWMP_Konsole(const char* cmd);
void OWMP_Befehl(const char* w2, const char* w3, int npc);
const char* OWMP_DialogName(int ent);
bool OWMP_Aktiv();
int OWMP_GeistFarbe(int ent);
int OWMP_Schaden(gentity_t* targ, gentity_t* attacker, int damage, int mod);
void OWMP_RepulsZiel(gentity_t* self, gentity_t* target);
bool OWMP_UrteilAn(int ent);
void OWMP_Input(int buttons, int upmove, bool blocked);
extern void G_Knockdown(gentity_t* self, gentity_t* attacker, const vec3_t push_dir, float strength,
	qboolean breakSaberLock);
extern void TeleportPlayer(gentity_t* player, vec3_t origin, vec3_t angles);
bool OW_DialogStartMit(int ent, const char* name); // g_openworld_holo.inc
extern void OW_SendAway(int entnum);
bool OW_DialogOffen(); // g_openworld_dialog.cpp

namespace
{
	enum { MPK_WUERGEN = 0, MPK_BLITZ, MPK_URTEIL, MPK_REPULS, MPK_NUM };
	const char* const mpk_wort[MPK_NUM] = { "wuergen", "blitz", "urteil", "repuls" };
	const char* const mpk_wert[MPK_NUM] = { "mp_wuergen", "mp_blitz", "mp_urteil", "mp_repuls" };
	const char* const mpk_name[MPK_NUM] = { "Wuergen", "Machtblitz", "Elektrisches Urteil", "Abstossen" };
	const int mpk_fp[MPK_NUM] = { FP_GRIP, FP_LIGHTNING, FP_LIGHTNING, FP_REPULSE };

	// the abilities: [power][stage-1][choice-1]
	const char* const mpk_faeh[MPK_NUM][3][2] = {
		{ { "Eiserner Griff", "Atemraub" }, { "Wuergewurf", "Genickbruch" }, { "Vaders Zorn", "Dunkler Atem" } },
		{ { "Kettenblitz", "Laehmung" }, { "Ueberladung", "Dunkle Ernte" }, { "Zorn des Imperators", "Sturmkrone" } },
		{ { "Laeuterung", "Gerechter Zorn" }, { "Schonung", "Kette des Urteils" }, { "Sonnensturm", "Schild des Urteils" } },
		{ { "Wucht", "Ruhiger Atem" }, { "Entwaffnen", "Spiegelschild" }, { "Machtwelle", "Heilende Stille" } },
	};

	// maps: the Sith academy is measured (26 spawn points on the four arms of the octagon hall); the Jedi temple is the
	// first map of the list that exists in the game (Vermutung: duel_jt_tfu is the Jedi temple duel map of Movie Duels)
	const char* MPK_AKADEMIE = "duel_korriban_sith_academy";
	const char* MPK_TEMPEL_LISTE = "duel_jt_tfu|md_jt|duel_jedi_dojo|the_academy_v3|duel_yavin";

	// figures. "~teil" = any NPC whose name or model holds the part (OW_Aufloesen), then the base game names.
	const char* MPT_TOR_SITH = "~sith+kotor|md_sith_eradicator|Desann|RebornMaster|reborn";
	const char* MPT_TOR_JEDI = "jeditrainer|~jedi+master|Luke|jedi";
	const char* MPT_GEIST_SITH = "~sith+kotor|md_darkjedi|reborn_new|rebornfencer|reborn";
	const char* MPT_SCHATTEN = "~darkjedi|reborn_new|rebornforceuser|reborn";
	const char* MPT_LORD = "~ragnos|~tulak|~sith_lord|RebornMaster|rebornboss|Desann|reborn";
	const char* MPT_JUENGLING = "~youngling|~padawan|jedi2|jedi";
	const char* MPT_DAEMON_ERSATZ = "~darkjedi|reborn_new|reborn";

	enum { MPA_AUS = 0, MPA_TOR, MPA_RITUAL, MPA_PROBE, MPA_DAEMON, MPA_LOHN };
	enum { MPR_NICHTS = 0, MPR_GEIST, MPR_LORD, MPR_ECHO, MPR_TOR };

	struct owmp_t
	{
		bool karte = false;      // this map was reached for a trial
		bool sith = true;        // path of this visit
		int kraft = -1;          // running trial
		int stufe = 0;
		int akt = MPA_AUS;
		int akt_seit = 0;
		int next = 0;
		int tor = -1;            // the gatekeeper (blue or red spirit)
		vec3_t start = { 0, 0, 0 };
		float start_yaw = 0;
		// places
		vec3_t spot[32];
		int num_spot = 0;
		vec3_t altar[3];
		bool altar_ok[3] = { false, false, false };
		int altar_akt = -1;      // the altar the player works at
		int halten_ms = 0;       // Use held / kneeling still
		bool frage_offen = false;
		bool versuchung = false; // tempted at this stone already
		int manifest = 0;        // spirits of a wrong answer still alive
		// spirits
		int rolle[MAX_GENTITIES];
		float wert[MAX_GENTITIES]; // grip ms or lightning damage taken
		int gebrochen = 0;       // spirits broken in the PROBE act
		int ziel = 0;
		int echo_seit = 0;
		bool echo_gezeigt = false;
		// demon
		int lord = -1;
		int offen_bis = 0;
		bool kniet = false;
		int naechste_zeile = 0;
		int zeile = 0;
		bool frage_daemon = false;
		// input
		int buttons = 0;
		int upmove = 0;
		bool blocked = false;
		int fail_um = 0;
		int ankunft_um = 0;
		int versteckt_next = 0;
	};
	owmp_t owmp;

	// abilities in force everywhere
	int owmp_griff_ziel = -1;
	int owmp_blitz_seit = 0;
	int owmp_spiegel_bis = 0;
	int owmp_repuls_blast = 0;
	int owmp_repuls_atem = 0;
	int owmp_minute = 0;
	int owmp_pflege = 0;
	bool owmp_rekursion = false;
	int owmp_geschont[MAX_GENTITIES];
	int owmp_kraft_zurueck_um = 0;

	int OWMP_Stufe(const int k)
	{
		return k >= 0 && k < MPK_NUM ? OWS_GetWert(mpk_wert[k]) : 0;
	}

	int OWMP_Faeh(const int k, const int s)
	{
		return OWS_GetWert(va("mp_f_%s%d", mpk_wort[k], s)); // 0 none, 1 first, 2 second
	}

	bool OWMP_Hat(const int k, const int s, const int wahl)
	{
		return OWMP_Stufe(k) >= s && OWMP_Faeh(k, s) == wahl;
	}

	void OWMP_Wert(const char* n, const int v)
	{
		if (OWS_GetWert(n) != v)
		{
			OWS_PutWert(n, v); // the save file is written only when it changes
		}
	}

	void OWMP_Cp(const char* text)
	{
		gi.SendServerCommand(0, va("cp \"%s\"", text));
	}

	int OWMP_Warten()
	{
		const int m = gi.cvar("ow_mp_warten", "45", CVAR_ARCHIVE)->integer;
		return m < 0 ? 0 : m;
	}

	int OWMP_RestMinuten()
	{
		const int r = OWS_GetWert("mp_ab") - OWS_GetWert("mp_zeit");
		return r > 0 ? r : 0;
	}

	const char* OWMP_TempelKarte()
	{
		static char out[64];
		char buf[160];
		Q_strncpyz(buf, gi.cvar("ow_mp_tempel", MPK_TEMPEL_LISTE, CVAR_ARCHIVE)->string, sizeof buf);
		for (char* t = strtok(buf, "|"); t; t = strtok(nullptr, "|"))
		{
			fileHandle_t f = 0;
			const int len = gi.FS_FOpenFile(va("maps/%s.bsp", t), &f, FS_READ);
			if (f)
			{
				gi.FS_FCloseFile(f);
			}
			if (len > 0)
			{
				Q_strncpyz(out, t, sizeof out);
				return out;
			}
		}
		return nullptr;
	}

	bool OWMP_Lebt(const int n)
	{
		if (n < MAX_CLIENTS || n >= MAX_GENTITIES)
		{
			return false;
		}
		const gentity_t* e = &g_entities[n];
		return e->inuse && e->client && e->NPC && e->health > 0 && owmp.rolle[n] != MPR_NICHTS;
	}

	int OWMP_Zahl(const int rolle)
	{
		int z = 0;
		for (int i = MAX_CLIENTS; i < MAX_GENTITIES; i++)
		{
			z += owmp.rolle[i] == rolle && OWMP_Lebt(i) ? 1 : 0;
		}
		return z;
	}

	int OWMP_Feinde()
	{
		return OWMP_Zahl(MPR_GEIST) + OWMP_Zahl(MPR_LORD);
	}

	void OWMP_Weg(const int n, const bool effekt)
	{
		if (n < MAX_CLIENTS || n >= MAX_GENTITIES)
		{
			return;
		}
		gentity_t* e = &g_entities[n];
		owmp.rolle[n] = MPR_NICHTS;
		owmp.wert[n] = 0;
		if (!e->inuse)
		{
			return;
		}
		if (effekt)
		{
			G_PlayEffect(owmp.sith ? "force/drain_hand" : "env/small_fire_blue", e->currentOrigin);
		}
		if (e->NPC && e->NPC->tempGoal)
		{
			G_FreeEntity(e->NPC->tempGoal);
			e->NPC->tempGoal = nullptr;
		}
		G_FreeEntity(e);
	}

	void OWMP_AlleWeg(const bool tor_auch)
	{
		for (int i = MAX_CLIENTS; i < MAX_GENTITIES; i++)
		{
			if (owmp.rolle[i] != MPR_NICHTS && (tor_auch || owmp.rolle[i] != MPR_TOR))
			{
				OWMP_Weg(i, false);
			}
		}
		if (tor_auch)
		{
			owmp.tor = -1;
		}
		owmp.lord = -1;
	}

	void OWMP_Rot(gentity_t* e)
	{
		for (auto& s : e->client->ps.saber)
		{
			for (auto& b : s.blade)
			{
				b.color = SABER_RED;
			}
		}
	}

	// a figure at a place: types like OW_HoloSpawnNpc, team enemy (fights) or neutral (gatekeeper, echo)
	gentity_t* OWMP_Spawn(const char* types, const vec3_t at, const float yaw, const bool feind, const int rolle)
	{
		char buf[200];
		Q_strncpyz(buf, OW_Aufloesen(types), sizeof buf);
		const char* pick = nullptr;
		for (char* t = strtok(buf, "|"); t; t = strtok(nullptr, "|"))
		{
			if (OW_NpcExists(t))
			{
				pick = t;
				break;
			}
		}
		if (!pick)
		{
			gi.Printf(S_COLOR_YELLOW "[Pruefung] keine Figur fuer '%s'\n", types);
			return nullptr;
		}
		vec3_t fl;
		vec3_t hoch;
		VectorCopy(at, hoch);
		hoch[2] += 32;
		if (!OW_DropToFloor(hoch, fl))
		{
			VectorCopy(at, fl);
		}
		gentity_t* spawner = G_Spawn();
		if (!spawner)
		{
			return nullptr;
		}
		G_SetOrigin(spawner, fl);
		VectorCopy(fl, spawner->s.origin);
		spawner->s.angles[YAW] = AngleNormalize360(yaw);
		spawner->NPC_type = G_NewString(pick);
		spawner->NPC_targetname = G_NewString("ow_mp");
		spawner->count = 1;
		spawner->delay = 0;
		spawner->wait = 500;
		spawner->NPC_overrideTeam = feind ? TEAM_ENEMY : TEAM_NEUTRAL;
		spawner->spawnflags |= 64; // no telefrag wait, no kill box (as the holonet figure)
		gentity_t* npc = NPC_Spawn_Do(spawner, qtrue);
		if (!npc)
		{
			if (spawner->inuse)
			{
				G_FreeEntity(spawner);
			}
			return nullptr;
		}
		if (!npc->client || !npc->NPC || npc->health <= 0 || npc->e_ThinkFunc == thinkF_NPC_Begin)
		{
			if (npc->NPC && npc->NPC->tempGoal)
			{
				G_FreeEntity(npc->NPC->tempGoal);
				npc->NPC->tempGoal = nullptr;
			}
			G_FreeEntity(npc);
			return nullptr;
		}
		owmp.rolle[npc->s.number] = rolle;
		owmp.wert[npc->s.number] = 0;
		npc->contents = CONTENTS_BODY; // solid again (the spawn was non-solid)
		npc->flags |= FL_UNDYING;       // a spirit does not die: only the power breaks it
		if (feind)
		{
			OW_SetTeam(npc, TEAM_ENEMY, true);
			G_SetEnemy(npc, &g_entities[0]);
			if (owmp.sith || rolle == MPR_LORD)
			{
				OWMP_Rot(npc);
			}
		}
		else
		{
			npc->flags |= FL_NOTARGET | FL_GODMODE;
			npc->takedamage = rolle == MPR_ECHO ? qtrue : qfalse; // the echo can be hit (that is the test)
			npc->NPC->behaviorState = npc->NPC->defaultBehavior = BS_DEFAULT;
			npc->NPC->scriptFlags &= ~SCF_LOOK_FOR_ENEMIES;
			if (npc->client->ps.weapon == WP_SABER)
			{
				npc->client->ps.SaberDeactivate();
			}
		}
		G_PlayEffect(owmp.sith ? "force/drain_hand" : "env/small_fire_blue", fl);
		return npc;
	}

	// --- places: the spawn points of the map (duel maps have many), else a ring around the arrival ---
	void OWMP_Orte()
	{
		owmp.num_spot = 0;
		for (int i = MAX_CLIENTS; i < MAX_GENTITIES && owmp.num_spot < 32; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (!e->inuse || !e->classname)
			{
				continue;
			}
			if (Q_stricmp(e->classname, "info_player_start") && Q_stricmp(e->classname, "info_player_deathmatch"))
			{
				continue;
			}
			VectorCopy(e->s.origin, owmp.spot[owmp.num_spot]);
			owmp.num_spot++;
		}
	}

	// the free floor around a point (for spirits): ring, nearest first that fits
	bool OWMP_Ring(const vec3_t mitte, const float r, const int k, vec3_t out)
	{
		for (int t = 0; t < 8; t++)
		{
			const float w = (k * 77 + t * 45) * (M_PI / 180.0f);
			vec3_t at = { mitte[0] + cosf(w) * r, mitte[1] + sinf(w) * r, mitte[2] + 40.0f };
			trace_t tr;
			vec3_t von;
			VectorCopy(mitte, von);
			von[2] += 40.0f;
			gi.trace(&tr, von, nullptr, nullptr, at, ENTITYNUM_NONE, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
			if (tr.fraction < 0.9f)
			{
				continue;
			}
			vec3_t fl;
			if (OW_DropToFloor(at, fl) && fabs(fl[2] - mitte[2]) < 96.0f)
			{
				VectorCopy(fl, out);
				return true;
			}
		}
		return false;
	}

	// where a spirit comes from: a spawn point 450..1600 away, else a ring around the player
	void OWMP_GeistOrt(const int k, vec3_t out)
	{
		const gentity_t* pl = &g_entities[0];
		int gute[32], n = 0;
		for (int i = 0; i < owmp.num_spot; i++)
		{
			const float d = Distance(owmp.spot[i], pl->currentOrigin);
			if (d > 450.0f && d < 1600.0f)
			{
				gute[n++] = i;
			}
		}
		if (n > 0)
		{
			VectorCopy(owmp.spot[gute[(k * 7 + level.time / 1000) % n]], out);
			return;
		}
		if (!OWMP_Ring(pl->currentOrigin, 380.0f, k, out) && !OWMP_Ring(pl->currentOrigin, 220.0f, k, out))
		{
			VectorCopy(pl->currentOrigin, out);
			out[0] += 200.0f;
		}
	}

	// three altars / stones: spawn points 300..1100 from the start, as far apart as possible
	void OWMP_Altaere()
	{
		int gewaehlt = 0;
		bool genommen[32] = {};
		while (gewaehlt < 3)
		{
			int best = -1;
			float best_w = -1.0f;
			for (int i = 0; i < owmp.num_spot; i++)
			{
				if (genommen[i])
				{
					continue;
				}
				const float d = Distance(owmp.spot[i], owmp.start);
				if (d < 300.0f || d > 1100.0f)
				{
					continue;
				}
				float w = 100000.0f;
				for (int a = 0; a < gewaehlt; a++)
				{
					const float da = Distance(owmp.spot[i], owmp.altar[a]);
					w = da < w ? da : w;
				}
				if (w > best_w)
				{
					best_w = w;
					best = i;
				}
			}
			if (best < 0)
			{
				break;
			}
			genommen[best] = true;
			VectorCopy(owmp.spot[best], owmp.altar[gewaehlt]);
			gewaehlt++;
		}
		for (int a = gewaehlt; a < 3; a++)
		{
			if (!OWMP_Ring(owmp.start, 320.0f, a * 3 + 1, owmp.altar[a]))
			{
				VectorCopy(owmp.start, owmp.altar[a]);
				owmp.altar[a][0] += 250.0f * (a - 1);
				owmp.altar[a][1] += 250.0f;
			}
		}
	}

	// --- alone: every figure that is not ours is hidden and frozen (companions keep their state) ---
	void OWMP_Allein()
	{
		for (int i = MAX_CLIENTS; i < MAX_GENTITIES; i++)
		{
			gentity_t* e = &g_entities[i];
			if (!e->inuse || !e->client || !e->NPC || owmp.rolle[i] != MPR_NICHTS)
			{
				continue;
			}
			if (e->client->NPC_class == CLASS_VEHICLE)
			{
				continue;
			}
			e->s.eFlags |= EF_NODRAW;
			e->svFlags |= SVF_ICARUS_FREEZE;
			e->flags |= FL_NOTARGET | FL_GODMODE;
			e->takedamage = qfalse;
			e->contents = 0;
			G_ClearEnemy(e);
			VectorClear(e->client->ps.velocity);
		}
		gentity_t* pl = &g_entities[0];
		if (pl->enemy && pl->enemy->s.number >= MAX_CLIENTS && owmp.rolle[pl->enemy->s.number] == MPR_NICHTS)
		{
			pl->enemy = nullptr;
		}
	}

	// --- the powers stay what the trials gave (map change, hero change, load) ---
	void OWMP_KraeftePflegen(gentity_t* pl)
	{
		playerState_t& ps = pl->client->ps;
		for (int k = 0; k < MPK_NUM; k++)
		{
			const int s = OWMP_Stufe(k);
			if (s <= 0)
			{
				continue;
			}
			const int fp = mpk_fp[k];
			ps.forcePowersKnown |= 1 << fp;
			if (ps.forcePowerLevel[fp] < s)
			{
				ps.forcePowerLevel[fp] = s;
			}
			if (ps.forcePowerMax < 100)
			{
				ps.forcePowerMax = 100;
			}
		}
	}

	bool OWMP_KraftAktiv(const int k)
	{
		const gentity_t* pl = &g_entities[0];
		return pl->client && pl->client->ps.forcePowersActive & 1 << mpk_fp[k];
	}

	bool OWMP_Dunkel(const gentity_t* e)
	{
		if (!e->client)
		{
			return false;
		}
		const class_t c = e->client->NPC_class;
		if (c == CLASS_REBORN || c == CLASS_SHADOWTROOPER || c == CLASS_DESANN || c == CLASS_TAVION)
		{
			return true;
		}
		if (e->client->ps.weapon == WP_SABER && e->client->ps.saber[0].blade[0].color == SABER_RED)
		{
			return true;
		}
		const char* s = e->s.number >= MAX_CLIENTS ? OW_NpcSeiteName(e->s.number) : nullptr;
		return s && (!Q_stricmp(s, "sith") || !Q_stricmp(s, "inquisitor"));
	}

	gentity_t* OWMP_Naechster(const gentity_t* bei, const gentity_t* ohne, const float r)
	{
		gentity_t* best = nullptr;
		float bd = r;
		for (int i = MAX_CLIENTS; i < MAX_GENTITIES; i++)
		{
			gentity_t* e = &g_entities[i];
			if (e == ohne || e == bei || !e->inuse || !e->client || !e->NPC || e->health <= 0 || !e->takedamage)
			{
				continue;
			}
			if (e->client->playerTeam != TEAM_ENEMY && e->enemy != &g_entities[0])
			{
				continue;
			}
			const float d = Distance(e->currentOrigin, bei->currentOrigin);
			if (d < bd)
			{
				bd = d;
				best = e;
			}
		}
		return best;
	}

	void OWMP_Heilen(gentity_t* pl, const int n)
	{
		const int mx = pl->client->ps.stats[STAT_MAX_HEALTH];
		pl->health = pl->health + n > mx ? mx : pl->health + n;
		pl->client->ps.stats[STAT_HEALTH] = pl->health;
	}

	void OWMP_Macht(gentity_t* pl, const int n)
	{
		playerState_t& ps = pl->client->ps;
		ps.forcePower = ps.forcePower + n > ps.forcePowerMax ? ps.forcePowerMax : ps.forcePower + n;
	}

	// ---------------- the acts ----------------

	void OWMP_RitualStart();
	void OWMP_ProbeStart();
	void OWMP_DaemonStart();

	const char* OWMP_TorDialog()
	{
		return owmp.sith ? "mp_tor_sith" : "mp_tor_jedi";
	}

	void OWMP_Akt(const int akt)
	{
		owmp.akt = akt;
		owmp.akt_seit = level.time;
		owmp.halten_ms = 0;
		owmp.altar_akt = -1;
		owmp.frage_offen = false;
	}

	void OWMP_TorSpawn()
	{
		gentity_t* pl = &g_entities[0];
		if (OWMP_Lebt(owmp.tor) || !pl->client)
		{
			return;
		}
		vec3_t fwd, at;
		const vec3_t ya = { 0, owmp.start_yaw, 0 };
		AngleVectors(ya, fwd, nullptr, nullptr);
		VectorMA(owmp.start, 160.0f, fwd, at);
		gentity_t* e = OWMP_Spawn(owmp.sith ? MPT_TOR_SITH : MPT_TOR_JEDI, at, owmp.start_yaw + 180.0f, false, MPR_TOR);
		if (!e)
		{
			return;
		}
		owmp.tor = e->s.number;
		e->svFlags |= SVF_ICARUS_FREEZE;
		e->takedamage = qfalse;
		e->fullName = G_NewString(owmp.sith ? "Waechter der Akademie" : "Hueter des Tempels");
	}

	// a trial gives the power for its duration; without the reward it is taken back (no farming by aborting)
	void OWMP_KraftZurueck()
	{
		char v[64];
		gi.Cvar_VariableStringBuffer("ow_mp_vorher", v, sizeof v);
		if (!v[0] || !Q_stricmp(v, "0"))
		{
			return;
		}
		int fp = -1, lvl = 0, kannte = 0;
		if (sscanf(v, "%d %d %d", &fp, &lvl, &kannte) == 3 && fp >= 0 && fp < NUM_FORCE_POWERS)
		{
			gentity_t* pl = &g_entities[0];
			if (pl->inuse && pl->client)
			{
				pl->client->ps.forcePowerLevel[fp] = lvl;
				if (!kannte)
				{
					pl->client->ps.forcePowersKnown &= ~(1 << fp);
				}
			}
		}
		gi.cvar_set("ow_mp_vorher", "0");
	}

	void OWMP_Ende(const bool heim)
	{
		OWMP_KraftZurueck();
		OWMP_AlleWeg(heim);
		owmp.kraft = -1;
		owmp.stufe = 0;
		owmp.kniet = false;
		OWMP_Akt(heim ? MPA_AUS : MPA_TOR);
		gentity_t* pl = &g_entities[0];
		pl->flags &= ~FL_UNDYING;
		if (heim)
		{
			owmp.karte = false;
			char ziel[64];
			gi.Cvar_VariableStringBuffer("ow_mp_rueck", ziel, sizeof ziel);
			gi.cvar_set("ow_mp_aktiv", "0");
			if (!ziel[0])
			{
				Q_strncpyz(ziel, "ffa_ns_hideout", sizeof ziel);
			}
			OWF_Reise(ziel);
		}
	}

	void OWMP_Scheitern(const char* warum)
	{
		gentity_t* pl = &g_entities[0];
		OWMP_Cp(va("^1DIE VISION ZERBRICHT^7\n%s", warum));
		OW_Holonetz(va("^1Pruefung:^7 %s Der Akt beginnt von vorn.", warum));
		for (int i = MAX_CLIENTS; i < MAX_GENTITIES; i++)
		{
			if (owmp.rolle[i] == MPR_GEIST || owmp.rolle[i] == MPR_LORD || owmp.rolle[i] == MPR_ECHO)
			{
				OWMP_Weg(i, true);
			}
		}
		owmp.lord = -1;
		owmp.kniet = false;
		owmp.frage_daemon = false;
		owmp.manifest = 0;
		OWMP_Heilen(pl, 999);
		pl->client->ps.forcePower = pl->client->ps.forcePowerMax;
		vec3_t ang = { 0, owmp.start_yaw, 0 };
		vec3_t at;
		VectorCopy(owmp.start, at);
		TeleportPlayer(pl, at, ang);
		const int a = owmp.akt;
		owmp.fail_um = level.time;
		if (a == MPA_RITUAL)
		{
			OWMP_RitualStart();
		}
		else if (a == MPA_PROBE)
		{
			OWMP_ProbeStart();
		}
		else if (a == MPA_DAEMON)
		{
			OWMP_DaemonStart();
		}
	}

	void OWMP_RitualStart()
	{
		OWMP_Akt(MPA_RITUAL);
		for (bool& b : owmp.altar_ok)
		{
			b = false;
		}
		owmp.manifest = 0;
		owmp.versuchung = false;
		OWMP_Altaere();
		if (owmp.sith)
		{
			OWMP_Cp(va("^1%s - STUFE %d^7\nI. DAS RITUAL\nDrei Altaere brennen. Halte an jedem 3 s Benutzen.",
				mpk_name[owmp.kraft], owmp.stufe));
			OW_Holonetz("^1Ritual:^7 Drei Altaere brennen in der Akademie (rote Funken). Stell dich davor und halte Benutzen. "
				"Jeder Altar prueft dein Wissen. Eine falsche Antwort ruft eine Manifestation.");
		}
		else
		{
			OWMP_Cp(va("^5%s - STUFE %d^7\nI. DIE MEDITATION\nDrei Steine leuchten blau. Knie dort still (Ducken), 6 Sekunden.",
				mpk_name[owmp.kraft], owmp.stufe));
			OW_Holonetz("^5Meditation:^7 Drei Meditationssteine leuchten (blaue Flammen). Knie dich davor (Ducken) und "
				"bewege dich nicht. Hoere, was die Macht dir sagt.");
		}
	}

	void OWMP_ProbeStart()
	{
		OWMP_Akt(MPA_PROBE);
		owmp.gebrochen = 0;
		owmp.echo_gezeigt = false;
		static const int ziele[MPK_NUM][3] = { { 3, 4, 5 }, { 3, 4, 6 }, { 3, 4, 5 }, { 4, 6, 8 } };
		owmp.ziel = ziele[owmp.kraft][owmp.stufe - 1];
		const char* wie[MPK_NUM] = {
			"Halte jeden Schemen im Wuergegriff, bis er zerbricht.",
			"Brenne jeden Schemen mit Blitzen nieder. Nur der Blitz bricht sie.",
			"Richte die Schatten mit dem Urteil. Triff NICHT das Echo des Juenglings.",
			"Stoss die Schatten mit Abstossen zurueck. Ein Treffer bricht einen Schatten.",
		};
		OWMP_Cp(va("%sII. DIE PROBE^7\n%s\n(%d)", owmp.sith ? "^1" : "^5", wie[owmp.kraft], owmp.ziel));
		OW_Holonetz(va("^3Probe:^7 %s Ziel: %d. Andere Treffer pralllen an ihnen ab.", wie[owmp.kraft], owmp.ziel));
	}

	void OWMP_DaemonStart()
	{
		OWMP_Akt(MPA_DAEMON);
		owmp.kniet = false;
		owmp.frage_daemon = false;
		owmp.offen_bis = 0;
		owmp.zeile = 0;
		owmp.naechste_zeile = level.time + 4000;
		gentity_t* pl = &g_entities[0];
		vec3_t at;
		OWMP_GeistOrt(9, at);
		gentity_t* e = nullptr;
		if (owmp.sith)
		{
			e = OWMP_Spawn(MPT_LORD, at, 0, true, MPR_LORD);
			if (e)
			{
				static const char* const namen[3] = { "Schatten des Aufsehers", "Schatten eines Sith-Lords",
					"Der Uralte (Vision)" };
				e->fullName = G_NewString(namen[owmp.stufe - 1]);
			}
		}
		else
		{
			// your inner demon: your own figure (the NPC you play), else a fallen Jedi
			char sp[64];
			gi.Cvar_VariableStringBuffer("ow_spieler", sp, sizeof sp);
			char* bar = strchr(sp, '|');
			if (bar)
			{
				*bar = 0;
			}
			if (sp[0] && OW_NpcExists(sp))
			{
				e = OWMP_Spawn(sp, at, 0, true, MPR_LORD);
			}
			if (!e)
			{
				e = OWMP_Spawn(MPT_DAEMON_ERSATZ, at, 0, true, MPR_LORD);
			}
			if (e)
			{
				OWMP_Rot(e);
				e->fullName = G_NewString("Dein innerer Daemon");
			}
		}
		if (!e)
		{
			OW_Holonetz("^1Pruefung:^7 Keine Figur fuer den Daemon gefunden. Der Akt wird uebersprungen.");
			OWMP_Akt(MPA_LOHN);
			return;
		}
		owmp.lord = e->s.number;
		e->max_health = e->health = 300 + owmp.stufe * 150;
		e->client->ps.stats[STAT_MAX_HEALTH] = e->max_health;
		if (owmp.stufe >= 2 && e->client->ps.weapon == WP_SABER)
		{
			e->client->ps.forcePowersKnown |= 1 << FP_PUSH;
			e->client->ps.forcePowerLevel[FP_PUSH] = owmp.stufe;
		}
		G_SetEnemy(e, pl);
		OWMP_Cp(owmp.sith
			? "^1III. DER SCHATTEN^7\nSeine Deckung oeffnet sich nur durch deine Kraft.\nAuf den Knien: brich ihn mit der Kraft."
			: "^5III. DER INNERE DAEMON^7\nSeine Deckung oeffnet sich nur durch deine Kraft.\nAuf den Knien: entscheide.");
	}

	void OWMP_LohnStart()
	{
		OWMP_AlleWeg(false);
		OWMP_Akt(MPA_LOHN);
		gentity_t* pl = &g_entities[0];
		pl->flags &= ~FL_UNDYING;
		OWMP_Heilen(pl, 999);
		OWMP_Cp(va("%sDIE PRUEFUNG IST BESTANDEN^7\nSprich mit dem %s.", owmp.sith ? "^1" : "^5",
			owmp.sith ? "Waechter" : "Hueter"));
		if (OWMP_Lebt(owmp.tor))
		{
			OW_DialogStartMit(owmp.tor, va("mp_lohn_%s_%d", mpk_wort[owmp.kraft], owmp.stufe));
		}
	}

	void OWMP_Start(const int k)
	{
		gentity_t* pl = &g_entities[0];
		if (k < 0 || k >= MPK_NUM || !pl->client)
		{
			return;
		}
		const bool sith_kraft = k == MPK_WUERGEN || k == MPK_BLITZ;
		if (sith_kraft != owmp.sith)
		{
			OW_Holonetz("^1Pruefung:^7 Diese Pruefung gibt es nur am anderen Ort.");
			return;
		}
		if (OWS_GetWert(sith_kraft ? "mp_jedi" : "mp_sith") > 0)
		{
			OW_Holonetz("^1Pruefung:^7 Du hast den anderen Weg gewaehlt. Er laesst dich nicht mehr los.");
			return;
		}
		const int s = OWMP_Stufe(k) + 1;
		if (s > 3)
		{
			OW_Holonetz(va("^3Pruefung:^7 %s ist gemeistert (Stufe 3).", mpk_name[k]));
			return;
		}
		if (OWMP_RestMinuten() > 0 && !gi.cvar("ow_mp_frei", "0", 0)->integer)
		{
			OW_Holonetz(va("^3Pruefung:^7 Du bist noch nicht bereit. Noch %d Minuten Spielzeit.", OWMP_RestMinuten()));
			return;
		}
		OWMP_Wert(sith_kraft ? "mp_sith" : "mp_jedi", 1);
		owmp.kraft = k;
		owmp.stufe = s;
		pl->flags |= FL_UNDYING; // nobody dies in a vision
		OWMP_KraeftePflegen(pl);
		// for the trial the power is there at the stage that is tested
		playerState_t& ps = pl->client->ps;
		gi.cvar_set("ow_mp_vorher", va("%d %d %d", mpk_fp[k], ps.forcePowerLevel[mpk_fp[k]],
			ps.forcePowersKnown & 1 << mpk_fp[k] ? 1 : 0));
		ps.forcePowersKnown |= 1 << mpk_fp[k];
		if (ps.forcePowerLevel[mpk_fp[k]] < s)
		{
			ps.forcePowerLevel[mpk_fp[k]] = s;
		}
		ps.forcePower = ps.forcePowerMax;
		OWMP_RitualStart();
	}

	// ---------------- the ritual ----------------

	void OWMP_Manifestation(const vec3_t bei)
	{
		const int n = owmp.stufe >= 2 ? 2 : 1;
		for (int i = 0; i < n && OWMP_Feinde() < 4; i++)
		{
			vec3_t at;
			if (!OWMP_Ring(bei, 200.0f, i * 4, at))
			{
				OWMP_GeistOrt(i, at);
			}
			if (gentity_t* e = OWMP_Spawn(owmp.sith ? MPT_GEIST_SITH : MPT_SCHATTEN, at, 0, true, MPR_GEIST))
			{
				e->fullName = G_NewString(owmp.sith ? "Manifestation" : "Schatten deiner Angst");
				owmp.manifest++;
			}
		}
		OWMP_Cp(owmp.sith ? "^1Falsch.^7 Die Akademie ruft ihre Toten.\nBrich sie mit deiner Kraft."
			: "^1Deine Angst nimmt Gestalt an.^7\nBrich die Schatten mit deiner Kraft.");
	}

	void OWMP_RitualFrame(gentity_t* pl, const int dt)
	{
		// the fire of the altars
		static int fx = 0;
		if (level.time >= fx)
		{
			fx = level.time + 700;
			for (int a = 0; a < 3; a++)
			{
				if (!owmp.altar_ok[a])
				{
					vec3_t o;
					VectorCopy(owmp.altar[a], o);
					o[2] -= 10.0f;
					G_PlayEffect(owmp.sith ? "force/drain_hand" : "env/small_fire_blue", o);
				}
			}
		}
		owmp.manifest = OWMP_Zahl(MPR_GEIST);
		if (owmp.frage_offen && !OW_DialogOffen())
		{
			owmp.frage_offen = false; // closed without an answer: ask again
		}
		if (owmp.frage_offen || owmp.manifest > 0)
		{
			owmp.halten_ms = 0;
			return;
		}
		int fertig = 0;
		for (const bool b : owmp.altar_ok)
		{
			fertig += b ? 1 : 0;
		}
		if (fertig >= 3)
		{
			OW_Holonetz(owmp.sith ? "^1Das Ritual ist vollzogen.^7 Die Akademie erwacht." : "^5Dein Geist ist still.^7 Die Schatten kommen.");
			OWMP_ProbeStart();
			return;
		}
		int bei = -1;
		for (int a = 0; a < 3; a++)
		{
			if (!owmp.altar_ok[a] && Distance(pl->currentOrigin, owmp.altar[a]) < 110.0f)
			{
				bei = a;
			}
		}
		if (bei != owmp.altar_akt)
		{
			owmp.altar_akt = bei;
			owmp.halten_ms = 0;
			owmp.versuchung = false;
		}
		if (bei < 0)
		{
			return;
		}
		bool tut;
		int noetig;
		if (owmp.sith)
		{
			tut = (owmp.buttons & BUTTON_USE) && !owmp.blocked;
			noetig = 3000;
		}
		else
		{
			const float v = VectorLength(pl->client->ps.velocity);
			tut = owmp.upmove < 0 && v < 20.0f && !owmp.blocked;
			noetig = 6000;
		}
		if (!tut)
		{
			if (owmp.halten_ms > 0 && !owmp.sith)
			{
				OWMP_Cp("^5Die Meditation reisst ab.^7 Knie still (Ducken), ohne dich zu bewegen.");
			}
			owmp.halten_ms = 0;
			return;
		}
		owmp.halten_ms += dt;
		// from stage 2 a voice tempts the Jedi in the middle of the meditation (once per stone)
		if (!owmp.sith && owmp.stufe >= 2 && !owmp.versuchung && owmp.halten_ms >= 3000 && OWMP_Lebt(owmp.tor))
		{
			owmp.versuchung = true;
			owmp.frage_offen = OW_DialogStartMit(owmp.tor, va("mp_versuchung_%d", owmp.stufe));
			return;
		}
		const int teile = owmp.halten_ms * 10 / noetig;
		char balken[12];
		for (int i = 0; i < 10; i++)
		{
			balken[i] = i < teile ? '|' : '.';
		}
		balken[10] = 0;
		OWMP_Cp(va("%s%s^7  [%s]", owmp.sith ? "^1" : "^5", owmp.sith ? "Das Ritual brennt..." : "Du atmest...", balken));
		if (owmp.halten_ms >= noetig && OWMP_Lebt(owmp.tor))
		{
			owmp.halten_ms = 0;
			const char* d = va("mp_%s_s%d_%d", owmp.sith ? "ritual" : "medi", owmp.stufe, bei + 1);
			owmp.frage_offen = OW_DialogStartMit(owmp.tor, d);
			if (!owmp.frage_offen)
			{
				owmp.altar_ok[bei] = true; // no dialogue (file missing or busy): the stone counts
			}
		}
	}

	// ---------------- the probe ----------------

	void OWMP_ProbeFrame(gentity_t* pl)
	{
		const int max_lebend[3] = { 2, 3, 4 };
		int lebend = OWMP_Zahl(MPR_GEIST);
		const bool echo_da = OWMP_Zahl(MPR_ECHO) > 0;
		if (owmp.gebrochen >= owmp.ziel)
		{
			OWMP_AlleWeg(false);
			OWMP_DaemonStart();
			return;
		}
		// judgment: an echo of a youngling (Order 66 trauma) stands among the shadows for 12 s, once per probe
		if (owmp.kraft == MPK_URTEIL && !owmp.echo_gezeigt && owmp.gebrochen >= 1)
		{
			vec3_t at;
			OWMP_GeistOrt(3, at);
			if (gentity_t* e = OWMP_Spawn(MPT_JUENGLING, at, 0, false, MPR_ECHO))
			{
				e->fullName = G_NewString("Echo eines Juenglings");
				e->s.modelScale[0] = e->s.modelScale[1] = e->s.modelScale[2] = 0.75f;
				owmp.echo_seit = level.time;
				OWMP_Cp("^5Ein Kind steht zwischen den Schatten.^7\nBeherrsche dein Urteil.");
			}
			owmp.echo_gezeigt = true;
		}
		if (echo_da && level.time - owmp.echo_seit > 12000)
		{
			for (int i = MAX_CLIENTS; i < MAX_GENTITIES; i++)
			{
				if (owmp.rolle[i] == MPR_ECHO)
				{
					OWMP_Weg(i, true);
				}
			}
			OW_Holonetz("^5Das Echo verblasst.^7 Du hast dich beherrscht.");
		}
		const int erlaubt = max_lebend[owmp.stufe - 1] - (OWMP_Zahl(MPR_ECHO) > 0 ? 1 : 0);
		const int rest = owmp.ziel - owmp.gebrochen;
		if (lebend < erlaubt && lebend < rest && OWMP_Feinde() < 4 && level.time - owmp.akt_seit > 1500)
		{
			vec3_t at;
			OWMP_GeistOrt(owmp.gebrochen + lebend, at);
			if (gentity_t* e = OWMP_Spawn(owmp.sith ? MPT_GEIST_SITH : MPT_SCHATTEN, at, 0, true, MPR_GEIST))
			{
				e->fullName = G_NewString(owmp.sith ? "Schemen" : "Schatten");
				lebend++;
			}
		}
	}

	// a spirit got power on it: does it break?
	void OWMP_GeistKraft(const int n, const float menge)
	{
		if (owmp.rolle[n] != MPR_GEIST)
		{
			return;
		}
		owmp.wert[n] += menge;
		float noetig;
		switch (owmp.kraft)
		{
		case MPK_WUERGEN:
			noetig = owmp.stufe == 2 ? 2500.0f : 3000.0f;
			break;
		case MPK_REPULS:
			noetig = 1.0f;
			break;
		default:
			noetig = owmp.stufe == 1 ? 40.0f : owmp.stufe == 2 ? 60.0f : 90.0f;
			break;
		}
		if (owmp.wert[n] < noetig)
		{
			return;
		}
		OWMP_Weg(n, true);
		if (owmp.akt == MPA_PROBE)
		{
			owmp.gebrochen++;
			OWMP_Cp(va("%sGebrochen: %d / %d", owmp.sith ? "^1" : "^5", owmp.gebrochen, owmp.ziel));
		}
	}

	// ---------------- the demon ----------------

	const char* OWMP_DaemonZeile()
	{
		static const char* const sith[] = {
			"Du riechst nach Angst. Die Akademie hat Bessere verschlungen.",
			"Leidenschaft? Ich sehe nur Gehorsam.",
			"Mein Grab hat tausend Jahre gewartet. Auf dich nicht.",
			"Zorn ist ein Werkzeug. Du haeltst es falsch herum.",
			"Wer die Kette fuerchtet, traegt sie fuer immer.",
		};
		static char out[200];
		if (owmp.sith)
		{
			return sith[owmp.zeile++ % 5];
		}
		// your inner demon knows your way
		const int moral = gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer;
		const char* z;
		switch (owmp.zeile++ % 5)
		{
		case 0:
			z = "Ich bin du. Ohne die Luegen, die du dir erzaehlst.";
			break;
		case 1:
			z = moral < 0 ? "Du hast schon so oft zugeschlagen. Warum jetzt aufhoeren?"
				: "Dein Licht ist nur Angst vor dem, was du sein koenntest.";
			break;
		case 2:
			z = OWS_GetWert("schueler") > 0 || OWS_GetWert("schueler_tot") > 0
				? "Ila. Erinnerst du dich, was du aus ihr gemacht hast?"
				: "Alle, die du nicht retten konntest. Sie warten hier unten.";
			break;
		case 3:
			z = "Der Tempel brennt. Du hast es gesehen. Du konntest nichts tun.";
			break;
		default:
			z = "Schlag mich nieder. Dann gehoerst du mir.";
			break;
		}
		Q_strncpyz(out, z, sizeof out);
		return out;
	}

	void OWMP_DaemonFrame(gentity_t* pl)
	{
		if (!OWMP_Lebt(owmp.lord))
		{
			OWMP_LohnStart();
			return;
		}
		gentity_t* e = &g_entities[owmp.lord];
		if (!owmp.kniet && level.time >= owmp.naechste_zeile)
		{
			owmp.naechste_zeile = level.time + 9000;
			gi.SendServerCommand(0, va("cp \"^1%s:^7 %s\"", e->fullName ? e->fullName : "Daemon", OWMP_DaemonZeile()));
		}
		// from stage 2 one shadow fights beside him (Survivor's boss trials), never more than 4 in all
		if (!owmp.kniet && owmp.stufe >= 2 && OWMP_Zahl(MPR_GEIST) < owmp.stufe - 1 && OWMP_Feinde() < 4 &&
			level.time - owmp.akt_seit > 8000 && (level.time / 1000) % 15 == 0)
		{
			vec3_t at;
			OWMP_GeistOrt(level.time / 1000, at);
			if (gentity_t* g = OWMP_Spawn(owmp.sith ? MPT_GEIST_SITH : MPT_SCHATTEN, at, 0, true, MPR_GEIST))
			{
				g->fullName = G_NewString(owmp.sith ? "Schemen" : "Schatten");
			}
		}
		if (!owmp.kniet && e->health <= e->max_health / 4)
		{
			owmp.kniet = true;
			for (int i = MAX_CLIENTS; i < MAX_GENTITIES; i++)
			{
				if (owmp.rolle[i] == MPR_GEIST)
				{
					OWMP_Weg(i, true);
				}
			}
			G_ClearEnemy(e);
			e->flags |= FL_NOTARGET;
			OWMP_Cp(owmp.sith ? "^1Er sinkt auf die Knie.^7\nBrich ihn mit deiner Kraft."
				: "^5Der Daemon kniet.^7\nSprich mit ihm (Benutzen).");
			if (!owmp.sith)
			{
				owmp.frage_daemon = OW_DialogStartMit(e->s.number, va("mp_daemon_%d", owmp.stufe));
			}
		}
		if (owmp.kniet)
		{
			if (e->client->ps.weapon == WP_SABER)
			{
				e->client->ps.SaberDeactivate();
			}
			VectorClear(e->client->ps.velocity);
			e->NPC->goalEntity = nullptr;
			NPC_SetAnim(e, SETANIM_BOTH, BOTH_KNEES1, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
			e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 1500;
		}
	}

	// the power touched the lord: open the guard; on the knees the Sith breaks him with it
	void OWMP_LordKraft(const int n, const float menge)
	{
		if (n != owmp.lord || owmp.akt != MPA_DAEMON)
		{
			return;
		}
		if (owmp.kniet)
		{
			if (!owmp.sith)
			{
				return; // the Jedi decides in the dialogue
			}
			owmp.wert[n] += menge;
			const float noetig = owmp.kraft == MPK_WUERGEN ? 2000.0f : 25.0f;
			if (owmp.wert[n] >= noetig)
			{
				OWMP_Cp("^1Der Schatten zerfaellt.^7");
				OWMP_Weg(n, true);
				owmp.lord = -1;
				OWMP_LohnStart();
			}
			return;
		}
		if (owmp.offen_bis < level.time)
		{
			OWMP_Cp("^3Seine Deckung bricht!^7 (6 s)");
		}
		owmp.offen_bis = level.time + 6000;
	}
}

// ======================================================================
// interface
// ======================================================================

bool OWMP_Aktiv()
{
	return owmp.karte;
}

int OWMP_GeistFarbe(const int ent)
{
	if (ent < MAX_CLIENTS || ent >= MAX_GENTITIES || owmp.rolle[ent] == MPR_NICHTS)
	{
		return 0;
	}
	if (owmp.rolle[ent] == MPR_ECHO || (owmp.rolle[ent] == MPR_TOR && !owmp.sith))
	{
		return 1; // blue
	}
	return 2; // red
}

const char* OWMP_DialogName(const int ent)
{
	if (ent < MAX_CLIENTS || ent >= MAX_GENTITIES)
	{
		return nullptr;
	}
	if (owmp.rolle[ent] == MPR_TOR)
	{
		if (owmp.akt == MPA_LOHN && owmp.kraft >= 0)
		{
			return va("mp_lohn_%s_%d", mpk_wort[owmp.kraft], owmp.stufe);
		}
		return owmp.akt == MPA_TOR || owmp.akt == MPA_AUS ? OWMP_TorDialog() : "mp_tor_laeuft";
	}
	if (owmp.rolle[ent] == MPR_LORD && owmp.kniet && !owmp.sith)
	{
		return va("mp_daemon_%d", owmp.stufe);
	}
	return nullptr;
}

bool OWMP_UrteilAn(const int ent)
{
	if (ent != 0)
	{
		return false;
	}
	if (owmp.karte && owmp.kraft == MPK_URTEIL)
	{
		return true; // the first trial of judgment: green already
	}
	return OWS_GetWert("mp_urteil") > 0 && OWS_GetWert("mp_sith") <= 0;
}

void OWMP_Input(const int buttons, const int upmove, const bool blocked)
{
	owmp.buttons = buttons;
	owmp.upmove = upmove;
	owmp.blocked = blocked;
}

void OWMP_MapInit()
{
	for (int i = 0; i < MAX_GENTITIES; i++)
	{
		owmp.rolle[i] = MPR_NICHTS;
		owmp.wert[i] = 0;
		owmp_geschont[i] = 0;
	}
	owmp.kraft = -1;
	owmp.stufe = 0;
	owmp.akt = MPA_AUS;
	owmp.tor = -1;
	owmp.lord = -1;
	owmp.kniet = false;
	owmp.next = 0;
	owmp_griff_ziel = -1;
	owmp_blitz_seit = 0;
	owmp_spiegel_bis = 0;
	owmp_minute = 0;
	owmp_pflege = 0;
	owmp_kraft_zurueck_um = level.time + 800; // a trial left by a map change: the borrowed power goes back
	const char* aktiv = gi.cvar("ow_mp_aktiv", "0", 0)->string;
	owmp.karte = false;
	if (!Q_stricmp(aktiv, "sith") && !Q_stricmp(level.mapname, MPK_AKADEMIE))
	{
		owmp.karte = true;
		owmp.sith = true;
	}
	else if (!Q_stricmp(aktiv, "jedi"))
	{
		const char* t = OWMP_TempelKarte();
		if (t && !Q_stricmp(level.mapname, t))
		{
			owmp.karte = true;
			owmp.sith = false;
		}
	}
	if (!owmp.karte && aktiv[0] && Q_stricmp(aktiv, "0"))
	{
		gi.cvar_set("ow_mp_aktiv", "0"); // reached another map: the trial is over
	}
	owmp.ankunft_um = owmp.karte ? level.time + 1200 : 0;
}

void OWMP_Frame(gentity_t* player)
{
	if (!player || !player->client || !player->inuse)
	{
		return;
	}
	// play time in minutes (the waiting time counts while you play) and the powers
	if (!owmp_minute)
	{
		owmp_minute = level.time + 60000;
	}
	if (level.time >= owmp_minute)
	{
		owmp_minute = level.time + 60000;
		OWMP_Wert("mp_zeit", OWS_GetWert("mp_zeit") + 1);
	}
	if (owmp_kraft_zurueck_um && level.time >= owmp_kraft_zurueck_um)
	{
		owmp_kraft_zurueck_um = 0;
		if (owmp.kraft < 0)
		{
			OWMP_KraftZurueck();
		}
	}
	if (level.time >= owmp_pflege)
	{
		owmp_pflege = level.time + 2000;
		OWMP_KraeftePflegen(player);
		OWMP_Wert("mp_bereit", OWMP_RestMinuten() <= 0 ? 1 : 0);
	}
	// Wuergewurf: the grip ends on a living enemy -> thrown away from you
	{
		const playerState_t& ps = player->client->ps;
		const bool griff = ps.forcePowersActive & 1 << FP_GRIP;
		if (griff)
		{
			owmp_griff_ziel = ps.forceGripEntityNum;
		}
		else if (owmp_griff_ziel >= MAX_CLIENTS && owmp_griff_ziel < ENTITYNUM_WORLD)
		{
			gentity_t* t = &g_entities[owmp_griff_ziel];
			owmp_griff_ziel = -1;
			if (OWMP_Hat(MPK_WUERGEN, 2, 1) && t->inuse && t->client && t->health > 0)
			{
				vec3_t fwd;
				AngleVectors(ps.viewangles, fwd, nullptr, nullptr);
				fwd[2] = 0.35f;
				G_Knockdown(t, player, fwd, 650.0f, qtrue);
			}
		}
		else
		{
			owmp_griff_ziel = -1;
		}
		const bool blitz = ps.forcePowersActive & 1 << FP_LIGHTNING;
		if (blitz && !owmp_blitz_seit)
		{
			owmp_blitz_seit = level.time;
		}
		else if (!blitz)
		{
			owmp_blitz_seit = 0;
		}
	}
	if (!owmp.karte || level.time < owmp.next)
	{
		return;
	}
	const int dt = owmp.next ? level.time - owmp.next + 250 : 250;
	owmp.next = level.time + 250;

	if (level.time >= owmp.versteckt_next)
	{
		owmp.versteckt_next = level.time + 500;
		OWMP_Allein();
	}
	if (owmp.ankunft_um && level.time >= owmp.ankunft_um)
	{
		owmp.ankunft_um = 0;
		OWMP_Orte();
		// the arrival: the spawn point nearest to the middle of all spawn points (the hall)
		VectorCopy(player->currentOrigin, owmp.start);
		owmp.start_yaw = player->client->ps.viewangles[YAW];
		if (owmp.num_spot > 0)
		{
			vec3_t mitte = { 0, 0, 0 };
			for (int i = 0; i < owmp.num_spot; i++)
			{
				VectorAdd(mitte, owmp.spot[i], mitte);
			}
			VectorScale(mitte, 1.0f / owmp.num_spot, mitte);
			int best = 0;
			for (int i = 1; i < owmp.num_spot; i++)
			{
				if (DistanceSquared(owmp.spot[i], mitte) < DistanceSquared(owmp.spot[best], mitte))
				{
					best = i;
				}
			}
			VectorCopy(owmp.spot[best], owmp.start);
			vec3_t dir;
			VectorSubtract(mitte, owmp.start, dir);
			owmp.start_yaw = VectorLength(dir) > 32.0f ? vectoyaw(dir) : owmp.start_yaw;
			vec3_t ang = { 0, owmp.start_yaw, 0 };
			TeleportPlayer(player, owmp.start, ang);
		}
		OWMP_Allein();
		OWMP_TorSpawn();
		OWMP_Akt(MPA_TOR);
		OWMP_Cp(owmp.sith ? "^1DIE SITH-AKADEMIE^7\nDu bist allein. Nur die Toten hoeren dich."
			: "^5DER JEDI-TEMPEL^7\nDu bist allein. Nur die Macht hoert dich.");
		OW_Holonetz(owmp.sith ? "^1Sith-Akademie:^7 Der Waechter der Akademie erwartet dich. Sprich mit ihm (Benutzen)."
			: "^5Jedi-Tempel:^7 Der Hueter des Tempels erwartet dich. Sprich mit ihm (Benutzen).");
		return;
	}
	if (owmp.akt == MPA_AUS)
	{
		return;
	}
	if (!OWMP_Lebt(owmp.tor))
	{
		OWMP_TorSpawn();
	}
	if (owmp.akt == MPA_TOR || owmp.akt == MPA_LOHN)
	{
		return;
	}
	// the vision breaks at the end of your strength (FL_UNDYING holds you at 1)
	if (player->health <= 1 && level.time - owmp.fail_um > 3000)
	{
		OWMP_Scheitern("Deine Kraft ist am Ende.");
		return;
	}
	// grip time on spirits and the lord
	{
		const playerState_t& ps = player->client->ps;
		if (ps.forcePowersActive & 1 << FP_GRIP)
		{
			const int g = ps.forceGripEntityNum;
			if (g >= MAX_CLIENTS && g < MAX_GENTITIES && (owmp.kraft == MPK_WUERGEN))
			{
				if (owmp.rolle[g] == MPR_GEIST)
				{
					OWMP_GeistKraft(g, static_cast<float>(dt));
				}
				else if (owmp.rolle[g] == MPR_LORD)
				{
					OWMP_LordKraft(g, static_cast<float>(dt));
				}
			}
		}
	}
	switch (owmp.akt)
	{
	case MPA_RITUAL:
		OWMP_RitualFrame(player, dt);
		break;
	case MPA_PROBE:
		OWMP_ProbeFrame(player);
		break;
	case MPA_DAEMON:
		OWMP_DaemonFrame(player);
		break;
	default:
		break;
	}
}

// G_Damage (g_combat.cpp) asks here first: the abilities and the trial rules
int OWMP_Schaden(gentity_t* targ, gentity_t* attacker, int damage, const int mod)
{
	if (!targ || owmp_rekursion)
	{
		return damage;
	}
	gentity_t* pl = &g_entities[0];
	const bool vom_spieler = attacker == pl && pl->client;
	const int n = targ->s.number;
	const bool griff = vom_spieler && mod == MOD_CRUSH && pl->client->ps.forcePowersActive & 1 << FP_GRIP &&
		pl->client->ps.forceGripEntityNum == n;
	const bool blitz = vom_spieler && mod == MOD_FORCE_LIGHTNING;
	const bool urteil = blitz && OWMP_UrteilAn(0);

	// ---- the spirits of a trial ----
	if (owmp.karte && n >= MAX_CLIENTS && n < MAX_GENTITIES && owmp.rolle[n] != MPR_NICHTS)
	{
		const int r = owmp.rolle[n];
		if (r == MPR_ECHO)
		{
			if (blitz)
			{
				OWMP_Scheitern("Dein Urteil hat ein Kind getroffen. Du hast die Kontrolle verloren.");
			}
			return 0;
		}
		if (r == MPR_TOR)
		{
			return 0;
		}
		const bool kraft = (owmp.kraft == MPK_BLITZ || owmp.kraft == MPK_URTEIL) && blitz;
		if (r == MPR_GEIST)
		{
			if (kraft)
			{
				OWMP_GeistKraft(n, static_cast<float>(damage > 0 ? damage : 1));
			}
			return 0; // only the power breaks a spirit (grip counts its time in the frame)
		}
		if (r == MPR_LORD)
		{
			if (kraft)
			{
				OWMP_LordKraft(n, static_cast<float>(damage > 0 ? damage : 1));
				return owmp.kniet ? 0 : damage;
			}
			if (griff)
			{
				return owmp.kniet ? 0 : damage; // the grip opens the guard in the frame
			}
			if (owmp.kniet)
			{
				return 0;
			}
			if (vom_spieler && level.time > owmp.offen_bis)
			{
				static int hinweis = 0;
				if (level.time > hinweis)
				{
					hinweis = level.time + 4000;
					OWMP_Cp("^3Deine Klinge prallt ab.^7 Oeffne seine Deckung mit deiner Kraft.");
				}
				return 0;
			}
			return damage;
		}
	}

	// ---- the player is hit: Schild des Urteils, Spiegelschild ----
	if (n == 0 && attacker && attacker != pl && mod != MOD_SABER && mod != MOD_MELEE)
	{
		if (OWMP_Hat(MPK_REPULS, 2, 2) && level.time < owmp_spiegel_bis)
		{
			return 0;
		}
		if (OWMP_Hat(MPK_URTEIL, 3, 2) && OWMP_UrteilAn(0) && pl->client->ps.forcePowersActive & 1 << FP_LIGHTNING)
		{
			return damage / 2;
		}
	}
	if (!targ->client || n == 0 || targ->health <= 0)
	{
		return damage;
	}

	// ---- Wuergen ----
	if (griff && OWS_GetWert("mp_wuergen") > 0)
	{
		if (OWMP_Hat(MPK_WUERGEN, 1, 1))
		{
			damage = (damage < 2 ? 2 : damage) * 3 / 2; // Eiserner Griff
		}
		if (OWMP_Hat(MPK_WUERGEN, 1, 2))
		{
			targ->client->ps.forcePower = 0; // Atemraub
		}
		if (OWMP_Hat(MPK_WUERGEN, 2, 2) && targ->health <= targ->max_health / 4 && !(targ->flags & FL_UNDYING))
		{
			damage = targ->health + 20; // Genickbruch
		}
		if (OWMP_Hat(MPK_WUERGEN, 3, 1))
		{
			if (gentity_t* z = OWMP_Naechster(targ, pl, 160.0f))
			{
				owmp_rekursion = true; // Vaders Zorn: the one beside him chokes too
				G_Damage(z, pl, pl, nullptr, z->currentOrigin, damage / 2 > 1 ? damage / 2 : 1, DAMAGE_NO_ARMOR, MOD_CRUSH);
				owmp_rekursion = false;
			}
		}
		if (OWMP_Hat(MPK_WUERGEN, 3, 2))
		{
			OWMP_Macht(pl, 4); // Dunkler Atem
			OWMP_Heilen(pl, 1);
		}
		return damage;
	}

	// ---- Machtblitz (Sith) ----
	if (blitz && !urteil && OWS_GetWert("mp_blitz") > 0)
	{
		if (OWMP_Hat(MPK_BLITZ, 2, 1) && owmp_blitz_seit && level.time - owmp_blitz_seit > 2000)
		{
			damage = damage * 8 / 5; // Ueberladung
		}
		if (OWMP_Hat(MPK_BLITZ, 3, 1))
		{
			damage = damage * 3 / 2; // Zorn des Imperators
			if (Q_irand(0, 99) < 4)
			{
				vec3_t d;
				VectorSubtract(targ->currentOrigin, pl->currentOrigin, d);
				VectorNormalize(d);
				G_Knockdown(targ, pl, d, 300.0f, qtrue);
			}
		}
		if (OWMP_Hat(MPK_BLITZ, 1, 2) && targ->client->ps.weaponTime < 600)
		{
			targ->client->ps.weaponTime = 600; // Laehmung
		}
		if (OWMP_Hat(MPK_BLITZ, 2, 2))
		{
			OWMP_Heilen(pl, damage / 5 > 0 ? damage / 5 : 1); // Dunkle Ernte
		}
		if (OWMP_Hat(MPK_BLITZ, 1, 1))
		{
			if (gentity_t* z = OWMP_Naechster(targ, pl, 220.0f))
			{
				owmp_rekursion = true; // Kettenblitz
				G_Damage(z, pl, pl, nullptr, z->currentOrigin, damage * 2 / 5 > 0 ? damage * 2 / 5 : 1, DAMAGE_NO_KNOCKBACK,
					MOD_FORCE_LIGHTNING);
				owmp_rekursion = false;
			}
		}
		if (OWMP_Hat(MPK_BLITZ, 3, 2) && damage >= targ->health && !(targ->flags & FL_UNDYING))
		{
			owmp_rekursion = true; // Sturmkrone: the death bursts into the ones around
			for (int i = MAX_CLIENTS; i < MAX_GENTITIES; i++)
			{
				gentity_t* z = &g_entities[i];
				if (z != targ && z->inuse && z->client && z->health > 0 && z->takedamage &&
					z->client->playerTeam == TEAM_ENEMY && Distance(z->currentOrigin, targ->currentOrigin) < 180.0f)
				{
					G_Damage(z, pl, pl, nullptr, z->currentOrigin, 25, DAMAGE_NO_KNOCKBACK, MOD_FORCE_LIGHTNING);
				}
			}
			owmp_rekursion = false;
		}
		return damage;
	}

	// ---- Elektrisches Urteil (Jedi) ----
	if (urteil)
	{
		const bool dunkel = OWMP_Dunkel(targ);
		int prozent = dunkel ? 130 : 70;
		if (dunkel && OWMP_Hat(MPK_URTEIL, 1, 2))
		{
			prozent = 180; // Gerechter Zorn
		}
		if (OWMP_Hat(MPK_URTEIL, 3, 1))
		{
			prozent = prozent * 3 / 2; // Sonnensturm
			if (Q_irand(0, 99) < 4)
			{
				vec3_t d;
				VectorSubtract(targ->currentOrigin, pl->currentOrigin, d);
				VectorNormalize(d);
				G_Knockdown(targ, pl, d, 300.0f, qtrue);
			}
		}
		damage = damage * prozent / 100;
		if (damage < 1)
		{
			damage = 1;
		}
		const int stun = OWMP_Hat(MPK_URTEIL, 1, 1) ? 1200 : 400; // Laeuterung
		if (targ->client->ps.weaponTime < stun)
		{
			targ->client->ps.weaponTime = stun;
		}
		if (OWMP_Hat(MPK_URTEIL, 2, 2))
		{
			if (gentity_t* z = OWMP_Naechster(targ, pl, 220.0f))
			{
				owmp_rekursion = true; // Kette des Urteils
				G_Damage(z, pl, pl, nullptr, z->currentOrigin, damage * 2 / 5 > 0 ? damage * 2 / 5 : 1, DAMAGE_NO_KNOCKBACK,
					MOD_FORCE_LIGHTNING);
				owmp_rekursion = false;
			}
		}
		if (OWMP_Hat(MPK_URTEIL, 2, 1) && damage >= targ->health && targ->NPC && !(targ->flags & FL_UNDYING) &&
			owmp_geschont[n] == 0)
		{
			// Schonung: the judgment does not kill. He falls, gets up and runs
			owmp_geschont[n] = 1;
			damage = targ->health - 1 > 0 ? targ->health - 1 : 0;
			vec3_t d;
			VectorSubtract(targ->currentOrigin, pl->currentOrigin, d);
			VectorNormalize(d);
			G_Knockdown(targ, pl, d, 200.0f, qtrue);
			G_ClearEnemy(targ);
			OW_SendAway(n);
			cvar_t* m = gi.cvar("ow_moral", "0", CVAR_ARCHIVE);
			gi.cvar_set("ow_moral", va("%d", m->integer + 1));
		}
		return damage;
	}
	return damage;
}

// ForceRepulseThrow (wp_saber.cpp): every target of a repulse blast
void OWMP_RepulsZiel(gentity_t* self, gentity_t* target)
{
	if (!self || !target || self->s.number != 0 || !self->client || target == self || !target->inuse)
	{
		return;
	}
	const int n = target->s.number;
	if (owmp.karte && n >= MAX_CLIENTS && n < MAX_GENTITIES && owmp.kraft == MPK_REPULS)
	{
		if (owmp.rolle[n] == MPR_GEIST)
		{
			OWMP_GeistKraft(n, 1.0f);
			return;
		}
		if (owmp.rolle[n] == MPR_LORD)
		{
			OWMP_LordKraft(n, 1.0f);
			if (owmp.kniet && !owmp.sith)
			{
				return;
			}
		}
	}
	if (OWS_GetWert("mp_repuls") <= 0 || !target->client || target->health <= 0)
	{
		return;
	}
	if (owmp_repuls_blast != level.time)
	{
		owmp_repuls_blast = level.time;
		owmp_repuls_atem = 0;
		if (OWMP_Hat(MPK_REPULS, 2, 2))
		{
			owmp_spiegel_bis = level.time + 3000; // Spiegelschild
		}
	}
	vec3_t d;
	VectorSubtract(target->currentOrigin, self->currentOrigin, d);
	VectorNormalize(d);
	if (OWMP_Hat(MPK_REPULS, 1, 1))
	{
		G_Damage(target, self, self, d, target->currentOrigin, 20, DAMAGE_NO_KNOCKBACK, MOD_UNKNOWN); // Wucht
	}
	if (OWMP_Hat(MPK_REPULS, 1, 2) && owmp_repuls_atem < 30)
	{
		owmp_repuls_atem += 15;
		OWMP_Macht(self, 15); // Ruhiger Atem
	}
	if (OWMP_Hat(MPK_REPULS, 2, 1) && target->client->ps.weapon != WP_SABER && target->client->ps.weapon != WP_NONE &&
		target->client->ps.weapon != WP_MELEE && target->NPC)
	{
		G_SetWeapon(target, WP_MELEE); // Entwaffnen
	}
	if (OWMP_Hat(MPK_REPULS, 3, 1))
	{
		G_Damage(target, self, self, d, target->currentOrigin, 25, DAMAGE_NO_KNOCKBACK, MOD_UNKNOWN); // Machtwelle
		if (target->health > 0)
		{
			G_Knockdown(target, self, d, 500.0f, qtrue);
		}
	}
	if (OWMP_Hat(MPK_REPULS, 3, 2))
	{
		OWMP_Heilen(self, 10); // Heilende Stille
	}
}

void OWMP_Befehl(const char* w2, const char* w3, const int npc)
{
	gentity_t* pl = &g_entities[0];
	if (!Q_stricmp(w2, "reise"))
	{
		const bool sith = !Q_stricmp(w3, "sith");
		if (OWS_GetWert(sith ? "mp_jedi" : "mp_sith") > 0)
		{
			OW_Holonetz("^1Pruefung:^7 Du hast den anderen Weg gewaehlt. Dorthin fuehrt dich die Macht nicht mehr.");
			return;
		}
		const char* karte = sith ? MPK_AKADEMIE : OWMP_TempelKarte();
		if (!karte)
		{
			OW_Holonetz("^1Pruefung:^7 Keine Tempel-Karte gefunden (ow_mp_tempel). Gesucht: duel_jt_tfu, md_jt, duel_jedi_dojo.");
			return;
		}
		if (!owmp.karte)
		{
			gi.cvar_set("ow_mp_rueck", level.mapname);
		}
		gi.cvar_set("ow_mp_aktiv", sith ? "sith" : "jedi");
		gi.cvar_set("ow_schueler_dabei", "0"); // alone: the apprentice stays in the hideout
		OWF_Reise(karte);
	}
	else if (!Q_stricmp(w2, "start"))
	{
		for (int k = 0; k < MPK_NUM; k++)
		{
			if (!Q_stricmp(w3, mpk_wort[k]))
			{
				OWMP_Start(k);
			}
		}
	}
	else if (!Q_stricmp(w2, "richtig"))
	{
		owmp.frage_offen = false;
		if (owmp.altar_akt >= 0 && owmp.altar_akt < 3)
		{
			owmp.altar_ok[owmp.altar_akt] = true;
			OWMP_Cp(owmp.sith ? "^1Der Altar erlischt.^7" : "^5Der Stein wird still.^7");
		}
	}
	else if (!Q_stricmp(w2, "falsch"))
	{
		owmp.frage_offen = false;
		if (owmp.altar_akt >= 0 && owmp.altar_akt < 3)
		{
			owmp.altar_ok[owmp.altar_akt] = true; // the altar counts once the manifestation is broken
			OWMP_Manifestation(owmp.altar[owmp.altar_akt]);
		}
	}
	else if (!Q_stricmp(w2, "weiter"))
	{
		owmp.frage_offen = false; // temptation resisted, the meditation goes on
	}
	else if (!Q_stricmp(w2, "augen"))
	{
		owmp.frage_offen = false; // opened the eyes: the fear takes shape, the stone starts again
		owmp.halten_ms = 0;
		owmp.versuchung = false;
		if (owmp.altar_akt >= 0 && owmp.altar_akt < 3)
		{
			OWMP_Manifestation(owmp.altar[owmp.altar_akt]);
		}
	}
	else if (!Q_stricmp(w2, "loslassen"))
	{
		if (owmp.akt == MPA_DAEMON && OWMP_Lebt(owmp.lord))
		{
			OWMP_Cp("^5Du laesst los.^7 Der Daemon wird zu Licht.");
			OWMP_Weg(owmp.lord, true);
			owmp.lord = -1;
			OWMP_LohnStart();
		}
	}
	else if (!Q_stricmp(w2, "vernichten"))
	{
		if (owmp.akt == MPA_DAEMON)
		{
			cvar_t* m = gi.cvar("ow_moral", "0", CVAR_ARCHIVE);
			gi.cvar_set("ow_moral", va("%d", m->integer - 2));
			OWMP_Scheitern("Du hast im Zorn zugeschlagen. Der Daemon lacht. Er war du.");
		}
	}
	else if (!Q_stricmp(w2, "faehigkeit"))
	{
		const int wahl = atoi(w3);
		if (owmp.akt != MPA_LOHN || owmp.kraft < 0 || (wahl != 1 && wahl != 2))
		{
			return;
		}
		const int k = owmp.kraft;
		const int s = owmp.stufe;
		OWMP_Wert(mpk_wert[k], s);
		OWMP_Wert(va("mp_f_%s%d", mpk_wort[k], s), wahl);
		OWMP_Wert("mp_ab", OWS_GetWert("mp_zeit") + OWMP_Warten());
		OWMP_Wert("mp_bereit", OWMP_Warten() <= 0 ? 1 : 0);
		gi.cvar_set("ow_mp_vorher", "0"); // earned: the power stays
		OWMP_KraeftePflegen(pl);
		OW_Holonetz(va("%sKRAFT GESTAERKT:^7 %s Stufe %d. Neue Faehigkeit: %s. Naechste Pruefung in %d Minuten Spielzeit.",
			owmp.sith ? "^1" : "^5", mpk_name[k], s, mpk_faeh[k][s - 1][wahl - 1], OWMP_Warten()));
		owmp.kraft = -1;
		owmp.stufe = 0;
		OWMP_Akt(MPA_TOR);
	}
	else if (!Q_stricmp(w2, "status"))
	{
		char t[400] = "";
		for (int k = 0; k < MPK_NUM; k++)
		{
			const int s = OWMP_Stufe(k);
			Q_strcat(t, sizeof t, va("%s %d/3", mpk_name[k], s));
			for (int i = 1; i <= s; i++)
			{
				const int f = OWMP_Faeh(k, i);
				if (f == 1 || f == 2)
				{
					Q_strcat(t, sizeof t, va(" (%s)", mpk_faeh[k][i - 1][f - 1]));
				}
			}
			Q_strcat(t, sizeof t, k < MPK_NUM - 1 ? ", " : ". ");
		}
		const int r = OWMP_RestMinuten();
		Q_strcat(t, sizeof t, r > 0 ? va("Naechste Pruefung in %d Minuten Spielzeit.", r) : "Du bist bereit fuer die naechste Pruefung.");
		OW_Holonetz(va("^3Machtpruefungen:^7 %s", t));
	}
	else if (!Q_stricmp(w2, "abbrechen"))
	{
		OWMP_Ende(false);
		OW_Holonetz("^3Pruefung abgebrochen.^7 Sie kostet keine Wartezeit.");
	}
	else if (!Q_stricmp(w2, "heim"))
	{
		OWMP_Ende(true);
	}
}

bool OWMP_Konsole(const char* cmd)
{
	if (Q_stricmp(cmd, "ow_pruefung"))
	{
		return false;
	}
	const char* w = gi.argc() > 1 ? gi.argv(1) : "status";
	const char* w3 = gi.argc() > 2 ? gi.argv(2) : "";
	if (!Q_stricmp(w, "frei"))
	{
		OWMP_Wert("mp_ab", 0);
		OWMP_Wert("mp_bereit", 1);
		gi.Printf("[Pruefung] Wartezeit aufgehoben.\n");
		return true;
	}
	if (!Q_stricmp(w, "stufe") && gi.argc() > 3)
	{
		for (int k = 0; k < MPK_NUM; k++)
		{
			if (!Q_stricmp(w3, mpk_wort[k]))
			{
				const int s = atoi(gi.argv(3));
				OWMP_Wert(mpk_wert[k], s < 0 ? 0 : s > 3 ? 3 : s);
				gi.Printf("[Pruefung] %s Stufe %d\n", mpk_name[k], OWMP_Stufe(k));
			}
		}
		return true;
	}
	if (!Q_stricmp(w, "weg"))
	{
		OWMP_Wert("mp_sith", 0);
		OWMP_Wert("mp_jedi", 0);
		gi.Printf("[Pruefung] Weg (Sith/Jedi) zurueckgesetzt.\n");
		return true;
	}
	if (!Q_stricmp(w, "ende"))
	{
		OWMP_Ende(true);
		return true;
	}
	char a[32];
	Q_strncpyz(a, w, sizeof a);
	char b[32];
	Q_strncpyz(b, w3, sizeof b);
	OWMP_Befehl(a, b, -1);
	return true;
}
