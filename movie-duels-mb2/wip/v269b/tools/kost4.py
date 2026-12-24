import sys; sys.path.insert(0,'/tmp')
from ed import ed
ed('g_openworld_werkbank.inc',[
('	gi.Printf(" Klang %s Gas %s. %s\\n", owwb_klang, owwb_gas, owwb_meldung);\n','''	gi.Printf(" Klang %s Gas %s. %s\\n", owwb_klang, owwb_gas, owwb_meldung);
	char m[48], s[48], k[48];
	OWWB_KoerperJetzt(m, s);
	OWWB_Angelegt(WB_KOSTUEM, k, sizeof k);
	int da = 0;
	for (int i = 0; i < owwb_nk; i++)
	{
		da += OWWB_KostuemPasst(owwb_kost[i].key) ? 1 : 0;
	}
	gi.Printf("[Kostuem] %s, Koerper %s %s von %s, eigener Held %d, getarnt Imperium %d Republik %d Sith %d. %d von %d tragbar\\n", k[0] ? k : "keins", m, s,
		OWWB_KostuemNpc() ? OWWB_KostuemNpc() : "ihm selbst", OWWB_EigenerHeld(), OWWB_Getarnt(OW_SeiteNr("imperium")), OWWB_Getarnt(OW_SeiteNr("republik")),
		OWWB_Getarnt(OW_SeiteNr("sith")), da, owwb_nk);
'''),
])
