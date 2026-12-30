# v2.80b: wie v280/extra.py, dazu ow_tkw (Werkstatt) und ow_tgeist. v2.78 Testbefehl ow_tk, nur im Testspiel: Kampf Schritt fuer Schritt nachstellen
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
_p='code/cgame/cg_players.cpp'; _s=open(_p,encoding='latin-1').read(); open(_p,'w',encoding='latin-1').write(_s+'\nint cg_tk_log = 0;\n')

_p="code/game/bg_pmove.cpp"; _s=open(_p,encoding="latin-1").read(); open(_p,"w",encoding="latin-1").write(_s+"\nvoid OWT_Kraft(int x) { for (int i = 0; i < MAX_SHOWPOWERS; i++) if (showPowers[i] == x) cg.forcepowerSelect = i; }\n")

ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tk"))', '''	if (!Q_stricmp(cmd, "ow_tkw")) { extern void OWT_Kw(int, int); OWT_Kw(atoi(gi.argv(1)), atoi(gi.argv(2))); return true; }
	if (!Q_stricmp(cmd, "ow_techo")) { extern void OWIM_EchoZeigen(const char*, const vec3_t); OWIM_EchoZeigen(gi.argv(1), g_entities[0].currentOrigin); gi.Printf("[T] echo gerufen\\n"); return true; }
	if (!Q_stricmp(cmd, "ow_tgeister")) { int z = 0; for (int i = 1; i < globals.num_entities; i++) { const gentity_t* e = &g_entities[i]; if (!e->inuse || !e->client || !e->NPC) continue; float r = -1; extern int OWVG_Farbe(int, float*); const int v = OWVG_Farbe(i, &r); z++; gi.Printf("[T] figur %d %s farbe %d marke %s vergeht %d rest %.2f tempo %.0f\\n", i, e->NPC_type, OWMP_GeistFarbe(i), e->closetarget ? e->closetarget : "-", v, r, VectorLength(e->client->ps.velocity)); } gi.Printf("[T] figuren %d\\n", z); return true; }
	if (!Q_stricmp(cmd, "ow_tvergiss")) { extern void OWIM_MapInit(); OWIM_MapInit(); gi.Printf("[T] echo vergessen\\n"); return true; }
	if (!Q_stricmp(cmd, "ow_tk"))'''.replace('\\\\n','\\n'))
_p='code/game/g_openworld_werkstatt.inc'; _s=open(_p).read()+'''
void OWT_Kw(int tat, int wert) { const nk_feld_t f = { 0, 0, 0, 0, tat, wert, "" }; KW_Tu(&g_entities[0], f); gi.Printf("[T] kw %d %d: %s\\n", tat, wert, KW_Messung()); }
'''.replace('\\\\n','\\n'); open(_p,'w').write(_s)
_p='code/game/wp_saber_mb2.cpp'; ers(_p, "	int want = MB2_BackwardBlend(gent, blend_time);\n", '	if (!gent->s.number) gi.Printf("[T] blend %d anim %s zug %d kommt %d heim %d\\n", level.time, animTable[anim].name, gent->client->ps.saberMove, blend_time, mb2_parry_heim[0]);\n	int want = MB2_BackwardBlend(gent, blend_time);\n')
ers('code/game/g_openworld_schwarzerstern_hud.inc', '	OWX_Hud(h);\n	if (!h.an)\n	{\n		return;\n	}\n	static qhandle_t', '''	OWX_Hud(h);
	if (gi.cvar("ow_twarn", "0", 0)->integer) // Probe: zwei Einschlaege und zwei Wachen vor dem Spieler
	{
		h.an = true; h.n_marken = 4; const gentity_t* p = &g_entities[0]; vec3_t f, r; AngleVectors(p->client->ps.viewangles, f, r, nullptr);
		for (int k = 0; k < 4; k++) { VectorMA(p->currentOrigin, k < 2 ? 190 : 260, f, h.marke[k]); VectorMA(h.marke[k], k & 1 ? 120 : -120, r, h.marke[k]); h.marke[k][2] += k < 2 ? -23 : 48; h.marke_rest[k] = k ? 0.1f : 0.7f; h.marke_wache[k] = k >= 2; }
	}
	if (!h.an)
	{
		return;
	}
	static qhandle_t''')
_p='code/game/g_openworld_werkstatt.inc'; _s=open(_p).read()+'\nvoid OWT_KwMaus(float x, float y) { nk_mx = NK.w * x; nk_my = NK.h * y; }\n'; open(_p,'w').write(_s)
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '	if (!Q_stricmp(cmd, "ow_tkm")) { extern void OWT_KwMaus(float, float); OWT_KwMaus(atof(gi.argv(1)), atof(gi.argv(2))); return true; }\n	if (!Q_stricmp(cmd, "ow_tkw"))')
# v2.81: ow_twalk auch fuer Karten, die weiter noerdlich und tiefer liegen
ers('code/game/g_openworld.cpp', 'static byte da[256][256][64];', 'static byte da[256][384][96];')
ers('code/game/g_openworld.cpp', '(static_cast<int>(p[2]) + 1200) / 32]', '(static_cast<int>(p[2]) + 1840) / 32]')
# nach jeder Ankunft durch eine Tuer laeuft tsN.cfg (ts_an 1), auch auf Karten mit eigener Schleife
ers('code/game/g_openworld_tueren.inc', '		owtu_titel = 0;\n	}\n	if (owtu_titel == 0', '		owtu_titel = 0;\n		if (gi.cvar("ts_an", "0", 0)->integer) { const int n = gi.cvar("ts_n", "0", 0)->integer; gi.cvar_set("ts_n", va("%d", n + 1)); gi.SendConsoleCommand(va("exec ts%d.cfg\\n", n)); }\n	}\n	if (owtu_titel == 0')
