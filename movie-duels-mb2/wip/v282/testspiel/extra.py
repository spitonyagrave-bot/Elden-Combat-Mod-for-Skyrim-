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

# v2.79: ow_ta BEFEHL ... = werkbank-Befehl; an ART KEY = anlegen; seite N, slot N, nimm KEY, ok = Fenster bedienen; stand; med = Meditation
_p='code/game/g_openworld_dialog.cpp'; _s=open(_p,encoding='latin-1').read(); open(_p,'w',encoding='latin-1').write(_s+"""
void OWT_Ruest()
{
	const char* w = gi.argv(1);
	OWWB_Lies();
	if (!Q_stricmp(w, "an")) { const int a = OWWB_Art(gi.argv(2)); OWWB_Gib(a, gi.argv(3)); OWWB_Anlegen(a, gi.argv(3)); gi.Printf("[T] an %s %s art %d teil %d da %d\\n", gi.argv(2), gi.argv(3), a, OWWB_Teil(a, gi.argv(3)), OWRT_Art(a) ? OWRT_TeilDa(a, gi.argv(3)) : -1); }
	else if (!Q_stricmp(w, "auf")) { OWWB_Oeffnen(atoi(gi.argv(2)), true); }
	else if (!Q_stricmp(w, "zu")) { OWWB_Zu(); }
	else if (!Q_stricmp(w, "slot")) { OWWB_Slot(OWWB_SlotArt(owwb_seite, atoi(gi.argv(2)))); }
	else if (!Q_stricmp(w, "nimm")) { for (int i = 0; i < owwb_no; i++) if (!Q_stricmp(owwb_opt[i].key, gi.argv(2))) owwb_wahl = i; }
	else if (!Q_stricmp(w, "ok")) { OWWB_Einsetzen(); gi.Printf("[T] ok: %s\\n", owwb_meldung); }
	else if (!Q_stricmp(w, "med")) { gi.Printf("[T] med %d\\n", OWKY_Meditation()); }
	else if (!Q_stricmp(w, "farbe")) { g_entities[0].client->ps.saber[0].blade[0].color = static_cast<saber_colors_t>(atoi(gi.argv(2))); }
	else if (!Q_stricmp(w, "moral")) { gi.cvar_set("ow_moral", gi.argv(2)); }
	else if (!Q_stricmp(w, "wert")) { OWS_PutWert(gi.argv(2), atoi(gi.argv(3))); }
	else if (!Q_stricmp(w, "tot")) { gentity_t* p = &g_entities[0]; char* war = p->NPC_type; char* neu = const_cast<char*>(gi.argv(2)); char b[64]; Q_strncpyz(b, neu, 64); p->NPC_type = b; const saber_colors_t f = p->client->ps.saber[0].blade[0].color; if (gi.argc() > 3) p->client->ps.saber[0].blade[0].color = static_cast<saber_colors_t>(atoi(gi.argv(3))); gi.Printf("[T] tot %s: %d\\n", b, OWKY_Tot(p, true)); p->NPC_type = war; p->client->ps.saber[0].blade[0].color = f; }
	else if (!Q_stricmp(w, "held")) { extern void OWH_Laden(int); OWH_Laden(atoi(gi.argv(2))); }
	else if (!Q_stricmp(w, "efx")) { vec3_t f, p; const vec3_t auf = { 0, 0, 1 }; AngleVectors(g_entities[0].client->ps.viewangles, f, nullptr, nullptr); if (gi.argc() > 3) { vec3_t a = { 0, (float)atof(gi.argv(3)), 0 }; SetClientViewAngle(&g_entities[0], a); return; } VectorMA(g_entities[0].client->renderInfo.eyePoint, 130, f, p); G_PlayEffect(gi.argv(2), p, auf); }
	else if (!Q_stricmp(w, "danach")) { gi.SendConsoleCommand(va("exec %s\\n", gi.argv(2))); }
	else if (!Q_stricmp(w, "heldneu")) { extern void OWH_Neu(); OWH_Neu(); }
	else if (!Q_stricmp(w, "stand"))
	{
		const playerState_t& ps = g_entities[0].client->ps;
		char t[512] = "";
		for (int i = 0; i < WBB_ANZAHL; i++) if (owwb_bonus[i]) Q_strcat(t, sizeof t, va("%s %d ", owwb_bonus_wort[i], owwb_bonus[i]));
		for (int i = 0; i < OWLO_ANZAHL; i++) if (owlo_jetzt[i]) Q_strcat(t, sizeof t, va("%s=%d ", owlo_was[i].wort, owlo_jetzt[i]));
		{ gentity_t* pp = &g_entities[0]; for (int i = 0; i < pp->ghoul2.size(); i++) gi.Printf("[T] G2: %d idx %d %s\\\\n", i, pp->ghoul2[i].mModelindex, pp->ghoul2[i].mFileName); gi.Printf("[T] G2: hand %d %d waffe %d %d mdl %s\\\\n", pp->handRBolt, pp->handLBolt, pp->weaponModel[0], pp->weaponModel[1], weaponData[pp->client->ps.weapon].weaponMdl); }
		gi.Printf("[T] stand: %s | Waffe %d Saebel %d %s Farbe %d zweit '%s' Liste", t, ps.weapon, ps.weapons[WP_SABER], ps.saber[0].name ? ps.saber[0].name : "-", ps.saber[0].blade[0].color, gi.cvar(OWZS_Cvar(), "", 0)->string);
		for (int i = 0; i < owwb_no && i < 12; i++) gi.Printf(" %s", owwb_opt[i].key);
		gi.Printf("\\n[T] fach:"); const char* n; int x;
		for (int i = 0; OWS_WertNummer(i, n, x); i++) if (x && (!Q_stricmpn(n, "sp_", 3) || !Q_stricmpn(n, "wb_w", 4) || !Q_stricmpn(n, "ky_", 3) || !Q_stricmpn(n, "wb_k", 4) || !Q_stricmpn(n, "wb_r", 4) || !Q_stricmpn(n, "held", 4))) gi.Printf(" %s=%d", n, x);
		gi.Printf("\\n");
	}
	else OWWB_Befehl(w, gi.argv(2), gi.argv(3), -1);
}
""".replace('\\\\n','\\n').replace('\\\\\\n','\\n'))
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tk"))', '	if (!Q_stricmp(cmd, "ow_ta")) { extern void OWT_Ruest(); OWT_Ruest(); return true; }\n	if (!Q_stricmp(cmd, "ow_tk"))')

# v2.79: welcher Effekt wirklich laeuft (cvar owt_fx 1)
ers('code/cgame/FxScheduler.cpp', '''	// Loop through the primitives and schedule each bit
	for (int i = 0; i < fx->mPrimitiveCount; i++)
	{
		CPrimitiveTemplate* prim = fx->mPrimitives[i];

		if (ow_uw_ton''', '''	if (gi.cvar("owt_fx", "0", 0)->integer) Com_Printf("[T] fx %s %s\\n", fx->mEffectName, ow_uw_ton ? "NUR TON" : "");
	// Loop through the primitives and schedule each bit
	for (int i = 0; i < fx->mPrimitiveCount; i++)
	{
		CPrimitiveTemplate* prim = fx->mPrimitives[i];

		if (ow_uw_ton''')
