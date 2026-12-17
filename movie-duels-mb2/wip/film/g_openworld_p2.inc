// ======================================================================
// v2.50 (Joel 17.12.2026, Expertenrunde 14/15, P2 + P3): WELT, DIE AUF DICH REAGIERT
// Included at the end of g_openworld.cpp (after g_openworld_schueler.inc).
//  - Countdown ("film uhr SEK" / "film uhr aus"): a set-piece clock at the top of the screen. At 0 the mission
//    starts again (ow_neustart). Drawn in g_openworld_film.inc from OWP_UhrRest.
//  - Dunkle Seite sichtbar (Joel: KEINE Effekte): citizens near a dark player (moral <= -50) shy away and cower,
//    near a light one (>= 50) they nod; a short line now and then. Own model for the dark side only if Joel names
//    one (console ow_dunkel MODELL [HELLMODELL]), because no model name is guessed.
//  - Macht-Vision: the first time the player crosses -50 or +50 a vision scene plays once (sz_vision_dunkel / _hell).
// ======================================================================

int OWP_UhrRest = -1; // seconds left on the set-piece clock, -1 = no clock (read by the drawing)
void OWP_Uhr(int sek);
void OWP_Frame(gentity_t* player);
bool OWP_Konsole(const char* cmd);
extern void OWF_Befehl(const char* w2, const char* w3);
extern int OWS_GetWert(const char* name);
extern void OWS_PutWert(const char* name, int v);
const char* OW_NpcRoleName(int entnum);

namespace
{
	int owp_uhr_bis = 0;
	int owp_letzt = 0;
	int owp_naechst = 0;
	int owp_satz_bis = 0;
	int owp_reakt_bis[MAX_GENTITIES];

	void OWP_Satz(const bool dunkel)
	{
		if (level.time < owp_satz_bis)
		{
			return;
		}
		owp_satz_bis = level.time + Q_irand(70000, 120000);
		static const char* d[] = { "(Ein Haendler senkt den Blick und tritt zur Seite.)", "(Eine Mutter zieht ihr Kind weg.)",
			"(Jemand verstummt mitten im Satz, als du vorbeigehst.)", "(Zwei Leute drehen sich weg und gehen schneller.)" };
		static const char* h[] = { "(Ein alter Mann nickt dir dankbar zu.)", "(Ein Kind zeigt auf dich und laechelt.)",
			"(Jemand tippt sich gruessend an die Stirn.)", "(Eine Haendlerin winkt dir zu.)" };
		gi.SendServerCommand(0, va("cp \"^7%s\"", dunkel ? d[Q_irand(0, 3)] : h[Q_irand(0, 3)]));
	}

	void OWP_Reaktionen(const gentity_t* player, const int moral)
	{
		const bool dunkel = moral <= -50;
		if (!dunkel && moral < 50)
		{
			return;
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (!e->inuse || !e->client || !e->NPC || e->health <= 0 || e->enemy || level.time < owp_reakt_bis[i])
			{
				continue;
			}
			const char* role = OW_NpcRoleName(i);
			if (!role || Q_stricmp(role, "buerger"))
			{
				continue;
			}
			if (Distance(e->currentOrigin, player->currentOrigin) > 230.0f || !OW_PlayerCanSee(player, e->currentOrigin))
			{
				continue;
			}
			owp_reakt_bis[i] = level.time + 45000;
			vec3_t d;
			VectorSubtract(player->currentOrigin, e->currentOrigin, d);
			e->NPC->desiredYaw = vectoyaw(d); // he looks at you
			if (dunkel && PM_HasAnimation(e, BOTH_COWER1))
			{
				NPC_SetAnim(e, SETANIM_BOTH, BOTH_COWER1, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
				e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 1600;
			}
			else if (!dunkel && PM_HasAnimation(e, BOTH_TALKGESTURE1))
			{
				NPC_SetAnim(e, SETANIM_TORSO, BOTH_TALKGESTURE1, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
				e->client->ps.torsoAnimTimer = 1200;
			}
			OWP_Satz(dunkel);
			return; // one person at a time
		}
	}

	void OWP_Modell(const int moral)
	{
		const char* dm = gi.cvar("ow_dunkel_modell", "", CVAR_ARCHIVE)->string;
		if (!dm[0])
		{
			return;
		}
		const int an = OWS_GetWert("dunkel_modell_an");
		if (moral <= -50 && !an)
		{
			gi.SendConsoleCommand(va("playerModel %s\n", dm));
			OWS_PutWert("dunkel_modell_an", 1);
			gi.SendServerCommand(0, "cp \"^1Die dunkle Seite hat dich veraendert.\"");
		}
		else if (moral > -40 && an)
		{
			const char* hm = gi.cvar("ow_hell_modell", "", CVAR_ARCHIVE)->string;
			if (hm[0])
			{
				gi.SendConsoleCommand(va("playerModel %s\n", hm));
			}
			OWS_PutWert("dunkel_modell_an", 0);
		}
	}

	void OWP_Vision(const int moral)
	{
		if (OW_DialogOffen() || OWZ_Laeuft())
		{
			return;
		}
		if (moral <= -50 && !OWS_GetWert("vision_dunkel"))
		{
			OWS_PutWert("vision_dunkel", 1);
			OWZ_Play("sz_vision_dunkel", -1);
		}
		else if (moral >= 50 && !OWS_GetWert("vision_hell"))
		{
			OWS_PutWert("vision_hell", 1);
			OWZ_Play("sz_vision_hell", -1);
		}
	}
}

void OWP_Uhr(const int sek)
{
	owp_uhr_bis = sek > 0 ? level.time + sek * 1000 : 0;
	OWP_UhrRest = sek > 0 ? sek : -1;
}

void OWP_Frame(gentity_t* player)
{
	if (level.time < owp_letzt)
	{
		owp_uhr_bis = 0; // new map
		OWP_UhrRest = -1;
		owp_naechst = 0;
		owp_satz_bis = 0;
		memset(owp_reakt_bis, 0, sizeof owp_reakt_bis);
	}
	owp_letzt = level.time;
	if (owp_uhr_bis)
	{
		const int rest = (owp_uhr_bis - level.time + 999) / 1000;
		OWP_UhrRest = rest > 0 ? rest : 0;
		if (level.time >= owp_uhr_bis && !OWZ_Laeuft())
		{
			owp_uhr_bis = 0;
			OWP_UhrRest = -1;
			gi.SendServerCommand(0, "cp \"^1ZU SPAET.\"");
			OWF_Befehl("neustart", "");
		}
	}
	if (!player || !player->client || player->health <= 0 || level.time < owp_naechst)
	{
		return;
	}
	owp_naechst = level.time + 1000;
	const int moral = gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer;
	if (!OW_DialogOffen() && !OWZ_Laeuft())
	{
		OWP_Reaktionen(player, moral);
	}
	OWP_Modell(moral);
	OWP_Vision(moral);
}

// ow_dunkel MODELL [HELLMODELL] | ow_dunkel aus | ow_uhr SEK
bool OWP_Konsole(const char* cmd)
{
	if (!Q_stricmp(cmd, "ow_uhr"))
	{
		OWP_Uhr(gi.argc() > 1 ? atoi(gi.argv(1)) : 0);
		return true;
	}
	if (Q_stricmp(cmd, "ow_dunkel"))
	{
		return false;
	}
	if (gi.argc() < 2)
	{
		gi.Printf("ow_dunkel MODELL [HELLMODELL]  (Modell fuer die dunkle Seite, ab Moral -50)   ow_dunkel aus\n"
			"jetzt: dunkel '%s', hell '%s'\n", gi.cvar("ow_dunkel_modell", "", CVAR_ARCHIVE)->string,
			gi.cvar("ow_hell_modell", "", CVAR_ARCHIVE)->string);
		return true;
	}
	if (!Q_stricmp(gi.argv(1), "aus"))
	{
		gi.cvar_set("ow_dunkel_modell", "");
		return true;
	}
	gi.cvar_set("ow_dunkel_modell", gi.argv(1));
	if (gi.argc() > 2)
	{
		gi.cvar_set("ow_hell_modell", gi.argv(2));
	}
	OWS_PutWert("dunkel_modell_an", 0);
	gi.Printf("[OpenWorld] Dunkle Seite: Modell %s ab Moral -50\n", gi.argv(1));
	return true;
}
