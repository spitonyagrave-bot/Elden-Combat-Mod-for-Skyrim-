import re
p='/home/user/work/mdt/src/code/game/g_openworld_dialog.cpp';s=open(p).read()
if 'owt_vorn' not in s:
    m=re.search(r'int OWD_Vorn\([^)]*\)\s*\{',s)
    m0=s.rfind('\n',0,m.start())+1
    s=s[:m0]+'\tint owt_vorn = 0;\n'+s[m0:m.end()]+' if (owt_vorn) return owt_vorn;'+s[m.end():]
    s=s.replace('gi.Printf("[T] offen %d %s\\n", OW_DialogStartMit(i, OWES_DialogName(i)), OWES_DialogName(i));','owt_vorn = i; gi.Printf("[T] offen %d an %s\\n", OWT_USE(sp), e->fullName); owt_vorn = 0;')
    s=s.replace('!Q_stricmp(e->fullName, knoten)','Q_stristr(e->fullName, knoten)')
    s=s.replace('OWT_USE','OWD_TryOpen')
    open(p,'w').write(s)
s=open(p).read()
if 'schlag' not in s:
    s=s.replace('	if (!Q_stricmp(dlg, "maus"))','''	if (!Q_stricmpn(dlg, "schlag", 6)) // schlagN NAME
	{
		for (int i = 1; i < globals.num_entities; i++) { gentity_t* e = &g_entities[i]; if (e->inuse && e->NPC && e->client && e->health > 0 && e->fullName && Q_stristr(e->fullName, knoten)) { const int v = e->health; G_Damage(e, sp, sp, nullptr, e->currentOrigin, atoi(dlg + 6), DAMAGE_NO_PROTECTION, MOD_BLASTER); gi.Printf("[T] schlag %s hp %d -> %d\\n", e->fullName, v, e->health); return; } }
		gi.Printf("[T] schlag kein %s\\n", knoten); return;
	}
	if (!Q_stricmp(dlg, "maus"))''',1)
    open(p,'w').write(s)
p='/home/user/work/mdt/src/code/game/g_openworld_film.inc';s=open(p).read()
if 'ow_tplan' not in s:
    i=s.index('{',s.index('void OWF_Frame()\n'))
    s=s[:i+1]+'''
	{ // Test: "ow_tplan1..3" = cfg, 15 s nach Kartenstart
		static int owt_t = 0; if (level.time < 1500) owt_t = 0;
		if (!owt_t && level.time > 15000) { owt_t = 1; for (int i = 1; i < 4; i++) { const char* n = va("ow_tplan%d", i); if (gi.cvar(n, "", 0)->string[0]) { gi.SendConsoleCommand(va("exec %s\\n", gi.cvar(n, "", 0)->string)); gi.cvar_set(n, ""); break; } } }
	}'''+s[i+1:]
    open(p,'w').write(s)
