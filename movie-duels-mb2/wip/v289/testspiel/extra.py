# neue Machtkraefte: wie v283/extra.py, dazu ow_tm (Gegner im Kreis aufstellen, Rad oeffnen)
exec(open('/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v283/testspiel/extra.py').read())
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '''	if (!Q_stricmp(cmd, "ow_tm")) // TYP WEIT WINKEL
	{
		extern gentity_t* NPC_Spawn_Do(gentity_t*, qboolean);
		gentity_t* pl = &g_entities[0]; vec3_t o, a = { 0, pl->client->ps.viewangles[YAW] + (float)atof(gi.argv(3)), 0 }, f; AngleVectors(a, f, nullptr, nullptr); VectorMA(pl->currentOrigin, atof(gi.argv(2)), f, o);
		trace_t tr; vec3_t mi = { -16, -16, -24 }, ma = { 16, 16, 32 }; gi.trace(&tr, pl->currentOrigin, mi, ma, o, 0, MASK_PLAYERSOLID, static_cast<EG2_Collision>(0), 0); VectorCopy(tr.endpos, o);
		gentity_t* s = G_Spawn(); s->NPC_type = G_NewString(gi.argv(1)); s->count = 1; s->delay = 0; s->wait = 500; s->classname = "NPC_spawner"; G_SetOrigin(s, o); VectorCopy(o, s->s.origin); s->s.angles[YAW] = a[YAW] + 180; s->currentAngles[YAW] = a[YAW] + 180; s->fxID = 0;
		s->e_UseFunc = useF_NPC_Spawn; gi.linkentity(s); gentity_t* n = NPC_Spawn_Do(s, qtrue); gi.Printf("[T] tm %s %d bei %.0f %.0f %.0f steht %.0f %.0f %.0f ich %.0f %.0f %.0f\\n", gi.argv(1), n ? n->s.number : -1, o[0], o[1], o[2], n ? n->currentOrigin[0] : 0, n ? n->currentOrigin[1] : 0, n ? n->currentOrigin[2] : 0, pl->currentOrigin[0], pl->currentOrigin[1], pl->currentOrigin[2]); return true;
	}
	if (!Q_stricmp(cmd, "ow_tfrei"))
	{
		for (int i = 1; i < globals.num_entities; i++) { gentity_t* e = &g_entities[i]; if (!e->classname || !strstr(e->classname, "info_player")) continue; float mi = 9999, su = 0; trace_t tr; vec3_t o; VectorCopy(e->s.origin, o); o[2] += 30;
			for (int k = 0; k < 16; k++) { vec3_t z = { o[0] + 1500 * cosf(k * .3927f), o[1] + 1500 * sinf(k * .3927f), o[2] }; gi.trace(&tr, o, nullptr, nullptr, z, 0, MASK_SOLID, static_cast<EG2_Collision>(0), 0); const float d = tr.fraction * 1500; su += d / 16; if (d < mi) mi = d; }
			vec3_t z = { o[0], o[1], o[2] + 1500 }; gi.trace(&tr, o, nullptr, nullptr, z, 0, MASK_SOLID, static_cast<EG2_Collision>(0), 0); gi.Printf("[T] frei %.0f %.0f %.0f min %.0f mittel %.0f hoch %.0f\\n", e->s.origin[0], e->s.origin[1], e->s.origin[2], mi, su, tr.fraction * 1500); }
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tkw"))'''.replace('\\\\n','\\n'))
_p='code/game/g_openworld_macht.inc'; _s=open(_p).read()+'''
void OWT_Mk(const char* w, int x) // ow_tmk rad N (waehlen) | schwach P | taste ms | wo
{
	extern void CG_OWMachtWaehlen(int); gentity_t* pl = &g_entities[0];
	if (!Q_stricmp(w, "rad")) CG_OWMachtWaehlen(x);
	if (!Q_stricmp(w, "schwach")) for (int i = 1; i < globals.num_entities; i++) if (OWMT_Feind(&g_entities[i])) { g_entities[i].health = Q_max(1, g_entities[i].max_health * x / 100); g_entities[i].client->ps.weapon = WP_SABER; }
	gi.Printf("[T] mk wahl %d kandidat %d fin %d schlag %d leben %d kraft %d duell %d kniet %d\\n", owmt.wahl, owmt.fin_kand, owmt.fin_seit, owmt.fin_schlag, pl->health, pl->client->ps.forcePower, ow_duell_ent, OW_BesiegtEnt());
}
'''; open(_p,'w').write(_s)
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '	if (!Q_stricmp(cmd, "ow_tmk")) { extern void OWT_Mk(const char*, int); OWT_Mk(gi.argv(1), atoi(gi.argv(2))); return true; }\n	if (!Q_stricmp(cmd, "ow_tkw"))')

# ow_tlehr NAME: vor diese Figur stellen und sie ansehen (danach +use wie im Spiel)
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '	if (!Q_stricmp(cmd, "ow_tlehr")) { for (int i = 1; i < globals.num_entities; i++) { gentity_t* e = &g_entities[i]; if (e->inuse && e->NPC && e->client && e->fullName && !Q_stricmp(e->fullName, gi.argv(1))) { vec3_t zu, w; VectorCopy(e->currentOrigin, zu); zu[0] += 56; G_SetOrigin(&g_entities[0], zu); VectorCopy(zu, g_entities[0].client->ps.origin); VectorSet(w, 0, 180, 0); SetClientViewAngle(&g_entities[0], w); gi.linkentity(&g_entities[0]); gi.Printf("[T] lehrer %d %s geist %d\\n", i, e->NPC_type, OWMP_GeistFarbe(i)); break; } } return true; }\n	if (!Q_stricmp(cmd, "ow_tkw"))')

# v2.86: nach jedem Kartenwechsel nach_KARTE.cfg; ow_tsteck (Gegner in eine Wand/weit weg), ow_tdinge (Einsatz-Objekte ueberall probieren), ow_tschlag (toedlicher Treffer)
_p='code/game/g_openworld_film.inc'; _s=open(_p).read(); _a='void OWF_MapInit()\n{\n'; assert _s.count(_a)==1
open(_p,'w').write(_s.replace(_a,_a+'	if (level.mapname[0]) { gi.SendConsoleCommand(va("exec nach_%s.cfg\\n", strrchr(level.mapname, \'/\') ? strrchr(level.mapname, \'/\') + 1 : level.mapname)); }\n'))
_p='code/game/g_openworld.cpp'; _s=open(_p).read(); _s+='''
void OWT_Fehler(const char* w)
{
	gentity_t* pl = &g_entities[0];
	if (!Q_stricmp(w, "steck"))
	{
		int n = 0;
		for (int i = 1; i < globals.num_entities; i++) { gentity_t* e = &g_entities[i]; if (e->inuse && e->client && e->NPC && e->health > 0 && e->client->playerTeam == TEAM_ENEMY) { vec3_t o = { e->currentOrigin[0], e->currentOrigin[1], e->currentOrigin[2] + 3000 }; e->client->ps.gravity = 0; e->svFlags |= SVF_CUSTOM_GRAVITY; OW_MoveNpcTo(e, o); n++; } }
		gi.Printf("[T] steck %d t %d\\n", n, level.time);
	}
	if (!Q_stricmp(w, "landen")) { OWRB_Befehl("landen", "", ""); }
	if (!Q_stricmp(w, "cmd")) { OW_RunCommandString(gi.argv(2), -1); }
	if (!Q_stricmp(w, "leben")) { gi.Printf("[T] leben %d duell %d klinik %d karte %s t %d\\n", pl->health, ow_duell_ent, OWC_Aktiv(), level.mapname, level.time); }
	if (!Q_stricmp(w, "level"))
	{
		gi.Printf("[T] level req %d cur %d/%d final %d t %d", owl.req, owl.cur, owl.num, owl.final_on, level.time);
		if (owl.cur < owl.num) { const owl_st_t& s = owl.st[owl.cur]; gi.Printf(" block %s state %d sub %d num %d leben %d klemmt %d", OWL_BlockName(s.block), s.state, s.sub, s.num, OWL_Alive(s), s.klemmt); }
		gi.Printf("\\n");
	}
	if (!Q_stricmp(w, "halten")) // die laufende Station wird Stellung halten, genau hier
	{
		if (owl.cur < owl.num) { owl_st_t& s = owl.st[owl.cur]; s.block = OWL_HALTEN; s.state = 0; VectorCopy(pl->currentOrigin, s.pos); s.adist = OWL_PlayerAdist(); }
	}
	if (!Q_stricmp(w, "dinge"))
	{
		int alle = 0, frei = 0, fest = 0; owl_st_t st = {}; st.block = OWL_SABOTAGE; const vec3_t null = { 0, 0, 0 };
		for (int i = 0; i < ow_num_spots; i += 1 + ow_num_spots / 300)
		{
			if (!OW_SpotFits(ow_spots[i]) || OW_SpotGuete(i) <= 0) continue;
			owl_ohne_karte = true; const int n = OWL_ObjektSetzen(st, ow_spots[i], false, null); owl_ohne_karte = false; if (n < 1) continue;
			gentity_t* e = &g_entities[n]; alle++; if (e->contents) { frei++; trace_t tr; vec3_t mi, ma; VectorCopy(e->mins, mi); VectorCopy(e->maxs, ma); mi[2] += 9; for (int k = 0; k < 2; k++) { mi[k] += 2; ma[k] -= 2; } gi.trace(&tr, e->currentOrigin, mi, ma, e->currentOrigin, n, MASK_SOLID, static_cast<EG2_Collision>(0), 0); fest += tr.startsolid ? 1 : 0; }
			G_FreeEntity(e);
		}
		gi.Printf("[T] dinge %d frei %d davon in der Wand %d\\n", alle, frei, fest);
	}
	if (!Q_stricmp(w, "schlag"))
	{
		gentity_t* e = nullptr; for (int i = 1; i < globals.num_entities && !e; i++) if (g_entities[i].inuse && g_entities[i].client && g_entities[i].health > 0 && g_entities[i].enemy == pl) e = &g_entities[i];
		G_Damage(pl, e, e, nullptr, pl->currentOrigin, 5000, 0, MOD_SABER);
		gi.Printf("[T] schlag von %d leben %d duell %d klinik %d\\n", e ? e->s.number : -1, pl->health, ow_duell_ent, OWC_Aktiv());
	}
	if (!Q_stricmp(w, "wer"))
	{
		for (int i = 1; i < globals.num_entities; i++) { gentity_t* e = &g_entities[i]; if (e->inuse && e->client && e->NPC && e->NPC_type && (Q_stristr(e->NPC_type, "sidious") || Q_stristr(e->NPC_type, "emperor") || Q_stristr(e->NPC_type, "palp"))) gi.Printf("[T] wer %d %s '%s' waffe %d saebel %s farbe %d an %d gunof %d fix %s\\n", i, e->NPC_type, e->fullName ? e->fullName : "", e->client->ps.weapon, e->client->ps.saber[0].name ? e->client->ps.saber[0].name : "-", e->client->ps.saber[0].blade[0].color, e->client->ps.SaberActive(), ow_gun_of[i], ow_fix_of[i] >= 0 ? ow_fix[ow_fix_of[i]].name : "-"); }
	}
}
'''; open(_p,'w').write(_s)
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '	if (!Q_stricmp(cmd, "ow_tf")) { extern void OWT_Fehler(const char*); OWT_Fehler(gi.argv(1)); return true; }\n	if (!Q_stricmp(cmd, "ow_tkw"))')
