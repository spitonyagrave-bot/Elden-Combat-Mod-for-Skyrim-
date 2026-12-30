// ======================================================================
// v2.79 RUESTUNG IN KOERPERTEILEN (Joel, M80 and M81: "ein inquisitor helm geht auf den koerper von luke").
// Included by g_openworld_werkbank.inc. Data: openworld/ruestungen.txt. Page 5 of the workbench.
//
// - A set is a model of the game taken apart: head, shoulders, torso, arms, legs, back. Every part is found, worn and saved for itself.
// - A worn part is a model of its own (the donor, everything but this group of surfaces switched off) that moves with the player's
//   bones. It exists only while the picture is drawn: hits, saved games and the weapon in his hand never see it.
// - The player's own surfaces of this group are switched off for the picture and back on behind it, like the head in the first person.
// - The groups come from the names of the surfaces, so every model that is installed can be a donor.
// - A donor with another animation file gets a copy of its mesh that points to the file of the player (models/players/ow_rt).
// Saved: wb_1_SET .. wb_6_SET like every piece of the crate, wm_XXXXX_1..6 = what this figure wears, rt_aus, rt_helm_aus = only the values.
// ======================================================================

#include <string>
#include <vector>

namespace
{
	constexpr int OWRT_SAETZE = 48, OWRT_TEILE = 6;
	const char* const owrt_teilwort[OWRT_TEILE] = { "kopf", "schulter", "torso", "arme", "beine", "umhang" };
	const char* const owrt_teilname[OWRT_TEILE] = { "Helm", "Schultern", "Brust", "Arme", "Beine", "Ruecken" };
	const char* const owrt_familie[3] = { "jedi", "sith", "jagd" };
	constexpr float OWRT_LANG = 53.5f;
	enum { OWRT_JETPACK = 1, OWRT_FLAMME = 2, OWRT_HAKEN = 4 };
	struct owrt_bonus_t { short was[3], wert[3]; int zahl; }; // was: a value of the workbench, from 100 on an effect of lohn.txt
	struct owrt_satz_t
	{
		char key[24], name[40], text[180], quelle[160], npc[160];
		char modell[48], haut[32];
		char flaechen[400];        // " name=2 name=-2 ": surfaces of this model that the words sort wrong
		bool auf;                  // the head part sits on his own head, a mask or an open helmet
		int familie, teile, extra; // teile: bits, what the data offers
		int zu;                    // bits: the parts that close the shoulder without a sleeve below them
		int da;                    // -1 not looked at yet, else the bits the installed model really has
		owrt_bonus_t drei, voll;
	};
	owrt_satz_t owrt_satz[OWRT_SAETZE];
	int owrt_n = 0;

	// ---- a mesh file: its surfaces, sorted by the part of the body ----
	struct owrt_flaeche_t { char name[64]; int teil; bool aus, ansatz; short stumpf; float hoch, breit; }; // hoch: the highest point in the mesh, breit: how far it goes to the side at the shoulder
	struct owrt_modell_t
	{
		char datei[MAX_QPATH], anim[MAX_QPATH];
		int knochen, laenge;
		std::vector<owrt_flaeche_t> f;
	};
	std::vector<owrt_modell_t*> owrt_modelle;

	bool OWRT_Wort(const char* n, const char* const* w)
	{
		for (; *w; w++)
		{
			if (strstr(n, *w))
			{
				return true;
			}
		}
		return false;
	}

	bool OWRT_Ansatz(const char* n) // l_shoulder, torsoa_r_shoulder, l_shoulder_tcw: the upper end of the sleeve, no armour. It belongs to the shirt
	{
		const int lang = static_cast<int>(strlen(n));
		return lang >= 10 && (!strcmp(n + lang - 10, "l_shoulder") || !strcmp(n + lang - 10, "r_shoulder") || !strncmp(n + 1, "_shoulder_tcw", 13));
	}

	int OWRT_Gruppe(const char* n) // -1 = nothing of its own to say, the parent decides. -2 = no real surface
	{
		static const char* const umhang[] = { "cape", "cloak", "robe", "mantle", "poncho", "jetpack", "jet_pack", "backpack", "wings", nullptr };
		static const char* const schulter[] = { "shoulder", "shoulda", "shldr", "pauldron", "spaulder", "torso_pads", nullptr };
		static const char* const kopf[] = { "helm", "hair", "horn", "eyes", "eye_", "face", "mouth", "teeth", "visor", "antenna", "goggle", "mask", "tongue", "lekku", "beard", "brow", "tentacle", nullptr };
		static const char* const arme[] = { "gaunt", "glove", "elbow", "forearm", "wrist", "vambrace", "bracer", "finger", "hand", nullptr };
		static const char* const beine[] = { "leg", "foot", "feet", "boot", "knee", "thigh", "holster", "belt", "skirt", "calf", "shin", "pouch", "kama", "tunic", nullptr };
		static const char* const torso[] = { "torso", "chest", "armor", "armour", "neck", "collar", nullptr };
		const int lang = static_cast<int>(strlen(n));
		if (n[0] == '*' || strstr(n, "_cap_") || (lang > 4 && !strcmp(n + lang - 4, "_off")))
		{
			return -2;
		}
		if (!strncmp(n, "head", 4) || strstr(n, "_head_"))
		{
			return 0;
		}
		if (!strcmp(n, "l_pad") || !strcmp(n, "r_pad") || !strcmp(n, "robe_shoulders"))
		{
			return 1;
		}
		if (OWRT_Ansatz(n))
		{
			return 2;
		}
		if (OWRT_Wort(n, umhang) || (strstr(n, "hood") && strncmp(n, "hood_h", 6)))
		{
			return 5;
		}
		if (OWRT_Wort(n, schulter))
		{
			return 1;
		}
		if ((n[0] == 'l' || n[0] == 'r') && (!strncmp(n + 1, "_arm", 4) || !strncmp(n + 1, "_hand", 5)))
		{
			return 3;
		}
		if (!strncmp(n, "torso", 5))
		{
			return 2;
		}
		if (!strncmp(n, "hips", 4))
		{
			return 4;
		}
		return OWRT_Wort(n, kopf) ? 0 : OWRT_Wort(n, arme) ? 3 : OWRT_Wort(n, beine) ? 4 : OWRT_Wort(n, torso) ? 2 : -1;
	}

	const owrt_modell_t* OWRT_Modell(const char* pfad)
	{
		char datei[MAX_QPATH];
		Q_strncpyz(datei, pfad, sizeof datei);
		if (!strstr(datei, ".glm"))
		{
			Q_strcat(datei, sizeof datei, ".glm");
		}
		for (const owrt_modell_t* m : owrt_modelle)
		{
			if (!Q_stricmp(m->datei, datei))
			{
				return m->f.empty() ? nullptr : m;
			}
		}
		owrt_modell_t* m = new owrt_modell_t;
		owrt_modelle.push_back(m);
		Q_strncpyz(m->datei, datei, sizeof m->datei);
		m->anim[0] = 0;
		m->knochen = m->laenge = 0;
		byte* d = nullptr;
		const int len = gi.FS_ReadFile(datei, reinterpret_cast<void**>(&d));
		if (!d)
		{
			return nullptr;
		}
		const auto zahl = [&](const int o)
		{
			int v = 0;
			if (o >= 0 && o + 4 <= len)
			{
				memcpy(&v, d + o, 4);
			}
			return v;
		};
		const int n = len > 164 && !memcmp(d, "2LGM", 4) ? zahl(152) : 0;
		if (n > 0 && n < 1000)
		{
			std::vector<int> eltern;
			Q_strncpyz(m->anim, reinterpret_cast<const char*>(d) + 72, sizeof m->anim);
			m->knochen = zahl(140);
			m->laenge = len;
			for (int i = 0; i < n; i++)
			{
				const int o = 164 + zahl(164 + i * 4);
				if (o < 164 || o + 140 > len)
				{
					m->f.clear();
					break;
				}
				owrt_flaeche_t f;
				Q_strncpyz(f.name, reinterpret_cast<const char*>(d) + o, sizeof f.name);
				Q_strlwr(f.name);
				f.aus = (zahl(o + 64) & 2) != 0;
				f.teil = OWRT_Gruppe(f.name);
				f.ansatz = OWRT_Ansatz(f.name);
				f.stumpf = -1; // the engine cuts "_off" from the names: an empty "hips_off" is then found instead of the real "hips"
				for (size_t k = 0; k < m->f.size() && f.stumpf < 0; k++)
				{
					const size_t l = strlen(f.name);
					f.stumpf = !strncmp(m->f[k].name, f.name, l) && (!m->f[k].name[l] || !strcmp(m->f[k].name + l, "_off")) ? static_cast<short>(k) : f.stumpf;
				}
				f.hoch = -999;
				f.breit = 0;
				m->f.push_back(f);
				eltern.push_back(zahl(o + 132));
			}
			for (size_t i = 0, l = zahl(148) + 4; i < m->f.size() && l + 4 * m->f.size() < static_cast<size_t>(len); i++) // the first level of detail
			{
				const int o = static_cast<int>(l) + zahl(static_cast<int>(l + 4 * i));
				if (o < 0 || o + 40 > len)
				{
					break;
				}
				const int nr = zahl(o + 4), punkte = zahl(o + 12), v = o + zahl(o + 16);
				if (nr < 0 || nr >= static_cast<int>(m->f.size()) || punkte < 0 || punkte > 100000 || v < 0 || v + punkte * 32 > len)
				{
					break;
				}
				for (int k = 0; k < punkte; k++)
				{
					float w[3];
					memcpy(w, d + v + k * 32 + 12, sizeof w);
					m->f[nr].hoch = w[2] > m->f[nr].hoch ? w[2] : m->f[nr].hoch;
					m->f[nr].breit = w[2] > 49 && w[2] < 56 && fabsf(w[0]) > m->f[nr].breit ? fabsf(w[0]) : m->f[nr].breit;
				}
			}
			for (size_t i = 0; i < m->f.size(); i++)
			{
				for (int e = eltern[i], halt = 0; m->f[i].teil == -1 && halt < 40; halt++)
				{
					if (e < 0 || e >= static_cast<int>(m->f.size()))
					{
						m->f[i].teil = 2; // the root is the chest
						break;
					}
					m->f[i].teil = m->f[e].teil == -2 ? -1 : m->f[e].teil;
					e = eltern[e];
				}
				m->f[i].teil = m->f[i].teil == -1 ? 2 : m->f[i].teil;
			}
		}
		gi.FS_FreeFile(d);
		return m->f.empty() ? nullptr : m;
	}

	// ---- the data ----
	void OWRT_BonusLesen(const char* p, owrt_bonus_t& b)
	{
		b.zahl = 0;
		char w[24];
		int wert = 0;
		for (int len = 0; b.zahl < 3 && sscanf(p, "%23s %d %n", w, &wert, &len) >= 2 && len > 0; p += len, len = 0)
		{
			int was = OWLO_Was(w);
			was = was >= 0 ? was + 100 : -1;
			for (int k = 0; k < WBB_ANZAHL; k++)
			{
				was = !Q_stricmp(w, owwb_bonus_wort[k]) ? k : was;
			}
			if (was >= 0)
			{
				b.was[b.zahl] = static_cast<short>(was);
				b.wert[b.zahl++] = static_cast<short>(wert);
			}
		}
	}

	void OWRT_BonusText(const owrt_bonus_t& b, char* out, const int size)
	{
		out[0] = 0;
		for (int i = 0; i < b.zahl; i++)
		{
			Q_strcat(out, size, out[0] ? " " : "");
			Q_strcat(out, size, b.was[i] >= 100 ? va(owlo_was[b.was[i] - 100].satz, b.wert[i]) : va("%s.", va(owwb_bonus_text[b.was[i]], b.wert[i])));
		}
	}

	// satz KEY | Name | jedi|sith|jagd | modell:haut, modell:haut | kopf torso ... | Werte je Teil | ab drei Teilen | vollstaendig | NPC NPC | Quelle | Satz [| jetpack flamme haken]
	void OWRT_Lies()
	{
		owrt_n = 0;
		char* buf = nullptr;
		if (gi.FS_ReadFile("openworld/ruestungen.txt", reinterpret_cast<void**>(&buf)) <= 0 || !buf)
		{
			return;
		}
		for (const char* p = buf; *p;)
		{
			char z[1400];
			int l = 0;
			for (; *p && *p != '\n'; p++)
			{
				if (*p != '\r' && l < static_cast<int>(sizeof z) - 1)
				{
					z[l++] = *p;
				}
			}
			z[l] = 0;
			p += *p ? 1 : 0;
			if (!Q_stricmpn(z, "flaeche ", 8)) // flaeche KEY [aufgesetzt] name=torso name=aus: right below its satz
			{
				char w[80];
				int len = 0;
				const char* q = z + 8;
				if (sscanf(q, "%79s%n", w, &len) != 1 || !owrt_n || Q_stricmp(owrt_satz[owrt_n - 1].key, w))
				{
					gi.Printf(S_COLOR_YELLOW "[Ruestung] Zeile nicht verstanden: %s\n", z);
					continue;
				}
				owrt_satz_t& s = owrt_satz[owrt_n - 1];
				Q_strncpyz(s.flaechen, " ", sizeof s.flaechen);
				for (q += len, len = 0; sscanf(q, "%79s%n", w, &len) == 1 && len > 0; q += len, len = 0)
				{
					char* g = strchr(w, '=');
					s.auf = s.auf || !Q_stricmp(w, "aufgesetzt");
					if (g)
					{
						*g++ = 0;
						int teil = -2;
						for (int i = 0; i < OWRT_TEILE; i++)
						{
							teil = !Q_stricmp(g, owrt_teilwort[i]) ? i : teil;
						}
						Q_strcat(s.flaechen, sizeof s.flaechen, va("%s=%d ", Q_strlwr(w), teil));
					}
				}
				continue;
			}
			if (Q_stricmpn(z, "satz ", 5))
			{
				continue;
			}
			char* t[12] = { z + 5 };
			int n = 1;
			for (char* c = z + 5; *c; c++)
			{
				if (*c == '|' && n < 12)
				{
					*c = 0;
					t[n++] = c + 1;
				}
			}
			for (int i = 0; i < n; i++)
			{
				while (*t[i] == ' ')
				{
					t[i]++;
				}
				for (int e = static_cast<int>(strlen(t[i])) - 1; e >= 0 && t[i][e] == ' '; e--)
				{
					t[i][e] = 0;
				}
			}
			if (n < 11 || owrt_n >= OWRT_SAETZE)
			{
				gi.Printf(S_COLOR_YELLOW "[Ruestung] Zeile nicht verstanden: %s\n", z + 5);
				continue;
			}
			owrt_satz_t& s = owrt_satz[owrt_n];
			memset(&s, 0, sizeof s);
			Q_strncpyz(s.key, t[0], sizeof s.key);
			Q_strncpyz(s.name, t[1], sizeof s.name);
			for (int f = 0; f < 3; f++)
			{
				s.familie = !Q_stricmp(t[2], owrt_familie[f]) ? f : s.familie;
			}
			for (char* q = strtok(t[3], ", "); q && !s.modell[0]; q = strtok(nullptr, ", ")) // the first model that is installed
			{
				char* d = strchr(q, ':');
				if (d)
				{
					*d = 0;
				}
				const char* haut = d ? d + 1 : "default";
				for (char* c = d ? d + 1 : nullptr; c && *c; c++)
				{
					*c = *c == '+' ? '|' : *c; // the parts of the character menu: head_a1+torso_b1+lower_c1
				}
				if (OWWB_DateiDa(va("models/players/%s/model.glm", q)) && OWWB_HautDa(q, haut))
				{
					Q_strncpyz(s.modell, q, sizeof s.modell);
					Q_strncpyz(s.haut, haut, sizeof s.haut);
				}
			}
			for (int i = 0; i < OWRT_TEILE; i++)
			{
				s.teile |= OWWB_InListe(va(" %s ", t[4]), owrt_teilwort[i]) ? 1 << i : 0;
			}
			OWRT_BonusLesen(t[6], s.drei);
			OWRT_BonusLesen(t[7], s.voll);
			Com_sprintf(s.npc, sizeof s.npc, " %s ", t[8]);
			Q_strncpyz(s.quelle, t[9], sizeof s.quelle);
			Q_strncpyz(s.text, t[10], sizeof s.text);
			s.extra = n < 12 ? 0 : (strstr(t[11], "jetpack") ? OWRT_JETPACK : 0) | (strstr(t[11], "flamme") ? OWRT_FLAMME : 0) | (strstr(t[11], "haken") ? OWRT_HAKEN : 0);
			s.da = s.modell[0] ? -1 : 0;
			owrt_bonus_t werte;
			OWRT_BonusLesen(t[5], werte);
			for (int i = 0; i < OWRT_TEILE; i++)
			{
				if (!(s.teile & 1 << i) || owwb_nt >= OWWB_TEILE)
				{
					continue;
				}
				owwb_teil_t& e = owwb_teil[owwb_nt++];
				memset(&e, 0, sizeof e);
				e.art = static_cast<signed char>(WB_RKOPF + i);
				Q_strncpyz(e.key, s.key, sizeof e.key);
				Com_sprintf(e.name, sizeof e.name, "%s: %s", s.name, i == 5 && s.extra & OWRT_JETPACK ? "Jetpack" : owrt_teilname[i]);
				Q_strncpyz(e.text, s.text, sizeof e.text);
				for (int k = 0; k < werte.zahl; k++)
				{
					e.b[werte.was[k] < 100 ? werte.was[k] : 0] += static_cast<signed char>(werte.was[k] < 100 ? werte.wert[k] : 0);
				}
			}
			owrt_n++;
		}
		gi.FS_FreeFile(buf);
	}

	owrt_satz_t* OWRT_Satz(const char* key)
	{
		for (int i = 0; key[0] && i < owrt_n; i++)
		{
			if (!Q_stricmp(owrt_satz[i].key, key))
			{
				return &owrt_satz[i];
			}
		}
		return nullptr;
	}

	int OWRT_TeilVon(const owrt_satz_t& s, const owrt_flaeche_t& f) // the slot of a surface in this set
	{
		if (s.flaechen[0])
		{
			char n[72];
			Com_sprintf(n, sizeof n, " %s=", f.name);
			const char* p = strstr(s.flaechen, n);
			if (p)
			{
				return atoi(p + strlen(n));
			}
		}
		return f.teil;
	}

	const char* OWRT_Haut(const owrt_satz_t& s)
	{
		return strchr(s.haut, '|') ? va("models/players/%s/|%s", s.modell, s.haut) : va("models/players/%s/model_%s.skin", s.modell, s.haut);
	}

	void OWRT_HautAus(const owrt_satz_t& s, std::string& aus) // the surfaces this skin switches off: " name name "
	{
		aus = " ";
		char t[48];
		Q_strncpyz(t, s.haut, sizeof t);
		const bool teile = strchr(t, '|') != nullptr;
		for (char* p = t; p;)
		{
			char* e = strchr(p, '|');
			if (e)
			{
				*e++ = 0;
			}
			char* buf = nullptr;
			if (gi.FS_ReadFile(teile ? va("models/players/%s/%s.skin", s.modell, p) : va("models/players/%s/model_%s.skin", s.modell, p), reinterpret_cast<void**>(&buf)) > 0 && buf)
			{
				for (const char* z = buf; *z;)
				{
					char n[64], b[64];
					n[0] = b[0] = 0;
					if (sscanf(z, " %63[^, \t\r\n] , %63s", n, b) == 2 && !Q_stricmpn(b, "*off", 4))
					{
						aus += Q_strlwr(n);
						aus += " ";
					}
					while (*z && *z != '\n')
					{
						z++;
					}
					z += *z ? 1 : 0;
				}
				gi.FS_FreeFile(buf);
			}
			p = e;
		}
	}

	int OWRT_Da(owrt_satz_t& s) // bits: the parts that exist, once looked up
	{
		if (s.da < 0)
		{
			s.da = 0;
			if (const owrt_modell_t* m = OWRT_Modell(va("models/players/%s/model.glm", s.modell)))
			{
				std::string aus;
				OWRT_HautAus(s, aus);
				float arm = -999, brust = 0;
				for (const owrt_flaeche_t& f : m->f)
				{
					char n[64];
					Q_strncpyz(n, f.name, sizeof n);
					const int teil = OWRT_TeilVon(s, f);
					if (teil < 0 || f.aus || aus.find(va(" %s ", Q_strlwr(n))) != std::string::npos)
					{
						continue;
					}
					s.da |= 1 << teil;
					arm = teil == 3 && f.hoch > arm ? f.hoch : arm;
					brust = teil == 2 && f.breit > brust ? f.breit : brust;
				}
				// long sleeves reach the shoulder themselves. Half sleeves end below: then the shirt has the rest
				s.zu = (arm >= OWRT_LANG ? 1 << 3 : 0) | (brust >= 10.5f || arm < OWRT_LANG ? 1 << 2 : 0);
				s.da &= s.teile;
			}
		}
		return s.da;
	}

	bool OWRT_TeilDa(const int art, const char* key)
	{
		owrt_satz_t* s = OWRT_Satz(key);
		return s && OWRT_Da(*s) & 1 << (art - WB_RKOPF);
	}

	bool OWRT_Art(const int art)
	{
		return art >= WB_RKOPF && art <= WB_RUMHANG;
	}

	// ---- what he wears now ----
	char owrt_an[OWRT_TEILE][24];
	bool owrt_zeigen = true, owrt_helm = true;

	void OWRT_Tragen() // every 0.7 seconds and after each change
	{
		for (int i = 0; i < OWRT_TEILE; i++)
		{
			char k[48];
			OWWB_Angelegt(WB_RKOPF + i, k, sizeof k);
			Q_strncpyz(owrt_an[i], k, sizeof owrt_an[i]);
		}
		owrt_zeigen = !OWS_GetWert("rt_aus");
		owrt_helm = !OWS_GetWert("rt_helm_aus");
	}

	int OWRT_Zahl(const owrt_satz_t& s, const bool besitz) // parts of this set he wears or has
	{
		int n = 0;
		for (int i = 0; i < OWRT_TEILE; i++)
		{
			n += besitz ? OWS_GetWert(OWWB_WertName(WB_RKOPF + i, s.key)) > 0 : !Q_stricmp(owrt_an[i], s.key);
		}
		return n;
	}

	int OWRT_Voll(owrt_satz_t& s)
	{
		int n = 0;
		for (int i = 0; i < OWRT_TEILE; i++)
		{
			n += OWRT_Da(s) >> i & 1;
		}
		return n;
	}

	void OWRT_Dazu(int sum[WBB_ANZAHL], int eigen[OWLO_ANZAHL])
	{
		OWRT_Tragen();
		for (int i = 0; i < OWRT_TEILE; i++)
		{
			int b[WBB_ANZAHL];
			OWWB_Werte(WB_RKOPF + i, owrt_an[i], b);
			for (int k = 0; k < WBB_ANZAHL; k++)
			{
				sum[k] += b[k];
			}
		}
		for (int i = 0; i < owrt_n; i++)
		{
			owrt_satz_t& s = owrt_satz[i];
			const int an = OWRT_Zahl(s, false);
			for (int g = 0; an >= 3 && g < (an >= OWRT_Voll(s) ? 2 : 1); g++)
			{
				const owrt_bonus_t& b = g ? s.voll : s.drei;
				for (int k = 0; k < b.zahl; k++)
				{
					const int w = b.was[k] - 100;
					if (w < 0)
					{
						sum[b.was[k]] += b.wert[k];
					}
					else
					{
						eigen[w] = !owlo_was[w].jeder ? eigen[w] + b.wert[k] : !eigen[w] || b.wert[k] < eigen[w] ? b.wert[k] : eigen[w];
					}
				}
			}
		}
	}

	// ---- the picture ----
	struct owrt_bild_t
	{
		char key[24], spieler[MAX_QPATH];
		CGhoul2Info_v g2;
		int haut;
		bool gut, auf;
		float hoch;
	};
	owrt_bild_t owrt_bild[OWRT_TEILE];
	std::vector<short> owrt_versteckt;
	const owrt_modell_t* owrt_versteckt_von = nullptr;

	bool OWRT_Sichtbar(const CGhoul2Info* g, const owrt_modell_t* m, const int i)
	{
		for (const surfaceInfo_t& e : g->mSlist)
		{
			if (e.surface == i)
			{
				return !(e.offFlags & 2);
			}
		}
		return !m->f[i].aus;
	}

	bool OWRT_Schalten(CGhoul2Info* g, const owrt_modell_t* m, const int i, const bool an)
	{
		if (OWRT_Sichtbar(g, m, i) == an)
		{
			return true;
		}
		const int stumpf = m->f[i].stumpf;
		if (stumpf < 0)
		{
			return gi.G2API_SetSurfaceOnOff(g, m->f[i].name, an ? 0 : 2);
		}
		for (int runde = 0; runde < 2; runde++) // two surfaces with one name: by number. A new entry comes only through the engine
		{
			for (surfaceInfo_t& e : g->mSlist)
			{
				if (e.surface == i || (runde && e.surface == stumpf))
				{
					e.surface = i;
					e.offFlags = an ? e.offFlags & ~2 : e.offFlags | 2;
					return true;
				}
			}
			gi.G2API_SetSurfaceOnOff(g, m->f[i].name, m->f[stumpf].aus ? 0 : 2);
		}
		return false;
	}

	void OWRT_Leeren(owrt_bild_t& b)
	{
		if (b.key[0])
		{
			b.g2.clear();
		}
		b.key[0] = 0;
		b.gut = false;
	}

	// the mesh of the donor for the player's animation file
	const char* OWRT_Datei(const owrt_modell_t* m, const owrt_modell_t* pl, const char* name)
	{
		static char pfad[MAX_QPATH];
		if (!Q_stricmp(m->anim, pl->anim))
		{
			return m->datei;
		}
		Com_sprintf(pfad, sizeof pfad, "models/players/ow_rt/%s_%08x.glm", name, OWWB_Hash(va("%s %d", pl->anim, m->laenge)));
		if (OWWB_DateiDa(pfad))
		{
			return pfad;
		}
		byte* d = nullptr;
		const int len = gi.FS_ReadFile(m->datei, reinterpret_cast<void**>(&d));
		if (!d || len < 164)
		{
			return nullptr;
		}
		memset(d + 72, 0, 64);
		Q_strncpyz(reinterpret_cast<char*>(d) + 72, pl->anim, 64);
		fileHandle_t f = 0;
		gi.FS_FOpenFile(pfad, &f, FS_WRITE);
		if (f)
		{
			gi.FS_Write(d, len, f);
			gi.FS_FCloseFile(f);
		}
		gi.FS_FreeFile(d);
		return f ? pfad : nullptr;
	}

	void OWRT_Bauen(owrt_bild_t& b, const int teil, const char* key, const owrt_modell_t* pl)
	{
		OWRT_Leeren(b);
		Q_strncpyz(b.key, key, sizeof b.key);
		Q_strncpyz(b.spieler, pl->datei, sizeof b.spieler);
		owrt_satz_t* s = OWRT_Satz(key);
		b.auf = s && s->auf && !teil;
		b.hoch = -999;
		const owrt_modell_t* m = s && OWRT_Da(*s) & 1 << teil ? OWRT_Modell(va("models/players/%s/model.glm", s->modell)) : nullptr;
		const char* datei = m && m->knochen == pl->knochen ? OWRT_Datei(m, pl, s->modell) : nullptr;
		if (!datei)
		{
			return;
		}
		if (gi.G2API_InitGhoul2Model(b.g2, datei, 0, NULL_HANDLE, NULL_HANDLE, 0, 0) < 0 || !b.g2.size())
		{
			return;
		}
		b.haut = gi.RE_RegisterSkin(OWRT_Haut(*s));
		if (!b.haut)
		{
			return;
		}
		CGhoul2Info* g = &b.g2[0];
		gi.G2API_SetSkin(g, 0, b.haut);
		std::vector<char> aus(m->f.size(), 0); // what the skin has switched off
		for (const surfaceInfo_t& i : g->mSlist)
		{
			if (i.surface >= 0 && i.surface < static_cast<int>(aus.size()) && i.offFlags & 2)
			{
				aus[i.surface] = 1;
			}
		}
		for (size_t i = 0; i < m->f.size(); i++)
		{
			if (m->f[i].aus || aus[i] || m->f[i].name[0] == '*')
			{
				continue;
			}
			if (OWRT_TeilVon(*s, m->f[i]) == teil)
			{
				b.gut = true;
				b.hoch = m->f[i].hoch > b.hoch ? m->f[i].hoch : b.hoch;
			}
			else
			{
				OWRT_Schalten(g, m, static_cast<int>(i), false);
			}
		}
	}

	// the bones of the player for this part. The list grows only through the engine, its memory is not ours
	bool OWRT_Knochen(CGhoul2Info* zu, const CGhoul2Info* von)
	{
		const size_t n = von->mBlist.size();
		while (zu->mBlist.size() < n)
		{
			const size_t vorher = zu->mBlist.size();
			for (boneInfo_t& b : zu->mBlist)
			{
				b.boneNumber = 0; // the root of every skeleton. The engine reads the name behind this number, so it has to exist
			}
			gi.G2API_GetBoneIndex(zu, "pelvis", qtrue); // another name than the root: a new place
			if (zu->mBlist.size() <= vorher)
			{
				break;
			}
		}
		if (zu->mBlist.size() < n)
		{
			return false;
		}
		for (size_t i = 0; i < zu->mBlist.size(); i++)
		{
			if (i < n)
			{
				zu->mBlist[i] = von->mBlist[i];
			}
			else
			{
				zu->mBlist[i].boneNumber = -1;
				zu->mBlist[i].flags = 0;
			}
		}
		zu->animModelIndexOffset = von->animModelIndexOffset;
		return true;
	}

	const char* OWRT_Soll(const int teil) // what is to be seen in this slot: in the window the part he looks at
	{
		if (owwb_offen && owwb_seite == 5 && owwb_slot == WB_RKOPF + teil && owwb_wahl < owwb_no)
		{
			return owwb_opt[owwb_wahl].key;
		}
		return owrt_zeigen && (teil || owrt_helm) ? owrt_an[teil] : "";
	}
}

// behind the picture: the player has his own body back (cg_ego.inc, OWE_BildEnde)
void OWRT_Zurueck()
{
	const gentity_t* pl = &g_entities[0];
	if (!owrt_versteckt.empty() && owrt_versteckt_von && pl->ghoul2.IsValid() && pl->playerModel >= 0 && pl->ghoul2.size() > pl->playerModel)
	{
		CGhoul2Info* g = const_cast<CGhoul2Info*>(&pl->ghoul2[pl->playerModel]);
		if (OWRT_Modell(g->mFileName) == owrt_versteckt_von)
		{
			for (const short i : owrt_versteckt)
			{
				OWRT_Schalten(g, owrt_versteckt_von, i, true);
			}
		}
	}
	owrt_versteckt.clear();
}

// for each picture of the player. koerper: his body as it is drawn, kopf: false = first person, the helmet would be before the eyes
void OWRT_Zeichnen(gentity_t* pl, const refEntity_t* koerper, const bool kopf)
{
	OWRT_Zurueck();
	bool etwas = false;
	for (int i = 0; i < OWRT_TEILE; i++)
	{
		etwas = etwas || OWRT_Soll(i)[0];
	}
	if (!etwas || !pl->client || !pl->ghoul2.IsValid() || pl->playerModel < 0 || pl->ghoul2.size() <= pl->playerModel || koerper->customShader ||
		pl->client->ps.powerups[PW_CLOAKED] || pl->client->ps.powerups[PW_UNCLOAKING] || pl->client->ps.powerups[PW_DISRUPTION] || pl->client->ps.eFlags & EF_NODRAW)
	{
		return;
	}
	CGhoul2Info* g = &pl->ghoul2[pl->playerModel];
	const owrt_modell_t* m = OWRT_Modell(g->mFileName);
	if (!m)
	{
		return;
	}
	int weg = 0;
	for (int i = 0; i < OWRT_TEILE; i++)
	{
		const char* k = OWRT_Soll(i);
		owrt_bild_t& b = owrt_bild[i];
		if (!k[0] || (!i && !kopf))
		{
			continue;
		}
		if (Q_stricmp(b.key, k) || Q_stricmp(b.spieler, m->datei))
		{
			OWRT_Bauen(b, i, k, m);
		}
		if (!b.gut || !OWRT_Knochen(&b.g2[0], g))
		{
			continue;
		}
		weg |= i || !b.auf ? 1 << i : 0;
		refEntity_t r = *koerper;
		r.ghoul2 = &b.g2;
		r.customSkin = b.haut;
		r.shaderRGBA[0] = r.shaderRGBA[1] = r.shaderRGBA[2] = 255;
		cgi_R_AddRefEntityToScene(&r);
	}
	if (!weg)
	{
		return;
	}
	bool zu = false; // is the shoulder closed by what he wears? If not, the end of his own sleeve stays, or his whole sleeve
	for (int i = 0; i < OWRT_TEILE; i++)
	{
		const owrt_satz_t* st = weg & 1 << i ? OWRT_Satz(OWRT_Soll(i)) : nullptr;
		zu = zu || (st && st->zu & 1 << i);
	}
	// the collar of a few shirts belongs to the helmet. Without that helmet his own shirt stays below
	const bool hals = weg & 1 << 2 && (!(weg & 1) || Q_stricmp(OWRT_Soll(0), OWRT_Soll(2))) && owrt_bild[2].hoch < 57.5f;
	// trousers without the shirt that hangs over them: his own waist (hipsa_torso) closes the gap
	const bool bund = weg & 1 << 4 && Q_stricmp(OWRT_Soll(4), OWRT_Soll(2));
	owrt_versteckt_von = m;
	for (size_t i = 0; i < m->f.size(); i++)
	{
		if ((hals && m->f[i].teil == 2 && !m->f[i].ansatz) || (bund && !strncmp(m->f[i].name, "hips", 4) && strstr(m->f[i].name, "_torso")))
		{
			continue;
		}
		if (m->f[i].ansatz ? !zu : !zu && weg & 1 << 3 && m->f[i].teil == 3 && strstr(m->f[i].name, "_arm") && m->f[i].hoch > owrt_bild[3].hoch + 2.5f)
		{
			continue;
		}
		if (m->f[i].teil >= 0 && (weg & 1 << m->f[i].teil || m->f[i].ansatz) && !m->f[i].aus && OWRT_Sichtbar(g, m, static_cast<int>(i)) && OWRT_Schalten(g, m, static_cast<int>(i), false))
		{
			owrt_versteckt.push_back(static_cast<short>(i));
		}
	}
}

void OWRT_Ende() // new map, end of the game
{
	OWRT_Zurueck();
	for (owrt_bild_t& b : owrt_bild)
	{
		OWRT_Leeren(b);
	}
}

// ---- jet pack, flame thrower and hook come with the parts that carry them
bool OWRT_Kann(const gentity_t* self, const int was)
{
	if (!self || self->s.number || !self->client)
	{
		return false;
	}
	const owrt_satz_t* s = OWRT_Satz(owrt_an[was == OWRT_JETPACK ? 5 : 3]);
	return s && s->extra & was;
}

void OWRT_Geraete(gentity_t* pl)
{
	static bool haken = false;
	if (OWRT_Kann(pl, OWRT_HAKEN))
	{
		haken = haken || !pl->client->ps.inventory[INV_GRAPPLEHOOK];
		pl->client->ps.inventory[INV_GRAPPLEHOOK] = 1;
	}
	else if (haken) // only the one that came with the part
	{
		haken = false;
		pl->client->ps.inventory[INV_GRAPPLEHOOK] = 0;
	}
	// the flames of the jet pack: most bodies have no nozzles, so they come out behind the shoulder blades
	extern qboolean JET_Flying(const gentity_t * self);
	static int naechst = 0;
	if (OWRT_Kann(pl, OWRT_JETPACK) && pl->genericBolt1 == -1 && JET_Flying(pl) && (level.time >= naechst || naechst > level.time + 500))
	{
		naechst = level.time + 50;
		vec3_t w = { 0, pl->client->ps.legsYaw, 0 }, vor, seit, p;
		AngleVectors(w, vor, seit, nullptr);
		for (int i = -1; i < 2; i += 2)
		{
			VectorMA(pl->currentOrigin, -11.0f, vor, p);
			VectorMA(p, 4.0f * i, seit, p);
			VectorMA(p, 0.05f, pl->client->ps.velocity, p);
			p[2] += 12;
			const vec3_t ab = { 0, 0, -1 };
			G_PlayEffect("boba/jet", p, ab);
		}
	}
}

// ---- where the parts come from ----
namespace
{
	bool OWRT_NpcPasst(const char* liste, const char* npc) // one of the words is inside of the name: "boba" fits jb_boba and boba_fett_esb
	{
		char w[32];
		for (int len = 0; sscanf(liste, "%31s%n", w, &len) == 1 && len > 0; liste += len, len = 0)
		{
			if (Q_stristr(npc, w))
			{
				return true;
			}
		}
		return false;
	}

	int OWRT_Seite() // the family he hunts for himself: 0 jedi, 1 sith, 2 bounty hunter
	{
		const gentity_t* pl = &g_entities[0];
		if (!pl->client || !pl->client->ps.weapons[WP_SABER])
		{
			return 2;
		}
		return gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer < -20 ? 1 : 0;
	}
}

// npc "" = any set of this family, else the sets of this figure. familie -1 = whatever fits him. true = he has a new part
bool OWRT_Fund(const int familie, const char* npc, const char* woher)
{
	OWWB_Lies();
	int wahl = -1, teil = 0, n = 0;
	for (int runde = 0; runde < 2 && wahl < 0; runde++)
	{
		for (int i = 0; i < owrt_n; i++)
		{
			owrt_satz_t& s = owrt_satz[i];
			if (npc[0] ? !OWRT_NpcPasst(s.npc, npc) : s.familie != (familie >= 0 ? familie : OWRT_Seite()))
			{
				continue;
			}
			const int hat = OWRT_Zahl(s, true);
			if (!npc[0] && !runde && !hat) // first the sets he has begun
			{
				continue;
			}
			for (int k = 0; k < OWRT_TEILE; k++)
			{
				if (OWRT_Da(s) & 1 << k && !OWWB_Hat(WB_RKOPF + k, s.key) && !Q_irand(0, n++))
				{
					wahl = i;
					teil = k;
				}
			}
		}
		if (npc[0] || (!runde && wahl >= 0 && Q_irand(0, 2) == 0)) // one in three opens a new set
		{
			if (npc[0])
			{
				break;
			}
			wahl = -1;
			n = 0;
		}
	}
	if (wahl < 0)
	{
		return false;
	}
	owrt_satz_t& s = owrt_satz[wahl];
	OWWB_Gib(WB_RKOPF + teil, s.key);
	char name[48], w[100];
	OWWB_Name(WB_RKOPF + teil, s.key, name, sizeof name);
	OWWB_WerteText(WB_RKOPF + teil, s.key, w, sizeof w);
	const int hat = OWRT_Zahl(s, true), voll = OWRT_Voll(s);
	OW_Holonetz(va("^2%s:^7 %s. %s. %d von %d Teilen. Anlegen: Charakterfenster, Reiter Ruestung.", woher, name, w, hat, voll));
	if (hat >= voll)
	{
		char b[200];
		OWRT_BonusText(s.voll, b, sizeof b);
		OWTR_Gross(va("RUESTUNG VOLLSTAENDIG: %s", s.name), b[0] ? b : s.text, "Alle Teile liegen in deiner Kiste.");
	}
	return true;
}

// OWWB_Tot: what a figure wore. true = something has fallen
bool OWRT_Beute(const char* npc, const bool bekannt, const int glueck)
{
	if (!npc || !npc[0])
	{
		return false;
	}
	return Q_irand(1, 100) <= (bekannt ? 100 : 10) + glueck / 2 && OWRT_Fund(-1, npc, "RUESTUNG");
}

// ---- page 5, left side ----
namespace
{
	constexpr float WB_RHX = 34, WB_RHY = 326; // the two boxes

	void OWRT_Seite5(const char* key)
	{
		owrt_satz_t* s = OWRT_Satz(key[0] ? key : owrt_an[owwb_slot - WB_RKOPF]);
		int saetze = 0, teile = 0, alle = 0;
		for (int i = 0; i < owrt_n; i++)
		{
			const int hat = OWRT_Zahl(owrt_satz[i], true), voll = OWRT_Voll(owrt_satz[i]);
			saetze += voll && hat >= voll;
			teile += hat;
			alle += voll;
		}
		OWHUD_Text(34, 76, "RUESTUNG", owhud_gold, 0.7f);
		OWWB_Passend(34, 94, va("%d von %d Teilen gefunden, %d Saetze vollstaendig", teile, alle, saetze), owhud_grau, 0.46f, 214);
		char zeile[4][160];
		float y = 114;
		if (!s)
		{
			const int nl = OWHUD_Umbruch("Jedes Teil sitzt fuer sich. Ein Helm von hier, eine Brustplatte von dort. Ab drei Teilen eines Satzes kommt etwas dazu.", zeile, 4, 214, 0.48f);
			for (int i = 0; i < nl; i++, y += 13)
			{
				OWHUD_Text(34, y, zeile[i], owhud_grau, 0.48f);
			}
		}
		else
		{
			OWWB_Passend(34, y, s->name, owhud_weiss, 0.7f, 214);
			y += 20;
			for (int i = 0, k = 0; i < OWRT_TEILE; i++) // a box for each part: gold = worn, white = in the crate, dark = missing
			{
				if (OWRT_Da(*s) & 1 << i)
				{
					const bool an = !Q_stricmp(owrt_an[i], s->key), hat = OWWB_Hat(WB_RKOPF + i, s->key);
					const float x = 34 + k++ * 36.0f;
					CG_FillRect(x, y, 32, 6, an ? owhud_gold : hat ? owhud_weiss : owwb_stumm);
					OWWB_Passend(x, y + 8, owrt_teilname[i], an ? owhud_gold : hat ? owhud_weiss : owwb_stumm, 0.38f, 32);
				}
			}
			y += 26;
			int nl = OWHUD_Umbruch(s->text, zeile, 4, 214, 0.46f);
			for (int i = 0; i < nl; i++, y += 12.5f)
			{
				OWHUD_Text(34, y, zeile[i], owhud_grau, 0.46f);
			}
			const int an = OWRT_Zahl(*s, false), voll = OWRT_Voll(*s);
			for (int g = 0; g < 2; g++)
			{
				char b[260];
				OWRT_BonusText(g ? s->voll : s->drei, b, sizeof b);
				const bool gilt = an >= (g ? Q_max(3, voll) : 3);
				y += 4;
				OWHUD_Text(34, y, g ? va("Vollstaendig (%d von %d)", an, voll) : va("Drei Teile (%d von 3)", Q_min(an, 3)), gilt ? owwb_gruen : owhud_gold, 0.48f);
				y += 13;
				nl = OWHUD_Umbruch(b, zeile, 2, 214, 0.46f);
				for (int i = 0; i < nl; i++, y += 12.5f)
				{
					OWHUD_Text(34, y, zeile[i], gilt ? owwb_gruen : owhud_grau, 0.46f);
				}
			}
			if (s->extra)
			{
				OWWB_Passend(34, y + 3, va("%s%s%s", s->extra & OWRT_JETPACK ? "Ruecken: Jetpack (in der Luft springen). " : "", s->extra & OWRT_FLAMME ? "Arme: Flammenwerfer. " : "",
					s->extra & OWRT_HAKEN ? "Arme: Haken." : ""), owhud_weiss, 0.44f, 214);
				y += 14;
			}
			if (OWRT_Zahl(*s, true) < voll)
			{
				nl = OWHUD_Umbruch(va("Fundort: %s", s->quelle), zeile, 2, 214, 0.44f);
				for (int i = 0; i < nl; i++)
				{
					OWHUD_Text(34, y + 4 + i * 12, zeile[i], owwb_stumm, 0.44f);
				}
			}
		}
		OWWB_Haken(WB_RHX, WB_RHY, "Ruestung zeigen", owrt_zeigen);
		OWWB_Haken(WB_RHX + 112, WB_RHY, "Helm zeigen", owrt_helm);
		OWWB_Rahmen(258, 74, 92, 268, owwb_dunkel, owwb_stumm);
		OWWB_MaleHeld(&g_entities[0], 259, 75, 90, 266);
	}

	void OWRT_Symbol(const int art, const char* key, const float x, const float y, const float w, const float h)
	{
		const owrt_satz_t* s = OWRT_Satz(key);
		if (!s)
		{
			return;
		}
		static const vec4_t farbe[3] = { { 0.55f, 0.75f, 1.0f, 1 }, { 1.0f, 0.42f, 0.36f, 1 }, { 0.95f, 0.78f, 0.42f, 1 } };
		OWHUD_Bild(va("gfx/ow/rt_%s", owrt_teilwort[art - WB_RKOPF]), x, y, w, h, farbe[s->familie]);
	}

	bool OWRT_HakenKlick()
	{
		const char* w = OWWB_Drauf(WB_RHX, WB_RHY - 2, 108, 14) ? "rt_aus" : OWWB_Drauf(WB_RHX + 112, WB_RHY - 2, 100, 14) ? "rt_helm_aus" : nullptr;
		if (w)
		{
			OWS_PutWert(w, OWS_GetWert(w) ? 0 : 1);
			OWRT_Tragen();
			G_SoundOnEnt(&g_entities[0], CHAN_AUTO, "sound/interface/button1.wav");
		}
		return w != nullptr;
	}
}
