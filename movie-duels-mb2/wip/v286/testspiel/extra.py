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

# v2.83: feste Kamera fuer die Ragdolls: ow_tkam WEIT HOCH WINKEL (0 = aus), schaut auf den ersten Ragdoll oder die naechste Figur
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '	if (!Q_stricmp(cmd, "ow_rkam")) { extern float ow_tkam[4]; for (int i = 0; i < 4; i++) ow_tkam[i] = atof(gi.argv(i + 1)); g_entities[0].s.eFlags |= EF_NODRAW; g_entities[0].client->ps.eFlags |= EF_NODRAW; return true; }\n	if (!Q_stricmp(cmd, "ow_tschuss")) { gentity_t* pl = &g_entities[0]; for (int i = 1; i < globals.num_entities; i++) { gentity_t* e = &g_entities[i]; if (!e->inuse || !e->NPC || !e->client || e->health <= 0 || !e->NPC_type || !strstr(e->NPC_type, "ow_rd")) continue; vec3_t p, d; const char* w = gi.argv(1); renderInfo_t& r = e->client->renderInfo; VectorCopy(!Q_stricmp(w, "kopf") ? r.headPoint : !Q_stricmp(w, "arm") ? r.handRPoint : r.torsoPoint, p); if (!Q_stricmp(w, "bauch")) p[2] -= 9; if (!Q_stricmp(w, "bein")) { VectorCopy(e->currentOrigin, p); p[2] -= 8; vec3_t re; AngleVectors(e->client->ps.viewangles, nullptr, re, nullptr); VectorMA(p, 5, re, p); } VectorSubtract(p, pl->currentOrigin, d); d[2] = 0; VectorNormalize(d); VectorMA(p, -4, d, p); G_Damage(e, pl, pl, d, p, atoi(gi.argv(2)), 0, MOD_BLASTER); gi.Printf("[T] schuss %d leben %d\\n", i, e->health); if (!Q_stricmp(gi.argv(3), "eins")) break; } return true; }\n	if (!Q_stricmp(cmd, "ow_tleben")) { for (int i = 1; i < globals.num_entities; i++) if (g_entities[i].inuse && g_entities[i].NPC) g_entities[i].health = atoi(gi.argv(1)); return true; }\n	if (!Q_stricmp(cmd, "ow_tgriff")) { extern int ow_tgriff_e; extern vec3_t ow_tgriff_o; ow_tgriff_e = 0; if (atoi(gi.argv(1))) for (int i = 1; i < globals.num_entities; i++) { gentity_t* e = &g_entities[i]; if (e->inuse && e->NPC && e->NPC_type && strstr(e->NPC_type, "ow_rd")) { ow_tgriff_e = i; VectorCopy(e->currentOrigin, ow_tgriff_o); break; } } return true; }\n	if (!Q_stricmp(cmd, "ow_tkw"))')
_p='code/game/g_openworld.cpp'; _s=open(_p,encoding='latin-1').read(); _s=_s.replace('	OWRD_Frame(); // v2.83 ragdolls\n','	{ extern int ow_tgriff_e; extern vec3_t ow_tgriff_o; static int seit = 0; if (!ow_tgriff_e) { if (seit) { for (int i = 1; i < globals.num_entities; i++) if (g_entities[i].client) { g_entities[i].client->ps.eFlags &= ~EF_FORCE_GRIPPED; g_entities[i].s.eFlags &= ~EF_FORCE_GRIPPED; } } seit = 0; } else { if (!seit) seit = level.time; gentity_t* e = &g_entities[ow_tgriff_e]; const float t = (level.time - seit) * .001f; e->client->ps.eFlags |= EF_FORCE_GRIPPED; vec3_t z = { ow_tgriff_o[0], ow_tgriff_o[1] + (t > 2 ? 110 * sinf((t - 2) * 3) : 0), ow_tgriff_o[2] + Q_min(60.0f, t * 60) }; for (int k = 0; k < 3; k++) e->client->ps.velocity[k] = (z[k] - e->currentOrigin[k]) * 8; e->client->ps.groundEntityNum = ENTITYNUM_NONE; } }\n	OWRD_Frame(); // v2.83 ragdolls\n',1)
_s+='\nint ow_tgriff_e = 0; vec3_t ow_tgriff_o;\nfloat ow_tkam[4];\n'; open(_p,'w',encoding='latin-1').write(_s)
ers('code/cgame/cg_view.cpp','		inwater = CG_CalcViewValues();\n','''		inwater = CG_CalcViewValues();
		{ extern float ow_tkam[4]; if (ow_tkam[0]) { const gentity_t* z = nullptr; for (int i = 1; i < MAX_GENTITIES; i++) { const gentity_t* e = &g_entities[i]; if (e->inuse && e->NPC && e->NPC_type && strstr(e->NPC_type, "ow_rd")) { z = e; break; } } static vec3_t m; if (z) VectorCopy(z->currentOrigin, m); if (ow_tkam[3]) m[2] = ow_tkam[3]; vec3_t a = { ow_tkam[1], ow_tkam[2], 0 }, f; AngleVectors(a, f, nullptr, nullptr); VectorMA(m, -ow_tkam[0], f, cg.refdef.vieworg); VectorCopy(a, cg.refdefViewAngles); AnglesToAxis(a, cg.refdef.viewaxis); } }
''')
