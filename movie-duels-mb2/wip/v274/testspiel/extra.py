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
