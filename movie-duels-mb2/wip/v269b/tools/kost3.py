import sys; sys.path.insert(0,'/tmp')
from ed import ed
ed('g_openworld.cpp',[
("const char* OW_NpcSeiteName(const int entnum)\n","int OW_SeiteNr(const char* wort) // g_openworld_werkbank.inc\n{\n	return OW_SeiteFromWord(wort);\n}\n\nconst char* OW_NpcSeiteName(const int entnum)\n"),
("ow_legionen[l].name), \"Neue Ruestung, neue Brueder, neue Karten\"); // v2.67\n","""ow_legionen[l].name), "Neue Ruestung, neue Brueder, neue Karten"); // v2.67
	static const char* const kleid[] = { "", "501", "212", "327", "332", "garde", "nova" };
	OWWB_KostuemGeben(l < 7 ? kleid[l] : "", "AUS DER KAMMER", false); // v2.69
"""),
])
s=open('g_openworld_werkbank.inc','rb').read().decode('latin-1')
s=s.replace('OW_SeiteFromWord(','OW_SeiteNr(')
s=s.replace('extern char NPCParms[];\n','extern char NPCParms[];\nint OW_SeiteNr(const char* wort); // g_openworld.cpp\n',1).replace('extern char NPCParms[];\r\n','extern char NPCParms[];\r\nint OW_SeiteNr(const char* wort); // g_openworld.cpp\r\n',1)
open('g_openworld_werkbank.inc','wb').write(s.encode('latin-1'))
ed('g_openworld_imperium.inc',[
('OWIM_Feld(OWIM_Zeile("zweig", va("%d", neu)), 0));\n','OWIM_Feld(OWIM_Zeile("zweig", va("%d", neu)), 0));\n\t\tstatic const char* const kleid[5] = { "isb", "sturm", "scout", "elite", "flotte" };\n\t\tOWWB_KostuemGeben(kleid[neu - 1], "DIENSTKLEIDUNG", false);\n'),
])
ed('g_openworld_rollen.inc',[
('OW_Holonetz(va("^3NEUER RANG:^7 %s. %s", OWRL_Titel(rolle, r), owrl_vorteil[rolle][r]));\n','''OW_Holonetz(va("^3NEUER RANG:^7 %s. %s", OWRL_Titel(rolle, r), owrl_vorteil[rolle][r]));
			static const char* const kleid[OWRL_ROLLEN] = { "", "tempelwache", "rebellen", "", "soeldner", "sith", "", "" };
			if (r == 2 && rolle > 0 && rolle < OWRL_ROLLEN && kleid[rolle][0])
			{
				OWWB_KostuemGeben(kleid[rolle], "ZUM RANG", false); // v2.69
			}
'''),
])
