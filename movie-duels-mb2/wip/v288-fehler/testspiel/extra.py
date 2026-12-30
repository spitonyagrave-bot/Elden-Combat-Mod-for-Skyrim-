# v2.88: wie v289/extra.py, dazu ow_tnetz (alle Punkte des Laufnetzes mit Weg zum Spieler) und ow_tfig (alle Figuren)
exec(open('/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v289/testspiel/extra.py').read())
_p='code/game/g_openworld.cpp'; _s=open(_p).read(); _s+='''
void OWT_Netz()
{
	for (int i = 0; i < ow_num_spots; i++) { bool raum = false; for (int k = MAX_CLIENTS; k < globals.num_entities; k++) { const gentity_t* e = &g_entities[k]; if (e->inuse && e->classname && !Q_stricmp(e->classname, "trigger_space")) { bool in = true; for (int a = 0; a < 3; a++) if (ow_spots[i][a] < e->absmin[a] - 40 || ow_spots[i][a] > e->absmax[a] + 40) in = false; raum |= in; } }
		gi.Printf("[N] %.0f %.0f %.0f d %d g %d i %d r %d\\n", ow_spots[i][0], ow_spots[i][1], ow_spots[i][2], ow_fdist[i], OW_SpotGuete(i), OW_SpotInnen(i) ? 1 : 0, raum ? 1 : 0); }
}
void OWT_Fig()
{
	for (int i = 0; i < globals.num_entities; i++) { const gentity_t* e = &g_entities[i]; if (e->inuse && e->client) { const int s = OW_NearestSpot(e->currentOrigin); gi.Printf("[F] %d %s '%s' hp %d bei %.0f %.0f %.0f d %d\\n", i, e->NPC_type ? e->NPC_type : "-", e->fullName ? e->fullName : "", e->health, e->currentOrigin[0], e->currentOrigin[1], e->currentOrigin[2], s < 0 ? -9 : ow_fdist[s]); } }
}
'''; _s=_s.replace('	if (!Q_stricmp(cmd, "ow_tkw"))','	if (!Q_stricmp(cmd, "ow_tnetz")) { extern void OWT_Netz(); OWT_Netz(); return true; }\n	if (!Q_stricmp(cmd, "ow_tfig")) { extern void OWT_Fig(); OWT_Fig(); return true; }\n	if (!Q_stricmp(cmd, "ow_tkw"))',1); open(_p,'w').write(_s)

# Tutaminis: was die Entladung trifft
ers('code/game/g_openworld_macht.inc', '		G_SoundOnEnt(pl, CHAN_ITEM, "sound/weapons/force/lightning2.wav");', '		gi.Printf("[T] tuta los %.2f ziel %d leben %d\\n", l, e ? e->s.number : -1, e ? e->health : 0);\n		G_SoundOnEnt(pl, CHAN_ITEM, "sound/weapons/force/lightning2.wav");')

# ow_tbolz GRAD: jeder Feind schickt einen echten Blasterbolzen auf den Spieler (Ersatzfiguren schiessen selten selbst)
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '''	if (!Q_stricmp(cmd, "ow_tbolz")) { extern void WP_FireBlasterMissile(gentity_t*, vec3_t, vec3_t, qboolean); for (int i = 1; i < globals.num_entities; i++) { gentity_t* e = &g_entities[i]; if (e->inuse && e->NPC && e->client && e->health > 0 && Distance(e->currentOrigin, g_entities[0].currentOrigin) < 900) { vec3_t s, d; VectorCopy(e->currentOrigin, s); s[2] += 20; VectorSubtract(g_entities[0].currentOrigin, s, d); d[2] += 12; VectorNormalize(d); VectorMA(s, 30, d, s); WP_FireBlasterMissile(e, s, d, qfalse); } } return true; }
	if (!Q_stricmp(cmd, "ow_tkw"))''')

# ow_th [KARTE]: Stand von Flug und Sprung, mit KARTE wie ein Klick auf der Sternkarte. ow_tland: Landen wie im Schiff
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '''	if (!Q_stricmp(cmd, "ow_th")) { extern void OWT_Hyper(); if (gi.argc() > 1) OWF_ReiseArt(gi.argv(1), true); OWT_Hyper(); return true; }
	if (!Q_stricmp(cmd, "ow_tkw"))''')

ers('code/game/g_openworld.cpp', '#include "g_openworld_reise.inc"', '#include "g_openworld_reise.inc"\nvoid OWT_Hyper() { extern void OWT_Hyper2(); gi.Printf("[T] flug phase %d in %d ziel %s karte %s ", owrb.phase, owrb.wann - level.time, OWRB_Ziel(), level.mapname); OWT_Hyper2(); }')
ers('code/game/g_openworld_dialog.cpp', '#include "g_openworld_film.inc"', '#include "g_openworld_film.inc"\nvoid OWT_Hyper2() { gi.Printf("sprung %d leise %d anbord %d landet %d in %d\\n", owf_hyper, owf_leise, owf_an_bord, owf_landet, owf_hyper_sprung - level.time); }')
