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
