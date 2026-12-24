# v2.72s Teil 2: Aliens sprechen ihre eigene Sprache. Nach einbau.py laufen lassen.
import sys,os,re
q=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'einbau.py')).read().split('# ---- die Stimme selbst')[0]; exec(q)
ersetze(H,'''	int OWST_Laenge(const char* path) // ms, 0 = no such file''','''	// Aliens (Joel 24.12.): the text stays German, the voice is one of a few recordings in their own tongue.
	// sound/ow_stimme/alien/ART_K_N.mp3   K = kurz, mittel, lang by the length of the text, N = 1..4 by the text: a line always sounds the same
	const char* OWST_Alien(const gentity_t* e)
	{
		static const char* art[][2] = { { "rodian", "rodian" }, { "trando", "trando" }, { "jawa", "jawa" }, { "weequay", "huttisch" }, { "gran", "huttisch" },
			{ "ithorian", "tief" }, { "aqualish", "tief" }, { "ugnaught", "jawa" }, { "sullustan", "rodian" }, { "bith", "rodian" } };
		if (!e->NPC_type || (e->fullName && Q_stristr(e->fullName, "Zamba")) || Q_stristr(e->NPC_type, "grand"))
		{
			return nullptr; // the crew has voices of its own
		}
		for (const auto& a : art)
		{
			if (Q_stristr(e->NPC_type, a[0]))
			{
				return a[1];
			}
		}
		return nullptr;
	}

	int OWST_Laenge(const char* path) // ms, 0 = no such file''')
ersetze(H,'''	Com_sprintf(path, size, "sound/ow_stimme/t/%08x_%c.mp3", h, OWST_Frau(&g_entities[n]) ? 'w' : 'm');''','''	if (const char* art = OWST_Alien(&g_entities[n]))
	{
		const int l = static_cast<int>(strlen(text));
		Com_sprintf(path, size, "sound/ow_stimme/alien/%s_%s_%u.mp3", art, l < 25 ? "kurz" : l < 60 ? "mittel" : "lang", h % 4 + 1);
		if (const int ms = OWST_Laenge(path))
		{
			return ms;
		}
	}
	Com_sprintf(path, size, "sound/ow_stimme/t/%08x_%c.mp3", h, OWST_Frau(&g_entities[n]) ? 'w' : 'm');''')
open(p,'w',encoding='latin-1',newline='').write('\n'.join(L))
