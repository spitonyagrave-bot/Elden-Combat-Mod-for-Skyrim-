import sys; sys.path.insert(0,'/tmp')
from ed import ed
K='g_openworld_kostuem.inc'
ed(K,[
('{ "republik", "der Republik" }, { "separatisten", "den Separatisten" }, { "imperium", "dem Imperium" }','{ "republik", "bei der Republik" }, { "separatisten", "bei den Separatisten" }, { "imperium", "beim Imperium" }'),
('{ "rebellen", "den Rebellen" }, { "jedi", "den Jedi" }, { "sith", "den Sith" }, { "hutten", "den Hutten" }, { "bande", "den Banden" }','{ "rebellen", "bei den Rebellen" }, { "jedi", "bei den Jedi" }, { "sith", "bei den Sith" }, { "hutten", "bei den Hutten" }, { "bande", "bei den Banden" }'),
('va("Tarnt dich bei %s", bei)','va("Tarnt dich %s", bei)'),
])
ed('g_openworld_werkbank.inc',[
("		owwb_seit = -1; // opens when the talk is closed\n","		OWWB_Zu();\n		owwb_seit = -1; // opens when the talk is closed\n"),
('	else if (!Q_stricmp(a, "zu"))\n','	else if (!Q_stricmp(a, "lage"))\n	{\n		// only the lines below\n	}\n	else if (!Q_stricmp(a, "zu"))\n'),
("// do the people of this side take him","""// the side of a soldier nobody has put on a list (a map's own guards), 0 = unknown
int OWWB_NpcSeite(const char* npc)
{
	OWWB_Lies();
	for (int i = 0; npc && i < owwb_nk; i++)
	{
		if (OWWB_InNamen(owwb_kost[i].npc, npc) >= 0)
		{
			const int s = OW_SeiteNr(owwb_kost[i].seite);
			return s > 0 ? s : 0;
		}
	}
	return 0;
}

// do the people of this side take him"""),
])
ed('g_openworld.cpp',[("bool OWWB_Getarnt(int seite);","int OWWB_NpcSeite(const char* npc);\nbool OWWB_Getarnt(int seite);")])
ed('g_openworld_schleichen.inc',[("		return OWL_Laeuft() ? OW_SeiteFromWord(owl.fseite) : 0;","		const int s = OWWB_NpcSeite(g_entities[n].NPC_type);\n		return s ? s : OWL_Laeuft() ? OW_SeiteFromWord(owl.fseite) : 0;")])
