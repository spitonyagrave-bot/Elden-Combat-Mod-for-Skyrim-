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
