import sys; sys.path.insert(0,'/tmp')
from ed import ed
ed('g_client.cpp',[
("static qboolean AllowedDualPistol(const gentity_t* ent)\n","""// v2.69: another body for the player, nothing else (g_openworld_kostuem.inc). NPC_type, team, weapons and values stay
void G_KoerperTauschen(gentity_t* ent, const char* modell, const char* skin, const char* npc)
{
	if (!ent || !ent->client || !modell || !modell[0])
	{
		return;
	}
	char surf_off[1024] = {};
	char surf_on[1024] = {};
	if (npc && npc[0])
	{
		NPC_GetSurfaceParms(npc, surf_off, sizeof surf_off, surf_on, sizeof surf_on);
	}
	vec3_t groesse;
	VectorCopy(ent->s.modelScale, groesse);
	const float radius = ent->s.radius;
	G_RemovePlayerModel(ent);
	G_RemoveWeaponModels(ent);
	G_RemoveHolsterModels(ent);
	g_set_g2_player_model(ent, modell, skin && skin[0] && Q_stricmp(skin, "default") ? skin : nullptr, surf_off[0] ? surf_off : nullptr, surf_on[0] ? surf_on : nullptr);
	VectorCopy(groesse, ent->s.modelScale);
	ent->s.radius = radius;
	G_AddWeaponModels(ent);
	NPC_SetAnim(ent, SETANIM_LEGS, ent->client->ps.legsAnim, SETANIM_FLAG_NORMAL | SETANIM_FLAG_RESTART);
	NPC_SetAnim(ent, SETANIM_TORSO, ent->client->ps.torsoAnim, SETANIM_FLAG_NORMAL | SETANIM_FLAG_RESTART);
}

static qboolean AllowedDualPistol(const gentity_t* ent)
"""),
("	if (pl->NPC_type && Q_stricmp(pl->NPC_type, \"player\") && !strchr(pl->NPC_type, '|'))\n	{\n		NPC_GetSurfaceParms(pl->NPC_type, surf_off","""	if (const char* kostuem = OWWB_KostuemNpc()) // v2.69: he wears a costume
	{
		NPC_GetSurfaceParms(kostuem, surf_off, sizeof surf_off, surf_on, sizeof surf_on);
	}
	else if (pl->NPC_type && Q_stricmp(pl->NPC_type, "player") && !strchr(pl->NPC_type, '|'))
	{
		NPC_GetSurfaceParms(pl->NPC_type, surf_off"""),
("extern void NPC_GetSurfaceParms(const char* npc_name, char* surf_off, int off_size, char* surf_on, int on_size);\n","extern void NPC_GetSurfaceParms(const char* npc_name, char* surf_off, int off_size, char* surf_on, int on_size);\nextern const char* OWWB_KostuemNpc(); // g_openworld_werkbank.inc\n"),
])
ed('g_openworld_werkbank.inc',[
("		OWWB_KostuemZeigen(\"\"); // his own clothes are below it\n","		OWWB_KostuemZeigen(\"\"); // his own clothes are below it\n"),
("			char kostuem[48];\n			OWWB_Angelegt(WB_KOSTUEM, kostuem, sizeof kostuem);\n			OWWB_KostuemZeigen(owwb_slot","""			if (OWWB_EigenerHeld())
			{
				OWWB_HautSetzen(g_char_skin_torso->string, g_char_skin_legs->string);
			}
			char kostuem[48];
			OWWB_Angelegt(WB_KOSTUEM, kostuem, sizeof kostuem);
			OWWB_KostuemZeigen(owwb_slot"""),
("// a random piece for the crate. art -1 =","""// ----------------------------------------------------------------------
// v2.69 the costume: who believes it, and where it comes from
// ----------------------------------------------------------------------
const char* OWWB_KostuemNpc() // the NPC whose body he wears, nullptr = his own
{
	const owwb_kost_t* k = OWWB_KostuemKoerper();
	return k ? k->wer : nullptr;
}

// do the people of this side take him for one of theirs? A blade that burns gives him away
bool OWWB_Getarnt(const int seite)
{
	static int bis = 0, tarn = -1;
	if (level.time >= bis || bis > level.time + 1000)
	{
		bis = level.time + 400;
		tarn = -1;
		char k[48];
		OWWB_Angelegt(WB_KOSTUEM, k, sizeof k);
		const int i = k[0] && OWWB_KostuemPasst(k) ? OWWB_KostuemNr(k) : -1;
		if (i >= 0 && OWWB_KostuemAera(owwb_kost[i]))
		{
			tarn = OW_SeiteFromWord(owwb_kost[i].seite);
		}
		else if (i < 0 && OWWB_MannAusBaukasten()) // the coat of a uniform from the crate does it too
		{
			const char* t = Q_stristr(g_char_skin_torso->string, "torso_u");
			for (int n = 0; t && n < owwb_nk; n++)
			{
				tarn = owwb_kost[n].u && owwb_kost[n].u == atoi(t + 7) && OWWB_KostuemAera(owwb_kost[n]) ? OW_SeiteFromWord(owwb_kost[n].seite) : tarn;
			}
		}
	}
	const playerState_t& ps = g_entities[0].client->ps;
	return seite > 0 && tarn == seite && !(ps.weapon == WP_SABER && ps.SaberActive());
}

// into the crate; anziehen = also on him, when he wears none
bool OWWB_KostuemGeben(const char* key, const char* woher, const bool anziehen)
{
	OWWB_Lies();
	if (!OWWB_KostuemPasst(key) || !OWWB_Gib(WB_KOSTUEM, key))
	{
		return false;
	}
	char n[48], w[80], jetzt[48];
	OWWB_Name(WB_KOSTUEM, key, n, sizeof n);
	OWWB_WerteText(WB_KOSTUEM, key, w, sizeof w);
	OWWB_Angelegt(WB_KOSTUEM, jetzt, sizeof jetzt);
	if (anziehen && !jetzt[0])
	{
		OWWB_Anlegen(WB_KOSTUEM, key);
	}
	OW_Holonetz(va("^2%s:^7 %s (Kostuem). %s. Charakterfenster, Platz Kostuem.", woher, n, w));
	return true;
}

// a uniform of this side that people wear in these years. true = he has one now, and wears it
bool OWWB_KostuemFuer(const int seite, const char* woher)
{
	OWWB_Lies();
	OWWB_KostuemSuchen();
	if (OWWB_Getarnt(seite))
	{
		return true;
	}
	int wahl = -1, n = 0;
	for (int i = 0; i < owwb_nk; i++)
	{
		if (OW_SeiteFromWord(owwb_kost[i].seite) == seite && OWWB_KostuemAera(owwb_kost[i]) && OWWB_KostuemPasst(owwb_kost[i].key))
		{
			if (OWWB_Hat(WB_KOSTUEM, owwb_kost[i].key))
			{
				continue;
			}
			wahl = !Q_irand(0, n++) ? i : wahl;
		}
	}
	if (wahl < 0 || !OWWB_KostuemGeben(owwb_kost[wahl].key, woher, false))
	{
		return false;
	}
	OWWB_Anlegen(WB_KOSTUEM, owwb_kost[wahl].key);
	return true;
}

// a random piece for the crate. art -1 ="""),
("WB_LINSE, WB_GRIFF, WB_KYBER }, b[] = { WB_LAUF, WB_VISIER, WB_GAS, WB_OBEN, WB_BEINE, WB_GUERTEL };","WB_LINSE, WB_GRIFF, WB_KYBER, WB_KOSTUEM }, b[] = { WB_LAUF, WB_VISIER, WB_GAS, WB_OBEN, WB_BEINE, WB_GUERTEL, WB_KOSTUEM };"),
("s[Q_irand(0, 7)] : b[Q_irand(0, 5)]","s[Q_irand(0, 8)] : b[Q_irand(0, 6)]"),
("	if (Q_irand(1, 100) <= (bekannt ? 60 : 6) + glueck / 2)\n","""	// v2.69: what a soldier wore
	OWWB_KostuemSuchen();
	for (int i = 0; !bekannt && e->NPC_type && i < owwb_nk; i++)
	{
		const owwb_kost_t& k = owwb_kost[i];
		if (OWWB_InNamen(k.npc, e->NPC_type) >= 0 && !OWWB_Hat(WB_KOSTUEM, k.key) && Q_irand(1, 100) <= 8 + glueck / 2)
		{
			if (OWWB_KostuemGeben(k.key, "BEUTE", false))
			{
				return;
			}
		}
	}
	if (Q_irand(1, 100) <= (bekannt ? 60 : 6) + glueck / 2)
"""),
("	else if (!Q_stricmp(w2, \"gib\"))\n	{\n","""	else if (!Q_stricmp(w2, "gib") && !Q_stricmp(w3, "kostuem"))
	{
		OWWB_KostuemGeben(w4, "IN DEINER KISTE", false);
	}
	else if (!Q_stricmp(w2, "gib"))
	{
"""),
])
ed('g_openworld_level.inc',[
("				if (!OWL_BeglWinkt(s) && owl.verkleidet)\n","				if (!OWL_BeglWinkt(s) && (owl.verkleidet || OWWB_Getarnt(OW_SeiteFromWord(owl.fseite))))\n"),
("					owl.verkleidet = true;\n					OW_Holonetz(","					owl.verkleidet = !OWWB_KostuemFuer(fsd, \"FUND\"); // v2.69: a real piece for the costume slot; without one as before\n					OW_Holonetz("),
("		return owl.verkleidet && OW_Seite","		return (owl.verkleidet || OWWB_Getarnt(OW_SeiteFromWord(owl.fseite))) && OW_Seite"),
])
ed('g_openworld.cpp',[
("void OWWB_Frame(gentity_t* pl);\n","void OWWB_Frame(gentity_t* pl);\nbool OWWB_Getarnt(int seite); // v2.69 the costume convinces this side\nbool OWWB_KostuemFuer(int seite, const char* woher);\nbool OWWB_KostuemGeben(const char* key, const char* woher, bool anziehen);\n"),
])
ed('g_openworld_schleichen.inc',[
("	bool OWSL_Blick(const gentity_t* e, const vec3_t ort","""	int OWSL_Seite(const int n) // whose uniform he wears himself
	{
		const int t = ow_type_of[n];
		if (t >= 0 && t < ow_num_types && ow_types[t].seite != OW_SEITE_KEINE && ow_types[t].seite < 16)
		{
			return ow_types[t].seite;
		}
		return OWL_Laeuft() ? OW_SeiteFromWord(owl.fseite) : 0;
	}

	bool OWSL_Blick(const gentity_t* e, const vec3_t ort"""),
("				dazu = 0.34f; // right in front of him the crouch does not help\n			}\n","""				dazu = 0.34f; // right in front of him the crouch does not help
			}
			if (level.time - owsl.kampf_um > 6000 && v < 0.7f && OWWB_Getarnt(OWSL_Seite(i)))
			{
				// v2.69: one of ours. Only who stands before him for long is looked at twice
				dazu = d < 110 ? 0.012f : -0.012f;
			}
"""),
])
