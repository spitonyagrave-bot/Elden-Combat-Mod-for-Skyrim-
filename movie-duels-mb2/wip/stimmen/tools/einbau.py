# v2.72s: baut die Stimmen je Satz in openworld-u8.patch ein (nur Dateien, die der Patch neu anlegt; Zeilenzahlen werden angepasst)
import sys,re
p=sys.argv[1]; L=open(p,encoding='latin-1',newline='').read().split('\n')
def bereich(name):
    s=next(i for i,l in enumerate(L) if l.startswith(f'diff --git a/code/game/{name} '))
    h=next(i for i in range(s,s+9) if L[i].startswith('@@ -0,0 +1,'))
    n=int(re.match(r'@@ -0,0 \+1,(\d+) @@',L[h])[1]); return h,h+1,h+1+n
def ersetze(name,alt,neu):
    h,a,e=bereich(name); A=['+'+x for x in alt.strip('\n').split('\n')]; N=['+'+x for x in neu.strip('\n').split('\n')]
    tr=[i for i in range(a,e-len(A)+1) if [x.rstrip('\r') for x in L[i:i+len(A)]]==A]
    assert len(tr)==1,(name,len(tr),alt[:80]); i=tr[0]
    L[i:i+len(A)]=N; L[h]='@@ -0,0 +1,%d @@'%(e-a+len(N)-len(A))
G='g_openworld_gespraech.inc'; H='g_openworld_holo.inc'; D='g_openworld_dialog.cpp'; C='g_openworld_crew.inc'; T='g_openworld_gedanken.inc'
# ---- die Stimme selbst
ersetze(H,'// a new dialogue screen: its spoken line, sound/ow_stimme/<dialog>_<knoten>.mp3','''
// ---------------- v2.72s: a voice for every line (Joel 24.12.) ----------------
// Any line said over a head, thought, said by the crew or in a dialogue box is looked up by its own text:
//   sound/ow_stimme/t/KEY.mp3      KEY = FNV-1a over the first 90 characters, as in wip/stimmen/liste.py
//   KEY_m.mp3 and KEY_w.mp3        the same line for a man and for a woman. No file: the text alone, as before
// Played through cgame on purpose: G_SoundIndex would use up one of the few sound slots of the map for every line.
// Files are 64 kbit/s, so the length is known from the size. Off: ow_stimmen 0
namespace
{
	bool OWST_Frau(const gentity_t* e)
	{
		static const char* wort[] = { "fem", "_f1", "_f2", "_f3", "_f4", "_f_", "JediF", "frau", "schmugglerin", "tanz", "2ndsister", "7thsister", "9thsister",
			"mothma", "leia", "padme", "ahsoka", "shaak", "luminara", "barriss", "ventress", "bokatan", "bo_katan" };
		for (const char* w : wort)
		{
			if (e->NPC_type && Q_stristr(e->NPC_type, w))
			{
				return true;
			}
		}
		return false;
	}

	int OWST_Laenge(const char* path) // ms, 0 = no such file
	{
		fileHandle_t f = 0;
		const int len = gi.FS_FOpenFile(path, &f, FS_READ);
		if (f)
		{
			gi.FS_FCloseFile(f);
		}
		return len > 0 ? len / 8 : 0;
	}
}

// the recording of this line for this figure. Returns its length in ms, 0 = none
int OWST_Such(const int n, const char* text, char* path, const int size)
{
	if (n < MAX_CLIENTS || n >= MAX_GENTITIES || !g_entities[n].inuse || !text || !text[0] || !gi.cvar("ow_stimmen", "1", CVAR_ARCHIVE)->integer)
	{
		return 0;
	}
	unsigned int h = 0x811c9dc5u;
	for (int i = 0; text[i] && i < 90; i++)
	{
		h = (h ^ static_cast<unsigned char>(text[i])) * 0x01000193u;
	}
	Com_sprintf(path, size, "sound/ow_stimme/t/%08x_%c.mp3", h, OWST_Frau(&g_entities[n]) ? 'w' : 'm');
	int ms = OWST_Laenge(path);
	if (!ms)
	{
		Com_sprintf(path, size, "sound/ow_stimme/t/%08x.mp3", h);
		ms = OWST_Laenge(path);
	}
	return ms;
}

int owst_bis = 0; // the last voice is over then

int OWST_Sprich(const int n, const char* text)
{
	char path[MAX_QPATH];
	const int ms = OWST_Such(n, text, path, sizeof path);
	if (ms)
	{
		cgi_S_StartSound(nullptr, n, CHAN_VOICE, cgi_S_RegisterSound(path));
		owst_bis = level.time + ms;
	}
	return ms;
}

// a new dialogue screen: its spoken line, sound/ow_stimme/<dialog>_<knoten>.mp3''')
# ---- Dialogbox: der Satz, wie er in der Datei steht (vor dem Einsetzen von $...)
ersetze(D,'''		OWR_DialogKnoten(); // v2.52: fresh next steps ($haken1..3, wert haken1..3) before text and answers are built''','''		char roh[96]; // v2.72s: the line as it stands in the file, for its voice
		Q_strncpyz(roh, owd_said, sizeof roh);
		OWR_DialogKnoten(); // v2.52: fresh next steps ($haken1..3, wert haken1..3) before text and answers are built''')
ersetze(D,'''		OW_HoloOnNode(owd_dialog, owd_nodes[node].name, owd_npc); // Prototyp: spoken line, if a sound file exists''','''		if (!OWST_Sprich(owd_npc, roh))
		{
			OW_HoloOnNode(owd_dialog, owd_nodes[node].name, owd_npc); // Prototyp: spoken line, if a sound file exists
		}''')
ersetze(D,'''				Q_strncpyz(owd_said, nein, sizeof owd_said);
				OWD_SplitSpeakers();''','''				Q_strncpyz(owd_said, nein, sizeof owd_said);
				OWST_Sprich(owd_npc, owd_said);
				OWD_SplitSpeakers();''')
ersetze(D,'void OW_HoloOnNode(int dialog, const char* node, int npc);','''void OW_HoloOnNode(int dialog, const char* node, int npc);
int OWST_Sprich(int n, const char* text); // v2.72s g_openworld_holo.inc''')
# ---- ueber den Koepfen, Gruppenbox, Gedanken
ersetze(G,'int OWGE_Stufe(); // g_openworld_gesicht.inc','''int OWGE_Stufe(); // g_openworld_gesicht.inc
int OWST_Such(int n, const char* text, char* path, int size); // v2.72s voices, g_openworld_holo.inc
int OWST_Sprich(int n, const char* text);
extern int owst_bis;''')
ersetze(G,'''		b.gedanke = false;
		Q_strncpyz(b.text, text, sizeof b.text);
	}''','''		b.gedanke = false;
		Q_strncpyz(b.text, text, sizeof b.text);
		const int ms = OWST_Sprich(n, text); // v2.72s: the text stays as long as the voice
		b.bis = ms && b.bis < ab + ms + 500 ? ab + ms + 500 : b.bis;
	}''')
ersetze(G,'''		const int d = OWSD_Dauer(t.text[l.zeile]);
		if (l.n > 2)
		{
			OWSD_Box(l, l.ent[w], t.text[l.zeile], d);''','''		int d = OWSD_Dauer(t.text[l.zeile]);
		char ton[MAX_QPATH];
		const int ms = OWST_Such(l.ent[w], t.text[l.zeile], ton, sizeof ton);
		d = ms ? ms + 350 : d; // v2.72s: with a voice the other one answers when it is over
		if (l.n > 2)
		{
			OWST_Sprich(l.ent[w], t.text[l.zeile]);
			OWSD_Box(l, l.ent[w], t.text[l.zeile], d);''')
# ---- Gedanke im Gespraech: hoerbar, sobald er zu sehen ist
ersetze(T,'''	owgd_letzt = level.time;
	if (level.time < owgd_next)''','''	owgd_letzt = level.time;
	owst_bis = owst_bis > level.time + 60000 ? 0 : owst_bis; // a new map
	if (owgd_ton >= 0 && level.time >= owgd_ab && level.time >= owst_bis) // v2.72s: the thought behind the words, when he has finished speaking
	{
		if (owgd_text[0] && level.time < owgd_bis && OW_DialogOffen())
		{
			OWST_Sprich(owgd_ton, owgd_text);
		}
		owgd_ton = -1;
	}
	if (level.time < owgd_next)''')
ersetze(T,'''	int owgd_ab = 0, owgd_bis = 0;''','''	int owgd_ab = 0, owgd_bis = 0;
	int owgd_ton = -1; // v2.72s: his thought still has to be heard''')
ersetze(T,'''		owgd_bis = owgd_ab + 9000;
	}
}''','''		owgd_bis = owgd_ab + 9000;
		owgd_ton = npc;
	}
}''')
# ---- Crew
ersetze(C,'const char* OWCR_DialogName(int ent);','''const char* OWCR_DialogName(int ent);
int OWST_Sprich(int n, const char* text); // v2.72s voices, g_openworld_holo.inc''')
ersetze(C,'''	int owcr_antwort_um = 0;''','''	int owcr_antwort_um = 0;
	int owcr_antwort_ent = -1; // v2.72s: who says it, for the voice
	char owcr_antwort_roh[96] = { 0 };''')
ersetze(C,'''	const char* OWCR_IlaWort()
	{
		return OWSch_Licht() ? "ila" : "ilad";
	}''','''	const char* OWCR_IlaWort()
	{
		return OWSch_Licht() ? "ila" : "ilad";
	}

	int OWCR_StimmeVon(const char* wer) // v2.72s
	{
		const int k = OWCR_Idx(wer);
		const gentity_t* e = !Q_stricmpn(wer, "ila", 3) ? OWSch_Ent() : k >= 0 ? OWCR_Ent(k) : nullptr;
		return e ? e->s.number : -1;
	}''')
ersetze(C,'''			owcr_antwort_um = level.time + 4500;''','''			owcr_antwort_um = level.time + 4500;
			owcr_antwort_ent = OWCR_StimmeVon(zu);
			Q_strncpyz(owcr_antwort_roh, q, sizeof owcr_antwort_roh);''')
ersetze(C,'''		OW_Holonetz(va("^5%s:^7 \\"%s\\"", OWCR_Name(von), text));
		return true;''','''		const int ms = OWST_Sprich(OWCR_StimmeVon(von), text); // v2.72s
		owcr_antwort_um = antwort && ms ? level.time + ms + 400 : owcr_antwort_um;
		OW_Holonetz(va("^5%s:^7 \\"%s\\"", OWCR_Name(von), text));
		return true;''')
ersetze(C,'''		OW_Holonetz(owcr_antwort);''','''		OW_Holonetz(owcr_antwort);
		OWST_Sprich(owcr_antwort_ent, owcr_antwort_roh);''')
open(p,'w',encoding='latin-1',newline='').write('\n'.join(L))
