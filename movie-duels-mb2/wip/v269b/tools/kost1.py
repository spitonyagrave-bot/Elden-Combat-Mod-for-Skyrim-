import sys; sys.path.insert(0,'/tmp')
from ed import ed
W='g_openworld_werkbank.inc'
ed(W,[
("// Saved numbers: wb_ART_KEY","// v2.69: page 2 has a fifth slot, the costume (g_openworld_kostuem.inc).\n// Saved numbers: wb_ART_KEY"),
("extern cvar_t* g_char_skin_legs;\n","extern cvar_t* g_char_skin_legs;\nextern cvar_t* g_char_color_red;\nextern cvar_t* g_char_color_green;\nextern cvar_t* g_char_color_blue;\nextern char NPCParms[];\nextern void OWGE_Original(char* pfad, int groesse); // g_openworld_gesicht.inc\nvoid G_KoerperTauschen(gentity_t* ent, const char* modell, const char* skin, const char* npc); // g_client.cpp\n"),
("WB_CANDENKEN, WB_ARTEN }; // v2.68: the last four belong to the crew","WB_CANDENKEN, // v2.68: these four belong to the crew\n\tWB_KOSTUEM, WB_ARTEN };"),
('"c", "p", "m", "n" };','"c", "p", "m", "n", "o" };'),
('"modul", "andenken" };','"modul", "andenken", "kostuem" };'),
('"Modul", "Andenken" };','"Modul", "Andenken", "Kostuem" };'),
('"ANDENKEN FUER DIE CREW" };','"ANDENKEN FUER DIE CREW", "KOSTUEME UND UNIFORMEN" };'),
('"sichtbar", "nur Wert", "nur Wert", "nur Wert" };','"sichtbar", "nur Wert", "nur Wert", "nur Wert", "Aussehen, Tarnung" };'),
('"wb_modul", "wb_andenken" };','"wb_modul", "wb_andenken", "" };'),
("\tint OWWB_Art(const char* w)\n","""	bool OWWB_IstCrew(const int art)
	{
		return art >= WB_CWAFFE && art <= WB_CANDENKEN;
	}

	int OWWB_Slots(const int seite) // v2.69: the character has five
	{
		return seite == 2 ? 5 : 4;
	}

	int OWWB_SlotArt(const int seite, const int i)
	{
		return seite == 2 && i == 4 ? WB_KOSTUEM : seite * 4 + i;
	}

	int OWWB_SlotNr()
	{
		return owwb_slot == WB_KOSTUEM ? 4 : owwb_slot % 4;
	}

	void OWWB_FigurZeile(const char* z);
	const char* OWWB_KostuemText(const char* key);

	int OWWB_Art(const char* w)
"""),
("\t\tsscanf(t[0], \"%15s %15s %31s\", a, b, c);\n","""		if (!Q_stricmp(a, "figur"))
		{
			char ganz[200]; // the names were cut at the |
			Q_strncpyz(ganz, t[0] + ab, sizeof ganz);
			for (int i = 1; i < n; i++)
			{
				Q_strcat(ganz, sizeof ganz, va("|%s", t[i]));
			}
			OWWB_FigurZeile(ganz);
			return;
		}
		sscanf(t[0], "%15s %15s %31s", a, b, c);
"""),
("\tvoid OWWB_WerteText(const int art, const char* key, char* out, const int size)\n\t{\n","""	void OWWB_WerteText(const int art, const char* key, char* out, const int size)
	{
		if (art == WB_KOSTUEM)
		{
			Q_strncpyz(out, OWWB_KostuemText(key), size);
			return;
		}
"""),
("\tbool OWWB_EigenerHeld() //",'#include "g_openworld_kostuem.inc"\n\n\tbool OWWB_EigenerHeld() //'),
("""		const char* ordner = va("models/players/%s/", g_char_model->string);
		if (Q_stricmpn(pl->ghoul2[pl->playerModel].mFileName, ordner, static_cast<int>(strlen(ordner))))
		{
			return false;
		}
""","""		if (pl->NPC_type && strchr(pl->NPC_type, '|') && Q_stricmpn(pl->NPC_type, va("%s|", g_char_model->string), static_cast<int>(strlen(g_char_model->string)) + 1))
		{
			return false; // another model from the menu
		}
		if (!OWWB_EigenerKoerper() && !OWWB_KostuemKoerper()) // v2.69: below a costume he is still himself
		{
			return false;
		}
"""),
("\t\tconst bool crew = art >= WB_CWAFFE;","\t\tconst bool crew = OWWB_IstCrew(art);"),
('Q_strncpyz(out, art == WB_KLANG ? "Wie der Griff" :','Q_strncpyz(out, art == WB_KOSTUEM ? "Eigene Kleidung" : art == WB_KLANG ? "Wie der Griff" :'),
("\t\tfor (int i = 0; i < owwb_nt; i++)\n\t\t{\n\t\t\tif (owwb_teil[i].art == art && !OWWB_Hat(art, owwb_teil[i].key) && !Q_irand(0, n++))",
"""		for (int i = 0; i < owwb_nt; i++)
		{
			if (art == WB_KOSTUEM && owwb_teil[i].art == art && (!OWWB_KostuemPasst(owwb_teil[i].key) || !OWWB_KostuemAera(owwb_kost[OWWB_KostuemNr(owwb_teil[i].key)])))
			{
				continue; // only what people wear in these years, and only bodies that are installed
			}
			if (owwb_teil[i].art == art && !OWWB_Hat(art, owwb_teil[i].key) && !Q_irand(0, n++))"""),
("\t\tif (art >= WB_CWAFFE)\n\t\t{\n\t\t\tchar vor[8], mein[48];","\t\tif (OWWB_IstCrew(art))\n\t\t{\n\t\t\tchar vor[8], mein[48];"),
("\t\t\t\tif (art == WB_GRIFF && !OWWB_Griff(name + 5))\n","\t\t\t\tif (art == WB_KOSTUEM && !OWWB_KostuemPasst(name + 5))\n\t\t\t\t{\n\t\t\t\t\tcontinue;\n\t\t\t\t}\n\t\t\t\tif (art == WB_GRIFF && !OWWB_Griff(name + 5))\n"),
("\t\tif (!OWWB_EigenerHeld() || pl->playerModel < 0 || !pl->ghoul2.IsValid())","\t\tif (!OWWB_EigenerHeld() || !OWWB_EigenerKoerper())"),
("""		if (owwb_seite != 2 || !OWWB_EigenerHeld())
		{
			return;
		}
""","""		if (owwb_seite != 2)
		{
			return;
		}
		if (owwb_slot != WB_OBEN && owwb_slot != WB_BEINE) // v2.69: the costume he looks at, else the one he wears
		{
			char kostuem[48];
			OWWB_Angelegt(WB_KOSTUEM, kostuem, sizeof kostuem);
			OWWB_KostuemZeigen(owwb_slot == WB_KOSTUEM && owwb_wahl < owwb_no ? owwb_opt[owwb_wahl].key : kostuem);
			return;
		}
		OWWB_KostuemZeigen(""); // his own clothes are below it
		if (!OWWB_EigenerHeld())
		{
			return;
		}
"""),
("""			OWWB_HautSetzen(g_char_skin_torso->string, g_char_skin_legs->string);
		}
		for (owwb_g2_t& g : owwb_g2)
""","""			OWWB_HautSetzen(g_char_skin_torso->string, g_char_skin_legs->string);
		}
		char kostuem[48];
		OWWB_Angelegt(WB_KOSTUEM, kostuem, sizeof kostuem);
		OWWB_KostuemZeigen(kostuem);
		for (owwb_g2_t& g : owwb_g2)
"""),
("\t\tif (art >= WB_CWAFFE) // v2.68: the crew","\t\tif (OWWB_IstCrew(art)) // v2.68: the crew"),
("\t\tdefault:\n\t\t\tOWWB_Anlegen(art, o.key);\n\t\t}\n","""		case WB_KOSTUEM:
			OWWB_Anlegen(art, o.key);
			OWWB_Vorschau();
			G_SoundOnEnt(pl, CHAN_AUTO, "sound/weapons/w_pkup.wav");
			OWWB_Melde(!o.key[0] ? "Du traegst wieder deine eigene Kleidung." : OWWB_KostuemAera(owwb_kost[OWWB_KostuemNr(o.key)]) ?
				va("%s angezogen. Die Tarnung haelt, solange dein Lichtschwert aus ist.", o.name) :
				va("%s angezogen. In dieser Zeit traegt das niemand, es taeuscht keinen.", o.name));
			return;
		default:
			OWWB_Anlegen(art, o.key);
		}
"""),
("art <= WB_VISIER ? blaster : art >= WB_CWAFFE ? crew : tuch;","art <= WB_VISIER ? blaster : OWWB_IstCrew(art) ? crew : tuch;"),
("""		vec4_t c;
		OWWB_ZeichenFarbe(art, key, c);
""","""		if (art == WB_KOSTUEM)
		{
			const int i = OWWB_KostuemNr(key);
			if (i >= 0 && owwb_kost[i].u && OWWB_MannAusBaukasten())
			{
				OWHUD_Bild(va("models/players/jedi_hm/icon_torso_u%d", owwb_kost[i].u), bx, by, bw, bh, owhud_weiss);
			}
			else if (i >= 0 && owwb_kost[i].da)
			{
				OWHUD_Bild(OWWB_KostuemBild(owwb_kost[i]), bx, by, bw, bh, owhud_weiss);
			}
			return;
		}
		vec4_t c;
		OWWB_ZeichenFarbe(art, key, c);
"""),
("\tfor (int i = 0; i < 4; i++)\n\t{\n\t\tOWWB_Jetzt(owwb_seite * 4 + i, k, sizeof k);","\tconst int slots = OWWB_Slots(owwb_seite);\n\tfor (int i = 0; i < slots; i++)\n\t{\n\t\tOWWB_Jetzt(OWWB_SlotArt(owwb_seite, i), k, sizeof k);"),
('va("%s, %d von 4 Slots belegt",','va("%s, %d von %d Slots belegt",'),
('owwb_seiten[owwb_seite], belegt)','owwb_seiten[owwb_seite], belegt, slots)'),
("""	// ---- the four slots ----
	const bool held = OWWB_EigenerHeld();
	for (int i = 0; i < 4; i++)
	{
		const int art = owwb_seite * 4 + i;
		const float y = WB_SY + i * WB_SD;""","""	// ---- the slots ----
	const bool held = OWWB_EigenerHeld();
	const float sh = OWWB_SlotHoch(), sm = slots > 4 ? 19.0f : 22.0f, su = slots > 4 ? 33.0f : 38.0f;
	for (int i = 0; i < slots; i++)
	{
		const int art = OWWB_SlotArt(owwb_seite, i);
		const float y = OWWB_SlotY(i);"""),
("OWWB_Rahmen(WB_SX, y, WB_SW, WB_SH, an ? owwb_feld : owwb_bg, an ? owhud_gold : OWWB_Drauf(WB_SX, y, WB_SW, WB_SH) ?","OWWB_Rahmen(WB_SX, y, WB_SW, sh, an ? owwb_feld : owwb_bg, an ? owhud_gold : OWWB_Drauf(WB_SX, y, WB_SW, sh) ?"),
("OWWB_Rahmen(WB_SX + 6, y + 7, 42, WB_SH - 14, owwb_dunkel","OWWB_Rahmen(WB_SX + 6, y + 5, 42, sh - 10, owwb_dunkel"),
('OWWB_Passend(WB_SX + 56, y + 22, "gesperrt,','OWWB_Passend(WB_SX + 56, y + sm, "gesperrt,'),
("OWWB_Symbol(art, k, 1, WB_SX + 7, y + 8, 40, WB_SH - 16);","OWWB_Symbol(art, k, 1, WB_SX + 7, y + 6, 40, sh - 12);"),
("OWWB_Passend(WB_SX + 56, y + 22, n, owhud_grau, 0.54f, WB_SW - 62);","OWWB_Passend(WB_SX + 56, y + sm, n, owhud_grau, 0.54f, WB_SW - 62);"),
("OWWB_Passend(WB_SX + 56, y + 38, n, owwb_gruen","OWWB_Passend(WB_SX + 56, y + su, n, owwb_gruen"),
("\tconst char* owwb_seiten[] =","""	float OWWB_SlotHoch()
	{
		return owwb_seite == 2 ? 50.0f : WB_SH;
	}

	float OWWB_SlotY(const int i)
	{
		return WB_SY + i * (owwb_seite == 2 ? 53.5f : WB_SD);
	}

	const char* owwb_seiten[] ="""),
("\t\tOWWB_Slot(owwb_seite * 4 + (owwb_slot % 4 + (hoch > 0 ? 3 : 1)) % 4);","\t\tconst int n = OWWB_Slots(owwb_seite);\n\t\tOWWB_Slot(OWWB_SlotArt(owwb_seite, (OWWB_SlotNr() + (hoch > 0 ? n - 1 : 1)) % n));"),
("""	for (int i = 0; i < 4; i++)
	{
		if (OWWB_Drauf(WB_SX, WB_SY + i * WB_SD, WB_SW, WB_SH))
		{
			OWWB_Slot(owwb_seite * 4 + i);
			return true;
		}
""","""	for (int i = 0; i < OWWB_Slots(owwb_seite); i++)
	{
		if (OWWB_Drauf(WB_SX, OWWB_SlotY(i), WB_SW, OWWB_SlotHoch()))
		{
			OWWB_Slot(OWWB_SlotArt(owwb_seite, i));
			return true;
		}
	}
	for (int i = 0; i < 4; i++)
	{
"""),
("for (int a = WB_CWAFFE; a < WB_ARTEN; a++)","for (int a = WB_CWAFFE; a <= WB_CANDENKEN; a++)"),
("static const int arten[] = { WB_OBEN, WB_BEINE, WB_GUERTEL, WB_RELIKT };","static const int arten[] = { WB_OBEN, WB_BEINE, WB_GUERTEL, WB_RELIKT, WB_KOSTUEM };"),
("\t\t\tOWWB_FigurMerken();\n\t\t}\n","\t\t\tOWWB_FigurMerken();\n\t\t\tif (!owwb_offen)\n\t\t\t{\n\t\t\t\tchar k[48];\n\t\t\t\tOWWB_Angelegt(WB_KOSTUEM, k, sizeof k);\n\t\t\t\tOWWB_KostuemZeigen(k); // v2.69\n\t\t\t}\n\t\t}\n"),
("\t\tOWWB_Slot(owwb_seite * 4 + atoi(gi.argv(2)) % 4);","\t\tOWWB_Slot(OWWB_SlotArt(owwb_seite, atoi(gi.argv(2)) % OWWB_Slots(owwb_seite)));"),
])
K='g_openworld_kostuem.inc'
ed(K,[
("bool OWWB_EigenerHeld();\n\nbool OWWB_Mann","""bool OWWB_EigenerKoerper() // the body to be seen is the one of the character menu
{
	char m[48], s[48];
	return g_char_model && OWWB_KoerperJetzt(m, s) && !Q_stricmp(m, g_char_model->string);
}

const char* OWWB_KostuemBild(owwb_kost_t& k) // its icon, asked once; without one the badge of the slot
{
	if (!k.bild[0])
	{
		Q_strncpyz(k.bild, "gfx/ow/wb_platten", sizeof k.bild);
		for (int i = 0; i < 4; i++)
		{
			char p[96];
			Com_sprintf(p, sizeof p, "models/players/%s/%sicon_%s", k.modell, i & 1 ? "mb2_" : "", i < 2 ? k.skin : "default");
			if (strlen(p) < sizeof k.bild - 5 && (OWWB_DateiDa(va("%s.jpg", p)) || OWWB_DateiDa(va("%s.tga", p)) || OWWB_DateiDa(va("%s.png", p))))
			{
				Q_strncpyz(k.bild, p, sizeof k.bild);
				break;
			}
		}
	}
	return k.bild;
}

bool OWWB_EigenerHeld();

bool OWWB_Mann"""),
("wer[32], modell[48], skin[48];","wer[32], modell[48], skin[48], bild[MAX_QPATH];"),
])
