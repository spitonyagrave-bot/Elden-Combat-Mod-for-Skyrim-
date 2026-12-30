# v2.83 Parade: wie v285/extra.py, dazu ow_tkl 1|0 = Klinge je Bild (Richtung im Koerperrahmen: vorn rechts oben, dazu Brust und Stoss)
exec(open('/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v285/testspiel/extra.py').read())
ers('code/game/g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkw"))', '	if (!Q_stricmp(cmd, "ow_tkl")) { extern int cg_tk_klinge; cg_tk_klinge = atoi(gi.argv(1)); return true; }\n	if (!Q_stricmp(cmd, "ow_tkw"))')
ers('code/cgame/cg_players.cpp', '		const qboolean schwingt = MB2_Schwung(cent->currentState.number, schwung);', '''		const qboolean schwingt = MB2_Schwung(cent->currentState.number, schwung);
		extern int cg_tk_klinge; static int kl_z[2] = {}; const int tk_n = cent->currentState.number ? 1 : 0;
		if (cg_tk_klinge && (!tk_n || g_entities[0].enemy == cent->gent) && kl_z[tk_n] != cg.time)
		{
			kl_z[tk_n] = cg.time;
			const gclient_t* c = cent->gent->client; const playerState_t& q = c->ps; vec3_t g = { 0, q.viewangles[YAW], 0 }, f, r, u; AngleVectors(g, f, r, u);
			mdxaBone_t bm; vec3_t ax[3], p; gi.G2API_GetBoltMatrix(cent->gent->ghoul2, cent->gent->playerModel, cent->gent->handRBolt, &bm, vec3_origin, vec3_origin, cg.time, cgs.model_draw, cent->currentState.modelScale);
			for (int i = 0; i < 3; i++) { p[i] = bm.matrix[i][3]; for (int k = 0; k < 3; k++) ax[k][i] = bm.matrix[i][k]; }
			Com_Printf("[K] %d %d %d %d %d %d  %.4f %.4f %.4f  %.4f %.4f %.4f  %.4f %.4f %.4f  %.1f %.1f %.1f %.2f\\n", cg.time, tk_n, q.saberMove, q.torsoAnim, q.torsoAnimTimer, q.weaponTime, ax[0][0], ax[0][1], ax[0][2], ax[1][0], ax[1][1], ax[1][2], ax[2][0], ax[2][1], ax[2][2], p[0], p[1], p[2], schwingt ? VectorLength(schwung) : 0.0f);
		}''')
_p='code/cgame/cg_players.cpp'; _s=open(_p,encoding='latin-1').read(); open(_p,'w',encoding='latin-1').write(_s+'\nint cg_tk_klinge = 0;\n')
ers('code/game/bg_panimate.cpp', '				von = b.von;\n				gi.G2API_SetBoneAnimIndex', '				von = b.von; gi.Printf("[T] sprung %d nr %d seit %d von %d statt %.1f\\n", level.time, nr, seit, von, tors_current);\n				gi.G2API_SetBoneAnimIndex')
