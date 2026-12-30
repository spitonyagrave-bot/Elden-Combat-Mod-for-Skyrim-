# einmalig: Spielcode fuer Legenden an Bord anpassen. umbau.py ORDNER(code/game)
import sys,re
G=sys.argv[1]+'/'
def e(f,a,b,n=1):
    s=open(G+f,encoding='latin-1',newline='').read(); assert s.count(a)==n,(f,a[:70],s.count(a)); open(G+f,'w',encoding='latin-1',newline='').write(s.replace(a,b))
C='g_openworld_crew.inc'; B='g_openworld_begleiter.inc'; L='g_openworld_leben.inc'
s=open(G+C,encoding='latin-1').read()
i=s.index('	};\n	constexpr int OWCR_N =')
s=s[:i]+'''		// v2.83 the legends of the bounty hunters: won in a mission, a mentor after the second one (g_openworld_legenden.inc).
		// Behind the master on purpose: saved numbers (ns_mit, ns_opfer) count from the front
		{ "bossk", "Bossk", "Bossk", "md_bossk|~bossk|Trandoshan", "c7", -1, "BOSSK: Trink. Frag nicht, was es war. Es war schnell." },
		{ "dengar", "Dengar", "Dengar", "ow_dengar|human_merc_key", "c8", 0, "DENGAR: Hier, saubere Binde. Na ja. Eine Binde." },
		{ "ig88", "IG-88", "IG-88", "ow_ig88|bxdroid", "c9", 0, "IG-88: Ihre Ueberlebenschance betrug 61 Prozent. Jetzt 64. Gern geschehen." },
		{ "zuckuss", "Zuckuss", "Zuckuss", "ow_zuckuss|Rodian", "c10", 1, "ZUCKUSS: Zuckuss hat eine Binde uebrig. Der Nebel sagte, dass du sie brauchst." },
		{ "lom", "4-LOM", "4-LOM", "ow_4lom|bxdroid", "c11", 0, "4-LOM: Ein Fund. Der Vorbesitzer war unaufmerksam. Das ist kein Diebstahl, das ist Statistik." },
'''+s[i:]
s=s.replace('''	constexpr int OWCR_MEISTER = OWCR_N - 1;
	constexpr int OWCR_NIMA = OWCR_N - 2;
''','''	constexpr int OWCR_NIMA = 4, OWCR_MEISTER = 5, OWCR_LEGENDE = 6; // the first of the legends
	static_assert(OWCR_N == 11, "crew list");
	bool owcr_spawnt = false; // our own spawn: only then a legend of the crew may appear
''')
open(G+C,'w',encoding='latin-1').write(s)
e(C,'''const char* OWCR_DialogName(int ent);
int OWST_Sprich''','''const char* OWCR_DialogName(int ent);
bool OWLG_HeuteAnBord(int k); // v2.83 g_openworld_legenden.inc
int OWLG_Check(const char* w, int k);
void OWLG_Eigen(const char* w, int k, int npc);
const char* OWLG_DialogName(int k, int ent);
int OWST_Sprich''')
e(C,'''		return k == OWCR_MEISTER ? OWMS_Da''','''		if (k >= OWCR_LEGENDE + 2) // IG-88, Zuckuss and 4-LOM hunt after the Clone Wars: hidden in that time, never lost
		{
			return OWCR_Wert(k, "") == 1 && ow_aera && ow_aera->integer != 1;
		}
		return k == OWCR_MEISTER ? OWMS_Da''')
e(C,'''		ow_spawn_vorrang = true;
		gentity_t* e = OW_SpawnAt(&ow_types[ti], pos, yaw);
		ow_spawn_vorrang = false;''','''		ow_spawn_vorrang = owcr_spawnt = true;
		gentity_t* e = OW_SpawnAt(&ow_types[ti], pos, yaw);
		ow_spawn_vorrang = owcr_spawnt = false;''')
e(C,'''		case OWCR_NIMA:
			if (pl->health >= ps''','''		case OWCR_LEGENDE:
		case OWCR_LEGENDE + 1:
		case OWCR_LEGENDE + 2:
		case OWCR_LEGENDE + 3:
			if (pl->health >= ps.stats[STAT_MAX_HEALTH] * 3 / 4)
			{
				owcr[k].perk = false; // later, when you need it
				return;
			}
			pl->health = ps.stats[STAT_HEALTH] = Q_min(ps.stats[STAT_MAX_HEALTH], pl->health + 40);
			break;
		case OWCR_LEGENDE + 4:
			gi.cvar_set("ow_credits", va("%d", gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer + 120));
			break;
		case OWCR_NIMA:
			if (pl->health >= ps''')
e(C,'''	if (wer < 0 || wer > 6)
	{
		return false;
	}''','''	if (wer < 0 || wer > OWCR_N)
	{
		return false;
	}''')
e(C,'{ v[wer][0], v[wer][1], 26.0f }','{ v[wer % 7][0], v[wer % 7][1], 26.0f }')
e(C,'''				OWCR_Gehen(k);
				OW_Holonetz(va("BEGLEITER: %s ist schwer verwundet''','''				OWCR_Gehen(k);
				OWCR_Setz(k, "_wund", 1); // v2.83: he lies in the sick bay on the next visit
				OW_Holonetz(va("BEGLEITER: %s ist schwer verwundet''')
e(C,'''		if (!schiff && !dabei && !tempel)
		{
			continue;
		}''','''		if ((!schiff && !dabei && !tempel) || (schiff && !dabei && !OWLG_HeuteAnBord(k)))
		{
			continue;
		}''')
e(C,'''	static char out[32];
	if (k == OWCR_MEISTER && OWCR_Wert''','''	static char out[32];
	if (const char* lg = OWLG_DialogName(k, ent))
	{
		return lg; // v2.83: he fetches you, or he lies in the sick bay
	}
	if (k == OWCR_MEISTER && OWCR_Wert''')
e(C,'''	if (k < 0)
	{
		return 0;
	}
	if (!Q_stricmp(w, "mit"))''','''	if (const int lg = OWLG_Check(w, k); lg >= 0)
	{
		return lg;
	}
	if (k < 0)
	{
		return 0;
	}
	if (!Q_stricmp(w, "mit"))''')
e(C,'''	const int k = OWCR_Wer(npc);
	if (k < 0)
	{
		return;
	}
	gentity_t* e = &g_entities[npc];''','''	const int k = OWCR_Wer(npc);
	if (!Q_stricmp(w2, "eigen"))
	{
		OWLG_Eigen(w3, k, npc);
		return;
	}
	if (k < 0)
	{
		return;
	}
	gentity_t* e = &g_entities[npc];''')
# ---- begleiter
e(B,'BG_LEHREN = 24, BG_REDEN = 220, BG_LEHRER = 8, BG_URTEILE = 60','BG_LEHREN = 48, BG_REDEN = 300, BG_LEHRER = 16, BG_URTEILE = 100')
e(B,'void OWF_Reise(const char* karte);\n','''void OWF_Reise(const char* karte);
int OWLG_Schaden(gentity_t* targ, gentity_t* attacker, int d, int wer_a, int wer_t); // v2.83 g_openworld_legenden.inc
void OWLG_Kampf(int i, gentity_t* e, gentity_t* pl);
void OWLG_NachKampf(gentity_t* pl);
''')
e(B,'''	bool OWBG_Kann(const int wer, const char* wort)
	{
		return''','''	bool OWBG_IstLegende(const int i)
	{
		return i >= OWCR_LEGENDE && i < OWCR_N;
	}

	int OWBG_TreueVon(int i);

	bool OWBG_Kann(const int wer, const char* wort)
	{
		if (OWBG_IstLegende(wer)) // a legend needs no teacher: he shows more the more he trusts you
		{
			for (int k = 0; k < owbg_nl; k++)
			{
				if (owbg_lehre[k].wer == wer && !Q_stricmp(owbg_lehre[k].wort, wort))
				{
					return OWBG_TreueVon(wer) >= owbg_lehre[k].treue;
				}
			}
			return false;
		}
		return''')
s=open(G+B,encoding='latin-1').read()
m=re.search(r'	bool OWBG_LehreOffen\(const int wer\)[^\n]*\n	\{\n',s); assert m
s=s[:m.end()]+'		if (OWBG_IstLegende(wer))\n		{\n			return false;\n		}\n'+s[m.end():]
s=s.replace('switch (i == BG_ILA ? 9 : i == OWCR_MEISTER ? 8 : i == OWCR_NIMA ? 7 : i)','switch (i == BG_ILA ? 29 : i == OWCR_MEISTER ? 28 : i == OWCR_NIMA ? 27 : i)')
s=s.replace('		case 7: return griff ? "Ich hasse das.','''		case OWCR_LEGENDE: return griff ? "Halt ihn ruhig. Er soll mich sehen." : "Beute liegt. Beute bleibt liegen.";
		case OWCR_LEGENDE + 1: return griff ? "Nicht wackeln, Partner!" : "Ah, der liegt gut!";
		case OWCR_LEGENDE + 2: return griff ? "Ziel fixiert. Danke fuer Ihre Mitarbeit." : "Ziel horizontal. Trefferquote hundert.";
		case OWCR_LEGENDE + 3: return griff ? "Zuckuss hat diesen Augenblick gesehen." : "Er fiel, wie der Nebel es zeigte.";
		case OWCR_LEGENDE + 4: return griff ? "Halten Sie ihn. Ich brauche seine Schluessel." : "Bitte bleiben Sie liegen. Das war eine Bitte.";
		case 27: return griff ? "Ich hasse das.''').replace('		case 8: return griff ? "So nicht.','		case 28: return griff ? "So nicht.')
s=s.replace('		return wer < OWCR_MEISTER && OWCR_Wert(wer, "") == 2','		return wer != OWCR_MEISTER && wer < OWCR_N && OWCR_Wert(wer, "") == 2')
s=s.replace('''		for (int i = 0; i < OWCR_MEISTER; i++)
		{
			if (!OWCR_Da(i)''','''		for (int i = 0; i < OWCR_N; i++)
		{
			if (i == OWCR_MEISTER || !OWCR_Da(i)''')
s=s.replace('''	if (i < OWCR_MEISTER)
	{''','''	if (i != OWCR_MEISTER && i < OWCR_N)
	{''')
s=s.replace('i >= 0 && i < OWCR_MEISTER && OWBG_Verloren(i)','i >= 0 && i < OWCR_N && OWBG_Verloren(i)')
s=s.replace('	if (k < OWCR_MEISTER && OWCR_Wert(k, "_fort") == 0)','	if (k != OWCR_MEISTER && OWCR_Wert(k, "_fort") == 0)')
s=s.replace('*kann = OWS_GetWert(OWBG_LehreWert(k)) > 0;','*kann = OWBG_Kann(wer, owbg_lehre[k].wort);')
s=s.replace('if (!OWBG_Feind(v) || n == ow_duell_ent || v->max_health >= 900','if (!OWBG_Feind(v) || n == ow_duell_ent || v->client->NPC_class == CLASS_RANCOR || v->max_health >= 900')
s=s.replace('''		// he goes for the one you fight
''','''		else if (OWBG_IstLegende(i))
		{
			OWLG_Kampf(i, e, pl);
		}
		// he goes for the one you fight
''')
s=s.replace('''	void OWBG_NachKampf(gentity_t* pl)
	{
''','''	void OWBG_NachKampf(gentity_t* pl)
	{
		OWLG_NachKampf(pl);
''')
s=s.replace('''	return d < 1 ? 1 : d;
}

const char* OWBG_DialogName''','''	d = OWLG_Schaden(targ, attacker, d, npc_a ? OWBG_Wer(a) : a == 0 ? -2 : -1, npc_t ? OWBG_Wer(t) : t == 0 ? -2 : -1);
	return d < 1 ? 1 : d;
}

const char* OWBG_DialogName''')
s=s.replace('''			if (OWBG_Verloren(owbg_lehrer[i].wer))''','''			if (OWQ_Check(va("rm_lq%sa", OWBG_Id(owbg_lehrer[i].wer)), "aktiv") || OWQ_Check(va("rm_lq%sb", OWBG_Id(owbg_lehrer[i].wer)), "aktiv"))
			{
				k = -1;
				break; // v2.83: the mission brings the teacher itself, never two of him
			}
			if (OWBG_Verloren(owbg_lehrer[i].wer))''')
# mehr als neun an Bord
s=s.replace('''	if (!Q_stricmpn(w, "cw", 2) && w[2] >= '1' && w[2] <= '9') // v2.70b
	{
		return OWBG_Nter(w[2] - '0') >= 0 ? 1 : 0;''','''	if (!Q_stricmpn(w, "cw", 2) && ((w[2] >= '1' && w[2] <= '9') || (w[2] >= 'a' && w[2] <= 'd' && !w[3]))) // v2.70b, v2.83 a..d = 10..13
	{
		return OWBG_Nter(w[2] >= 'a' ? w[2] - 'a' + 10 : w[2] - '0') >= 0 ? 1 : 0;''')
s=s.replace('''	if (!Q_stricmpn(p, "$bg_cw", 6) && p[6] >= '1' && p[6] <= '9') // v2.70b
	{
		*l = 7;
		const int i = OWBG_Nter(p[6] - '0');''','''	if (!Q_stricmpn(p, "$bg_cw", 6) && ((p[6] >= '1' && p[6] <= '9') || (p[6] >= 'a' && p[6] <= 'd'))) // v2.70b
	{
		*l = 7;
		const int i = OWBG_Nter(p[6] >= 'a' ? p[6] - 'a' + 10 : p[6] - '0');''')
s=s.replace('const int i = OWBG_Nter(atoi(a));',"const int i = OWBG_Nter(a[0] >= 'a' ? a[0] - 'a' + 10 : atoi(a));")
s=s.replace('''{ 7, "nima", "zamba" }, { 8, "jarek", "schuss" } };''','''{ 7, "nima", "zamba" }, { 8, "jarek", "schuss" },
		{ 9, "bossk", "zamba" }, { 10, "dengar", "jarek" }, { 11, "ig88", "bx" }, { 12, "lom", "zuckuss" } };''')
s=s.replace('''	owbg_schau_wer = -1;
	owbg_kleider = owbg_frage_um = 0;''','''	if (OWS_GetWert("bg_index") < 2) // v2.83: Ila was number 7 when the legends were not there yet
	{
		OWS_PutWert("bg_index", 2);
		const int mit = OWS_GetWert("ns_mit");
		if (mit & 1 << 6)
		{
			OWS_PutWert("ns_mit", (mit & ~(1 << 6)) | 1 << BG_ILA);
		}
		if (OWS_GetWert("ns_opfer") == 7)
		{
			OWS_PutWert("ns_opfer", BG_ILA + 1);
		}
	}
	owbg_schau_wer = -1;
	owbg_kleider = owbg_frage_um = 0;''')
open(G+B,'w',encoding='latin-1').write(s)
for t in ('OWLG_Kampf(i, e, pl)','case 28','d = OWLG_Schaden','bg_index") < 2','lq%sa','{ 12, "lom"',"p[6] - 'a' + 10","a[0] - 'a' + 10","w[2] - 'a' + 10",'i == OWCR_MEISTER || !OWCR_Da','OWBG_Kann(wer, owbg','OWLG_NachKampf(pl);\n','CLASS_RANCOR','wer != OWCR_MEISTER && wer < OWCR_N','k != OWCR_MEISTER &&','i != OWCR_MEISTER && i < OWCR_N'): assert t in s,t
# ---- leben: Taten und Krankenbett
e(L,'''			{ TAT_MEDITATION, TAT_STERNE, TAT_TISCH, TAT_UEBUNG, TAT_PLATZ, TAT_R5 },
''','''			{ TAT_MEDITATION, TAT_STERNE, TAT_TISCH, TAT_UEBUNG, TAT_PLATZ, TAT_R5 },
			{ TAT_WAFFE, TAT_SCHLAF, TAT_PLATZ, TAT_STERNE, TAT_PLATZ, TAT_WAFFE }, // v2.83 Bossk, Dengar, IG-88, Zuckuss, 4-LOM
			{ TAT_TISCH, TAT_SCHLAF, TAT_WAFFE, TAT_STERNE, TAT_PLATZ, TAT_R5 },
			{ TAT_WAFFE, TAT_PLATZ, TAT_STERNE, TAT_TISCH, TAT_PLATZ, TAT_R5 },
			{ TAT_MEDITATION, TAT_STERNE, TAT_PLATZ, TAT_MEDITATION, TAT_WAFFE, TAT_PLATZ },
			{ TAT_TISCH, TAT_R5, TAT_PLATZ, TAT_STERNE, TAT_PLATZ, TAT_TISCH },
''')
e(L,'''	owle_yaw[wer] = 270.0f;
	auto passt''','''	owle_yaw[wer] = 270.0f;
	if (wer > 0 && OWCR_Wert(wer - 1, "_wund")) // v2.83: the last bunk is the sick bay
	{
		owle_tat[wer] = TAT_SCHLAF;
		bool frei = true;
		for (int k = 0; k < OWLE_LEUTE; k++)
		{
			frei &= k == wer || owle_liegt[k] != OWLE_BETTEN;
		}
		const int b = frei ? OWLE_BETTEN - 1 : OWLE_BETTEN - 2;
		owle_liegt[wer] = b + 1;
		owle_yaw[wer] = 90.0f;
		VectorSet(out, owle_bett[b][0], owle_bett[b][1], owle_bett[b][2] + 24.0f);
		return true;
	}
	auto passt''')
e(L,'''		if (t == TAT_SCHLAF && !Q_stricmp(OWLE_Id(wer), "schuss"))''','''		if (t == TAT_SCHLAF && !owle_liegt[wer] && !Q_stricmp(OWLE_Id(wer), "schuss"))''')
e(L,'''		for (int i = 0; i < OWLE_BETTEN; i++)
		{
			const int b = (ab + i) % OWLE_BETTEN;''','''		for (int i = 0; i < OWLE_BETTEN; i++)
		{
			const int b = (ab + i) % OWLE_BETTEN;
			if (b == OWLE_BETTEN - 1)
			{
				continue; // v2.83: kept free for the wounded
			}''')
# ---- benannte Figuren, Rivalen, Legende des Tages
e('g_openworld_kontrollpunkt.inc','{ "Bossk", "md_bossk", 7 },','{ "Bossk", "md_bossk", 7 },\n		{ "Dengar", "ow_dengar", 7 }, { "IG-88", "ow_ig88", 6 }, { "Zuckuss", "ow_zuckuss", 6 }, { "4-LOM", "ow_4lom", 6 },')
e('g_openworld.cpp','''		if (!OWN_Erlaubt(type->name, ow_spawn_art))
		{''','''		if (OWLG_Vergeben(type->name) || !OWN_Erlaubt(type->name, ow_spawn_art)) // v2.83: who belongs to your crew stands nowhere else
		{''')
e('g_openworld.cpp','bool OWBG_Konsole(const char* cmd);\n','''bool OWBG_Konsole(const char* cmd);
bool OWLG_Vergeben(const char* typ); // v2.83 g_openworld_legenden.inc
void OWLG_MapInit();
void OWLG_Frame(gentity_t* pl);
bool OWLG_Konsole(const char* cmd);
''')
e('g_openworld.cpp','		{ "boba_fett_esb", "Boba Fett", 4 },\n	};','''		{ "boba_fett_esb", "Boba Fett", 4 },
		{ "ow_dengar", "Dengar", 7 },
		{ "ow_ig88", "IG-88", 6 },
		{ "ow_zuckuss", "Zuckuss", 6 },
		{ "ow_4lom", "4-LOM", 6 },
	};''')
e('g_openworld.cpp','OW_LegendUsed(r.type) || OWGX_PromiHier())','OW_LegendUsed(r.type) || OWLG_Vergeben(r.type) || OWGX_PromiHier())')
e('g_openworld.cpp','	OWBG_MapInit(); // v2.68 your crew\n','	OWBG_MapInit(); // v2.68 your crew\n	OWLG_MapInit(); // v2.83\n')
e('g_openworld.cpp','			OWBG_Frame(&g_entities[0]); // v2.68 your crew\n','			OWBG_Frame(&g_entities[0]); // v2.68 your crew\n			OWLG_Frame(&g_entities[0]); // v2.83\n')
e('g_openworld.cpp','	if (OWGX_Konsole(cmd) ||','	if (OWLG_Konsole(cmd) || OWGX_Konsole(cmd) ||')
e('g_openworld.cpp','#include "g_openworld_begleiter.inc" // v2.68 Deine Crew\n','#include "g_openworld_begleiter.inc" // v2.68 Deine Crew\n#include "g_openworld_legenden.inc" // v2.83 Legenden an Bord, Krankenbucht, Chronik\n')
e('g_openworld_funk.inc','if (h && OWFU_Hash(l.key) == h && (','if (h && OWFU_Hash(l.key) == h && !(l.key == "bossk" && OWS_GetWert("crew_bossk") == 1) && (')
e('g_openworld_dialog.cpp','|| OWBG_Marker(mp, here, mt) ||\n','|| OWBG_Marker(mp, here, mt) || OWLG_Marker(mp, here, mt) ||\n')
e('g_openworld_dialog.cpp','bool OWBG_Marker(vec3_t pos, bool& here, const char*& text);\n','bool OWBG_Marker(vec3_t pos, bool& here, const char*& text);\nbool OWLG_Marker(vec3_t pos, bool& here, const char*& text); // v2.83\n')
e('g_openworld_quest.cpp','const char* OWBG_Platzhalter(const char* p, int* l); // v2.68 g_openworld_begleiter.inc\n','const char* OWBG_Platzhalter(const char* p, int* l); // v2.68 g_openworld_begleiter.inc\nconst char* OWLG_Platzhalter(const char* p, int* l); // v2.83\n')
s=open(G+'g_openworld_quest.cpp',encoding='latin-1').read()
i=s.index('			else if (const char* r8 = OWBG_Platzhalter(p, &l)) // v2.68'); j=s.index('			else if',i+10); s=s[:j]+s[i:j].replace('r8','r83').replace('OWBG_','OWLG_').replace('v2.68','v2.83')+s[j:]
s=s.replace('{ "rm_ila", 1 },','{ "rm_ila", 1 }, { "rm_lq", 1 },'); open(G+'g_openworld_quest.cpp','w',encoding='latin-1').write(s)
# ---- kleine Listen
e('g_openworld_spielstaende.inc','"crew_nima", "crew_meister" }','"crew_nima", "crew_meister", "crew_bossk", "crew_dengar", "crew_ig88", "crew_zuckuss", "crew_lom" }')
e('g_openworld_reise.inc','{ "jarek", "bx", "schuss", "zamba" }','{ "jarek", "bx", "schuss", "zamba", "dengar", "bossk", "ig88", "zuckuss", "lom" }')
e('g_openworld_hud.inc','"Schuss", "Zamba" };','"Schuss", "Zamba", "Nima", "Ordan", "Bossk", "Dengar", "IG-88", "Zuckuss", "4-LOM" };')
e('g_openworld_dlgtext.inc','"Ordan", "Meister Ordan" };','"Ordan", "Meister Ordan", "Bossk", "Dengar", "IG-88", "Zuckuss", "4-LOM" };')
N='g_openworld_narshaddaa.inc'
e(N,'''			if (!OWBG_Hat(i))
			{
				continue;
			}
			if (i == BG_ILA ? OWSch_Dabei()''','''			if (!OWBG_Hat(i) || OWBG_IstLegende(i)) // v2.83: nobody kidnaps a legend
			{
				continue;
			}
			if (i == BG_ILA ? OWSch_Dabei()''')
e(N,'"Verzeih. Der Weg nach oben war laenger als meine Geduld.", "Nicht ohne mich." };','''"Verzeih. Der Weg nach oben war laenger als meine Geduld.", "Wer war das? Ich will ihn riechen.", "Vierhundert Stufen, Partner. Du zahlst das Bier.",
					"Verspaetung vier Minuten. Verluste der Gegenseite: alle.", "Zuckuss sah dich fallen. Zuckuss sah dich auch aufstehen.", "Ich habe unterwegs elf Schluessel gefunden.", "Nicht ohne mich." };''')
# ---- Rancor
R='AI_Rancor.cpp'
e(R,'''				victim->health > 0 &&
				Q_irand(0, 1))''','''				victim->health > 0 &&
				(victim->s.number == 0 || victim->flags & FL_UNDYING || Q_irand(0, 1))) // v2.83: he never swallows the player or his crew whole''')
e(R,'''				G_Sound(victim, G_SoundIndex("sound/chars/rancor/chomp.wav"));
			}
			break;

		case BOTH_ATTACK2:''','''				G_Sound(victim, G_SoundIndex("sound/chars/rancor/chomp.wav"));
				if (victim->health > 0 && (victim->s.number == 0 || victim->flags & FL_UNDYING) && Q_irand(0, 1))
				{
					Rancor_DropVictim(NPC); // v2.83: tough meat, he lets go
				}
			}
			break;

		case BOTH_ATTACK2:''')
D='g_openworld_druck.inc'
e(D,'''	bool OWDR_BossKommt(gentity_t* pl)
	{
		const owdr_takt_t& t = OWDR_T();
		vec3_t ort;
		if (t.fest)''','''	// v2.83 a beast needs room: a spot where its body fits, far from the player
	bool OWDR_Bestienplatz(const gentity_t* pl, vec3_t ort)
	{
		static const vec3_t mi = { -62, -62, 0 }, ma = { 62, 62, 128 };
		float best = -1.0f;
		for (int i = 0; i < ow_num_spots; i++)
		{
			const float d = Distance(ow_spots[i], pl->currentOrigin);
			if (d < 420.0f || d > 1900.0f || owl_adist[i] < 0 || fabs(ow_spots[i][2] - pl->currentOrigin[2]) > 260.0f)
			{
				continue;
			}
			const vec3_t p = { ow_spots[i][0], ow_spots[i][1], ow_spots[i][2] + 6.0f };
			trace_t tr;
			gi.trace(&tr, p, mi, ma, p, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
			const float w = 1000.0f - fabs(d - 900.0f) + Q_irand(0, 200);
			if (!tr.startsolid && !tr.allsolid && w > best)
			{
				best = w;
				VectorCopy(p, ort);
			}
		}
		return best >= 0.0f;
	}

	bool OWDR_BossKommt(gentity_t* pl)
	{
		const owdr_takt_t& t = OWDR_T();
		vec3_t ort;
		std::string boss = OWDR_Liste(t.feld[0]);
		const bool bestie = boss.compare(0, 6, "rancor") == 0;
		if (bestie && !OWDR_Bestienplatz(pl, ort))
		{
			gi.Printf("[Druck] kein Platz fuer die Bestie\\n");
			const size_t p = boss.find('|');
			boss = p == std::string::npos ? OWDR_D().feinde : boss.substr(p + 1);
			OWDR_Herkunft(pl, false, ort);
		}
		else if (bestie)
		{
		}
		else if (t.fest)''')
e(D,'gentity_t* e = OWL_SpawnOne(OWDR_Liste(t.feld[0]).c_str(), 0, OW_GEGNER','gentity_t* e = OWL_SpawnOne(boss.c_str(), 0, OW_GEGNER')
e(D,'''		dr.phase = DP_ENDE;
		dr.um = level.time + 2500;
	}''','''		dr.phase = DP_ENDE;
		dr.um = level.time + 2500;
		OWLG_EinsatzEnde(); // v2.83 bets and finds
	}''')
e(D,'''	if (dr.phase == DP_AUS || dr.phase == DP_WARTET || dr.phase == DP_ENDE)
	{
		return;
	}
''','''	if (dr.phase == DP_AUS || dr.phase == DP_WARTET || dr.phase == DP_ENDE)
	{
		return;
	}
	OWLG_Gefallen(); // v2.83
''')
e(D,'int OWQ_WertVon(const char* quest);\n','int OWQ_WertVon(const char* quest);\nvoid OWLG_EinsatzEnde(); // v2.83 g_openworld_legenden.inc\nvoid OWLG_Gefallen();\n')
# ---- Dinge an Bord
X='g_openworld_galaxisleben.inc'
s=open(G+X,encoding='latin-1').read()
m=re.search(r'enum\s*\{[^}]*OWGX_ZELLE[^}]*\}',s); assert m; s=s.replace(m.group(0),m.group(0).replace('OWGX_ZELLE','OWGX_ZELLE, OWGX_CHRONIK, OWGX_BUCHT'))
s=s.replace('''		if (!OWGX_KarteTaugt())
		{
			return;
		}
		vec3_t ort;''','''		if (!Q_stricmp(level.mapname, "yt2000e")) // v2.83: the chronicle on the wall of the lounge, the kit of the sick bay
		{
			static const float an[][2] = { { -330, -540 }, { -330, -820 }, { -230, -600 }, { -60, -620 }, { 0, -900 }, { -60, -760 }, { 170, -640 }, { 340, -900 }, { -560, -420 }, { 540, -260 } };
			vec3_t da;
			float blick;
			for (const auto& a : an)
			{
				const vec3_t p = { a[0], a[1], 26.0f };
				vec3_t boden;
				if (OW_SpotFits(p) && OW_DropToFloor(p, boden) && OWGX_Wand(boden, 62.0f, 74.0f, da, blick))
				{
					OWGX_Neu(OWGX_CHRONIK, "ow/brett", da, blick);
					break;
				}
			}
			const vec3_t p = { -88.0f, -155.0f, 26.0f };
			vec3_t boden;
			if (OW_DropToFloor(p, boden))
			{
				boden[2] += ow_mins[2];
				OWGX_Neu(OWGX_BUCHT, "ow/buendel", boden, 0.0f);
			}
			OW_Debug("[Galaxis] an Bord %d Dinge", owgx_nd);
			return;
		}
		if (!OWGX_KarteTaugt())
		{
			return;
		}
		vec3_t ort;''')
s=s.replace('return o.art == OWGX_BRETT ? "Auftragsbrett" : "Lockeres Gitter";','return o.art == OWGX_CHRONIK ? "Chronik" : o.art == OWGX_BUCHT ? "Krankenbucht" : o.art == OWGX_BRETT ? "Auftragsbrett" : "Lockeres Gitter";')
s=s.replace('''		if (o.art == OWGX_BRETT)
		{
			if (OWCR_Kampf(pl))''','''		if (o.art == OWGX_CHRONIK || o.art == OWGX_BUCHT)
		{
			OW_HoloObjekt(o.art == OWGX_CHRONIK ? "crew_chronik" : "crew_bucht", OWGX_Name(o));
			return;
		}
		if (o.art == OWGX_BRETT)
		{
			if (OWCR_Kampf(pl))''')
s=s.replace('o.art == OWGX_BRETT ? "Auftraege ansehen"','o.art == OWGX_CHRONIK ? "lesen, was ihr erlebt habt" : o.art == OWGX_BUCHT ? "wer hier liegt, und Hilfe fuer dich" : o.art == OWGX_BRETT ? "Auftraege ansehen"')
s=s.replace('const int hell = d < weit ? o.art == OWGX_BRETT','const int hell = d < weit ? o.art == OWGX_BRETT || o.art == OWGX_CHRONIK')
s=s.replace(': o.art == OWGX_BRETT ? 80 |',': o.art == OWGX_BRETT || o.art == OWGX_BUCHT ? 80 |')
for t in ('OWGX_CHRONIK, "ow/brett"','"Krankenbucht" :','"crew_bucht"','wer hier liegt','|| o.art == OWGX_BUCHT ? 80'): assert t in s,t
open(G+X,'w',encoding='latin-1').write(s)
