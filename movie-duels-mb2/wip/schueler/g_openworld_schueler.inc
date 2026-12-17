// ======================================================================
// v2.47 (Joel 16.12.2026): DEIN SCHUELER.
// Included at the end of g_openworld.cpp (same unit: spawner, walk net, flow field, fixed figures).
//
// Mission sith3 (Die Grube von Mos Eisley): the captured Jedi Ila Shen can be turned to the dark side in the
// decision dialogue. Then she is your apprentice (saved: wert schueler = 1), no longer in Jedi robes but in the armour
// of a Sith Eradicator of the Old Republic (Joel's wish; before the fall: an Old Republic Jedi).
// Open world: call her over the holonet like the horse in Red Dead: she is somewhere out of sight and comes running
// to you (never pops up next to you), follows and fights on your side, also in missions. "Wegschicken" = she leaves.
// She never dies (lore and Joel's rule: no lost progress): at a quarter of her health she breaks off, wounded,
// and can be called again after 3 minutes or on the next map.
// Rules (Joel): one apprentice, one check every 0.5 s, nothing piles up, all gone on a map change.
// Console: ow_schueler rufen | weg | status | test (test = become an apprentice without the mission, for testing)
// ======================================================================

void OWSch_Frame(gentity_t* player);
void OWSch_MapInit();
const char* OWSch_DialogName(int ent);
void OWSch_Befehl(const char* w2, const char* w3, int npc);
bool OWSch_Konsole(const char* cmd);
bool OWSch_Ist(int ent);

namespace
{
	const char* OWSCH_NAME = "Ila Shen";
	// the Old Republic look (Joel). Movie Duels' own NPC names are not readable from here: "~teil" finds them by
	// a part of the name or model; the plain names behind them are the fallbacks if nothing matches.
	const char* OWSCH_SITH = "~eradicator|md_sith_eradicator|~sith+kotor|md_darkjedi|reborn_new|reborn";

	enum { OWSCH_AUS = 0, OWSCH_KOMMT, OWSCH_FOLGT, OWSCH_GEHT };
	int owsch_phase = OWSCH_AUS;
	int owsch_ent = -1;
	int owsch_next = 0;
	int owsch_seit = 0;      // phase began at
	int owsch_ruhe_bis = 0;  // wounded: can be called again at
	int owsch_auto = 0;      // she was with you before the map change: comes again at
	float owsch_dist_alt = 0;
	int owsch_stuck = 0;

	// v2.48 (Joel 17.12.): hideout, loyalty, light, training, betrayal
	const char* OWSCH_VERSTECK = "ffa_ns_hideout";            // Nar Shaddaa, the back room in the south-west (floor -128, measured)
	const vec3_t owsch_warteplatz = { 100.0f, -1790.0f, -100.0f };
	const vec3_t owsch_ankunft = { 420.0f, -1700.0f, -100.0f };
	int owsch_gespraech = 0;     // bit 1 loyalty, bit 2 light: changed by talk on this map already
	int owsch_kampf = 0;         // 0 none, 1 training, 2 betrayal, 3 her light, 4 the Rule of Two
	int owsch_lektion = 0;       // lesson of the running training
	int owsch_kampf_seit = 0;
	bool owsch_kniet = false;
	int owsch_ankunft_um = 0;    // travel to the hideout: put the player into the room at

	bool OWSch_ImVersteck()
	{
		return !Q_stricmp(level.mapname, OWSCH_VERSTECK);
	}

	void OWSch_Kraefte(gentity_t* e)
	{
		// the lessons (training in the hideout): powers the Jedi AI of the game uses by itself
		const int l = OWS_GetWert("schueler_lektion");
		playerState_t& ps = e->client->ps;
		auto gib = [&ps](const int fp, const int lvl)
		{
			ps.forcePowersKnown |= 1 << fp;
			if (ps.forcePowerLevel[fp] < lvl)
			{
				ps.forcePowerLevel[fp] = lvl;
			}
		};
		if (l >= 1)
		{
			gib(FP_RAGE, 2);
		}
		if (l >= 2)
		{
			gib(FP_GRIP, 2);
		}
		if (l >= 3)
		{
			gib(FP_SABERTHROW, 2);
			gib(FP_SABER_OFFENSE, 3);
		}
		if (l >= 1 && ps.forcePowerMax < 100)
		{
			ps.forcePowerMax = 100;
		}
	}

	void OWSch_Aendern(const char* was, const int d, const bool gespraech)
	{
		const bool treue = !Q_stricmp(was, "treue");
		if (gespraech)
		{
			const int bit = treue ? 1 : 2;
			if (owsch_gespraech & bit)
			{
				return; // one change by talk per map (no farming)
			}
			owsch_gespraech |= bit;
		}
		const char* name = treue ? "schueler_treue" : "schueler_licht";
		int v = OWS_GetWert(name) + d;
		const int lo = treue ? -10 : 0;
		v = v < lo ? lo : v > 10 ? 10 : v;
		OWS_PutWert(name, v);
		OW_Holonetz(va("^5%s:^7 %s %+d (jetzt %d)", OWSCH_NAME, treue ? "Treue" : "Licht", d, v));
	}

	bool OWSch_Hat()
	{
		return OWS_GetWert("schueler") >= 1;
	}

	cvar_t* OWSch_Dabei()
	{
		return gi.cvar("ow_schueler_dabei", "0", 0); // survives the map change, not the game start
	}

	gentity_t* OWSch_Ent()
	{
		if (owsch_ent < MAX_CLIENTS || owsch_ent >= MAX_GENTITIES)
		{
			return nullptr;
		}
		gentity_t* e = &g_entities[owsch_ent];
		if (!e->inuse || !e->client || !e->NPC || e->health <= 0 || !e->fullName || Q_stricmp(e->fullName, OWSCH_NAME))
		{
			owsch_ent = -1;
			return nullptr;
		}
		return e;
	}

	void OWSch_Rot(gentity_t* e)
	{
		for (int a = 0; a < MAX_SABERS; a++)
		{
			for (int b = 0; b < MAX_BLADES; b++)
			{
				e->client->ps.saber[a].blade[b].color = SABER_RED;
			}
		}
	}

	gentity_t* OWSch_Spawn(const vec3_t pos, const float yaw)
	{
		const char* typen = OW_Aufloesen(OWSCH_SITH);
		char typ[64] = "";
		{
			const char* p = typen;
			while (*p && !typ[0])
			{
				char t[64];
				int n = 0;
				while (*p && *p != '|' && n < 63)
				{
					t[n++] = *p++;
				}
				t[n] = 0;
				if (*p == '|')
				{
					p++;
				}
				if (t[0] && OW_NpcExists(t))
				{
					Q_strncpyz(typ, t, sizeof typ);
				}
			}
		}
		if (!typ[0])
		{
			gi.Printf(S_COLOR_YELLOW "[OpenWorld] Schueler: keine passende Figur installiert\n");
			return nullptr;
		}
		const int ti = OW_EventType(typ, false, OW_SEITE_SITH);
		if (ti < 0)
		{
			return nullptr;
		}
		ow_spawn_vorrang = true;
		gentity_t* e = OW_SpawnAt(&ow_types[ti], pos, yaw);
		ow_spawn_vorrang = false;
		if (!e)
		{
			return nullptr;
		}
		const int n = e->s.number;
		e->fullName = G_NewString(OWSCH_NAME);
		ow_kadett[n] = true;          // the spawner leaves her alone (no roaming, no recycling)
		ow_next_roam[n] = 0x7fffffff;
		ow_event_npc[n] = 0;
		ow_hostile_until[n] = 0;
		ow_fix_of[n] = -1;
		OW_SetTeam(e, TEAM_PLAYER, true);
		e->flags |= FL_UNDYING;       // she breaks off wounded, she never dies
		OWSch_Rot(e);
		OWSch_Kraefte(e);
		owsch_ent = n;
		return e;
	}

	void OWSch_Folgen(gentity_t* e)
	{
		gentity_t* player = &g_entities[0];
		const int n = e->s.number;
		e->client->leader = player;
		e->NPC->scriptFlags &= ~SCF_WALKING;
		e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
		e->NPC->followDist = 110.0f;
		e->NPC->behaviorState = e->NPC->defaultBehavior = BS_FOLLOW_LEADER;
		if (e->NPC->tempGoal)
		{
			G_FreeEntity(e->NPC->tempGoal);
			e->NPC->tempGoal = nullptr;
		}
		e->NPC->goalEntity = nullptr;
		ow_begl_slot[n] = 3;  // the companion code keeps her at your side (fights, comes back, catches up)
		ow_begl_wait[n] = false;
		owsch_phase = OWSCH_FOLGT;
		owsch_seit = level.time;
		OWSch_Dabei();
		gi.cvar_set("ow_schueler_dabei", "1");
	}

	// RDR: she comes from out of sight and runs to you
	bool OWSch_Rufen(gentity_t* player, const bool nah, const bool still)
	{
		if (!OWSch_Hat())
		{
			if (!still)
			{
				OW_Holonetz("HOLONETZ: Du hast keinen Schueler.");
			}
			return false;
		}
		if (OWSch_Ent())
		{
			if (!still)
			{
				OW_Holonetz(va("%s: Ich bin hier, Meister.", OWSCH_NAME));
			}
			if (owsch_phase == OWSCH_GEHT || !OWSch_Ent()->client->leader)
			{
				OWSch_Folgen(OWSch_Ent()); // v2.48: also when she waited in the hideout
			}
			return true;
		}
		if (level.time < owsch_ruhe_bis)
		{
			if (!still)
			{
				OW_Holonetz(va("%s: (Funk, schwer atmend) Ich bin verwundet, Meister. Gebt mir %d Minuten.", OWSCH_NAME,
					(owsch_ruhe_bis - level.time) / 60000 + 1));
			}
			return false;
		}
		vec3_t pos;
		bool weit = false;
		if (!nah && ow_num_spots > 0 && ow_player_spot >= 0)
		{
			weit = OW_FlowSpot(player, 7, 12, 0, pos) || OW_FlowSpot(player, 4, 16, 0, pos);
		}
		if (!weit && !OW_FindMemberSpot(player, player->currentOrigin, pos))
		{
			if (!still)
			{
				OW_Holonetz(va("%s: (Funk) Ich finde keinen Weg zu Euch, Meister. Hier ist kein Platz.", OWSCH_NAME));
			}
			return false;
		}
		vec3_t to;
		VectorSubtract(player->currentOrigin, pos, to);
		gentity_t* e = OWSch_Spawn(pos, vectoyaw(to));
		if (!e)
		{
			return false;
		}
		OWS_PutWert("schueler_ort", 0); // she left the hideout
		if (weit)
		{
			owsch_phase = OWSCH_KOMMT;
			owsch_seit = level.time;
			owsch_stuck = 0;
			owsch_dist_alt = Distance(e->currentOrigin, player->currentOrigin);
			e->client->leader = nullptr;
			e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
			e->NPC->scriptFlags &= ~SCF_WALKING;
			if (!still)
			{
				OW_Holonetz(va("%s: (Funk) Ich komme, Meister.", OWSCH_NAME));
			}
		}
		else
		{
			OWSch_Folgen(e);
			if (!still)
			{
				OW_Holonetz(va("%s ist bei dir.", OWSCH_NAME));
			}
		}
		return true;
	}

	void OWSch_Weg(const char* text)
	{
		gentity_t* e = OWSch_Ent();
		gi.cvar_set("ow_schueler_dabei", "0");
		if (!e)
		{
			owsch_phase = OWSCH_AUS;
			return;
		}
		const int n = e->s.number;
		ow_begl_slot[n] = 0;
		ow_kadett[n] = false;
		e->flags &= ~FL_UNDYING;
		e->client->leader = nullptr;
		e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
		OW_SendAway(n);
		owsch_phase = OWSCH_GEHT;
		owsch_ent = -1;
		if (text && text[0])
		{
			OW_Holonetz(text);
		}
	}

	// she waits in the hideout (sent back there, or not with you): standing at the west wall, talkable
	void OWSch_ImVersteckWarten()
	{
		if (!OWSch_Hat() || OWSch_Ent() || !OWSch_ImVersteck() || OWSch_Dabei()->integer)
		{
			return;
		}
		gentity_t* e = OWSch_Spawn(owsch_warteplatz, 0.0f);
		if (!e)
		{
			return;
		}
		e->client->leader = nullptr;
		e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
		ow_begl_slot[e->s.number] = 0;
		owsch_phase = OWSCH_FOLGT; // "with you" for the checks, but standing
		OWS_PutWert("schueler_ort", 1);
	}

	// a fight with her: 1 training (to half her strength), 2 betrayal / 3 her light / 4 Rule of Two (to a quarter, she kneels)
	void OWSch_KampfStart(const int art, const int lektion)
	{
		gentity_t* e = OWSch_Ent();
		gentity_t* player = &g_entities[0];
		if (!e || owsch_kampf)
		{
			return;
		}
		owsch_kampf = art;
		owsch_lektion = lektion;
		owsch_kampf_seit = level.time;
		owsch_kniet = false;
		const int n = e->s.number;
		ow_begl_slot[n] = 0;                    // the companion code must not pull her back to your side
		e->health = e->max_health;
		e->flags |= FL_UNDYING;
		e->client->leader = nullptr;
		e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
		OW_SetTeam(e, TEAM_ENEMY, true);
		G_SetEnemy(e, player);
		player->flags |= FL_UNDYING;            // nobody dies here: the fight ends before
		OW_Holonetz(art == 1 ? va("^3TRAINING:^7 Lektion %d. Bring sie auf die Haelfte ihrer Kraft.", lektion)
			: va("^1%s greift dich an!^7", OWSCH_NAME));
	}

	void OWSch_KampfEnde(const bool sieg)
	{
		gentity_t* e = OWSch_Ent();
		gentity_t* player = &g_entities[0];
		const int art = owsch_kampf;
		owsch_kampf = 0;
		player->flags &= ~FL_UNDYING;
		if (player->health < player->client->ps.stats[STAT_MAX_HEALTH] / 2)
		{
			player->health = player->client->ps.stats[STAT_HEALTH] = player->client->ps.stats[STAT_MAX_HEALTH] / 2;
		}
		if (!e)
		{
			return;
		}
		OW_SetTeam(e, TEAM_PLAYER, true);
		G_ClearEnemy(e);
		if (art == 1)
		{
			e->health = e->max_health;
			if (sieg && owsch_lektion > OWS_GetWert("schueler_lektion"))
			{
				OWS_PutWert("schueler_lektion", owsch_lektion);
				OWSch_Kraefte(e);
				const char* was[] = { "", "Zorn: sie nutzt jetzt Macht-Wut.", "Wuergen: sie packt Feinde mit der Macht.",
					"Klingenform: sie wirft ihr Schwert und schlaegt haerter zu." };
				OW_Holonetz(va("^3LEKTION %d GELERNT^7 - %s", owsch_lektion, was[owsch_lektion]));
				OWSch_Aendern("treue", 1, false);
			}
			else if (!sieg)
			{
				OW_Holonetz(va("%s: (senkt die Klinge) Heute nicht, Meister. Versucht es noch einmal.", OWSCH_NAME));
			}
			e->client->leader = nullptr;
			e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
			return;
		}
		if (!sieg)
		{
			// you went down: she is gone
			OWS_PutWert("schueler", 0);
			OWS_PutWert(art == 3 ? "schueler_jedi" : "schueler_verbannt", 1);
			OWSch_Weg(art == 3 ? va("%s laesst dich liegen und geht. Zurueck zum Licht. Du siehst sie nie wieder.", OWSCH_NAME)
				: va("%s steht ueber dir. Dann dreht sie sich um und geht. Sie ist nicht mehr deine Schuelerin.", OWSCH_NAME));
			return;
		}
		// beaten: on her knees, the dialogue decides
		owsch_kniet = true;
		e->flags |= FL_UNDYING | FL_NOTARGET;
		if (e->health < 1)
		{
			e->health = 1;
		}
		OW_Holonetz(va("%s ist besiegt und kniet. Sprich mit ihr.", OWSCH_NAME));
	}

	void OWSch_KnienFrame(gentity_t* e)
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

	void OWSch_KnienLos(gentity_t* e)
	{
		owsch_kniet = false;
		if (e)
		{
			e->flags &= ~FL_NOTARGET;
			e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 0;
			e->health = e->max_health;
		}
	}
}

bool OWSch_Ist(const int ent)
{
	return ent >= MAX_CLIENTS && ent == owsch_ent && OWSch_Ent() != nullptr;
}

void OWSch_MapInit()
{
	owsch_phase = OWSCH_AUS;
	owsch_ent = -1;
	owsch_next = 0;
	owsch_ruhe_bis = 0;
	owsch_gespraech = 0;
	owsch_kampf = 0;
	owsch_kniet = false;
	owsch_ankunft_um = 0;
	if (OWSch_ImVersteck() && gi.cvar("ow_versteck_ankunft", "0", 0)->integer)
	{
		owsch_ankunft_um = level.time + 1500; // travelled with the holonet: into the room
	}
	gi.cvar_set("ow_versteck_ankunft", "0");
	// she was with you when you left: she comes along (like the companions, 4 s after the arrival)
	owsch_auto = OWSch_Dabei()->integer ? level.time + 4000 : 0;
}

void OWSch_Frame(gentity_t* player)
{
	if (!player || !player->client || level.time < owsch_next)
	{
		return;
	}
	owsch_next = level.time + 500;
	if (owsch_ankunft_um && level.time >= owsch_ankunft_um)
	{
		owsch_ankunft_um = 0;
		vec3_t at, ang = { 0.0f, 180.0f, 0.0f };
		VectorCopy(owsch_ankunft, at);
		TeleportPlayer(player, at, ang);
		OW_Holonetz("^3DEIN VERSTECK^7 - Nar Shaddaa, Hinterzimmer. Der Verwalter steht an der Ostseite, deine Schuelerin wartet an der Westwand.");
	}
	if (owsch_auto && level.time >= owsch_auto)
	{
		owsch_auto = 0;
		if (OWSch_Hat() && !OWSch_Ent() && !OWG_Haft())
		{
			OWSch_Rufen(player, true, true);
		}
	}
	if (!owsch_auto && level.time > 3000)
	{
		OWSch_ImVersteckWarten();
	}
	gentity_t* e = OWSch_Ent();
	if (owsch_kampf && (!e || player->health <= 0))
	{
		owsch_kampf = 0;
		player->flags &= ~FL_UNDYING;
	}
	if (e && owsch_kniet)
	{
		OWSch_KnienFrame(e);
		return;
	}
	if (e && owsch_kampf)
	{
		OWSch_Rot(e);
		const int grenze = owsch_kampf == 1 ? e->max_health / 2 : e->max_health / 4;
		if (e->health <= grenze)
		{
			OWSch_KampfEnde(true);
		}
		else if (player->health <= player->client->ps.stats[STAT_MAX_HEALTH] / 5)
		{
			OWSch_KampfEnde(false);
		}
		else if (!e->enemy)
		{
			G_SetEnemy(e, player);
		}
		return;
	}
	if (!e)
	{
		if (owsch_phase == OWSCH_KOMMT || owsch_phase == OWSCH_FOLGT)
		{
			owsch_phase = OWSCH_AUS;
		}
		return;
	}
	OWSch_Rot(e);
	// wounded: she breaks off (never dies)
	if (e->health < e->max_health / 4)
	{
		owsch_ruhe_bis = level.time + 180000;
		OWSch_Weg(va("%s ist schwer verwundet und zieht sich zurueck. In 3 Minuten oder auf der naechsten Karte kannst du sie wieder rufen.",
			OWSCH_NAME));
		gi.cvar_set("ow_schueler_dabei", "1"); // on the next map she is back
		return;
	}
	if (owsch_phase == OWSCH_KOMMT)
	{
		const float d = Distance(e->currentOrigin, player->currentOrigin);
		if (d < 260.0f)
		{
			OWSch_Folgen(e);
			OW_Holonetz(va("%s: Meister. Ich bin da.", OWSCH_NAME));
			return;
		}
		// along the walk net towards you, running
		vec3_t goal;
		if (OW_HopToward(e, goal))
		{
			NPC_SetMoveGoal(e, goal, 40, qfalse);
		}
		else
		{
			NPC_SetMoveGoal(e, player->currentOrigin, 120, qfalse);
		}
		e->NPC->scriptFlags &= ~SCF_WALKING;
		// stuck (no progress for 6 s, or 40 s in all): she takes the next way round, out of your sight
		owsch_stuck = d > owsch_dist_alt - 20.0f ? owsch_stuck + 1 : 0;
		owsch_dist_alt = d;
		if (owsch_stuck >= 12 || level.time - owsch_seit > 40000)
		{
			vec3_t pos;
			if (!OW_PlayerCanSee(player, e->currentOrigin) &&
				(OW_FlowSpot(player, 2, 4, 0, pos) || OW_FindMemberSpot(player, player->currentOrigin, pos)))
			{
				OW_MoveNpcTo(e, pos);
			}
			owsch_stuck = 0;
			owsch_seit = level.time - 30000; // one more try in 10 s at most
		}
	}
}

// dialogue of the apprentice (Use key)
const char* OWSch_DialogName(const int ent)
{
	if (!OWSch_Ist(ent))
	{
		return nullptr;
	}
	if (owsch_kampf)
	{
		return "schueler_kampf";
	}
	if (owsch_kniet)
	{
		return "schueler_kniet";
	}
	if (OWS_GetWert("schueler_treue") <= -5)
	{
		return "schueler_verrat";
	}
	if (OWS_GetWert("schueler_licht") >= 5)
	{
		return "schueler_licht";
	}
	return OWSch_ImVersteck() ? "schueler_versteck" : "schueler";
}

// dialogue / scene commands: "schueler rufen|nah|weg|weihe|versteck|reise|treue N|licht N|treueplus N|lichtplus N|
// uebung N|verrat|niederstrecken|regel|verzeihen|verbannen|toeten|lichtgehen|verbieten|mission WORT"
void OWSch_Befehl(const char* w2, const char* w3, const int npc)
{
	gentity_t* player = &g_entities[0];
	gentity_t* e = OWSch_Ent();
	if (!Q_stricmp(w2, "rufen"))
	{
		OWSch_Rufen(player, false, false);
	}
	else if (!Q_stricmp(w2, "nah"))
	{
		OWSch_Rufen(player, true, true); // a scene brings her along quietly (missions)
	}
	else if (!Q_stricmp(w2, "weg"))
	{
		OWSch_Weg(va("%s verneigt sich und geht. Ruf sie ueber das Holonetz, wenn du sie brauchst.", OWSCH_NAME));
	}
	else if (!Q_stricmp(w2, "folgen"))
	{
		if (e)
		{
			OWSch_Folgen(e);
		}
	}
	else if (!Q_stricmp(w2, "versteck"))
	{
		// v2.48: back to the hideout, she waits there (and still comes when you call)
		OWS_PutWert("schueler_ort", 1);
		if (OWSch_ImVersteck() && e)
		{
			ow_begl_slot[e->s.number] = 0;
			e->client->leader = nullptr;
			e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
			NPC_SetMoveGoal(e, const_cast<float*>(owsch_warteplatz), 40, qtrue);
			gi.cvar_set("ow_schueler_dabei", "0");
			OW_Holonetz(va("%s geht an ihren Platz an der Westwand.", OWSCH_NAME));
			return;
		}
		OWSch_Weg(va("%s geht zurueck ins Versteck (Nar Shaddaa, Hinterzimmer). Dort wartet sie. Rufen geht weiter ueber das Holonetz.", OWSCH_NAME));
	}
	else if (!Q_stricmp(w2, "reise"))
	{
		if (OWSch_ImVersteck())
		{
			owsch_ankunft_um = level.time;
			return;
		}
		gi.cvar_set("ow_versteck_ankunft", "1");
		extern void OWF_Reise(const char* karte);
		OWF_Reise(OWSCH_VERSTECK); // v2.49: through hyperspace
	}
	else if (!Q_stricmp(w2, "treue") || !Q_stricmp(w2, "licht"))
	{
		OWSch_Aendern(w2, atoi(w3), true);
	}
	else if (!Q_stricmp(w2, "treueplus") || !Q_stricmp(w2, "lichtplus"))
	{
		OWSch_Aendern(w2[0] == 't' ? "treue" : "licht", atoi(w3), false);
	}
	else if (!Q_stricmp(w2, "uebung"))
	{
		OWSch_KampfStart(1, atoi(w3));
	}
	else if (!Q_stricmp(w2, "verrat") || !Q_stricmp(w2, "niederstrecken") || !Q_stricmp(w2, "regel"))
	{
		OWSch_KampfStart(!Q_stricmp(w2, "verrat") ? 2 : !Q_stricmp(w2, "niederstrecken") ? 3 : 4, 0);
	}
	else if (!Q_stricmp(w2, "verzeihen"))
	{
		OWSch_KnienLos(e);
		OWS_PutWert("schueler_treue", 0);
		OWS_PutWert("schueler_licht", 0);
		if (e)
		{
			OWSch_Folgen(e);
		}
		OW_Holonetz(va("%s steht auf. Treue und Licht sind wieder bei 0.", OWSCH_NAME));
	}
	else if (!Q_stricmp(w2, "verbannen") || !Q_stricmp(w2, "lichtgehen"))
	{
		const bool licht = !Q_stricmp(w2, "lichtgehen");
		OWSch_KnienLos(e);
		OWS_PutWert("schueler", 0);
		OWS_PutWert(licht ? "schueler_jedi" : "schueler_verbannt", 1);
		OWSch_Weg(licht ? va("%s geht. Zurueck zum Licht. Vielleicht kreuzen sich eure Wege noch einmal.", OWSCH_NAME)
			: va("%s ist verbannt. Sie ist nicht mehr deine Schuelerin.", OWSCH_NAME));
	}
	else if (!Q_stricmp(w2, "verbieten"))
	{
		OWSch_Aendern("licht", -3, false);
		OWSch_Aendern("treue", -2, false);
	}
	else if (!Q_stricmp(w2, "toeten"))
	{
		OWSch_KnienLos(e);
		OWS_PutWert("schueler", 0);
		OWS_PutWert("schueler_tot", 1);
		gi.cvar_set("ow_schueler_dabei", "0");
		if (e)
		{
			e->flags &= ~(FL_UNDYING | FL_GODMODE | FL_NOTARGET);
			G_Damage(e, player, player, nullptr, e->currentOrigin, e->health + 100, DAMAGE_NO_PROTECTION, MOD_SABER);
		}
		owsch_ent = -1;
		owsch_phase = OWSCH_AUS;
	}
	else if (!Q_stricmp(w2, "mission") && w3[0])
	{
		gi.SendConsoleCommand(va("ow_mission %s\n", w3));
	}
	else if (!Q_stricmp(w2, "weihe"))
	{
		// the fall: the Jedi in front of you (npc) is gone in the fade, the apprentice in Sith armour stands there
		OWS_PutWert("schueler", 1);
		vec3_t pos;
		float yaw = player->client->ps.viewangles[YAW] + 180.0f;
		bool ort = false;
		if (npc >= MAX_CLIENTS && npc < MAX_GENTITIES && g_entities[npc].inuse && g_entities[npc].client)
		{
			gentity_t* j = &g_entities[npc];
			VectorCopy(j->currentOrigin, pos);
			yaw = j->currentAngles[YAW];
			ort = true;
			OW_SendAway(npc);
			ow_leaving[npc] = level.time - 7000; // gone in the next check (the scene fades to black)
			j->s.eFlags |= EF_NODRAW;
			j->contents = 0;
			pos[0] += 40.0f; // never into the same box
		}
		gentity_t* e = nullptr;
		if (!OWSch_Ent())
		{
			if (ort)
			{
				e = OWSch_Spawn(pos, yaw);
			}
			if (!e)
			{
				OWSch_Rufen(player, true, true);
				e = OWSch_Ent();
			}
		}
		if (e)
		{
			OWSch_Folgen(e);
		}
		OW_Holonetz(va("^1SCHUELER:^7 %s ist gefallen. Sie dient jetzt dir. Ruf sie im Holonetz (H), wenn sie nicht bei dir ist.",
			OWSCH_NAME));
	}
}

bool OWSch_Konsole(const char* cmd)
{
	if (Q_stricmp(cmd, "ow_schueler"))
	{
		return false;
	}
	const char* w = gi.argc() > 1 ? gi.argv(1) : "status";
	if (!Q_stricmp(w, "test"))
	{
		OWS_PutWert("schueler", 1);
		gi.Printf("[OpenWorld] Schueler gesetzt (wert schueler 1). Jetzt: ow_schueler rufen\n");
		return true;
	}
	if (!Q_stricmp(w, "status"))
	{
		gi.Printf("[OpenWorld] Schueler: %s, Phase %d, Figur %d, Typen %s\n", OWSch_Hat() ? "ja" : "nein", owsch_phase, owsch_ent,
			OW_Aufloesen(OWSCH_SITH));
		return true;
	}
	if (!Q_stricmp(w, "liste"))
	{
		OW_NpcListeSchreiben(true);
		return true;
	}
	OWSch_Befehl(w, gi.argc() > 2 ? gi.argv(2) : "", -1);
	return true;
}
