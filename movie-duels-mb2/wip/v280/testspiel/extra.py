# v2.78 Testbefehl ow_tk, nur im Testspiel: Kampf Schritt fuer Schritt nachstellen
exec(open('/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v279/testspiel/extra.py').read())
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkill"))', '''	if (!Q_stricmp(cmd, "ow_tk"))
	{
		extern qboolean MB2_ResolveBlock(gentity_t*, gentity_t*, int, int, vec3_t);
		extern qboolean MB2_Schwung(int, vec3_t);
		extern int cg_tk_log;
		gentity_t* pl = &g_entities[0]; gentity_t* e = nullptr; const char* w = gi.argv(1); const int x = atoi(gi.argv(2));
		for (int i = 1; i < globals.num_entities; i++) if (g_entities[i].inuse && g_entities[i].client && g_entities[i].NPC && g_entities[i].health > 0 && (!e || Distance(g_entities[i].currentOrigin, pl->currentOrigin) < Distance(e->currentOrigin, pl->currentOrigin))) e = &g_entities[i];
		if (!Q_stricmp(w, "tipp")) { gi.SendConsoleCommand(x ? "+attack\\\\n" : "-attack\\\\n"); return true; }
		if (!Q_stricmp(w, "log")) { cg_tk_log = x; return true; }
		if (!Q_stricmp(w, "kraft")) { extern void OWT_Kraft(int); OWT_Kraft(x); return true; }
		if (!Q_stricmp(w, "waffe")) { extern void G_SetWeapon(gentity_t*, int); pl->client->ps.weapons[WP_SABER] = 1; G_SetWeapon(pl, WP_SABER); pl->client->ps.weaponstate = WEAPON_READY; pl->client->ps.SaberActivate(); return true; }
		if (!e) { gi.Printf("[T] tk %s: kein Gegner\\\\n", w); return true; }
		vec3_t f; AngleVectors(pl->client->ps.viewangles, f, nullptr, nullptr); f[2] = 0; VectorNormalize(f);
		if (!Q_stricmp(w, "hin")) { vec3_t z, a; VectorMA(pl->currentOrigin, x ? x : 60, f, z); G_SetOrigin(e, z); VectorCopy(z, e->client->ps.origin); vectoangles(f, a); a[YAW] += 180; SetClientViewAngle(e, a); if (e->NPC) { e->NPC->desiredYaw = AngleNormalize180(a[YAW]); e->NPC->nextBStateThink = level.time + 999999; } e->contents = CONTENTS_BODY; gi.linkentity(e); e->enemy = pl; pl->enemy = e; }
		if (!Q_stricmp(w, "nah")) { vec3_t z, a, r; VectorSubtract(e->currentOrigin, pl->currentOrigin, r); if (VectorLength(r) > 90) { VectorMA(e->currentOrigin, -x, f, z); z[2] += 4; TeleportPlayer(pl, z, pl->client->ps.viewangles); VectorSubtract(e->currentOrigin, z, r); } vectoangles(r, a); a[PITCH] = 0; SetClientViewAngle(pl, a); e->enemy = pl; return true; }
		if (!Q_stricmp(w, "treffer") || !Q_stricmp(w, "npc")) // attacker quad, side
		{
			gentity_t* b = !Q_stricmp(w, "npc") ? e : pl; gentity_t* a = b == e ? pl : e;
			b->client->ps.blockPoints = atoi(gi.argv(3)) ? atoi(gi.argv(3)) : 100;
			if (a == e) a->client->ps.saberMove = x; b->client->ps.ManualBlockingFlags |= b == e ? 1 << MBF_NPCBLOCKING : 1 << MBF_HOLDINGBLOCK;
			if (gi.argc() > 4) b->client->ps.ManualBlockingFlags |= 1 << MBF_PERFECTBLOCKING;
			vec3_t h, r; vec3_t g = {0, b->client->ps.viewangles[YAW], 0}; AngleVectors(g, h, r, nullptr); vec3_t o; VectorMA(b->currentOrigin, 24, h, o); VectorMA(o, 14, r, o); o[2] = b->client->renderInfo.eyePoint[2] - 10;
			const int bp = b->client->ps.blockPoints; const qboolean ok = MB2_ResolveBlock(b, a, 0, 0, o);
			gi.Printf("[T] treffer ok %d Blockpunkte %d -> %d blocked %d Angreifer-Schwert %s\\\\n", ok, bp, b->client->ps.blockPoints, b->client->ps.saberBlocked, a->client->ps.saberInFlight ? "WEG" : "da");
			b->client->ps.ManualBlockingFlags &= ~(1 << MBF_PERFECTBLOCKING);
		}
		if (!Q_stricmp(w, "wo")) gi.Printf("[T] wo: Abstand %.0f contents %x Griff %d aktiv %x Leben %d Kraft %d weaponTime %d\\\\n", Distance(pl->currentOrigin, e->currentOrigin), e->contents, pl->client->ps.forceGripEntityNum, pl->client->ps.forcePowersActive, e->health, pl->client->ps.forcePower, pl->client->ps.weaponTime);
		if (!Q_stricmp(w, "ich")) gi.Printf("[T] ich: %s / %s Stil %d Typ %s Cvar %s\\\\n", pl->client->ps.saber[0].name, pl->client->ps.dualSabers ? pl->client->ps.saber[1].name : "-", pl->client->ps.saberAnimLevel, pl->NPC_type, gi.cvar(va("ow_zweit_%s", pl->NPC_type), "", 0)->string);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tkill"))'''.replace('\\\\n','\\n'))
ers('code/cgame/cg_players.cpp', '''		if (MB2_Schwung(cent->currentState.number, schwung)) // v2.78''', '''		extern int cg_tk_log;
		static int tk_z[2] = {};
		const int tk_n = cent->currentState.number ? 1 : 0;
		const qboolean tk_da = MB2_Schwung(cent->currentState.number, schwung);
		if (cg_tk_log && tk_z[tk_n] != cg.time && (!tk_n || g_entities[0].enemy == cent->gent))
		{
			const playerState_t& q = cent->gent->client->ps;
			static int alt[2] = { -9, -9 };
			tk_z[tk_n] = cg.time;
			if (tk_da || alt[tk_n] != q.saberMove) Com_Printf("[T] %d %s zug %d taste %x r %d kette %d mb %x anim %d tt %d wt %d  Schwung %.1f %.1f %.1f\\n", cg.time, tk_n ? "GEGNER" : "ICH", q.saberMove, cent->gent->client->usercmd.buttons, cent->gent->client->usercmd.rightmove, q.saberAttackChainCount, q.ManualBlockingFlags, q.torsoAnim, q.torsoAnimTimer, q.weaponTime, tk_da ? schwung[0] : 0, tk_da ? schwung[1] : 0, tk_da ? schwung[2] : 0);
			alt[tk_n] = q.saberMove;
		}
		if (tk_da) // v2.78''')
_p='code/cgame/cg_players.cpp'; _s=open(_p,encoding='latin-1').read(); open(_p,'w',encoding='latin-1').write(_s+'\nint cg_tk_log = 0;\n')

_p="code/game/bg_pmove.cpp"; _s=open(_p,encoding="latin-1").read(); open(_p,"w",encoding="latin-1").write(_s+"\nvoid OWT_Kraft(int x) { for (int i = 0; i < MAX_SHOWPOWERS; i++) if (showPowers[i] == x) cg.forcepowerSelect = i; }\n")
