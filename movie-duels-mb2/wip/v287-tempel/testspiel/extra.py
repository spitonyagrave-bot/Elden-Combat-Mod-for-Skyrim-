# v2.83: wie v285/extra.py, dazu Karten weiter noerdlich und Ankunft durch Tueren
exec(open('/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v285/testspiel/extra.py').read())
# v2.81: ow_twalk auch fuer Karten, die weiter noerdlich und tiefer liegen
ers('code/game/g_openworld.cpp', 'static byte da[256][256][64];', 'static byte da[256][384][96];')
ers('code/game/g_openworld.cpp', '(static_cast<int>(p[2]) + 1200) / 32]', '(static_cast<int>(p[2]) + 1840) / 32]')
# nach jeder Ankunft durch eine Tuer laeuft tsN.cfg (ts_an 1), auch auf Karten mit eigener Schleife
ers('code/game/g_openworld_tueren.inc', '		owtu_titel = 0;\n	}\n	if (owtu_titel == 0', '		owtu_titel = 0;\n		if (gi.cvar("ts_an", "0", 0)->integer) { const int n = gi.cvar("ts_n", "0", 0)->integer; gi.cvar_set("ts_n", va("%d", n + 1)); gi.SendConsoleCommand(va("exec ts%d.cfg\\n", n)); }\n	}\n	if (owtu_titel == 0')
ers('code/game/g_openworld_coruscant.inc', '		owtu_titel = owtu_von.empty() ? -1 : 0;\n', '		owtu_titel = owtu_von.empty() ? -1 : 0;\n		if (gi.cvar("ts_an", "0", 0)->integer && !owtu_von.empty()) { const int n = gi.cvar("ts_n", "0", 0)->integer; gi.cvar_set("ts_n", va("%d", n + 1)); gi.SendConsoleCommand(va("exec ts%d.cfg\\n", n)); }\n')
