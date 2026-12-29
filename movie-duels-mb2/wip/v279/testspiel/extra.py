# zusaetzliche Testbefehle, nur fuer das Testspiel: nach /tmp/c/extra.py kopieren, dann wip/v270c/testspiel/sync.sh
# ow_tende: laufende Szene schnell zu Ende (alle Befehle darin laufen). ow_tab: zur naechsten Station / zum Ziel. ow_tab x: Station fertig
import os
exec(open('/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v270c/testspiel/extra.py').read())
def ers(p, a, b):
    s = open(p, encoding='latin-1').read(); assert s.count(a) >= 1, (p, a); open(p, 'w', encoding='latin-1').write(s.replace(a, b, 1))
G = 'code/game/'
ers('code/cgame/cg_main.cpp', '''			Com_Error(ERR_DROP, "misc_model_static failed to load model '%s'", MiscEnt->model);''', '''			CG_Printf("Modell fehlt: %s\\n", MiscEnt->model); memset(MiscEnt->model, 0, 1); continue;''')
ers(G + 'g_openworld_szene.inc', '	bool OWZ_Skip()\n	{', '	bool owt_skip = false;\n	bool OWZ_Skip()\n	{\n		if (owt_skip) return true;')
ers(G + 'g_openworld_szene.inc', '''abbruch ? "abgebrochen" : "fertig");''', '''abbruch ? "abgebrochen" : "fertig"); owt_skip = false;''')
ers(G + 'g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkill"))', '''	if (!Q_stricmp(cmd, "ow_tende")) { if (OWZ_Laeuft()) owt_skip = true; gi.Printf("[T] ende %d\\n", OWZ_Laeuft() ? 1 : 0); return true; }
	if (!Q_stricmp(cmd, "ow_tab"))
	{
		if (!owl.req || !owl.built) { gi.Printf("[T] kein Einsatz\\n"); return true; }
		if (gi.argv(1)[0] == 'x') { if (owl.cur < owl.num) OWL_Fertig(owl.st[owl.cur], owl.cur, false); }
		else
		{
			vec3_t p; VectorCopy(owl.cur < owl.num ? owl.st[owl.cur].pos : owl.final_pos, p); p[2] += 8; p[0] += 40;
			trace_t tr; gi.trace(&tr, p, g_entities[0].mins, g_entities[0].maxs, p, 0, MASK_PLAYERSOLID, static_cast<EG2_Collision>(0), 0); if (tr.startsolid) p[0] -= 40;
			TeleportPlayer(&g_entities[0], p, g_entities[0].currentAngles);
		}
		gi.Printf("[T] ab %d von %d '%s' Block %d Ort %.0f %.0f %.0f\\n", owl.cur, owl.num, owl.qname, owl.cur < owl.num ? owl.st[owl.cur].block : -1, owl.cur < owl.num ? owl.st[owl.cur].pos[0] : owl.final_pos[0], owl.cur < owl.num ? owl.st[owl.cur].pos[1] : owl.final_pos[1], owl.cur < owl.num ? owl.st[owl.cur].pos[2] : owl.final_pos[2]);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tkill"))''')
# v2.73: ow_tzw stellt ihn mit freier Sicht vor den Spaehposten und dreht ihn hin
ers(G + 'g_openworld_zweige.inc', '''bool OWZW_Konsole(const char* cmd)
{''', '''bool OWZW_Konsole(const char* cmd)
{
	if (!Q_stricmp(cmd, "ow_tzw"))
	{
		int z = -1; for (const int f : sp.fig) z = z < 0 && OWFR_Lebt(f) ? f : z;
		if (sp.phase != SP_SEHEN || z < 0) { gi.Printf("[T] kein Posten %d\\n", sp.phase); return true; }
		gentity_t* pl = &g_entities[0]; vec3_t ziel, d, a; VectorCopy(g_entities[z].currentOrigin, ziel); ziel[2] += 24; int n = -1; float bd = 0;
		for (int s = 0; s < ow_num_spots; s++) { vec3_t p; VectorCopy(ow_spots[s], p); p[2] += 40; const float e = Distance(p, ziel); if (e > 420 && e < 1300 && e > bd && OWZW_FreieSicht(p, ziel, 0, z)) { bd = e; n = s; } }
		if (n < 0) { gi.Printf("[T] keine Sicht auf %s\\n", vtos(ziel)); return true; }
		VectorCopy(ow_spots[n], d); d[2] += 8; vec3_t r; VectorSubtract(ziel, d, r); r[2] -= 24; vectoangles(r, a); TeleportPlayer(pl, d, a); gi.Printf("[T] Posten: Sicht aus %d\\n", (int)bd); return true;
	}''')

# test only: force a weapon into the hand
import re as _re
_p=[x for x in ('code/cgame/cg_ego.inc',) ][0]
_s=open(_p,encoding='latin-1').read()
_a="	gentity_t* ent = &g_entities[0];\n	if (!ent->client || cg.renderingThirdPerson || ent->health <= 0)\n"
assert _s.count(_a)==1
_s=_s.replace(_a,"""	{
		extern int OW_CvarZahl(const char* name);
		const int w = OW_CvarZahl("ow_waffe_test");
		if (w && g_entities[0].client)
		{
			playerState_t& q = g_entities[0].client->ps;
			q.weapons[w] = 1; q.weapon = w; g_entities[0].s.weapon = w; cg.weaponSelect = w;
			for (int i = 0; i < AMMO_MAX; i++) q.ammo[i] = 300;
			if (q.weaponstate > WEAPON_FIRING) q.weaponstate = WEAPON_READY;
		}
	}
"""+_a)
open(_p,'w',encoding='latin-1').write(_s)
_s=open(_p,encoding='latin-1').read()
_a="	if (!ow_visier->integer || !maus || !OWE_Aktiv())\n"
assert _s.count(_a)==1
_s=_s.replace(_a,"""	{ static int dz=0; if (level.time>dz) { dz=level.time+300; gi.Printf("[T] ego visier %d maus %d aktiv %d art %d w %d ws %d 3p %d zoom %d lehn %.1f cam %d ow %.1f\\n", ow_visier->integer, maus, OWE_Aktiv(), OWE_Art(ent), ent->client->ps.weapon, ent->client->ps.weaponstate, cg.renderingThirdPerson, cg.zoomMode, owe_lehn, in_camera, owe_lehnBild); } }
"""+_a)
open(_p,'w',encoding='latin-1').write(_s)

ers(G + 'g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkill"))', '''	if (!Q_stricmp(cmd, "ow_talarm")) { OW_AlarmTon("^1ALARM^7 Test"); gi.Printf("[T] alarm\\n"); return true; }
	if (!Q_stricmp(cmd, "ow_tkill"))''')
_p2='code/game/g_openworld_beute.inc'; _s=open(_p2,encoding='latin-1').read(); assert '].next = level.time + 60000;' in _s
open(_p2,'w',encoding='latin-1').write(_s.replace('].next = level.time + 60000;','].next = level.time + 5000;'))
# v2.77: ow_tnk X Y bewegt den Zeiger auf der Sternkarte und klickt (0..1480 breit, 0..720 hoch); ow_tnk nennt alle Felder
p = G + 'g_openworld_galaxis.inc'; s = open(p, encoding='latin-1').read()
s += '''
void OWNK_Test()
{
	if (gi.argc() < 3) { gi.Printf("[T] nk offen %d Seite %d Felder %d\\n", nk_offen ? 1 : 0, nk_seite, nk_felder); for (int i = 0; i < nk_felder; i++) gi.Printf("[F] %d %.0f %.0f t%d w%d %s\\n", i, nk_feld[i].x + nk_feld[i].w * 0.5f, nk_feld[i].y + nk_feld[i].h * 0.5f, static_cast<int>(nk_feld[i].tat), nk_feld[i].wert, va("%s", nk_feld[i].text ? nk_feld[i].text : "")); return; }
	nk_mx = atof(gi.argv(1)); nk_my = atof(gi.argv(2)); for (int i = nk_felder - 1; i >= 0; i--) if (NK_Drauf(nk_feld[i].x, nk_feld[i].y, nk_feld[i].w, nk_feld[i].h)) { const nk_feld_t f = nk_feld[i]; NK_Tu(f); return; }
}
'''; open(p, 'w', encoding='latin-1').write(s)
ers(G + 'g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkill"))', '	if (!Q_stricmp(cmd, "ow_tnk")) { extern void OWNK_Test(); OWNK_Test(); return true; }\n	if (!Q_stricmp(cmd, "ow_tkill"))')

# ow_tlohn: jede Wirkung einmal an lebenden Feinden, danach der toedliche Treffer. ow_thw: zum Rueckweg-Punkt, mit Taste
p = G + 'g_openworld_lohn.inc'; s = open(p, encoding='latin-1').read()
s += """
void OWLO_Test()
{
	gentity_t* pl = &g_entities[0];
	if (gi.argc() > 1)
	{
		owlo_jetzt[OWLO_RETTUNG] = 180; pl->flags &= ~FL_GODMODE; pl->client->ps.stats[STAT_ARMOR] = 0;
		for (int k = 0; k < 2; k++) { G_Damage(pl, &g_entities[1], &g_entities[1], nullptr, pl->currentOrigin, 5000, DAMAGE_NO_PROTECTION, MOD_BLASTER); gi.Printf("[T] toedlich %d: Leben %d\\n", k, pl->health); }
		return;
	}
	int f[8], n = 0; pl->client->ps.blockPoints = 20; pl->client->ps.forcePower = 20;
	{ int a = 0; for (int i = 1; i < globals.num_entities; i++) if (OWLO_Feind(&g_entities[i], pl)) { vec3_t o; VectorCopy(pl->currentOrigin, o); o[0] += 90 + 60 * a; o[1] += 40 * a; o[2] += 4; G_SetOrigin(&g_entities[i], o); VectorCopy(o, g_entities[i].client->ps.origin); a++; } }
	for (int i = 1; i < globals.num_entities && n < 8; i++) if (OWLO_Feind(&g_entities[i], pl)) f[n++] = i;
	gi.Printf("[T] Feinde %d Waffe %d\\n", n, pl->client->ps.weapon);
	for (int w = 0; w < OWLO_ANZAHL; w++)
	{
		memset(owlo_jetzt, 0, sizeof owlo_jetzt); owlo_treffer[0] = owlo_treffer[1] = owlo_treffer[2] = 0; owlo_siege = 0;
		static const int wert[OWLO_ANZAHL] = { 10, 10, 10, 40, 1, 180, 1, 1, 1, 25, 25, 50, 40, 5, 30 };
		owlo_jetzt[w] = wert[w];
		for (int k = 0; k < n; k++) g_entities[f[k]].health = g_entities[f[k]].client->ps.stats[STAT_HEALTH] = w == OWLO_HENKER ? 15 : 100;
		pl->health = w == OWLO_WUT || w == OWLO_FUNKE ? 20 : 60; const int c = gi.cvar("ow_credits", "0", 0)->integer, bp = pl->client->ps.blockPoints, fp = pl->client->ps.forcePower;
		const bool kl = w == OWLO_FUNKE || w == OWLO_FLUSS || w == OWLO_HALTUNG || w == OWLO_WUT; const int alt = pl->client->ps.weapon; pl->client->ps.weapon = kl ? WP_SABER : WP_BLASTER;
		const int a = pl->client->ps.ammo[weaponData[WP_BLASTER].ammoIndex]; int dmg = 0;
		if (n && w == OWLO_DORN) OWLO_Getroffen(pl, &g_entities[f[0]], 20, MOD_SABER);
		else if (n) { dmg = OWLO_Treffer(&g_entities[f[0]], pl, 10, kl ? MOD_SABER : MOD_BLASTER); OWLO_Sieg(f[n - 1]); }
		char b[200]; b[0] = 0; for (int k = 0; k < n; k++) Q_strcat(b, sizeof b, va(" %d%s", g_entities[f[k]].health, g_entities[f[k]].client->ps.legsAnimTimer > 400 ? "k" : ""));
		gi.Printf("[T] Wirkung %d: Schaden 10 -> %d, Leben %d, Credits +%d, Block %+d, Macht %+d, Munition %+d, Schuss 100 -> %d, Feinde%s\\n", w, dmg, pl->health, gi.cvar("ow_credits", "0", 0)->integer - c, pl->client->ps.blockPoints - bp, pl->client->ps.forcePower - fp, pl->client->ps.ammo[weaponData[WP_BLASTER].ammoIndex] - a, OWLO_Schuss(100), b);
		pl->client->ps.weapon = alt;
	}
}
"""; open(p, 'w', encoding='latin-1').write(s)
p = G + 'g_openworld_heimweg.inc'; s = open(p, encoding='latin-1').read()
s += """
void OWHW_Test()
{
	vec3_t o; OWHW_Ort(o); vec3_t m; char t[80] = ""; const bool z = OWHW_Marker(m, t, sizeof t);
	gi.Printf("[T] Rueckweg an %d da %d weit %d Marker '%s' %.0f %.0f %.0f\\n", owhw_an, owhw_da, owhw_weit, z ? t : "", o[0], o[1], o[2]);
	if (gi.argc() > 1) { o[0] += atof(gi.argv(1)); o[2] += 4; TeleportPlayer(&g_entities[0], o, g_entities[0].currentAngles); }
}
"""; open(p, 'w', encoding='latin-1').write(s)
ers(G + 'g_openworld.cpp', '	if (!Q_stricmp(cmd, "ow_tkill"))', '	if (!Q_stricmp(cmd, "ow_tlohn")) { extern void OWLO_Test(); OWLO_Test(); return true; }\n	if (!Q_stricmp(cmd, "ow_thw")) { extern void OWHW_Test(); OWHW_Test(); return true; }\n	if (!Q_stricmp(cmd, "ow_tkill"))')
# Befehle, die das Spiel selbst schickt (Reise), kommen erst nach dem Ende der cfg dran. Nach jedem Kartenstart laeuft ttN.cfg (tt_an 1)
ers(G + 'g_openworld_heimweg.inc', '			owhw_da = true;', '			owhw_da = true; if (gi.cvar("tt_an", "0", 0)->integer) { const int n = gi.cvar("tt_n", "0", 0)->integer; gi.cvar_set("tt_n", va("%d", n + 1)); gi.SendConsoleCommand(va("exec tt%d.cfg\\n", n)); }')
