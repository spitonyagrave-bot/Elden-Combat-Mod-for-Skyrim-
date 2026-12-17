// ======================================================================
// v2.53 (Joel 17.12.2026, Whiteboard 2 "Ankunft und Unterwelt"). Included at the end of g_openworld.cpp after
// g_openworld_regie.inc (same unit: spawner, syndicates, world scenes, director).
//
// 1. LANDUNG (Joel 17.12. 09:27: "die Animation des Fliegers, der langsam runterkommt und landet, danach wechselt die
//    Kamera auf dich in der Open World"): after a hyperspace jump a ship comes down slowly on a free place with open
//    sky near the arrival point and lands. The camera watches it from beside the player, then moves behind the player
//    and gives control back. The ship stays parked there for this visit. Use skips. No open sky / no room = no ship.
//    Model: an existing map model of the game (md3), checked on disk; its size is read from the file itself.
//    Console: ow_landung 0 off, ow_landung_modell PATH (own md3), ow_landung_test (play it here now).
// 2. LANDEWACHE: on a map ruled by a syndicate, two of its people wait at the landed ship (landing fee = protection
//    money of this map, so no collector comes after paying). Members of the ruling syndicate are waved through.
// 3. REVIER-STIMMEN: the ruling syndicate's guards say a line when the player walks past (at most every 40 s).
// 4. HITZE: with a bounty on you, Spice in the bag or a law faction that hates you, a checkpoint may wait for you after
//    the quiet window of the arrival (once per visit, chance by heat). Uses the world scene "Kontrolle".
// 5. SCHIFF: $r5 (the droid's report of the last mission, wanted level, apprentice) and "schiff route 1|2|3"
//    (smuggling run from the ship: safe/normal/hot, payout and checkpoint risk).
// Everything writes into openworld/landung_protokoll.txt (also in the report file).
// ======================================================================

extern void SetClientViewAngle(gentity_t* ent, vec3_t angle);
extern void CGCam_Enable();
extern void CGCam_Disable();
extern void CGCam_SetPosition(vec3_t org);
extern void CGCam_SetAngles(vec3_t ang);
extern void CGCam_Move(vec3_t dest, float duration);
bool OWW_HitzeKontrolle(const gentity_t* player, const char* grund); // g_openworld_welt.inc (v2.53)

namespace
{
	enum { OWLD_AUS = 0, OWLD_WARTE, OWLD_SINKT, OWLD_STEHT, OWLD_ZUM_SPIELER, OWLD_FERTIG };

	struct owld_t
	{
		int phase;
		int t0, phase_t;
		int ent;          // the ship entity (-1 none)
		vec3_t pad;       // floor point under the ship's middle
		vec3_t top;       // where the descent starts
		float yaw0, yaw1;
		vec3_t mins, maxs; // model bounds (md3 frame 0)
		vec3_t cam;
		bool kamera;
		int start_um;     // level.time the landing may begin
		char modell[MAX_QPATH];
	};
	owld_t owld;
	int owld_last_time = 0;
	bool owld_prot_neu = true;
	int owld_prot_n = 0;

	// landing guards + voices + heat
	bool owld_wachen_gesetzt = false;
	int owld_stimme_next = 0;
	int owld_hitze_um = 0;      // 0 = decided / nothing to do
	bool owld_hitze_gewuerfelt = false;

	const float OWLD_SINK_MS = 7000.0f;
	const int OWLD_STEH_MS = 1300;
	const int OWLD_MOVE_MS = 1400;

	void OWLD_Prot(const char* text)
	{
		if (owld_prot_n >= 60)
		{
			return;
		}
		fileHandle_t f = 0;
		gi.FS_FOpenFile("openworld/landung_protokoll.txt", &f, owld_prot_neu ? FS_WRITE : FS_APPEND);
		if (!f)
		{
			return;
		}
		owld_prot_neu = false;
		owld_prot_n++;
		const char* z = va("%s %6.1fs %s\r\n", level.mapname, static_cast<float>(level.time) / 1000.0f, text);
		gi.FS_Write(z, static_cast<int>(strlen(z)), f);
		gi.FS_FCloseFile(f);
	}

	int OWLD_LeseInt(const unsigned char* b, const int o)
	{
		return static_cast<int>(static_cast<unsigned>(b[o]) | static_cast<unsigned>(b[o + 1]) << 8 |
			static_cast<unsigned>(b[o + 2]) << 16 | static_cast<unsigned>(b[o + 3]) << 24);
	}

	float OWLD_LeseFloat(const unsigned char* b, const int o)
	{
		const int i = OWLD_LeseInt(b, o);
		float f;
		memcpy(&f, &i, sizeof f);
		return f;
	}

	// the size of an md3 model, read from the file (header "IDP3", frame 0 bounds). false = not there / no md3
	bool OWLD_Md3Groesse(const char* pfad, vec3_t mins, vec3_t maxs)
	{
		unsigned char* buf = nullptr;
		const long len = gi.FS_ReadFile(pfad, reinterpret_cast<void**>(&buf));
		if (len <= 0 || !buf)
		{
			return false;
		}
		bool ok = false;
		if (len >= 108 && buf[0] == 'I' && buf[1] == 'D' && buf[2] == 'P' && buf[3] == '3')
		{
			const int frames = OWLD_LeseInt(buf, 76);
			const int ofs = OWLD_LeseInt(buf, 92);
			if (frames > 0 && ofs > 0 && ofs + 24 <= len)
			{
				for (int k = 0; k < 3; k++)
				{
					mins[k] = OWLD_LeseFloat(buf, ofs + k * 4);
					maxs[k] = OWLD_LeseFloat(buf, ofs + 12 + k * 4);
				}
				ok = maxs[0] > mins[0] && maxs[1] > mins[1] && maxs[2] > mins[2] && maxs[0] - mins[0] < 4000.0f &&
					maxs[1] - mins[1] < 4000.0f && maxs[2] - mins[2] < 2000.0f;
			}
		}
		gi.FS_FreeFile(buf);
		return ok;
	}

	// which ship: Empire era on the dark side = Lambda shuttle, otherwise the game's shuttle; own model by cvar
	bool OWLD_ModellWahl()
	{
		const char* eigen = gi.cvar("ow_landung_modell", "", CVAR_ARCHIVE)->string;
		const int aera = ow_aera ? ow_aera->integer : 1;
		const bool imp = aera != 1 && OW_PlayerSide() != 1;
		const char* liste[6];
		int n = 0;
		if (eigen[0])
		{
			liste[n++] = eigen;
		}
		if (imp)
		{
			liste[n++] = "models/map_objects/cinematics/imp_shuttle.md3";
		}
		liste[n++] = "models/map_objects/cinematics/shuttle.md3";
		liste[n++] = "models/map_objects/imp_mine/shuttle.md3";
		liste[n++] = "models/map_objects/imp_detention/transport.md3";
		for (int i = 0; i < n; i++)
		{
			if (OWLD_Md3Groesse(liste[i], owld.mins, owld.maxs))
			{
				Q_strncpyz(owld.modell, liste[i], sizeof owld.modell);
				return true;
			}
			OWLD_Prot(va("Modell fehlt oder ist kein md3: %s", liste[i]));
		}
		return false;
	}

	// a free place with open sky for the ship near the player
	bool OWLD_PlatzSuchen(const gentity_t* pl)
	{
		const float hx = (owld.maxs[0] - owld.mins[0]) * 0.5f, hy = (owld.maxs[1] - owld.mins[1]) * 0.5f;
		const float halb = (hx > hy ? hx : hy) * 0.8f; // a little smaller than the model: wings may stick out
		const float hoch = owld.maxs[2] - owld.mins[2];
		const float rad = sqrtf(hx * hx + hy * hy);
		vec3_t bmin = { -halb, -halb, 0 }, bmax = { halb, halb, hoch * 0.8f };
		const float abst[3] = { rad + 160.0f, rad + 320.0f, rad + 520.0f };
		const int start = Q_irand(0, 15);
		for (const float d : abst)
		{
			for (int k = 0; k < 16; k++)
			{
				const float w = static_cast<float>((start + k) % 16) * (M_PI * 2.0f / 16.0f);
				vec3_t c = { pl->currentOrigin[0] + d * cosf(w), pl->currentOrigin[1] + d * sinf(w), pl->currentOrigin[2] + 48.0f };
				// the way there must be free (no ship behind a wall)
				trace_t tr;
				vec3_t auge;
				VectorCopy(pl->currentOrigin, auge);
				auge[2] += 48.0f;
				gi.trace(&tr, auge, nullptr, nullptr, c, pl->s.number, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
				if (tr.fraction < 1.0f || tr.startsolid)
				{
					continue;
				}
				// floor
				vec3_t unten;
				VectorCopy(c, unten);
				unten[2] -= 400.0f;
				gi.trace(&tr, c, nullptr, nullptr, unten, ENTITYNUM_NONE, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
				if (tr.fraction >= 1.0f || tr.startsolid || tr.plane.normal[2] < 0.85f || fabs(tr.endpos[2] - pl->currentOrigin[2]) > 140.0f)
				{
					continue;
				}
				vec3_t boden;
				VectorCopy(tr.endpos, boden);
				if (OW_InSperre(boden))
				{
					continue;
				}
				// open sky: straight up at least 900 units free (or the sky itself)
				vec3_t oben;
				VectorCopy(boden, oben);
				oben[2] += 3000.0f;
				vec3_t a;
				VectorCopy(boden, a);
				a[2] += 16.0f;
				gi.trace(&tr, a, nullptr, nullptr, oben, ENTITYNUM_NONE, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
				const float frei = tr.endpos[2] - boden[2];
				const bool himmel = tr.fraction >= 1.0f || (tr.surfaceFlags & SURF_SKY);
				if (!himmel || frei < 900.0f)
				{
					continue;
				}
				// the whole ship fits on the way down
				const float sh = frei - hoch - 40.0f < 1400.0f ? frei - hoch - 40.0f : 1400.0f;
				if (sh < 700.0f)
				{
					continue;
				}
				vec3_t von, bis;
				VectorCopy(boden, von);
				von[2] += sh;
				VectorCopy(boden, bis);
				bis[2] += 8.0f;
				gi.trace(&tr, von, bmin, bmax, bis, ENTITYNUM_NONE, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
				if (tr.startsolid || tr.allsolid || tr.fraction < 0.98f)
				{
					continue;
				}
				// not on top of a figure
				gentity_t* liste[MAX_GENTITIES];
				vec3_t amin = { boden[0] - halb, boden[1] - halb, boden[2] }, amax = { boden[0] + halb, boden[1] + halb, boden[2] + hoch };
				const int nn = gi.EntitiesInBox(amin, amax, liste, MAX_GENTITIES);
				bool belegt = false;
				for (int j = 0; j < nn && !belegt; j++)
				{
					belegt = liste[j]->client != nullptr;
				}
				if (belegt)
				{
					continue;
				}
				VectorCopy(boden, owld.pad);
				VectorCopy(boden, owld.top);
				owld.top[2] += sh;
				return true;
			}
		}
		return false;
	}

	void OWLD_SchiffSetzen(const float h, const float yaw)
	{
		if (owld.ent < MAX_CLIENTS)
		{
			return;
		}
		gentity_t* e = &g_entities[owld.ent];
		vec3_t p;
		VectorCopy(owld.pad, p);
		p[2] += h - owld.mins[2]; // the model's floor on the ground
		G_SetOrigin(e, p);
		const vec3_t ang = { 0, yaw, 0 };
		G_SetAngles(e, ang);
		gi.linkentity(e);
	}

	void OWLD_SchiffMitte(vec3_t out)
	{
		if (owld.ent >= MAX_CLIENTS)
		{
			VectorCopy(g_entities[owld.ent].currentOrigin, out);
			out[2] += (owld.mins[2] + owld.maxs[2]) * 0.5f;
		}
		else
		{
			VectorCopy(owld.pad, out);
		}
	}

	void OWLD_Blick(const vec3_t cam, const vec3_t ziel)
	{
		vec3_t d, ang;
		VectorSubtract(ziel, cam, d);
		vectoangles(d, ang);
		CGCam_SetAngles(ang);
	}

	void OWLD_KameraAus()
	{
		if (owld.kamera)
		{
			owld.kamera = false;
			if (!OWZ_Laeuft())
			{
				CGCam_Disable(); // a cutscene that took over keeps its own camera
			}
		}
		gentity_t* pl = &g_entities[0];
		if (pl->inuse)
		{
			pl->flags &= ~FL_NOTARGET;
		}
	}

	// the parked ship keeps people from spawning inside it (the walk net ignores the model)
	void OWLD_Sperre()
	{
		if (ow_num_sperren >= OW_MAX_SPERREN)
		{
			return;
		}
		const float hx = (owld.maxs[0] - owld.mins[0]) * 0.5f, hy = (owld.maxs[1] - owld.mins[1]) * 0.5f;
		const float r = (hx > hy ? hx : hy) + 32.0f;
		ow_sperre_min[ow_num_sperren][0] = owld.pad[0] - r;
		ow_sperre_min[ow_num_sperren][1] = owld.pad[1] - r;
		ow_sperre_min[ow_num_sperren][2] = owld.pad[2];
		ow_sperre_max[ow_num_sperren][0] = owld.pad[0] + r;
		ow_sperre_max[ow_num_sperren][1] = owld.pad[1] + r;
		ow_sperre_max[ow_num_sperren][2] = owld.pad[2] + owld.maxs[2] - owld.mins[2];
		ow_num_sperren++;
	}

	// a camera place beside the player that sees the landing place
	void OWLD_KameraPlatz(const gentity_t* pl)
	{
		vec3_t auge, zu, rechts;
		VectorCopy(pl->currentOrigin, auge);
		auge[2] += 40.0f;
		VectorSubtract(owld.pad, auge, zu);
		zu[2] = 0;
		VectorNormalize(zu);
		rechts[0] = zu[1];
		rechts[1] = -zu[0];
		rechts[2] = 0;
		vec3_t want;
		VectorMA(auge, -170.0f, zu, want);
		VectorMA(want, 90.0f, rechts, want);
		want[2] += 30.0f;
		trace_t tr;
		const vec3_t mn = { -8, -8, -8 }, mx = { 8, 8, 8 };
		gi.trace(&tr, auge, mn, mx, want, pl->s.number, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
		VectorCopy(tr.endpos, owld.cam);
	}

	void OWLD_Start(gentity_t* pl, const bool test)
	{
		owld.phase = OWLD_AUS;
		if (!OWLD_ModellWahl())
		{
			OWLD_Prot("keine Landung: kein Schiffsmodell gefunden");
			return;
		}
		if (!OWLD_PlatzSuchen(pl))
		{
			OWLD_Prot(va("keine Landung: kein freier Platz mit offenem Himmel (Modell %s, %.0f x %.0f x %.0f)", owld.modell,
				owld.maxs[0] - owld.mins[0], owld.maxs[1] - owld.mins[1], owld.maxs[2] - owld.mins[2]));
			if (test)
			{
				gi.Printf("[Landung] kein freier Platz mit offenem Himmel hier\n");
			}
			return;
		}
		gentity_t* e = G_Spawn();
		if (!e)
		{
			return;
		}
		e->classname = "ow_landeschiff";
		e->s.eType = ET_GENERAL;
		e->s.modelindex = G_ModelIndex(owld.modell);
		e->contents = 0;
		e->clipmask = 0;
		VectorCopy(owld.mins, e->mins);
		VectorCopy(owld.maxs, e->maxs);
		owld.ent = e->s.number;
		// it comes in from the side away from the player and turns a little while it sinks
		vec3_t d;
		VectorSubtract(owld.pad, pl->currentOrigin, d);
		owld.yaw1 = vectoyaw(d) + 90.0f;
		owld.yaw0 = owld.yaw1 - 35.0f;
		OWLD_SchiffSetzen(owld.top[2] - owld.pad[2], owld.yaw0);
		OWLD_KameraPlatz(pl);
		CGCam_Enable();
		owld.kamera = true;
		CGCam_SetPosition(owld.cam);
		vec3_t m;
		OWLD_SchiffMitte(m);
		OWLD_Blick(owld.cam, m);
		pl->flags |= FL_NOTARGET;
		owld.phase = OWLD_SINKT;
		owld.t0 = owld.phase_t = level.time;
		OWLD_Sperre();
		OWLD_Prot(va("Landung beginnt: %s bei %.0f %.0f %.0f, Hoehe %.0f", owld.modell, owld.pad[0], owld.pad[1], owld.pad[2],
			owld.top[2] - owld.pad[2]));
	}

	void OWLD_Ende(const char* grund)
	{
		if (owld.ent >= MAX_CLIENTS)
		{
			OWLD_SchiffSetzen(0, owld.yaw1); // parked
		}
		OWLD_KameraAus();
		owld.phase = OWLD_FERTIG;
		owld.phase_t = level.time;
		OWLD_Prot(va("Landung fertig (%s)", grund));
	}

	bool OWLD_Ueberspringen(const gentity_t* pl)
	{
		static cvar_t* sk = nullptr;
		if (!sk)
		{
			sk = gi.cvar("skippingCinematic", "0", 0);
		}
		return sk->integer || (pl->client && (pl->client->usercmd.buttons & BUTTON_USE) && level.time - owld.t0 > 600);
	}

	void OWLD_Lauf(gentity_t* pl)
	{
		if (owld.phase < OWLD_SINKT || owld.phase >= OWLD_FERTIG)
		{
			return;
		}
		if (pl->health <= 0 || OWZ_Laeuft() || OW_DialogOffen())
		{
			OWLD_Ende("unterbrochen");
			return;
		}
		if (OWLD_Ueberspringen(pl))
		{
			OWLD_Ende("uebersprungen");
			return;
		}
		const int t = level.time - owld.phase_t;
		vec3_t m;
		if (owld.phase == OWLD_SINKT)
		{
			float s = static_cast<float>(t) / OWLD_SINK_MS;
			s = s > 1.0f ? 1.0f : s;
			const float rest = 1.0f - s;
			const float h = (owld.top[2] - owld.pad[2]) * rest * rest * rest; // fast at first, very slow at the end
			OWLD_SchiffSetzen(h, owld.yaw0 + (owld.yaw1 - owld.yaw0) * (1.0f - rest * rest));
			OWLD_SchiffMitte(m);
			OWLD_Blick(owld.cam, m);
			if (s >= 1.0f)
			{
				owld.phase = OWLD_STEHT;
				owld.phase_t = level.time;
			}
			return;
		}
		if (owld.phase == OWLD_STEHT)
		{
			OWLD_SchiffMitte(m);
			OWLD_Blick(owld.cam, m);
			if (t >= OWLD_STEH_MS)
			{
				// the player looks at the ship; the camera moves behind him (where the game's own camera will be)
				vec3_t d, ang = { 0, 0, 0 };
				VectorSubtract(owld.pad, pl->currentOrigin, d);
				ang[YAW] = vectoyaw(d);
				SetClientViewAngle(pl, ang);
				vec3_t fwd, ziel, auge;
				AngleVectors(ang, fwd, nullptr, nullptr);
				VectorCopy(pl->currentOrigin, auge);
				auge[2] += pl->client ? pl->client->ps.viewheight : 40.0f;
				VectorMA(auge, -110.0f, fwd, ziel);
				ziel[2] += 12.0f;
				trace_t tr;
				const vec3_t mn = { -8, -8, -8 }, mx = { 8, 8, 8 };
				gi.trace(&tr, auge, mn, mx, ziel, pl->s.number, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
				VectorCopy(tr.endpos, ziel);
				CGCam_Move(ziel, static_cast<float>(OWLD_MOVE_MS));
				VectorCopy(ziel, owld.cam);
				OWLD_Blick(ziel, m);
				owld.phase = OWLD_ZUM_SPIELER;
				owld.phase_t = level.time;
			}
			return;
		}
		if (owld.phase == OWLD_ZUM_SPIELER && t >= OWLD_MOVE_MS)
		{
			OWLD_Ende("normal");
		}
	}

	// ---------------- landing guards ----------------
	void OWLD_Wachen()
	{
		if (owld_wachen_gesetzt || ow_syn_herr < 0 || ow_num_fix + 2 > OW_MAX_FIX || owld.phase == OWLD_AUS)
		{
			return;
		}
		owld_wachen_gesetzt = true;
		const int s = ow_syn_herr;
		// beside the ship, on the side of the player
		vec3_t zu, quer;
		VectorSubtract(g_entities[0].currentOrigin, owld.pad, zu);
		zu[2] = 0;
		VectorNormalize(zu);
		quer[0] = -zu[1];
		quer[1] = zu[0];
		quer[2] = 0;
		const float hx = (owld.maxs[0] - owld.mins[0]) * 0.5f, hy = (owld.maxs[1] - owld.mins[1]) * 0.5f;
		const float r = (hx > hy ? hx : hy) + 70.0f;
		for (int k = 0; k < 2; k++)
		{
			vec3_t p;
			VectorMA(owld.pad, r, zu, p);
			VectorMA(p, k ? -70.0f : 70.0f, quer, p);
			p[2] += 8.0f;
			const float yaw = vectoyaw(zu);
			const int fi = ow_num_fix;
			OW_AddFixedImpl(ow_syn[s].typen, k ? "landewache2" : "landewache", va("Landewache (%s)", ow_syn[s].kurz), p, yaw, false,
				"wache", OW_SeiteWort(ow_syn[s].seite), false, -1, -1, -1);
			if (ow_num_fix > fi)
			{
				ow_fix_fluechtig[fi] = true; // for this visit only
				ow_types[ow_fix[fi].type].syn1 = s + 1;
			}
		}
		OWLD_Prot(va("Landewache: %s", ow_syn[s].show));
	}

	// ---------------- voices of the turf ----------------
	const char* OWLD_Stimme(const int s, const bool mitglied, const bool rivale)
	{
		const char* key = ow_syn[s].key;
		if (mitglied)
		{
			static const char* m[] = { "Alles ruhig hier. Gut, dass du da bist.", "Der Boss laesst gruessen.", "Unsere Strassen. Unsere Regeln." };
			return m[Q_irand(0, 2)];
		}
		if (rivale)
		{
			static const char* r[] = { "Dich kenn ich. Falsches Revier.", "Sag deinen Leuten, sie sollen wegbleiben.", "Noch ein Schritt, und wir reden anders." };
			return r[Q_irand(0, 2)];
		}
		if (!Q_stricmp(key, "hutten"))
		{
			static const char* h[] = { "(Huttisch) Bo shuda. Der Hutt sieht alles.", "Wer hier Geschaefte macht, zahlt dem Hutt.",
				"Keine Waffen in der Hand. Nicht in diesem Viertel." };
			return h[Q_irand(0, 2)];
		}
		if (!Q_stricmp(key, "pykes"))
		{
			static const char* p[] = { "Die Ware geht durch uns. Immer.", "Kessel ist weit weg. Wir nicht.", "Kein Spice ohne die Pykes. Merk dir das." };
			return p[Q_irand(0, 2)];
		}
		if (!Q_stricmp(key, "deathwatch") || !Q_stricmp(key, "nachtfalken") || !Q_stricmp(key, "superkommandos"))
		{
			static const char* d[] = { "Ein Clan. Ein Wort. Geh weiter.", "Mandalore wird sich erinnern.", "Dieser Weg ist der Weg. Und er gehoert uns." };
			return d[Q_irand(0, 2)];
		}
		if (!Q_stricmp(key, "crimsondawn") || !Q_stricmp(key, "kollektiv"))
		{
			static const char* c[] = { "Lady Qi'ra hoert alles.", "Jeder schuldet irgendwem etwas. Hier schuldest du uns.",
				"Rot steht dir nicht. Halt dich raus." };
			return !Q_stricmp(key, "kollektiv") ? "Der Herr des Kollektivs vergisst keinen Namen." : c[Q_irand(0, 2)];
		}
		return "Das hier ist unser Revier.";
	}

	void OWLD_Stimmen(const gentity_t* pl)
	{
		if (ow_syn_herr < 0 || level.time < owld_stimme_next || OWR_Ruhe() || OW_Sterne() > 0)
		{
			return;
		}
		const int s = ow_syn_herr;
		const int m = OW_SynMitglied();
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (!OW_IsOurs(e) || e->health <= 0 || e->enemy || ow_type_of[i] < 0 || ow_types[ow_type_of[i]].syn1 != s + 1)
			{
				continue;
			}
			if (Distance(e->currentOrigin, pl->currentOrigin) > 220.0f || !OW_PlayerCanSee(pl, e->currentOrigin))
			{
				continue;
			}
			owld_stimme_next = level.time + 40000;
			gi.SendServerCommand(0, va("cp \"^3%s:^7 %s\"", e->fullName ? e->fullName : ow_syn[s].kurz,
				OWLD_Stimme(s, m == s, m >= 0 && OW_SynRivalen(m, s))));
			return;
		}
	}

	// ---------------- heat on arrival ----------------
	void OWLD_Hitze(const gentity_t* pl)
	{
		if (!owld_hitze_um || level.time < owld_hitze_um)
		{
			return;
		}
		if (OWR_Ruhe() || owld.phase == OWLD_SINKT || owld.phase == OWLD_STEHT || owld.phase == OWLD_ZUM_SPIELER)
		{
			owld_hitze_um = level.time + 3000; // after the quiet window of the arrival
			return;
		}
		owld_hitze_um = 0;
		if (owld_hitze_gewuerfelt)
		{
			return;
		}
		owld_hitze_gewuerfelt = true;
		const int kg = OW_KopfgeldSumme();
		const int spice = OWS_Ding("Spice");
		const int route = OWS_GetWert("schmuggel");
		const char* hass = OW_HassText();
		int chance = 0;
		const char* grund = "";
		if (spice > 0 && route > 0)
		{
			chance = route >= 3 ? 60 : route == 2 ? 35 : 15;
			grund = "Schmuggelware an Bord";
		}
		if (kg >= 500 && chance < 30)
		{
			chance = kg >= 2000 ? 45 : 30;
			grund = "Kopfgeld auf dich";
		}
		if (hass[0] && chance < 35)
		{
			chance = 35;
			grund = "verhasst bei der Obrigkeit";
		}
		if (!chance)
		{
			return;
		}
		const int w = Q_irand(1, 100);
		OWLD_Prot(va("Hitze: %s, Chance %d %%, Wurf %d", grund, chance, w));
		if (w > chance)
		{
			return;
		}
		if (OWW_HitzeKontrolle(pl, grund))
		{
			OW_Holonetz(va("^3HITZE:^7 %s. Am Raumhafen wird kontrolliert. Papiere, Bestechung, ein Machttrick oder die Klinge.", grund));
		}
	}
}

// ---------------- public ----------------

// the camera of the landing runs: cgame shows the player (cg_players.cpp asks OWZ_SpielerZeigen)
bool OWLD_Kamera()
{
	return owld.kamera;
}

bool OWLD_Laeuft()
{
	return owld.phase >= OWLD_SINKT && owld.phase < OWLD_FERTIG;
}

// $r5: what the droid says about the last mission, the wanted level and the apprentice
const char* OWLD_R5Text()
{
	static char t[400];
	t[0] = 0;
	const char* m = gi.cvar("ow_letzte_mission", "", 0)->string;
	if (m[0])
	{
		const char* q = va("rm_%s", m);
		const int v = OWQ_WertVon(q);
		Q_strcat(t, sizeof t, v >= 100 ? va("LETZTER EINSATZ: %s - ABGESCHLOSSEN. ", OWQ_TitelVon(q))
			: va("LETZTER EINSATZ: %s - OFFEN. ", OWQ_TitelVon(q)));
	}
	else
	{
		Q_strcat(t, sizeof t, "LETZTER EINSATZ: KEINE DATEN. ");
	}
	const int st = OW_Sterne();
	const int kg = OW_KopfgeldSumme();
	Q_strcat(t, sizeof t, st > 0 ? va("FAHNDUNG: %d STERNE. ", st) : "FAHNDUNG: KEINE. ");
	Q_strcat(t, sizeof t, kg > 0 ? va("KOPFGELD: %d CREDITS. ", kg) : "KOPFGELD: KEINS. ");
	if (OWS_GetWert("schueler") >= 1)
	{
		const int tr = OWS_GetWert("schueler_treue");
		Q_strcat(t, sizeof t, tr >= 60 ? "ILA: TREU. " : tr >= 30 ? "ILA: UNRUHIG. " : "ILA: ZWEIFELT AN DIR. ");
	}
	const int r = OWS_GetWert("schmuggel");
	Q_strcat(t, sizeof t, r > 0 && OWS_Ding("Spice") > 0 ? va("SCHMUGGELFACH: VOLL (ROUTE %s).", r >= 3 ? "HEISS" : r == 2 ? "NORMAL" : "SICHER")
		: "SCHMUGGELFACH: LEER.");
	return t;
}

// dialogue command "schiff route 1|2|3" (R5 on the ship): smuggling run with risk
const char* OWLD_Befehl(const char* w2, const char* w3)
{
	if (!Q_stricmp(w2, "route"))
	{
		const int r = atoi(w3);
		if (r < 1 || r > 3 || OWS_GetWert("schmuggel") > 0)
		{
			return nullptr;
		}
		OWS_AddDing("Spice", 3);
		OWS_PutWert("schmuggel", r);
		OW_Holonetz(va("^3SCHMUGGEL:^7 3 Spice im Schmuggelfach. Route %s: %d Credits beim Verwalter im Versteck (Nar Shaddaa). "
			"Kontrollposten nach jeder Landung: %s.", r == 3 ? "HEISS" : r == 2 ? "NORMAL" : "SICHER", r == 3 ? 1100 : r == 2 ? 650 : 350,
			r == 3 ? "oft (60 %)" : r == 2 ? "manchmal (35 %)" : "selten (15 %)"));
		return "Schmuggelauftrag";
	}
	if (!Q_stricmp(w2, "landung"))
	{
		gi.cvar_set("ow_landung_jetzt", "1"); // test: the next map start plays a landing
		return nullptr;
	}
	return nullptr;
}

bool OWLD_Konsole(const char* cmd)
{
	if (!Q_stricmp(cmd, "ow_landung_test"))
	{
		if (OWLD_Laeuft())
		{
			return true;
		}
		if (owld.ent >= MAX_CLIENTS && g_entities[owld.ent].inuse)
		{
			G_FreeEntity(&g_entities[owld.ent]);
		}
		owld.ent = -1;
		owld_prot_n = 0;
		OWLD_Start(&g_entities[0], true);
		return true;
	}
	return false;
}

void OWLD_Frame(gentity_t* player)
{
	static char karte[MAX_QPATH] = "";
	const bool neu = level.time < owld_last_time || Q_stricmp(karte, level.mapname);
	owld_last_time = level.time;
	Q_strncpyz(karte, level.mapname, sizeof karte);
	if (neu)
	{
		// new map: the old ship is gone with the map
		memset(&owld, 0, sizeof owld);
		owld.ent = -1;
		owld_wachen_gesetzt = false;
		owld_stimme_next = 0;
		owld_hitze_gewuerfelt = false;
		owld_hitze_um = 0;
		owld_prot_n = 0;
		if (gi.cvar("ow_landung_jetzt", "0", 0)->integer)
		{
			gi.cvar_set("ow_landung_jetzt", "0");
			const bool aus = !gi.cvar("ow_landung", "1", CVAR_ARCHIVE)->integer;
			const bool drinnen = !Q_stricmp(level.mapname, "yt2000e") || OWSch_ImVersteck() || OWMP_Aktiv() || OWL_AutorHier() ||
				ow_hartmax > 0;
			if (!aus && !drinnen)
			{
				owld.phase = OWLD_WARTE;
				owld.start_um = level.time + 900;
			}
			else
			{
				OWLD_Prot(aus ? "keine Landung: ow_landung 0" : "keine Landung: Innenraum, Versteck, Pruefung oder Mission");
			}
			owld_hitze_um = level.time + 8000; // decided after the quiet window of the arrival
		}
	}
	if (!player || !player->client || !player->inuse)
	{
		return;
	}
	if (owld.phase == OWLD_WARTE && level.time >= owld.start_um)
	{
		if (player->health > 0 && !OWZ_Laeuft() && !OW_DialogOffen())
		{
			OWLD_Start(player, false);
		}
		else
		{
			owld.phase = OWLD_AUS;
		}
	}
	OWLD_Lauf(player);
	if (owld.phase == OWLD_FERTIG || owld.phase == OWLD_SINKT)
	{
		OWLD_Wachen();
	}
	static int next = 0;
	if (level.time < next && next - level.time <= 250)
	{
		return;
	}
	next = level.time + 250;
	if (player->health > 0)
	{
		OWLD_Stimmen(player);
		OWLD_Hitze(player);
	}
}
