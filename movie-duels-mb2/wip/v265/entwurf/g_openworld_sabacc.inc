// ======================================================================
// v2.65 LAEDEN part 2: haggling (la_feil) and Sabacc (la_sabacc). Included by g_openworld_laden.inc.
//
// SABACC, the old table rules: 76 cards. Four suits (Saebel, Flakons, Stoecke, Muenzen) 1-11, Commander 12, Mistress 13, Master 14,
// Ace 15, and two of each face card with 0, -2, -8, -11, -13, -14, -15, -17. Whoever is closest to 23 or -23 wins the hand pot.
// Exactly 23, -23 or the Idiot's Array (Idiot 0, a 2 and a 3) also wins the Sabacc pot. Above 23, below -23 or 0: you bomb out and pay.
// The cards may SHIFT at any time. A card laid into the interference field is safe, but the other one sees it.
// The three players give themselves away, each in his own way: that is the thing to learn.
// ======================================================================

namespace
{
	// ------------------------------------------------------------------
	// Haggling. Temper of the dealer x what you try: discount and patience
	// ------------------------------------------------------------------
	enum { FEIL_GEIZIG, FEIL_STOLZ, FEIL_EILIG, FEIL_GEMUETLICH, FEIL_AENGSTLICH, FEIL_ARTEN };
	const char* owla_feil_art[FEIL_ARTEN] = { "geizig", "stolz", "eilig", "gemuetlich", "aengstlich" };
	const char* owla_feil_weg[6] = { "loben", "fehler", "gehen", "geschichte", "druck", "menge" };
	const int owla_feil_rab[FEIL_ARTEN][6] = {
		//  loben fehler gehen geschichte druck menge
		{ 0, 3, 7, 0, 1, 6 },     // the miser fears to lose the sale
		{ 7, -3, 2, 4, -3, 2 },   // the proud one loves his goods
		{ 1, 2, 6, -2, 4, 5 },    // no time
		{ 4, 1, -2, 7, -3, 2 },   // he likes to talk
		{ 3, 2, 3, 2, 7, 1 }      // he is afraid
	};
	int owla_feil_laden = -1, owla_feil_typ = 0, owla_feil_rabatt = 0, owla_feil_geduld = 0, owla_feil_benutzt = 0;
	bool owla_feil_aus = false;
	char owla_feil_text[330] = { 0 };

	void OWLA_FeilStart(const int laden, const int npc)
	{
		owla_feil_laden = laden;
		owla_feil_typ = static_cast<int>(OWLA_Hash(level.mapname, owla_laden[laden].wort, npc) % FEIL_ARTEN); // he stays who he is on this visit
		owla_feil_rabatt = owla_feil_benutzt = 0;
		owla_feil_geduld = 3 + (OWS_GetWert("la_l_zunge") ? 1 : 0);
		owla_feil_aus = false;
		Q_strncpyz(owla_feil_text, OWLA_Satz(va("feil_%s", owla_feil_art[owla_feil_typ])), sizeof owla_feil_text);
	}

	void OWLA_FeilFertig(const int prozent, const char* satz)
	{
		owla_feil_aus = true;
		OWLA_SetzHeute("f", owla_feil_laden, 50 + prozent);
		Q_strncpyz(owla_feil_text, OWLA_Satz(satz), sizeof owla_feil_text);
	}

	void OWLA_FeilZug(const char* w)
	{
		if (owla_feil_laden < 0 || owla_feil_aus)
		{
			return;
		}
		if (!Q_stricmp(w, "hand"))
		{
			OWLA_FeilFertig(owla_feil_rabatt, owla_feil_rabatt > 0 ? "feil_hand" : "feil_nichts");
			return;
		}
		int k = -1;
		for (int i = 0; i < 6; i++)
		{
			k = !Q_stricmp(w, owla_feil_weg[i]) ? i : k;
		}
		if (!Q_stricmp(w, "macht")) // it works, but a dealer who wakes up from it does not forget
		{
			owla_feil_benutzt |= 64;
			owla_feil_rabatt += 10;
			owla_feil_geduld -= 2;
			Q_strncpyz(owla_feil_text, OWLA_Satz("feil_macht"), sizeof owla_feil_text);
		}
		else if (k >= 0)
		{
			const int r = owla_feil_rab[owla_feil_typ][k];
			const bool schon = owla_feil_benutzt & 1 << k; // the same trick twice
			owla_feil_benutzt |= 1 << k;
			owla_feil_rabatt += schon ? 0 : r;
			owla_feil_geduld -= schon || r < 0 ? 2 : r >= 5 ? 0 : 1;
			Q_strncpyz(owla_feil_text, OWLA_Satz(schon ? "feil_schon" : r >= 5 ? va("feil_gut_%s", owla_feil_weg[k]) : r > 0 ? "feil_mittel" : "feil_schlecht"),
				sizeof owla_feil_text);
		}
		owla_feil_rabatt = owla_feil_rabatt < 0 ? 0 : owla_feil_rabatt > 20 ? 20 : owla_feil_rabatt;
		if (owla_feil_geduld < 0)
		{
			OWLA_FeilFertig(-10, "feil_beleidigt");
		}
		else if (owla_feil_rabatt >= 20)
		{
			OWLA_FeilFertig(20, "feil_ende");
		}
	}

	const char* OWLA_FeilText()
	{
		static char t[390];
		static const char* geduld[5] = { "am Ende", "duenn", "ordentlich", "gross", "sehr gross" };
		const int g = owla_feil_geduld < 0 ? 0 : owla_feil_geduld > 4 ? 4 : owla_feil_geduld;
		Com_sprintf(t, sizeof t, owla_feil_aus ? "%s" : "%s\\nNachlass: %d Prozent. Seine Geduld: %s.", owla_feil_text, owla_feil_rabatt, geduld[g]);
		return t;
	}

	bool OWLA_FeilCheck(const char* w) // an, aus, macht, WEG = not tried yet
	{
		if (!Q_stricmp(w, "aus"))
		{
			return owla_feil_aus;
		}
		if (!Q_stricmp(w, "macht"))
		{
			return !owla_feil_aus && !(owla_feil_benutzt & 64);
		}
		return !owla_feil_aus;
	}

	// ------------------------------------------------------------------
	// Sabacc
	// ------------------------------------------------------------------
	constexpr int OWSA_KARTEN = 76, OWSA_HAND = 5;
	struct owsa_hand_t
	{
		int k[OWSA_HAND];
		int n, feld; // feld: index of the card in the field, -1 = none
	};
	struct owsa_t
	{
		bool an, ruf; // ruf: a hand can be called from the second round on
		int stapel[OWSA_KARTEN], oben;
		owsa_hand_t ich, er;
		int einsatz, topf, runde;
		int wer; // which of the three players
		bool gelesen, geschummelt;
		char letztes[260];
	};
	owsa_t owsa;
	const char* owsa_wer[3] = { "Pfeifer Rutt", "Die alte Senna", "Kommt-drauf-an" };
	// what they do with a good (0) and with a bad hand (1)
	const char* owsa_wort[3] = { "sab_rutt", "sab_senna", "sab_drauf" };

	void OWSA_Reset()
	{
		memset(&owsa, 0, sizeof owsa);
	}

	int OWSA_Karte(const int nr) // number of the card in the deck -> value
	{
		static const int bild[8] = { 0, -2, -8, -11, -13, -14, -15, -17 };
		return nr < 60 ? nr % 15 + 1 : bild[(nr - 60) % 8];
	}

	const char* OWSA_Name(const int nr)
	{
		static const char* farbe[4] = { "Saebel", "Flakons", "Stoecke", "Muenzen" };
		static const char* bild[8] = { "Der Narr", "Koenigin von Luft und Dunkelheit", "Ausdauer", "Balance", "Untergang", "Maessigung", "Der Boese", "Der Stern" };
		static const char* hoch[4] = { "Kommandant", "Herrin", "Meister", "Ass" };
		if (nr >= 60)
		{
			return va("%s %d", bild[(nr - 60) % 8], OWSA_Karte(nr));
		}
		const int w = nr % 15 + 1;
		return w > 11 ? va("%s der %s %d", hoch[w - 12], farbe[nr / 15], w) : va("%s %d", farbe[nr / 15], w);
	}

	int OWSA_Zieh()
	{
		if (owsa.oben >= OWSA_KARTEN)
		{
			owsa.oben = 0; // cannot happen with ten cards, but never leave the deck
		}
		return owsa.stapel[owsa.oben++];
	}

	int OWSA_Summe(const owsa_hand_t& h)
	{
		int s = 0;
		for (int i = 0; i < h.n; i++)
		{
			s += OWSA_Karte(h.k[i]);
		}
		return s;
	}

	bool OWSA_Narr(const owsa_hand_t& h) // Idiot's Array
	{
		int bits = 0;
		for (int i = 0; i < h.n; i++)
		{
			const int w = OWSA_Karte(h.k[i]);
			bits |= w == 0 ? 1 : w == 2 ? 2 : w == 3 ? 4 : 8;
		}
		return h.n == 3 && bits == 7;
	}

	// strength of a hand: 1000 Idiot's Array, 24 pure Sabacc with 23, 23 with -23, then the distance to it, 0 = bombed out
	int OWSA_Wert(const owsa_hand_t& h)
	{
		if (OWSA_Narr(h))
		{
			return 1000;
		}
		const int s = OWSA_Summe(h), a = s < 0 ? -s : s;
		return a > 23 || a == 0 ? 0 : a == 23 ? s > 0 ? 25 : 24 : a;
	}

	void OWSA_Sag(const char* t)
	{
		Q_strncpyz(owsa.letztes, t, sizeof owsa.letztes);
	}

	void OWSA_Dazu(const char* t)
	{
		Q_strcat(owsa.letztes, sizeof owsa.letztes, owsa.letztes[0] ? " " : "");
		Q_strcat(owsa.letztes, sizeof owsa.letztes, t);
	}

	void OWSA_Shift(owsa_hand_t& h) // one card outside of the field becomes another one
	{
		int frei[OWSA_HAND], n = 0;
		for (int i = 0; i < h.n; i++)
		{
			if (i != h.feld)
			{
				frei[n++] = i;
			}
		}
		if (n)
		{
			h.k[frei[Q_irand(0, n - 1)]] = OWSA_Zieh();
		}
	}

	void OWSA_Neu(const int einsatz)
	{
		const int wer = (owsa.wer + 1) % 3;
		if (!OWLA_Kann(einsatz + einsatz / 2))
		{
			return;
		}
		memset(&owsa, 0, sizeof owsa);
		owsa.wer = wer;
		owsa.an = true;
		owsa.einsatz = einsatz;
		owsa.topf = einsatz * 2;
		OWLA_Zahle(-(einsatz + einsatz / 2));
		OWS_PutWert("la_sabacctopf", OWS_GetWert("la_sabacctopf") + einsatz); // both pay half of it
		for (int i = 0; i < OWSA_KARTEN; i++)
		{
			owsa.stapel[i] = i;
		}
		for (int i = OWSA_KARTEN - 1; i > 0; i--)
		{
			const int j = Q_irand(0, i), t = owsa.stapel[i];
			owsa.stapel[i] = owsa.stapel[j];
			owsa.stapel[j] = t;
		}
		owsa.ich.feld = owsa.er.feld = -1;
		for (int i = 0; i < 2; i++)
		{
			owsa.ich.k[owsa.ich.n++] = OWSA_Zieh();
			owsa.er.k[owsa.er.n++] = OWSA_Zieh();
		}
		owsa.runde = 1;
		OWSA_Sag(va("%s gibt.", owsa_wer[owsa.wer]));
	}

	void OWSA_Zeigen()
	{
		const int a = OWSA_Wert(owsa.ich), b = OWSA_Wert(owsa.er);
		const int sa = OWSA_Summe(owsa.ich), sb = OWSA_Summe(owsa.er);
		owsa.an = false;
		char t[260];
		Com_sprintf(t, sizeof t, "Du: %s. %s: %s.", OWSA_Narr(owsa.ich) ? "DER NARR (0, 2, 3)" : va("%d", sa), owsa_wer[owsa.wer],
			OWSA_Narr(owsa.er) ? "DER NARR (0, 2, 3)" : va("%d", sb));
		int haus = OWS_GetWert("la_sabacctopf");
		if (!a) // you bomb out: the hand pot's worth goes into the Sabacc pot as far as you can pay
		{
			const int zahl = owsa.topf / 2 > OWLA_Credits() ? OWLA_Credits() : owsa.topf / 2;
			OWLA_Zahle(-zahl);
			haus += zahl;
			Q_strcat(t, sizeof t, va(" Du bist geplatzt und zahlst %d in den Sabacc-Topf.", zahl));
		}
		if (!b)
		{
			haus += owsa.topf / 2;
			Q_strcat(t, sizeof t, " Er ist geplatzt.");
		}
		const bool gleich = a == b;
		if (gleich)
		{
			OWLA_Zahle(a ? owsa.topf / 2 : 0);
			Q_strcat(t, sizeof t, a ? " Gleichstand, der Topf wird geteilt." : " Der Topf bleibt beim Haus.");
		}
		else if (a > b)
		{
			int g = owsa.topf;
			if (a >= 24)
			{
				g += haus;
				haus = 0;
				Q_strcat(t, sizeof t, " SABACC! Beide Toepfe gehoeren dir.");
				OWS_PutWert("la_sabacc", OWS_GetWert("la_sabacc") + 1);
			}
			OWLA_Zahle(g);
			Q_strcat(t, sizeof t, va(" Du gewinnst %d Credits.", g));
			OWS_PutWert("la_siege", OWS_GetWert("la_siege") + 1);
		}
		else
		{
			if (b >= 24)
			{
				haus = 0;
				Q_strcat(t, sizeof t, " SABACC! Er raeumt beide Toepfe ab.");
			}
			else
			{
				Q_strcat(t, sizeof t, " Der Topf geht an ihn.");
			}
		}
		OWS_PutWert("la_sabacctopf", haus);
		OWSA_Sag(t);
	}

	void OWSA_Tell() // 85 of 100 times it is true
	{
		const int b = OWSA_Wert(owsa.er);
		const bool gut = b >= 18;
		OWSA_Dazu(OWLA_Satz(va("%s_%s", owsa_wort[owsa.wer], (Q_irand(1, 100) <= 85) == gut ? "gut" : "schlecht")));
	}

	// his turn, then perhaps the shift
	void OWSA_Weiter()
	{
		const int w = OWSA_Wert(owsa.er), s = OWSA_Summe(owsa.er);
		const int a = s < 0 ? -s : s;
		if (owsa.er.n < OWSA_HAND && (a < 14 || (a < 17 && Q_irand(0, 1))) && !OWSA_Narr(owsa.er))
		{
			owsa.er.k[owsa.er.n++] = OWSA_Zieh();
			OWSA_Dazu(va("%s zieht eine Karte.", owsa_wer[owsa.wer]));
		}
		else if (w >= 24 && owsa.er.feld < 0 && !OWSA_Narr(owsa.er) && owsa.er.n > 1)
		{
			int best = 0;
			for (int i = 1; i < owsa.er.n; i++)
			{
				const int x = OWSA_Karte(owsa.er.k[i]), y = OWSA_Karte(owsa.er.k[best]);
				best = (x < 0 ? -x : x) > (y < 0 ? -y : y) ? i : best;
			}
			owsa.er.feld = best;
			OWSA_Dazu(va("%s legt eine Karte ins Feld: %s.", owsa_wer[owsa.wer], OWSA_Name(owsa.er.k[best])));
		}
		else
		{
			OWSA_Dazu(va("%s bleibt.", owsa_wer[owsa.wer]));
		}
		if (Q_irand(1, 100) <= 22)
		{
			OWSA_Shift(owsa.ich);
			OWSA_Shift(owsa.er);
			OWSA_Dazu("^3SHIFT!^7 Der Zufallsgeber blinkt, Karten aendern ihr Gesicht.");
		}
		owsa.runde++;
		OWSA_Tell();
		if (owsa.runde > 7 || (owsa.runde > 2 && OWSA_Wert(owsa.er) >= 21 && Q_irand(1, 100) <= 40))
		{
			char vor[120];
			Com_sprintf(vor, sizeof vor, "%s klopft auf den Tisch: Zeigen!", owsa_wer[owsa.wer]);
			OWSA_Zeigen();
			char t[260];
			Q_strncpyz(t, owsa.letztes, sizeof t);
			OWSA_Sag(vor);
			OWSA_Dazu(t);
		}
	}

	void OWSA_Zug(const char* w, const int npc)
	{
		if (atoi(w) > 0)
		{
			OWSA_Neu(atoi(w));
			return;
		}
		if (!owsa.an)
		{
			return;
		}
		OWSA_Sag("");
		if (!Q_stricmp(w, "ziehen") && owsa.ich.n < OWSA_HAND)
		{
			const int k = OWSA_Zieh();
			owsa.ich.k[owsa.ich.n++] = k;
			OWSA_Sag(va("Du ziehst: %s.", OWSA_Name(k)));
			OWSA_Weiter();
		}
		else if (!Q_stricmp(w, "bleiben"))
		{
			OWSA_Weiter();
		}
		else if (!Q_stricmp(w, "feld")) // the highest card is safe from the shift
		{
			int best = 0;
			for (int i = 1; i < owsa.ich.n; i++)
			{
				const int x = OWSA_Karte(owsa.ich.k[i]), y = OWSA_Karte(owsa.ich.k[best]);
				best = (x < 0 ? -x : x) > (y < 0 ? -y : y) ? i : best;
			}
			owsa.ich.feld = best;
			OWSA_Sag(va("Im Feld, offen und sicher: %s.", OWSA_Name(owsa.ich.k[best])));
			OWSA_Weiter();
		}
		else if (!Q_stricmp(w, "erhoehen"))
		{
			if (!OWLA_Kann(owsa.einsatz))
			{
				return;
			}
			OWLA_Zahle(-owsa.einsatz);
			owsa.topf += owsa.einsatz;
			if (OWSA_Wert(owsa.er) < 10 && Q_irand(1, 100) <= 55)
			{
				owsa.an = false;
				OWLA_Zahle(owsa.topf);
				OWS_PutWert("la_siege", OWS_GetWert("la_siege") + 1);
				OWSA_Sag(va("%s wirft die Karten hin. Der Topf gehoert dir: %d Credits.", owsa_wer[owsa.wer], owsa.topf));
				return;
			}
			owsa.topf += owsa.einsatz;
			OWSA_Sag("Er geht mit.");
			OWSA_Weiter();
		}
		else if (!Q_stricmp(w, "zeigen"))
		{
			OWSA_Zeigen();
		}
		else if (!Q_stricmp(w, "lesen")) // the Force: a feeling, not a number
		{
			owsa.gelesen = true;
			const int b = OWSA_Wert(owsa.er);
			OWSA_Sag(b >= 24 ? "Du spuerst Triumph. Er hat Sabacc." : b >= 19 ? "Du spuerst Ruhe. Seine Hand ist stark." : b >= 12
				? "Du spuerst Zweifel. Seine Hand ist mittelmaessig." : b ? "Du spuerst Hoffnung ohne Grund. Seine Hand ist schwach." : "Du spuerst Angst. Er ist geplatzt.");
		}
		else if (!Q_stricmp(w, "schummeln"))
		{
			owsa.geschummelt = true;
			if (Q_irand(1, 100) <= 60)
			{
				OWSA_Shift(owsa.ich);
				OWSA_Sag("Der kleine Stoersender in deinem Aermel klickt. Eine deiner Karten hat sich geaendert. Niemand sagt etwas.");
			}
			else
			{
				owsa.an = false;
				OWSA_Sag(va("%s packt dein Handgelenk. \"Sender im Aermel.\" Der ganze Topf ist weg, und dein Ruf an diesem Tisch auch.", owsa_wer[owsa.wer]));
				OW_RufWortAdd("hutten", -2);
				OW_RunCommandString("moral -1", -1);
			}
		}
		else if (!Q_stricmp(w, "aufgeben"))
		{
			owsa.an = false;
			OWSA_Sag(va("Du legst die Karten verdeckt hin. %s nimmt den Topf und zeigt nichts.", owsa_wer[owsa.wer]));
		}
	}

	const char* OWSA_Text()
	{
		static char t[395];
		if (!owsa.einsatz)
		{
			return va("Sabacc-Topf: %d Credits.", OWS_GetWert("la_sabacctopf"));
		}
		Com_sprintf(t, sizeof t, "%s\\n", owsa.letztes);
		if (owsa.an)
		{
			char k[200] = { 0 };
			for (int i = 0; i < owsa.ich.n; i++)
			{
				Q_strcat(k, sizeof k, va("%s%s%s", i ? ", " : "", OWSA_Name(owsa.ich.k[i]), i == owsa.ich.feld ? " (Feld)" : ""));
			}
			char rest[260];
			Com_sprintf(rest, sizeof rest, "Du: %s = %d. Er: %d Karten. Topf %d, Sabacc-Topf %d.", k, OWSA_Summe(owsa.ich), owsa.er.n, owsa.topf,
				OWS_GetWert("la_sabacctopf"));
			const int platz = static_cast<int>(sizeof t) - static_cast<int>(strlen(rest)) - 4;
			if (static_cast<int>(strlen(owsa.letztes)) > platz) // the cards are more important than the small talk
			{
				t[platz] = 0;
				Q_strcat(t, sizeof t, "\\n");
			}
			Q_strcat(t, sizeof t, rest);
		}
		return t;
	}

	bool OWSA_Check(const char* w) // an, aus, ziehen, feld, zeigen, lesen, schummeln
	{
		if (!Q_stricmp(w, "aus"))
		{
			return !owsa.an;
		}
		if (!owsa.an)
		{
			return false;
		}
		return !Q_stricmp(w, "ziehen") ? owsa.ich.n < OWSA_HAND : !Q_stricmp(w, "feld") ? owsa.ich.feld < 0 : !Q_stricmp(w, "zeigen")
			? owsa.runde >= 2 : !Q_stricmp(w, "lesen") ? !owsa.gelesen : !Q_stricmp(w, "schummeln") ? !owsa.geschummelt : true;
	}
}
