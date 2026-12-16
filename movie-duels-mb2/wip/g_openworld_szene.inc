// ======================================================================
// v2.42 (Joel 16.12.2026): SZENEN-MOTOR. Cutscenes like Raven's levels, written as text (openworld/szenen.txt).
// Included at the end of g_openworld.cpp after g_openworld_level.inc (same unit: walk net, level, fixed figures).
//
// A scene is a list of lines that run one after the other:
//   szene NAME                      begins a scene (NAME without spaces)
//   wann start|sicht|fertig         (station scenes) when it plays: station begins / player sees its people / station done
//   kamera ANKER EINST [SEK]        cut to a shot. EINST: totale nah schulter seite hoch fahrt. SEK = length of a "fahrt"
//   blende schwarz|auf SEK          fade to black / back
//   sag WER [als NAME] [dauer S] | Text      a spoken line with subtitle (and voice sound/ow_stimme/sz_NAME_N.mp3)
//   geh WER ANKER [renn]            walk (or run) to the anchor
//   anim WER ANIM [SEK]             play an animation (BOTH_SIT2 ...), held SEK seconds (0 = until the scene ends)
//   auf WER                         stand up / end the held animation
//   blick WER ANKER                 turn to the anchor
//   warte SEK                       wait
//   holo TYPEN                      a hologram figure appears in front of the player (actor "holo")
//   holoweg                         the hologram goes out
//   titel TEXT                      the new goal in the middle of the screen (after the scene)
//   befehl BEFEHLE                  dialogue commands (quest, feind, duellmit, holo, wert ...)
//   ende                            end of the scene
// WER / ANKER: spieler, holo, fig (the station's speaker), st1..st6 (its people), ziel (the level's target),
//   a quest figure's short name; ANKER also: station, zielort.
// A scene without "kamera" is a live scene: the player keeps control, only the subtitles show.
// Rules (Joel): one scene at a time, never longer than 90 s, nothing repeats, all gone on map change, Use skips.
// ======================================================================

extern void CGCam_Fade(vec4_t source, vec4_t dest, float duration);
extern void OW_RunCommandString(const char* cmds, int npc); // g_openworld_dialog.cpp
extern gentity_t* OW_HoloSzeneSpawn(const char* types, const gentity_t* player); // g_openworld_holo.inc
extern void OW_HoloSzeneWeg();
extern bool OWQ_SzeneFaellig(char* name, int size); // g_openworld_quest.cpp: a quest goal's scene is due
extern void OWQ_SzeneGespielt(const char* name);

int ow_welt_ent[4] = { -1, -1, -1, -1 };
int ow_gezeichnet_zeit[MAX_GENTITIES]; // v2.45: cg.time an entity's body was last drawn (cg_players.cpp)
extern bool OW_KuerzlichGezeichnet(int n); // g_openworld_dialog.cpp // v2.43 Weltszenen actors w1..w4 (g_openworld_welt.inc)

namespace
{
	constexpr int OWZ_MAX_SZ = 768; // v2.46: + 110 cartel missions (was 256)
	constexpr int OWZ_MAX_Z = 12288; // v2.44 (was 2048)
	constexpr int OWZ_ZLEN = 320;
	constexpr int OWZ_MAX_DAUER = 90000;

	struct owz_szene_t
	{
		char name[40];
		int z0, nz; // lines
		int wann;   // 0 start, 1 sicht, 2 fertig
		bool kino;  // has a camera line
	};
	owz_szene_t owz_sz[OWZ_MAX_SZ];
	int owz_num = 0;
	char owz_z[OWZ_MAX_Z][OWZ_ZLEN];
	int owz_nz = 0;
	bool owz_geladen = false;

	// the running scene
	int owz_cur = -1;
	int owz_pc = 0;          // next line
	int owz_weiter = 0;      // level.time the next line runs
	int owz_start = 0;
	int owz_station = -1;
	int owz_sag_n = 0;
	bool owz_kamera = false; // the camera is ours now
	bool owz_notarget = false;
	int owz_blick = -1;      // the camera keeps looking at this entity
	vec3_t owz_blick_pos;
	vec3_t owz_cam_a, owz_cam_b; // the camera's place (a fahrt moves from a to b)
	int owz_cam_t0 = 0, owz_cam_dauer = 0;
	char owz_titel[256];
	// subtitle
	char owz_wer[48];
	char owz_text[512];
	int owz_text_bis = 0;
	// held animations
	int owz_halt[8];
	int owz_halt_bis[8];
	int owz_halt_anim[8];
	int owz_nhalt = 0;
	int owz_naechste_pruefung = 0;

	void OWZ_Trim(char* s)
	{
		int n = static_cast<int>(strlen(s));
		while (n > 0 && (s[n - 1] == ' ' || s[n - 1] == '\t' || s[n - 1] == '\r'))
		{
			s[--n] = 0;
		}
	}

	void OWZ_Load()
	{
		owz_num = 0;
		owz_nz = 0;
		owz_geladen = true;
		char* buf = nullptr;
		const long len = gi.FS_ReadFile("openworld/szenen.txt", reinterpret_cast<void**>(&buf));
		if (len <= 0 || !buf)
		{
			return;
		}
		owz_szene_t* sz = nullptr;
		const char* p = buf;
		while (*p)
		{
			char line[OWZ_ZLEN];
			int n = 0;
			while (*p && *p != '\n' && *p != '\r' && n < OWZ_ZLEN - 1)
			{
				line[n++] = *p++;
			}
			line[n] = 0;
			while (*p && *p != '\n')
			{
				p++; // a line longer than OWZ_ZLEN: the rest is cut
			}
			while (*p == '\n' || *p == '\r')
			{
				p++;
			}
			char* s = line;
			while (*s == ' ' || *s == '\t')
			{
				s++;
			}
			OWZ_Trim(s);
			if (!*s || *s == '#')
			{
				continue;
			}
			char w[40] = { 0 };
			sscanf(s, "%39s", w);
			if (!Q_stricmp(w, "szene"))
			{
				if (owz_num >= OWZ_MAX_SZ)
				{
					sz = nullptr;
					continue;
				}
				sz = &owz_sz[owz_num++];
				memset(sz, 0, sizeof * sz);
				sscanf(s, "%*s %39s", sz->name);
				sz->z0 = owz_nz;
				continue;
			}
			if (!sz)
			{
				continue;
			}
			if (!Q_stricmp(w, "ende"))
			{
				sz = nullptr;
				continue;
			}
			if (!Q_stricmp(w, "wann"))
			{
				char a[16] = { 0 };
				sscanf(s, "%*s %15s", a);
				sz->wann = !Q_stricmp(a, "sicht") ? 1 : !Q_stricmp(a, "fertig") ? 2 : 0;
				continue;
			}
			if (owz_nz >= OWZ_MAX_Z)
			{
				continue;
			}
			if (!Q_stricmp(w, "kamera"))
			{
				sz->kino = true;
			}
			Q_strncpyz(owz_z[owz_nz++], s, OWZ_ZLEN);
			sz->nz++;
		}
		gi.FS_FreeFile(buf);
		gi.Printf("[Szenen] %d Szenen geladen (%d Zeilen)\n", owz_num, owz_nz);
	}

	int OWZ_Find(const char* name)
	{
		if (!owz_geladen)
		{
			OWZ_Load();
		}
		for (int i = 0; i < owz_num; i++)
		{
			if (!Q_stricmp(owz_sz[i].name, name))
			{
				return i;
			}
		}
		return -1;
	}

	// v2.45: a short record of every cutscene shot in openworld/szenen_protokoll.txt (Dokumente\My Games\MovieDuels\MD),
	// so a missing figure can be proven from one play: which shot, which figure, was it drawn
	bool owz_prot_neu = true;
	int owz_prot_pruef = 0;
	void OWZ_Protokoll(const char* text)
	{
		fileHandle_t f = 0;
		gi.FS_FOpenFile("openworld/szenen_protokoll.txt", &f, owz_prot_neu ? FS_WRITE : FS_APPEND);
		if (!f)
		{
			return;
		}
		owz_prot_neu = false;
		const char* zeile = va("%s %6.1fs %s\r\n", level.mapname, static_cast<float>(level.time) / 1000.0f, text);
		gi.FS_Write(zeile, static_cast<int>(strlen(zeile)), f);
		gi.FS_FCloseFile(f);
	}

	// an actor: an entity number, or -1
	int OWZ_Ent(const char* wer)
	{
		if (!wer || !wer[0])
		{
			return -1;
		}
		if (!Q_stricmp(wer, "spieler"))
		{
			return 0;
		}
		if (!Q_stricmp(wer, "holo"))
		{
			return OW_HoloEntPub();
		}
		if ((wer[0] == 'w' || wer[0] == 'W') && wer[1] >= '1' && wer[1] <= '4' && !wer[2])
		{
			const int n = ow_welt_ent[wer[1] - '1'];
			return n >= MAX_CLIENTS && OWL_Lebt(n) ? n : -1;
		}
		const owl_st_t* s = owz_station >= 0 && owz_station < owl.num ? &owl.st[owz_station] : nullptr;
		if (!Q_stricmp(wer, "fig"))
		{
			return s && s->fig >= MAX_CLIENTS && OWL_Lebt(s->fig) ? s->fig : s && s->num > 0 && OWL_Lebt(s->ents[0]) ? s->ents[0] : -1;
		}
		if ((wer[0] == 's' || wer[0] == 'S') && (wer[1] == 't' || wer[1] == 'T') && wer[2] >= '1' && wer[2] <= '6' && !wer[3])
		{
			const int k = wer[2] - '1';
			return s && k < s->num && OWL_Lebt(s->ents[k]) ? s->ents[k] : -1;
		}
		if (!Q_stricmp(wer, "naechster"))
		{
			// the nearest living NPC (for test scenes on any map)
			int best = -1;
			float bd = 900.0f;
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				const gentity_t* e = &g_entities[i];
				if (e->inuse && e->client && e->NPC && e->health > 0 && i != OW_HoloEntPub() &&
					e->client->NPC_class != CLASS_VEHICLE)
				{
					const float d = Distance(e->currentOrigin, g_entities[0].currentOrigin);
					if (d < bd)
					{
						bd = d;
						best = i;
					}
				}
			}
			return best;
		}
		if (!Q_stricmp(wer, "ziel"))
		{
			return owl.req && owl.target[0] ? OW_FixEnt(owl.target) : -1;
		}
		return OW_FixEnt(wer);
	}

	// a place: actor or anchor. Returns the eye height point in eye[], the feet in pos[], the facing in yaw
	bool OWZ_Ort(const char* a, vec3_t pos, vec3_t eye, float& yaw)
	{
		if (!Q_stricmp(a, "station"))
		{
			if (owz_station < 0 || owz_station >= owl.num)
			{
				return false;
			}
			VectorCopy(owl.st[owz_station].pos, pos);
			yaw = owl.st[owz_station].yaw;
		}
		else if (!Q_stricmp(a, "zielort"))
		{
			if (!owl.req || !owl.built || owl.failed)
			{
				return false;
			}
			VectorCopy(owl.final_pos, pos);
			yaw = owl.final_yaw;
		}
		else
		{
			const int n = OWZ_Ent(a);
			if (n < 0)
			{
				return false;
			}
			const gentity_t* e = &g_entities[n];
			VectorCopy(e->currentOrigin, pos);
			yaw = e->client ? e->client->ps.viewangles[YAW] : e->currentAngles[YAW];
			VectorCopy(pos, eye);
			// v2.45b: a hologram is drawn at 0.6 size: its face is lower
			const float sk = e->s.modelScale[2] > 0.05f ? e->s.modelScale[2] : 1.0f;
			eye[2] += (e->client && e->client->ps.viewheight > 0 ? static_cast<float>(e->client->ps.viewheight) - 4.0f : 50.0f) * sk;
			return true;
		}
		VectorCopy(pos, eye);
		eye[2] += 50.0f;
		return true;
	}

	bool OWZ_Frei(const vec3_t from, const vec3_t to, vec3_t out)
	{
		trace_t tr;
		const vec3_t mins = { -6, -6, -6 };
		const vec3_t maxs = { 6, 6, 6 };
		gi.trace(&tr, from, mins, maxs, to, ENTITYNUM_NONE, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
		if (tr.startsolid || tr.allsolid)
		{
			return false;
		}
		if (tr.fraction >= 0.97f)
		{
			VectorCopy(to, out);
			return true;
		}
		if (tr.fraction < 0.45f)
		{
			return false;
		}
		// hit a wall on the way: a bit in front of it
		vec3_t d;
		VectorSubtract(to, from, d);
		VectorMA(from, tr.fraction - 0.08f, d, out);
		return true;
	}

	// v2.45b (Joel 16.12.: Malachor-Epilog, Sidious spricht, aber die Siebte Schwester steht vor der Kamera): the camera
	// place was only tested against walls, never against bodies. A figure between camera and anchor (one that walks off
	// after "abgang", a guard, a companion) filled the shot. Now a place with a living body in the line is skipped.
	int owz_platz_ohne = -1; // the anchor of the shot (it may stand there)
	bool OWZ_KoerperImWeg(const vec3_t cam, const vec3_t look, const bool spieler_erlaubt)
	{
		vec3_t d;
		VectorSubtract(look, cam, d);
		const float len = VectorNormalize(d);
		if (len < 1.0f)
		{
			return false;
		}
		for (int i = 0; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (!e->inuse || !e->client || e->health <= 0 || i == owz_platz_ohne || (i == 0 && spieler_erlaubt))
			{
				continue;
			}
			if (e->s.eFlags & EF_NODRAW)
			{
				continue;
			}
			// the body as a vertical stick from the feet to the head: nearest point to the camera line
			for (int h = 0; h <= 4; h++)
			{
				vec3_t p, rel;
				VectorCopy(e->currentOrigin, p);
				p[2] += -20.0f + 18.0f * static_cast<float>(h);
				VectorSubtract(p, cam, rel);
				const float t = DotProduct(rel, d);
				if (t < 6.0f || t > len - 10.0f)
				{
					continue;
				}
				vec3_t nah;
				VectorMA(cam, t, d, nah);
				if (Distance(nah, p) < 20.0f)
				{
					return true;
				}
			}
		}
		return false;
	}

	// a camera place for a shot of the anchor; looks at its eyes
	bool OWZ_KameraPlatz(const char* einst, const vec3_t eye, const float yaw, vec3_t cam, vec3_t look)
	{
		VectorCopy(eye, look);
		struct versuch_t
		{
			float ang, dist, hoch;
		};
		static const versuch_t totale[] = { { 0, 300, 110 }, { 40, 300, 110 }, { -40, 300, 110 }, { 80, 260, 90 },
			{ -80, 260, 90 }, { 0, 200, 80 }, { 180, 260, 110 } };
		// Joel 16.12.: close shots straight in front of the face, chest height, from the waist up (like ESO)
		static const versuch_t nah[] = { { 0, 80, 2 }, { 12, 80, 2 }, { -12, 80, 2 }, { 0, 66, 2 }, { 25, 66, 2 } };
		static const versuch_t seite[] = { { 90, 150, 0 }, { -90, 150, 0 }, { 60, 130, 10 }, { -60, 130, 10 } };
		static const versuch_t hoch[] = { { 0, 140, 230 }, { 90, 140, 230 }, { -90, 140, 230 }, { 180, 140, 230 },
			{ 0, 100, 160 } };
		const versuch_t* v = totale;
		int nv = static_cast<int>(sizeof totale / sizeof totale[0]);
		if (!Q_stricmp(einst, "nah"))
		{
			look[2] -= 12.0f; // the face in the upper third, the subtitles from the waist down
			v = nah;
			nv = static_cast<int>(sizeof nah / sizeof nah[0]);
		}
		else if (!Q_stricmp(einst, "seite"))
		{
			v = seite;
			nv = static_cast<int>(sizeof seite / sizeof seite[0]);
		}
		else if (!Q_stricmp(einst, "hoch"))
		{
			v = hoch;
			nv = static_cast<int>(sizeof hoch / sizeof hoch[0]);
		}
		else if (!Q_stricmp(einst, "schulter"))
		{
			// over the player's shoulder towards the anchor
			const gentity_t* pl = &g_entities[0];
			vec3_t peye, dir, right;
			VectorCopy(pl->currentOrigin, peye);
			peye[2] += 52.0f;
			VectorSubtract(eye, peye, dir);
			dir[2] = 0;
			if (VectorNormalize(dir) < 1.0f)
			{
				return false;
			}
			const vec3_t up = { 0, 0, 1 };
			CrossProduct(dir, up, right);
			vec3_t want;
			VectorMA(peye, -70.0f, dir, want);
			VectorMA(want, 22.0f, right, want);
			want[2] += 8.0f;
			return OWZ_Frei(peye, want, cam) && !OWZ_KoerperImWeg(cam, eye, true);
		}
		for (int i = 0; i < nv; i++)
		{
			vec3_t fwd;
			const vec3_t ang = { 0, yaw + v[i].ang, 0 };
			AngleVectors(ang, fwd, nullptr, nullptr);
			vec3_t want;
			VectorMA(eye, v[i].dist, fwd, want);
			want[2] += v[i].hoch;
			if (OWZ_Frei(eye, want, cam) && Distance(cam, eye) > 40.0f && !OWZ_KoerperImWeg(cam, look, false))
			{
				return true;
			}
		}
		return false;
	}

	void OWZ_Blick(const vec3_t cam, const vec3_t look)
	{
		vec3_t d, ang;
		VectorSubtract(look, cam, d);
		vectoangles(d, ang);
		CGCam_SetAngles(ang);
	}

	void OWZ_KameraAn()
	{
		if (owz_kamera)
		{
			return;
		}
		OWR_KameraAus(true); // the director's preview shot, if one runs
		CGCam_Enable();
		owz_kamera = true;
		// v2.45b: who walks off ("abgang") is gone when a cutscene starts (before: up to 9 s in the shot)
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (e->inuse && e->client && ow_leaving[i] && i != OW_HoloEntPub())
			{
				OWZ_Protokoll(va("Abgang %d (%s) verschwindet vor der Szene", i, e->NPC_type ? e->NPC_type : "?"));
				if (e->NPC && e->NPC->tempGoal)
				{
					G_FreeEntity(e->NPC->tempGoal);
					e->NPC->tempGoal = nullptr;
				}
				G_FreeEntity(e);
			}
		}
		{
			// v2.45: a scene that begins with "blende" switched the camera on without a place: it showed the old place
			// of the last cutscene. Start on a shot of the player.
			vec3_t p0, e0, c0, l0;
			float y0 = 0;
			owz_platz_ohne = 0;
			if (OWZ_Ort("spieler", p0, e0, y0) && (OWZ_KameraPlatz("totale", e0, y0, c0, l0) || OWZ_KameraPlatz("hoch", e0, y0, c0, l0)))
			{
				CGCam_SetPosition(c0);
				OWZ_Blick(c0, l0);
				VectorCopy(c0, owz_cam_a);
				VectorCopy(c0, owz_cam_b);
				owz_cam_dauer = 0;
			}
		}
		gentity_t* pl = &g_entities[0];
		if (pl->inuse && !(pl->flags & FL_NOTARGET))
		{
			pl->flags |= FL_NOTARGET;
			owz_notarget = true;
		}
		// nobody shoots at a frozen player
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (e->inuse && e->client && e->NPC && e->enemy == pl)
			{
				G_ClearEnemy(e);
			}
		}
	}

	bool OWZ_Skip()
	{
		static cvar_t* sk = nullptr;
		if (!sk)
		{
			sk = gi.cvar("skippingCinematic", "0", 0);
		}
		return sk->integer != 0;
	}

	void OWZ_HaltLos(const int k)
	{
		const int n = owz_halt[k];
		gentity_t* e = &g_entities[n];
		if (e->inuse && e->client)
		{
			const int a = owz_halt_anim[k];
			if (n >= MAX_CLIENTS && (a == BOTH_SIT1 || a == BOTH_SIT2 || a == BOTH_SIT3) && PM_HasAnimation(e, BOTH_SIT2TOSTAND5))
			{
				NPC_SetAnim(e, SETANIM_BOTH, BOTH_SIT2TOSTAND5, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
				e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 1000;
			}
			else
			{
				e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 0;
			}
		}
		owz_halt[k] = owz_halt[--owz_nhalt];
		owz_halt_bis[k] = owz_halt_bis[owz_nhalt];
		owz_halt_anim[k] = owz_halt_anim[owz_nhalt];
	}

	void OWZ_Ende(const bool abbruch)
	{
		if (owz_cur < 0)
		{
			return;
		}
		gi.Printf("[Szenen] '%s' %s\n", owz_sz[owz_cur].name, abbruch ? "abgebrochen" : "fertig");
		owz_cur = -1;
		while (owz_nhalt > 0)
		{
			OWZ_HaltLos(owz_nhalt - 1);
		}
		if (owz_kamera)
		{
			owz_kamera = false;
			CGCam_Disable(); // also ends a skip (timescale back to 1)
		}
		gentity_t* pl = &g_entities[0];
		if (owz_notarget && pl->inuse)
		{
			pl->flags &= ~FL_NOTARGET;
		}
		owz_notarget = false;
		owz_blick = -1;
		owz_text_bis = 0;
		OW_HoloSzeneWeg(); // a scene's hologram goes out with it (a dialogue with it keeps it)
		if (owz_titel[0])
		{
			gi.SendServerCommand(0, va("cp \"%s\"", owz_titel));
			owz_titel[0] = 0;
		}
	}

	// runs one line. Returns the time to wait after it (ms)
	int OWZ_Zeile(const char* z)
	{
		char w[8][48] = { { 0 } };
		sscanf(z, "%47s %47s %47s %47s %47s %47s %47s %47s", w[0], w[1], w[2], w[3], w[4], w[5], w[6], w[7]);
		const char* rest = z + strlen(w[0]);
		while (*rest == ' ' || *rest == '\t')
		{
			rest++;
		}
		// v2.44 (Expertenrunde 12): "nur wert NAME N | ZEILE" / "nur nicht wert NAME N | ZEILE": the line runs only when
		// the saved value NAME is (not) exactly N. Consequences of earlier choices in later missions.
		if (!Q_stricmp(w[0], "nur"))
		{
			const bool nicht = !Q_stricmp(w[1], "nicht");
			const int o = nicht ? 1 : 0;
			const char* bar = strchr(z, '|');
			if (Q_stricmp(w[1 + o], "wert") || !bar)
			{
				return 0;
			}
			const bool gleich = OWS_GetWert(w[2 + o]) == atoi(w[3 + o]);
			const char* zeile = bar + 1;
			while (*zeile == ' ')
			{
				zeile++;
			}
			if (gleich == nicht)
			{
				if (!Q_stricmpn(zeile, "sag ", 4))
				{
					owz_sag_n++; // keep the voice file numbers in step
				}
				return 0;
			}
			char kopie[OWZ_ZLEN];
			Q_strncpyz(kopie, zeile, sizeof kopie);
			return OWZ_Zeile(kopie);
		}
		gentity_t* pl = &g_entities[0];
		const bool skip = OWZ_Skip();
		if (!Q_stricmp(w[0], "kamera"))
		{
			vec3_t pos, eye, cam, look;
			float yaw = 0;
			const bool fahrt = !Q_stricmp(w[2], "fahrt");
			// v2.45 (Joel 16.12.: leere Zwischensequenz): a shot whose figure is missing or has no free camera place
			// used to fall out, and the camera stayed where it was (a shot of an empty room). Now it falls back:
			// the same figure from the other angles, then the player.
			const char* anker = w[1];
			owz_platz_ohne = OWZ_Ent(anker);
			bool platz = OWZ_Ort(anker, pos, eye, yaw) && OWZ_KameraPlatz(fahrt ? "totale" : w[2], eye, yaw, cam, look);
			if (!platz && OWZ_Ort(anker, pos, eye, yaw))
			{
				platz = OWZ_KameraPlatz("totale", eye, yaw, cam, look) || OWZ_KameraPlatz("seite", eye, yaw, cam, look) ||
					OWZ_KameraPlatz("hoch", eye, yaw, cam, look);
			}
			if (!platz && Q_stricmp(anker, "spieler"))
			{
				OWZ_Protokoll(va("kamera %s %s: Figur fehlt oder kein Platz -> Ersatz-Schnitt auf den Spieler", w[1], w[2]));
				anker = "spieler";
				owz_platz_ohne = 0;
				platz = OWZ_Ort(anker, pos, eye, yaw) && (OWZ_KameraPlatz(fahrt ? "totale" : w[2], eye, yaw, cam, look) ||
					OWZ_KameraPlatz("totale", eye, yaw, cam, look) || OWZ_KameraPlatz("seite", eye, yaw, cam, look) ||
					OWZ_KameraPlatz("hoch", eye, yaw, cam, look));
			}
			if (!platz)
			{
				gi.Printf(S_COLOR_YELLOW "[Szenen] kamera %s %s: kein freier Platz, Schnitt faellt aus\n", w[1], w[2]);
				OWZ_Protokoll(va("kamera %s %s: kein Platz, Schnitt faellt aus", w[1], w[2]));
				return 0;
			}
			OWZ_KameraAn();
			OWZ_Protokoll(va("kamera %s %s -> %s, Figur %d, Kamera %.0f %.0f %.0f", w[1], w[2], anker, OWZ_Ent(anker),
				cam[0], cam[1], cam[2]));
			owz_prot_pruef = level.time + 700;
			CGCam_SetPosition(cam);
			OWZ_Blick(cam, look);
			VectorCopy(cam, owz_cam_a);
			VectorCopy(cam, owz_cam_b);
			owz_cam_t0 = level.time;
			owz_cam_dauer = 0;
			const int n = OWZ_Ent(anker);
			owz_blick = n;
			VectorCopy(look, owz_blick_pos);
			if (fahrt)
			{
				vec3_t nah, d;
				VectorSubtract(look, cam, d);
				VectorMA(cam, 0.55f, d, nah);
				const float sek = w[3][0] ? static_cast<float>(atof(w[3])) : 4.0f;
				CGCam_Move(nah, sek * 1000.0f);
				VectorCopy(nah, owz_cam_b);
				owz_cam_dauer = static_cast<int>(sek * 1000.0f);
			}
			return 0;
		}
		if (!Q_stricmp(w[0], "blende"))
		{
			OWZ_KameraAn();
			const float sek = w[2][0] ? static_cast<float>(atof(w[2])) : 1.0f;
			vec4_t schwarz = { 0, 0, 0, 1 }, klar = { 0, 0, 0, 0 };
			if (!Q_stricmp(w[1], "schwarz"))
			{
				CGCam_Fade(klar, schwarz, sek * 1000.0f);
			}
			else
			{
				CGCam_Fade(schwarz, klar, sek * 1000.0f);
			}
			return static_cast<int>(sek * 1000.0f);
		}
		if (!Q_stricmp(w[0], "sag"))
		{
			// sag WER [als NAME...] [dauer S] | Text
			const char* bar = strchr(z, '|');
			const char* text = bar ? bar + 1 : "";
			while (*text == ' ')
			{
				text++;
			}
			char kopf[160];
			Q_strncpyz(kopf, rest, sizeof kopf);
			if (char* b = strchr(kopf, '|'))
			{
				*b = 0;
			}
			float dauer = 0;
			if (char* d = const_cast<char*>(Q_stristr(kopf, " dauer ")))
			{
				dauer = static_cast<float>(atof(d + 7));
				*d = 0;
			}
			char name[48] = { 0 };
			if (char* a = const_cast<char*>(Q_stristr(kopf, " als ")))
			{
				Q_strncpyz(name, a + 5, sizeof name);
				*a = 0;
			}
			OWZ_Trim(kopf);
			OWZ_Trim(name);
			const int n = OWZ_Ent(w[1]);
			if (!name[0])
			{
				Q_strncpyz(name, n == 0 ? "Du" : n > 0 && g_entities[n].fullName && g_entities[n].fullName[0] ? g_entities[n].fullName : w[1],
					sizeof name);
			}
			owz_sag_n++;
			int ms = dauer > 0 ? static_cast<int>(dauer * 1000.0f) + 600 : 1600 + 55 * static_cast<int>(strlen(text));
			ms = ms < 2500 ? 2500 : ms > 14000 ? 14000 : ms;
			if (skip)
			{
				return 0;
			}
			Q_strncpyz(owz_wer, name, sizeof owz_wer);
			Q_strncpyz(owz_text, text, sizeof owz_text);
			owz_text_bis = level.time + ms;
			const char* path = va("sound/ow_stimme/sz_%s_%d.mp3", owz_sz[owz_cur].name, owz_sag_n);
			if (OW_HoloFileExistsPub(path))
			{
				char keep[MAX_QPATH];
				Q_strncpyz(keep, path, sizeof keep);
				const gentity_t* sp = n >= 0 ? &g_entities[n] : pl;
				G_SoundOnEnt(sp, (n >= 0 && n == OW_HoloEntPub()) || n < 0 ? CHAN_VOICE_GLOBAL : CHAN_VOICE, keep);
			}
			return ms;
		}
		if (!Q_stricmp(w[0], "geh"))
		{
			const int n = OWZ_Ent(w[1]);
			vec3_t pos, eye;
			float yaw;
			if (n < MAX_CLIENTS || !g_entities[n].NPC || !OWZ_Ort(w[2], pos, eye, yaw))
			{
				return 0;
			}
			gentity_t* e = &g_entities[n];
			vec3_t d, ziel;
			VectorSubtract(pos, e->currentOrigin, d);
			d[2] = 0;
			const float len = VectorLength(d);
			if (len < 60.0f)
			{
				return 0;
			}
			VectorMA(e->currentOrigin, (len - 50.0f) / len, d, ziel); // stop a step in front
			ziel[2] = pos[2];
			if (!Q_stricmp(w[3], "renn"))
			{
				e->NPC->scriptFlags &= ~SCF_WALKING;
				e->NPC->scriptFlags |= SCF_RUNNING;
			}
			else
			{
				e->NPC->scriptFlags &= ~SCF_RUNNING;
				e->NPC->scriptFlags |= SCF_WALKING;
			}
			ow_next_roam[n] = 0x7fffffff;
			NPC_SetMoveGoal(e, ziel, 24, qfalse);
			e->NPC->goalEntity = e->NPC->tempGoal;
			e->NPC->goalRadius = 24;
			return 0;
		}
		if (!Q_stricmp(w[0], "anim") || !Q_stricmp(w[0], "auf"))
		{
			const int n = OWZ_Ent(w[1]);
			if (n < 0)
			{
				return 0;
			}
			gentity_t* e = &g_entities[n];
			for (int k = 0; k < owz_nhalt; k++)
			{
				if (owz_halt[k] == n)
				{
					OWZ_HaltLos(k);
					break;
				}
			}
			if (!Q_stricmp(w[0], "auf") || !e->client)
			{
				return 0;
			}
			const int a = GetIDForString(animTable, w[2]);
			if (a < 0 || !PM_HasAnimation(e, a))
			{
				gi.Printf(S_COLOR_YELLOW "[Szenen] Animation '%s' fehlt bei %s\n", w[2], e->NPC_type ? e->NPC_type : "?");
				return 0;
			}
			const float sek = w[3][0] ? static_cast<float>(atof(w[3])) : 0.0f;
			NPC_SetAnim(e, SETANIM_BOTH, a, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
			const int len = PM_AnimLength(e->client->clientInfo.animFileIndex, static_cast<animNumber_t>(a));
			e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = sek > 0 ? static_cast<int>(sek * 1000.0f) : len > 0 ? len : 1000;
			if (owz_nhalt < 8 && (sek <= 0 || sek > 1.5f))
			{
				owz_halt[owz_nhalt] = n;
				owz_halt_anim[owz_nhalt] = a;
				owz_halt_bis[owz_nhalt] = sek > 0 ? level.time + static_cast<int>(sek * 1000.0f) : 0x7fffffff;
				owz_nhalt++;
			}
			return 0;
		}
		if (!Q_stricmp(w[0], "blick"))
		{
			const int n = OWZ_Ent(w[1]);
			vec3_t pos, eye;
			float yaw;
			if (n < MAX_CLIENTS || !g_entities[n].NPC || !OWZ_Ort(w[2], pos, eye, yaw))
			{
				return 0;
			}
			vec3_t d;
			VectorSubtract(pos, g_entities[n].currentOrigin, d);
			g_entities[n].NPC->desiredYaw = vectoyaw(d);
			return 0;
		}
		if (!Q_stricmp(w[0], "warte"))
		{
			return skip ? 0 : static_cast<int>(atof(w[1]) * 1000.0f);
		}
		if (!Q_stricmp(w[0], "holo"))
		{
			const gentity_t* h = OW_HoloSzeneSpawn(rest, pl);
			OWZ_Protokoll(h ? va("holo %s -> Figur %d (%s)", rest, h->s.number, h->NPC_type ? h->NPC_type : "?")
				: va("holo %s -> FEHLT (keine Figur oder kein Platz)", rest));
			return 0;
		}
		if (!Q_stricmp(w[0], "holoweg"))
		{
			OW_HoloSzeneWeg();
			return 0;
		}
		if (!Q_stricmp(w[0], "titel"))
		{
			if (owz_sz[owz_cur].kino)
			{
				Q_strncpyz(owz_titel, rest, sizeof owz_titel);
			}
			else
			{
				gi.SendServerCommand(0, va("cp \"%s\"", rest));
			}
			return 0;
		}
		if (!Q_stricmp(w[0], "befehl"))
		{
			OW_RunCommandString(rest, -1);
			return 0;
		}
		gi.Printf(S_COLOR_YELLOW "[Szenen] unbekannte Zeile: %s\n", z);
		return 0;
	}
}

bool OWZ_Laeuft()
{
	return owz_cur >= 0;
}

bool OWZ_Kino()
{
	return owz_cur >= 0 && owz_kamera;
}

// plays a scene (station = index of the level station it belongs to, -1 none). false = unknown or busy
bool OWZ_Play(const char* name, const int station)
{
	const int i = OWZ_Find(name);
	const gentity_t* pl = &g_entities[0];
	if (i < 0)
	{
		gi.Printf(S_COLOR_YELLOW "[Szenen] Szene '%s' fehlt in openworld/szenen.txt\n", name);
		return false;
	}
	if (owz_cur >= 0 || !pl->inuse || !pl->client || pl->health <= 0)
	{
		return false;
	}
	owz_cur = i;
	owz_pc = 0;
	owz_weiter = level.time;
	owz_start = level.time;
	owz_station = station;
	owz_sag_n = 0;
	owz_titel[0] = 0;
	owz_blick = -1;
	gi.Printf("[Szenen] '%s' beginnt\n", name);
	OWZ_Protokoll(va("Szene '%s' beginnt (Holo %d)", name, OW_HoloEntPub()));
	return true;
}

int OWZ_Wann(const char* name)
{
	const int i = OWZ_Find(name);
	return i >= 0 ? owz_sz[i].wann : 0;
}

void OWZ_Reset()
{
	if (owz_cur >= 0)
	{
		OWZ_Ende(true);
	}
	owz_cur = -1;
	owz_nhalt = 0;
	owz_text_bis = 0;
	owz_kamera = false;
	owz_notarget = false;
	owz_geladen = false; // read again on every map (Joel can change the file)
}

// every game frame (OW_RunFrame)
void OWZ_Frame()
{
	gentity_t* pl = &g_entities[0];
	if (owz_cur < 0)
	{
		// a quest goal's scene that is due (two checks per second, never during a talk or a fight)
		if (level.time >= owz_naechste_pruefung && pl->inuse && pl->client && pl->health > 0 && !OW_DialogOffen())
		{
			owz_naechste_pruefung = level.time + 500;
			char name[40];
			if (OWQ_SzeneFaellig(name, sizeof name) && OWZ_Play(name, -1))
			{
				OWQ_SzeneGespielt(name);
			}
		}
		return;
	}
	if (!pl->inuse || !pl->client || pl->health <= 0 || level.time - owz_start > OWZ_MAX_DAUER)
	{
		OWZ_Ende(true);
		return;
	}
	for (int k = owz_nhalt - 1; k >= 0; k--)
	{
		const int n = owz_halt[k];
		gentity_t* e = &g_entities[n];
		if (!e->inuse || !e->client || e->health <= 0)
		{
			owz_halt[k] = owz_halt[--owz_nhalt];
			owz_halt_bis[k] = owz_halt_bis[owz_nhalt];
			owz_halt_anim[k] = owz_halt_anim[owz_nhalt];
			continue;
		}
		if (level.time >= owz_halt_bis[k])
		{
			OWZ_HaltLos(k);
			continue;
		}
		if (e->client->ps.legsAnimTimer < 300)
		{
			e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 600; // keep holding it
		}
		if (n >= MAX_CLIENTS)
		{
			VectorClear(e->client->ps.velocity);
		}
	}
	if (owz_kamera && owz_blick >= 0 && g_entities[owz_blick].inuse && level.time - owz_weiter < 0)
	{
		// the camera follows the one it looks at (only the angle)
		const gentity_t* e = &g_entities[owz_blick];
		vec3_t look;
		VectorCopy(e->currentOrigin, look);
		look[2] += e->client && e->client->ps.viewheight > 0 ? static_cast<float>(e->client->ps.viewheight) - 4.0f : 50.0f;
		if (Distance(look, owz_blick_pos) > 8.0f || owz_cam_dauer > 0)
		{
			vec3_t cam;
			const float f = owz_cam_dauer > 0 ? static_cast<float>(level.time - owz_cam_t0) / static_cast<float>(owz_cam_dauer) : 1.0f;
			const float g = f > 1.0f ? 1.0f : f < 0.0f ? 0.0f : f;
			for (int i = 0; i < 3; i++)
			{
				cam[i] = owz_cam_a[i] + (owz_cam_b[i] - owz_cam_a[i]) * g;
			}
			OWZ_Blick(cam, look);
			VectorCopy(look, owz_blick_pos);
		}
	}
	if (owz_prot_pruef && level.time >= owz_prot_pruef)
	{
		// v2.45: 0.7 s after a cut: were the player and the figure of the shot really drawn?
		owz_prot_pruef = 0;
		const int n = owz_blick;
		const bool sp = OW_KuerzlichGezeichnet(0);
		if (n > 0 && n < MAX_GENTITIES && g_entities[n].inuse)
		{
			const bool fz = OW_KuerzlichGezeichnet(n);
			OWZ_Protokoll(va("  gezeichnet: Spieler %s, Figur %d (%s) %s%s", sp ? "ja" : "NEIN", n,
				g_entities[n].NPC_type ? g_entities[n].NPC_type : "?", fz ? "ja" : "NEIN",
				g_entities[n].s.eFlags & EF_NODRAW ? " EF_NODRAW" : ""));
		}
		else
		{
			OWZ_Protokoll(va("  gezeichnet: Spieler %s", sp ? "ja" : "NEIN"));
		}
	}
	int guard = 0;
	while (owz_cur >= 0 && level.time >= owz_weiter && guard++ < 24)
	{
		const owz_szene_t& s = owz_sz[owz_cur];
		if (owz_pc >= s.nz)
		{
			OWZ_Ende(false);
			return;
		}
		const int ms = OWZ_Zeile(owz_z[s.z0 + owz_pc]);
		owz_pc++;
		owz_weiter = level.time + ms;
	}
}

// the subtitle for cgame (g_openworld_dialog.cpp draws it)
bool OWZ_Untertitel(const char*& wer, const char*& text, float& alpha, bool& kino)
{
	if (owz_text_bis <= level.time || !owz_text[0])
	{
		return false;
	}
	wer = owz_wer;
	text = owz_text;
	const int rest = owz_text_bis - level.time;
	alpha = rest < 400 ? static_cast<float>(rest) / 400.0f : 1.0f;
	kino = owz_kamera;
	return true;
}

// v2.43 (Joel 16.12.: "der Player war nicht in der Zwischensequenz"): the engine skips drawing the player while a
// scripted camera runs (cg_players.cpp CG_Player, in_camera). Our scenes show him: cgame asks here.
bool OWZ_SpielerZeigen()
{
	return owz_kamera;
}

