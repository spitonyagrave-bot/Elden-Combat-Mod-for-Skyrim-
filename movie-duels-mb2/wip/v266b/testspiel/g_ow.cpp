/*
===========================================================================
Open-World mod for Movie Duels SP: living cities (phase 2, v1)

- Finds good spawn spots on any map by itself (walkable floor, room for an NPC,
  not in water/lava), starting from the map's own entities.
- Spawns NPCs from a per-map list (openworld/<mapname>.txt; maps without a
  list stay untouched), always out of the player's sight.
- Keeps the city at a set number of NPCs: dead ones are replaced after a delay.
- Citizens ("buerger") stroll between nearby spots, guards ("wache") stand,
  enemies ("gegner") use the normal enemy AI.

Our NPCs carry targetname "ow_npc", so they are counted correctly after a
savegame is loaded.

Cvars: ow_aktiv (1/0), ow_max (overrides the list's max when > 0),
       ow_respawn (seconds), ow_debug (1 = print what happens),
       ow_aera (1 = clone wars, 2 = original trilogy; list sections "aera klon/imperium")
===========================================================================
*/

#include "g_local.h"
#include "b_local.h"
#include "g_functions.h"
#include "wp_saber.h"
#include <ctime>

extern gentity_t* NPC_Spawn_Do(gentity_t* ent, qboolean fullSpawnNow);
extern void NPC_PrecacheByClassName(const char* type);
extern void G_SetWeapon(gentity_t* self, int wp);
extern bool OWS_IsGone(const char* key);
extern void OWS_SetGone(const char* key);
extern void OWQ_Init();
extern void OWQ_Frame();
extern bool OWQ_FigureWanted(int quest, int ab, int bis);
extern void OWQ_FigureDied(const char* fig, bool einzig);
extern void OWQ_SpurAdd(const char* map, int n); // v2.34 Machtspur (g_openworld_quest.cpp)
extern void OWQ_Reset();
extern void OWH_Speichern(int n);
extern void OWH_Laden(int n);
extern void OWH_Neu();
extern void OWH_InfoAlle();
extern bool OWQ_HatKampf(int quest);      // v2.37 (g_openworld_quest.cpp)
extern void OWO_Start(const char* sicht); // v2.37 Order 66 views
extern void OWV_Tot(int ent); // v2.38 (g_openworld_quest.cpp)
extern void OWV_Reset();
static void OW_KyberBeute();
extern void OW_OpenJournal();
extern int OWB_GildenRang();
extern const char* OWB_Spontan();
extern void OW_Holonetz(const char* text);
extern void G_AddVoiceEvent(const gentity_t* self, int event, int speak_debounce_time);
// v2.39 mission levels (g_openworld_level.inc, included at the end of this file)
bool OWL_FinalPos(int quest, int ab, vec3_t pos, float& yaw, const char* name);
bool OWL_FixAllowed(int quest, int ab);
bool OWL_ZielJetzt(int quest, int ab); // v2.40c
bool OWL_Owns(int n);
void OWL_Think(gentity_t* player);
void OWL_Reset();
bool OWL_Ruhe(); // v2.41 mission calm
// v2.43 (Joel 16.12.: the Fifth Brother lay dead when "decide his fate" came): a scene duel ends with the enemy beaten
// on his knees, alive, until the dialogue decides (stirbt / abgang). He cannot die during the duel (FL_UNDYING).
static bool ow_duell_knien = false;
static int ow_besiegt_ent = -1;
static int ow_besiegt_bis = 0;
static void OW_BesiegtLos();
static int ow_karte_wann = 0;
static int ow_knie_naechst = 0;       // v2.56 next check of protected figures
bool OW_FigurGeschuetzt(const gentity_t* e); // v2.56 the player cannot kill who still has to talk (g_combat.cpp asks)
void OW_KnienJetzt(int n);
extern int OWQ_FigurZurueck(int quest, const char* fig, bool tot); // v2.56 g_openworld_quest.cpp
extern bool OWQ_FigurBraucht(int quest, const char* fig);
extern bool OWQ_FigurTod(int quest, const char* fig);
extern int OWE_FigurSchutz(int quest, const char* fig); // v2.62b 1 = goes on his knees, 2 = the rival, withdraws
void OW_FixFlieht(const char* name);
static int ow_kein_knie = -1; // v2.62b "no mercy" was chosen for this one: he fights to the end now
void OW_SzeneStehen(); // v2.56 the player stands still in a cutscene
bool OWZ_Kino();
bool OWZ_HaltSpieler();
bool OWLD_Kamera();
bool OWR_KameraLaeuft();
extern bool in_camera;
void OWK_KarteSchreiben(); // v2.56 g_openworld_karte.inc
void OWW_Frame(gentity_t* player); // v2.43 Weltszenen (g_openworld_welt.inc)
void OWR_Frame(gentity_t* player); // v2.52 Welt-Regisseur (g_openworld_regie.inc)
bool OWR_Ruhe();
bool OWR_StoryLaeuft();
const char* OWR_HeuteHierZusatz();
void OWLD_Frame(gentity_t* player); // v2.53 g_openworld_landung.inc
void OWSK_Frame(); // v2.54 g_openworld_sternkarte.inc
void OWSK_Haken(int n);
const char* OWRH_ListeDatei(); // v2.55 g_openworld_raumhafen.inc (Raumhafen + Garderobe)
void OWRH_Figuren();
void OWRH_Frame(gentity_t* pl);
bool OWRH_Konsole(const char* cmd);
bool OWRH_ImHafen();
void OWES_Reset();
void OWES_MapInit(); // v2.57 stille Szenen (g_openworld_ensemble.inc)
void OWES_Frame(gentity_t* player);
bool OWES_Ist(int n);
bool OWES_InGruppe(const char* g); // v2.58: this map belongs to a group of ensembles.txt
const char* OWES_ListeDatei();
void OWU_Frame(gentity_t* player); // v2.58 day and night (g_openworld_zeit.inc)
int OWU_Menge();
int OWU_Phase();
int OWU_Gesamt();
bool OWU_Wartet();
bool OWLD_Konsole(const char* cmd);
bool OWLD_Laeuft();
void OWG_Frame(gentity_t* player); // v2.46 Gefaengnis (g_openworld_gefaengnis.inc)
void OWG_MapInit();
void OWSch_Frame(gentity_t* player); // v2.47 Schueler (g_openworld_schueler.inc)
void OWCR_Frame(gentity_t* player); // v2.61 crew (g_openworld_crew.inc)
void OWCR_MapInit();
bool OWCR_Konsole(const char* cmd);
bool OWCR_Station(int ent, int typ);
extern void OWM_Start(const char* wort); // g_openworld_quest.cpp
void OWGR_Frame(gentity_t* player); // v2.61 tombs (g_openworld_grab.inc)
void OWGR_MapInit();
bool OWGR_Konsole(const char* cmd);
void OWSch_MapInit();
void OWMP_MapInit(); // v2.51 Macht-Pruefungen (g_openworld_pruefung.inc)
void OWMP_Frame(gentity_t* player);
bool OWMP_Aktiv();
bool OWMP_Konsole(const char* cmd);
bool OW_DuellLaeuft();
void OWF_Frame(); // v2.49 g_openworld_film.inc (in g_openworld_dialog.cpp)
void OWP_Frame(gentity_t* player); // v2.50 g_openworld_p2.inc
bool OWP_Konsole(const char* cmd);
void OWF_MapInit();
int OWF_Wisch(bool zu, float sek);
int OWF_Lauftext(const char* name);
void OWF_Reise(const char* karte);
bool OWF_Konsole(const char* cmd);
bool OWSch_Konsole(const char* cmd);
bool OWG_Haft();
bool OWW_Konsole(const char* cmd);
void OWZ_Frame(); // v2.42 scenes (g_openworld_szene.inc, included at the end of this file)
void OWZ_Reset();
extern void OWM_Start(const char* name); // v2.42 authored missions (g_openworld_quest.cpp)
const char* OWL_FigName(int n);
bool OWL_Konsole(const char* cmd); // v2.40 "Station hier setzen" (star map)
extern void OWS_AddDing(const char* name, int n);
extern int OWS_Ding(const char* name); // v2.50 checkpoint scan
extern qboolean PM_HasAnimation(const gentity_t* ent, int animation); // v2.50 boss phases
extern int OWS_GetWert(const char* name);
extern void OWF_Befehl();
extern void OWS_PutWert(const char* name, int n);
extern void OWS_Zerfall(const char* prefix, int n);
extern bool OWQ_Check(const char* name, const char* what);
extern void OWQ_Command(const char* name, const char* arg, const char* arg2);
void OW_MakeHostile(int entnum);
void OW_SendAway(int entnum);
void OW_HoldNpc(int entnum);
bool OW_ZucktVorDir(int n); // v2.62b g_openworld_ensemble.inc
void OW_FixGroupHostile(const char* lead);
extern const char* OW_KartenTitel(); // g_openworld_dialog.cpp (v2.31)
int OW_FahndungSterne();
void OW_RufWortAdd(const char* seite, int n);
void OW_FahndungDialog(int n);
bool OWL_AutorHier(); // g_openworld_level.inc (v2.42e)
int OWL_AutorAera(); // g_openworld_level.inc (v2.44): era of the authored mission here (0 = none)
// v2.44 (Joel 16.12.: "Era bedingte NPCs um die Welt zu unterscheiden"): while an authored mission plays on this
// map, the map's people come from the MISSION's era (ow_aera itself is never changed), civilians only, few of them.
int ow_mission_aera = 0;
bool ow_mission_nur_buerger = false;
bool OW_HoloIs(int entnum);
bool OW_ErgebenWaffenruhe();
bool OWC_Aktiv(); // v2.59 g_openworld_kontrollpunkt.inc
bool OWC_Schonzeit();
bool OWC_Laden(gentity_t* player);
void OWC_AbschnittFertig();
void OWC_Loeschen();
void OWC_MapInit();
void OWC_Frame(gentity_t* pl);
void OWI_MapInit(); // v2.60 g_openworld_festung.inc
extern void OWLB_MapInit(); // v2.60 g_openworld_laufbahn.inc (in g_openworld_quest.cpp)
extern void OWLB_Festung();
extern bool OWLB_RangWartet();
void OWI_Frame(gentity_t* pl);
bool OWT_Test(const char* cmd);
void OWT_Menue(const char* dlg, const char* knoten);
void OWRS_MapInit(); // v2.62 g_openworld_raumschlacht.inc
void OWAB_Spur(const char* text); // v2.64c g_openworld_absturz.cpp
void OWAB_Jetzt(const char* text);
#include "g_openworld_schwarzerstern.h" // Projekt Schwarzer Stern
void OWRS_Frame(gentity_t* pl);
bool OWRS_Konsole(const char* cmd);
bool OWI_FremdMission();
bool OWL_Hoehepunkt();

void OWLE_Frame(gentity_t* pl); // v2.63 g_openworld_leben.inc
void OWLE_MapInit();
void OWLE_Weltszene(int art);
bool OWLE_Konsole(const char* cmd);
bool OW_DialogOffen();
void OWFU_MapInit(); // v2.66 g_openworld_funk.inc
void OWFU_Figuren();
void OWFU_Frame(const gentity_t* pl);
bool OWFU_Konsole(const char* cmd);
int OWFU_Wirkung(const char* was);
bool OWFU_Kennt(const char* key);
void OWRB_MapInit(); // v2.66 g_openworld_reise.inc
void OWRB_Frame(gentity_t* pl);
bool OWRB_Konsole(const char* cmd);
bool OWRB_Unterwegs();
bool OWRB_Reise(const char* karte, const char* planet);
void OWRB_HafenWarten();
void OWBE_MapInit(); // v2.66 g_openworld_beute.inc
void OWBE_Frame(gentity_t* pl);
bool OWBE_Konsole(const char* cmd);
bool OWBE_Wache(int n);
void OWBE_JaegerRuf();
int OW_CvarZahl(const char* name) // for g_openworld_absturz.cpp, which has no game headers
{
	return gi.cvar(name, "0", 0)->integer;
}
static int ow_credits_wert()
{
	return gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer;
}
void OWRL_MapInit(); // v2.64 a life for every role (g_openworld_rollen.inc)
void OWRL_Frame(gentity_t* pl);
bool OWRL_Konsole(const char* cmd);
void OWLA_MapInit(); // v2.65 shops, services, things (g_openworld_laden.inc)
void OWLA_Frame(gentity_t* pl);
bool OWLA_Konsole(const char* cmd);
int OWLA_Hitze(int chance);
bool OWLA_ZweiterAtem(gentity_t* pl);
void OWLA_Gefallen();
void OWGD_Frame(gentity_t* pl); // v2.63 characters and thoughts (g_openworld_gedanken.inc)
void OWGD_MapInit();
void OWCH_Neu(int n);
void OWSD_Frame(gentity_t* pl); // v2.62b (g_openworld_gespraech.inc)
void OW_KopfText(int n, const char* text);
bool OW_CrewStill(int n); // v2.62b (g_openworld_gespraech.inc): this companion holds still (told to wait, or you fight a duel)
void OW_CrewStillFrame(gentity_t* player);
bool OW_Duellruhe(int n);
bool OW_Trainingsruhe(); // v2.62b (g_openworld_ensemble_welt.inc): a training duel runs, or ended just now
void OWI_Duellfeld(int npc, bool an); // v2.62b (g_openworld_festung.inc)
extern void cgi_R_GetLighting(const vec3_t origin, vec3_t ambientLight, vec3_t directedLight, vec3_t ligthDir); // v2.62b
static bool OW_NpcExists(const char* name);
const char* OW_Aufloesen(const char* types); // v2.47 "~teil" names
void OW_NpcListeSchreiben(bool immer);
namespace
{
	constexpr int OW_MAX_TYPES = 160;
	constexpr int OW_MAX_SPOTS = 4096;
	constexpr const char* OW_TAG = "ow_npc";

	enum ow_role_t
	{
		OW_BUERGER,
		OW_WACHE,
		OW_GEGNER,
		OW_TRUPP, // a squad: the leader patrols, the others follow him
		OW_GRUPPE // a few people standing together and talking (made by the spawner itself)
	};

	enum ow_era_t
	{
		OW_ERA_ALLE,
		OW_ERA_KLON,     // clone wars
		OW_ERA_IMPERIUM, // original trilogy
		OW_ERA_KK,       // only clone wars before order 66 (ow_aera 1)
		OW_ERA_66        // only after order 66 (ow_aera 3)
	};

	struct ow_type_t
	{
		char name[64];
		int weight;
		ow_role_t role;
		int era;
		int group; // how many spawn together (squads)
		bool unique;      // a known character (Fox, Cad Bane...): at most one, never again after death
		bool unique_dead; // died on this map
		int seite;        // faction (ow_seite_t): decides who attacks the player
		bool hidden;      // only used by encounters ("begegnung"), never picked by the normal spawner
		int syn1;         // syndicate + 1 (0 = none): list word "syndikat NAME" or the owner's guards
		bool clan;        // v2.52 list word "clan": stands together with its own kind (Mandalorians in groups)
	};

	// factions. Light side friends: Republik, Jedi, Rebellen. Dark side friends: Imperium, Separatisten, Sith.
	// Hutten and Banden never care about the player's side.
	enum ow_seite_t
	{
		OW_SEITE_KEINE,
		OW_SEITE_REPUBLIK,
		OW_SEITE_SEPARATISTEN,
		OW_SEITE_IMPERIUM,
		OW_SEITE_REBELLEN,
		OW_SEITE_JEDI,
		OW_SEITE_SITH,
		OW_SEITE_HUTTEN,
		OW_SEITE_BANDE
	};

	int OW_SeiteFromWord(const char* w)
	{
		static const char* names[] = { "keine", "republik", "separatisten", "imperium", "rebellen", "jedi", "sith",
			"hutten", "bande" };
		for (int i = 1; i < static_cast<int>(sizeof names / sizeof names[0]); i++)
		{
			if (!Q_stricmp(w, names[i]))
			{
				// after Order 66 the clone army IS the young Empire: "imperium" in lists and dialogues
				// means the same power as "republik" (one law, one reputation, one camp)
				const cvar_t* a = gi.cvar("ow_aera", "1", CVAR_ARCHIVE);
				if (i == 3 && a->integer == 3)
				{
					return 1;
				}
				return i;
			}
		}
		return -1;
	}

	// troops of an army or order: never stand around in a crowd of citizens or in a cantina
	bool OW_IsTroopSeite(const int seite)
	{
		return seite == OW_SEITE_REPUBLIK || seite == OW_SEITE_SEPARATISTEN || seite == OW_SEITE_IMPERIUM ||
			seite == OW_SEITE_REBELLEN || seite == OW_SEITE_JEDI || seite == OW_SEITE_SITH;
	}

	bool OW_LegendUsed(const char* type);
	void OW_LegendMark(const char* type);
	void OW_KopfgeldPlus(int k, int n);
	void OW_KopfgeldKill(int k, int n);

	// fixed NPCs: "platz" lines of the map list and the figures of quests.txt on this map
	constexpr int OW_MAX_FIX = 64;
	struct ow_fix_t
	{
		char alts[512];  // NPC types to try, "a|b|c"
		int alt;         // which one is used now
		int type;        // index into ow_types
		char name[32];   // short name for dialogues and quests ("" = none)
		char show[48];   // name shown in the dialogue box
		vec3_t pos;
		float yaw;
		bool autopos;    // no place given: picked near where the player arrives
		bool einzig;     // never comes back after death
		int quest, ab, bis;
		int ent;         // entity number, -1 = not there
		int next_try;
		bool broken;     // none of the types exists
		int near;        // stands next to this figure (index into ow_fix, -1 = no): guards of a bounty target
		bool rat;        // v2.32 "held ... bei KURZ": stands beside KURZ in a half circle (Jedi Council), not as a guard
		bool placed;     // autopos: place already picked
	};
	ow_fix_t ow_fix[OW_MAX_FIX];
	int ow_num_fix = 0;
	int ow_fix_of[MAX_GENTITIES]; // index into ow_fix, -1 = a normal NPC
	bool ow_fix_knie[OW_MAX_FIX]; // v2.56: comes back on his knees (he was beaten before he had said his part)
	bool ow_fix_placed = false;

	// boxes where nobody may appear (train tracks, crushers, laser grids, air traffic)
	constexpr int OW_MAX_SPERREN = 16;
	vec3_t ow_sperre_min[OW_MAX_SPERREN], ow_sperre_max[OW_MAX_SPERREN];
	int ow_num_sperren = 0;

	// NPC types of the map itself that are switched off (Luke, wampa, tauntauns on Tatooine...)
	constexpr int OW_MAX_ENTFERNE = 16;
	char ow_entferne[OW_MAX_ENTFERNE][48];
	int ow_num_entferne = 0;
	int ow_fz_haufen = 0;
	int ow_hartmax = 0;            // v2.37b list word "hartmax N": never more than N of our NPCs alive here (Korriban tombs: 4)
	bool ow_spawn_vorrang = false; // quest figures and companions may still come (they count, but are never refused) // v2.37b list word "fahrzeughaufen N": parked vehicles with N or more others close by go
	int ow_next_entferne = 0;

	// alarm: the player attacked someone of this faction, the faction fights him for a while
	int ow_alarm[16];
	int ow_last_hp[MAX_GENTITIES];
	int ow_hostile_until[MAX_GENTITIES]; // a hostile trooper recognised the player (lightsaber)
	int ow_leaving[MAX_GENTITIES];       // "abgang": walks away and vanishes at this time

	bool OW_InSperre(const vec3_t p)
	{
		for (int i = 0; i < ow_num_sperren; i++)
		{
			if (p[0] >= ow_sperre_min[i][0] && p[0] <= ow_sperre_max[i][0] && p[1] >= ow_sperre_min[i][1] &&
				p[1] <= ow_sperre_max[i][1] && p[2] >= ow_sperre_min[i][2] - 48 && p[2] <= ow_sperre_max[i][2] + 48)
			{
				return true;
			}
		}
		return false;
	}

	// random encounters: one group (or a lone Jedi/Sith) or two groups fighting each other
	struct ow_kampf_t
	{
		int a, na; // type index and how many
		int b, nb; // b = -1: nobody to fight
		int weight;
	};
	constexpr int OW_MAX_KAMPFE = 24;
	ow_kampf_t ow_kampfe[OW_MAX_KAMPFE];
	int ow_num_kampfe = 0;
	int ow_kampf_side[MAX_GENTITIES]; // 0 = no fight, 1/2 = side in an encounter fight
	int ow_kampf_id[MAX_GENTITIES];
	int ow_kampf_counter = 0;
	int ow_next_kampf = 0;
	int ow_next_side_check = 0;
	int ow_last_side = -1;
	int ow_type_of[MAX_GENTITIES]; // index into ow_types of each of our NPCs, -1 = none

	// guard posts: pairs of places left and right of doors and gates, facing away from the door
	constexpr int OW_MAX_POSTS = 256;
	struct ow_post_t
	{
		vec3_t pos;
		float yaw;
		int pair; // the post on the other side of the same door opening, -1 = none
	};
	ow_post_t ow_posts[OW_MAX_POSTS];
	int ow_num_posts = 0;

	ow_type_t ow_types[OW_MAX_TYPES];
	int ow_num_types = 0;
	int ow_total_weight = 0;
	int ow_list_max = 12;

	vec3_t ow_spots[OW_MAX_SPOTS];
	unsigned char ow_spot_open[OW_MAX_SPOTS]; // 0..8 free directions: 7-8 = open street/plaza, low = corner/corridor
	int ow_num_spots = 0;
	// v2.28 walk net: ow_nb = where one can walk from a spot (8 directions), ow_rev = from where one gets here,
	// ow_fdist = steps (128 units) a walker needs from that spot to the player (-1 = can't get there)
	short ow_nb[OW_MAX_SPOTS][8];
	short ow_rev[OW_MAX_SPOTS][16];
	short ow_fdist[OW_MAX_SPOTS];
	int ow_fdist_time = 0;
	int ow_player_spot = -1;
	// v2.28: death zones of the map (trigger_hurt). Nobody is placed in or right above them.
	constexpr int OW_MAX_KILL = 96;
	vec3_t ow_kill_min[OW_MAX_KILL], ow_kill_max[OW_MAX_KILL];
	int ow_num_kill = 0;

	int ow_next_think = 0;
	int ow_next_spawn = 0;
	int ow_level_start = 0;
	int ow_dead_seen[MAX_GENTITIES]; // 1 = we already counted this NPC's death
	constexpr int OW_MAX_DEATHS = 64;
	int ow_deaths[OW_MAX_DEATHS]; // level.time of recent deaths, each one blocks a respawn for ow_respawn seconds
	int ow_num_deaths = 0;
	int ow_next_roam[MAX_GENTITIES];
	ow_role_t ow_role_of[MAX_GENTITIES];
	void OWWA_Wort(int was, int n); // v2.62b
	int ow_talk_until[MAX_GENTITIES];
	void OW_MoveNpcTo(gentity_t* e, const vec3_t pos);
	short owwa_id[MAX_GENTITIES]; // v2.62b guards: 0 = none, else the squad number (formations are negative)
	bool OWWA_Hell(const vec3_t pos);
	int ow_leader_of[MAX_GENTITIES]; // squad member: entity number of the leader, -1 = none / is leader
	int ow_ort_of[MAX_GENTITIES];    // NPC belongs to this busy place (cantina, bar), -1 = city NPC

	// busy places ("orte"): a point with its own NPC count, e.g. a cantina with 12 guests
	constexpr int OW_MAX_ORTE = 32;
	constexpr int OW_ORT_SPOTS = 48;
	constexpr float OW_ORT_RADIUS = 350.0f;
	struct ow_ort_t
	{
		vec3_t pos;
		int count;
		vec3_t spots[OW_ORT_SPOTS];
		int num_spots;
		int blocked_until; // after a death: wait ow_respawn before a replacement
	};
	ow_ort_t ow_orte[OW_MAX_ORTE];
	int ow_num_orte = 0;

	cvar_t* ow_aktiv = nullptr;
	cvar_t* ow_max = nullptr;
	cvar_t* ow_respawn = nullptr;
	cvar_t* ow_debug = nullptr;
	cvar_t* ow_aera = nullptr;
	bool ow_belagerung = false; // list word "belagerung": a siege map (allied clones wear the player's legion)
	cvar_t* ow_spieler = nullptr;   // last character picked (NPC name), archived
	bool ow_spieler_done = false;   // restored on this map already
	bool ow_spieler_ersatz = false; // the stormtrooper fallback is running: don't remember it
	cvar_t* ow_md_team = nullptr;            // Movie Duels menu team (ui_char_team_select: 2 = enemy)
	bool ow_menu_swapped[MAX_GENTITIES];  // menu/map NPC whose team we mirrored
	bool ow_nur_wachen = false; // list word "nurwachen"
	bool ow_ruhig = false;      // list word "ruhig": citizens stand in places, no random shootouts between two groups
	cvar_t* ow_auto_orte = nullptr;
	cvar_t* ow_gruppen = nullptr;
	cvar_t* ow_seite = nullptr;       // 0 = automatic, 1 = light side, 2 = dark side, 3 = neutral
	cvar_t* ow_begegnung = nullptr;   // seconds between random encounters, 0 = off
	cvar_t* ow_moral_cv = nullptr;
	cvar_t* ow_ereignis = nullptr;    // percent: something happens shortly after arriving on a map

	bool ow_kadett[MAX_GENTITIES];     // follows the player (cadets, companions)
	int ow_begl_slot[MAX_GENTITIES];  // companion: 1 or 2, 0 = none
	bool ow_begl_wait[MAX_GENTITIES]; // companion told to wait
	bool OW_Steckt(const gentity_t* player, const gentity_t* e, float dist, bool sieht);
	// arrival events
	int ow_event_time = 0;   // when the dice are rolled (0 = done)
	int ow_event_npc[MAX_GENTITIES]; // 1 = reward when killed near the player, 2 = rival bounty hunter
	bool owl_mine[MAX_GENTITIES];    // v2.39: belongs to a station of the mission level (g_openworld_level.inc)
	int ow_event_pay = 0;
	int ow_event_reward = 0; // credits per kill
	int ow_last_pick_a = -1, ow_last_pick_b = -1;
	bool ow_event_near = false; // attackers start close (ambush)
	// known characters that already appeared on this map load (each one at most once per load)
	char ow_legend[32][32];
	int ow_num_legend = 0;
	// walking routes (list word "weg N X Y Z", set in game with ow_weg): NPCs walk them like real paths
	constexpr int OW_MAX_WEGE = 16;
	constexpr int OW_WEG_PUNKTE = 32;
	struct ow_weg_t
	{
		vec3_t p[OW_WEG_PUNKTE];
		int n;
		int walkers;
	};
	ow_weg_t ow_wege[OW_MAX_WEGE];
	int ow_weg_of[MAX_GENTITIES];  // route of this NPC, -1 = none
	int ow_weg_idx[MAX_GENTITIES]; // point it walks to
	int ow_weg_dir[MAX_GENTITIES]; // +1 / -1 (there and back)
	int ow_weg_cur = 0;            // route ow_weg adds to (1..16), 0 = start a new one
	int ow_next_weg_assign = 0;
	// little scenes: talking gestures, cowering, an arrest
	int ow_next_geste[MAX_GENTITIES];
	int ow_szene_until[MAX_GENTITIES]; // part of a scene until then (does not roam)
	int ow_szene_rolle[MAX_GENTITIES]; // 1 = arrested (hands up), 2 = arresting trooper
	int ow_szene_ziel[MAX_GENTITIES];  // the arrested one, for the troopers
	int ow_next_szene = 0;
	int ow_step_until[MAX_GENTITIES]; // stepping aside for the player until then
	int ow_gun_of[MAX_GENTITIES]; // citizens walk unarmed and draw this gun when they turn hostile
	bool ow_vader_kam = false;
	int ow_nemesis_ent = -1, ow_nemesis_stufe = 0, ow_nemesis_ri = 0;
	// v2.32 Nemesis 2.0
	int ow_nem_any = -1;     // the nemesis on this map (also after he gave up)
	int ow_nem_kapitul = -1; // a random nemesis gave up: talk to him ("dialog figur nemesis")
	int ow_nem_mod = 0;      // how the player hurt him last (MOD_*): decides his scar
	char ow_nem_name[64];    // shown name (HUD, messages)
	// v2.32 Emperor scenario (Joel 9.12.: a surprise when an exiled Jedi visits Palpatine)
	bool ow_kaiser_ruhe = false;  // the Emperor ordered his guards to let the exiled Jedi pass
	bool ow_kaiser_checked = false;
	// v2.34 (Joel 9.12.: "Gemetzel lockt Jedi an", Angst-Wert auch bei Sith und Imperium): fear on this map
	int ow_angst = 0;            // 0..100, killed citizens drive it up
	int ow_angst_ruf_zeit = 0;   // when the cries were heard (helpers come a little later)
	bool ow_angst_helfer = false; // helpers came on this map visit
	bool ow_angst_flucht = false; // "nobody talks here any more" was said
	bool ow_helfer[MAX_GENTITIES]; // a Jedi (or Rebel) who came to help the people
	gentity_t* ow_last_trupp[8];
	int ow_last_trupp_n = 0;
	int ow_kaiser_vader = -1;
	bool ow_kaiser_weg = false;

	// loot: 1 = already searched. A bounty target's corpse holds his head (proof for the reward)
	// reputation and wanted level
	int ow_player_hurt[MAX_GENTITIES]; // level.time when the player last hurt this NPC
	bool ow_tod_spieler = true; // v2.35: the figure that just died was last hurt by the player
	int ow_fahndung = 0;               // wanted points, 100 = one star, max 500
	int ow_fahndung_sterne = 0;        // stars last shown
	int ow_law_seen = 0;               // last time law troops were after the player
	int ow_next_decay = 0;
	int ow_next_verfolger = 0;
	bool ow_jaeger_kam = false, ow_inquisitor_kam = false;
	char ow_looted[MAX_GENTITIES];
	char ow_corpse_kopf[MAX_GENTITIES][40];

	bool OW_EraMatches(const int era)
	{
		if (era == OW_ERA_ALLE)
		{
			return true;
		}
		const int a = ow_mission_aera > 0 ? ow_mission_aera : ow_aera ? ow_aera->integer : 1; // v2.44
		if (era == OW_ERA_KK)
		{
			return a != 2 && a != 3;
		}
		if (era == OW_ERA_66)
		{
			return a == 3;
		}
		const int want = a == 2 ? OW_ERA_IMPERIUM : OW_ERA_KLON;
		return era == want;
	}

	const vec3_t ow_mins = { -16, -16, -24 };
	const vec3_t ow_maxs = { 16, 16, 40 };

	void OW_Debug(const char* fmt, ...)
	{
		if (!ow_debug || !ow_debug->integer)
		{
			return;
		}
		va_list args;
		char text[1024];
		va_start(args, fmt);
		Q_vsnprintf(text, sizeof text, fmt, args);
		va_end(args);
		gi.Printf(S_COLOR_CYAN "[OpenWorld] %s\n", text);
	}

	ow_role_t OW_RoleFromWord(const char* role)
	{
		if (!Q_stricmp(role, "wache"))
		{
			return OW_WACHE;
		}
		if (!Q_stricmp(role, "gegner"))
		{
			return OW_GEGNER;
		}
		if (!Q_stricmp(role, "trupp"))
		{
			return OW_TRUPP;
		}
		return OW_BUERGER;
	}

	void OW_PlaceAutoFix(int i, const gentity_t* player);

	void OW_AddFixedImpl(const char* alts, const char* name, const char* show, const vec3_t pos, const float yaw,
		const bool autopos, const char* role, const char* seite, const bool einzig, const int quest, const int ab,
		const int bis, const char* near = nullptr)
	{
		if (ow_num_fix >= OW_MAX_FIX || ow_num_types >= OW_MAX_TYPES)
		{
			return;
		}
		alts = OW_Aufloesen(alts); // v2.47: "~teil" names
		if (name && name[0])
		{
			for (int i = 0; i < ow_num_fix; i++)
			{
				if (!Q_stricmp(ow_fix[i].name, name))
				{
					return; // the same figure twice
				}
			}
		}
		ow_fix_t& f = ow_fix[ow_num_fix];
		memset(&f, 0, sizeof f);
		Q_strncpyz(f.alts, alts, sizeof f.alts);
		Q_strncpyz(f.name, name ? name : "", sizeof f.name);
		Q_strncpyz(f.show, show ? show : "", sizeof f.show);
		VectorCopy(pos, f.pos);
		f.yaw = yaw;
		f.autopos = autopos;
		f.einzig = einzig;
		f.quest = quest;
		f.ab = ab;
		f.bis = bis;
		f.ent = -1;

		ow_type_t& t = ow_types[ow_num_types];
		memset(&t, 0, sizeof t);
		char first[64];
		Q_strncpyz(first, alts, sizeof first);
		if (char* bar = strchr(first, '|'))
		{
			*bar = 0;
		}
		Q_strncpyz(t.name, first, sizeof t.name);
		t.weight = 1;
		t.role = OW_RoleFromWord(role);
		t.era = OW_ERA_ALLE;
		t.group = 1;
		t.unique = einzig;
		t.seite = OW_SeiteFromWord(seite) > 0 ? OW_SeiteFromWord(seite) : OW_SEITE_KEINE;
		t.hidden = true;
		f.type = ow_num_types++;
		f.near = -1;
		if (near && near[0])
		{
			for (int i = 0; i < ow_num_fix; i++)
			{
				if (!Q_stricmp(ow_fix[i].name, near))
				{
					f.near = i;
				}
			}
		}
		ow_num_fix++;
		NPC_PrecacheByClassName(t.name);
		// added while the map is already running (a wanted person seen here): place it now
		if (ow_fix_placed && autopos && g_entities[0].inuse && g_entities[0].client)
		{
			OW_PlaceAutoFix(ow_num_fix - 1, &g_entities[0]);
		}
	}

	// the key under which a known character is remembered as dead or gone
	const char* OW_FixKey(const ow_fix_t& f)
	{
		return f.name[0] ? f.name : ow_types[f.type].name;
	}

	// syndicate keys (same order as ow_syn further down) and the start values read from the list
	const char* ow_syn_keys[] = { "hutten", "pykes", "blacksun", "deathwatch", "kollektiv", "nachtfalken", "superkommandos",
		"crimsondawn", "piraten" };
	int ow_syn_start_early[9];
	int OW_SynIdxEarly(const char* w)
	{
		for (int i = 0; i < 9; i++)
		{
			if (!Q_stricmp(w, ow_syn_keys[i]))
			{
				return i;
			}
		}
		return -1;
	}

	// ------------------------------------------------------------------
	// List file
	// ------------------------------------------------------------------

	bool OW_LoadListFile(const char* path)
	{
		char* buf = nullptr;
		const long len = gi.FS_ReadFile(path, reinterpret_cast<void**>(&buf));
		if (len <= 0 || !buf)
		{
			return false;
		}

		int section_era = OW_ERA_ALLE;
		bool wenn = true;
		int zuf_n = 0, zuf_ab = 0, zuf_da = 0; // civilians pack: "zufall N" = N random ones of the npc lines that follow
		const char* p = buf;
		while (*p)
		{
			char line[256];
			int n = 0;
			while (*p && *p != '\n' && *p != '\r' && n < static_cast<int>(sizeof line) - 1)
			{
				line[n++] = *p++;
			}
			line[n] = 0;
			while (*p == '\n' || *p == '\r')
			{
				p++;
			}

			char* s = line;
			while (*s == ' ' || *s == '\t')
			{
				s++;
			}
			if (!*s || *s == '#' || (s[0] == '/' && s[1] == '/'))
			{
				continue;
			}

			char word[64] = { 0 }, name[64] = { 0 }, role[64] = { 0 };
			int weight = 1;
			int group = 1;
			const int got = sscanf(s, "%63s %63s %d %63s %d", word, name, &weight, role, &group);

			if (!Q_stricmp(word, "wenn"))
			{
				// v2.62: a base changes after its mission: "wenn NAME N" / "wenn nicht NAME N" (OWS value), until "wenn alle"
				char w2[48] = { 0 }, w3[48] = { 0 }, w4[16] = { 0 };
				sscanf(s, "%*s %47s %47s %15s", w2, w3, w4);
				wenn = !Q_stricmp(w2, "nicht") ? OWS_GetWert(w3) != atoi(w4) : !Q_stricmp(w2, "alle") || OWS_GetWert(w2) == atoi(w3);
				continue;
			}
			if (!wenn)
			{
				continue;
			}
			if (!Q_stricmp(word, "aera") && got >= 2)
			{
				section_era = !Q_stricmp(name, "klon") ? OW_ERA_KLON
					: !Q_stricmp(name, "imperium") ? OW_ERA_IMPERIUM
					: !Q_stricmp(name, "klonkriege") ? OW_ERA_KK
					: !Q_stricmp(name, "order66") ? OW_ERA_66 : OW_ERA_ALLE;
			}
			else if (!Q_stricmp(word, "belagerung"))
			{
				ow_belagerung = true;
			}
			else if (!Q_stricmp(word, "ort"))
			{
				float x, y, z;
				int n2 = 8;
				if (sscanf(s, "%*s %f %f %f %d", &x, &y, &z, &n2) >= 3 && ow_num_orte < OW_MAX_ORTE)
				{
					ow_ort_t& o = ow_orte[ow_num_orte++];
					VectorSet(o.pos, x, y, z);
					o.count = n2 > 0 ? (n2 > OW_ORT_SPOTS ? OW_ORT_SPOTS : n2) : 8;
					o.num_spots = 0;
					o.blocked_until = 0;
				}
			}
			else if (!Q_stricmp(word, "platz") && OW_EraMatches(section_era))
			{
				// platz TYP X Y Z YAW ROLLE [einzig] [SEITE] [name KURZ] [heisst ANZEIGE...]
				char copy[256];
				Q_strncpyz(copy, s, sizeof copy);
				char show[48] = { 0 };
				if (char* h = const_cast<char*>(Q_stristr(copy, " heisst ")))
				{
					Q_strncpyz(show, h + 8, sizeof show);
					*h = 0;
				}
				char* tok[16];
				int nt = 0;
				for (char* t2 = strtok(copy, " \t"); t2 && nt < 16; t2 = strtok(nullptr, " \t"))
				{
					tok[nt++] = t2;
				}
				if (nt < 7)
				{
					continue;
				}
				const vec3_t pos = { static_cast<float>(atof(tok[2])), static_cast<float>(atof(tok[3])),
					static_cast<float>(atof(tok[4])) };
				bool einzig = false;
				const char* seite = "keine";
				const char* kurz = "";
				for (int i = 7; i < nt; i++)
				{
					if (!Q_stricmp(tok[i], "einzig"))
					{
						einzig = true;
					}
					else if (!Q_stricmp(tok[i], "name") && i + 1 < nt)
					{
						kurz = tok[++i];
					}
					else if (OW_SeiteFromWord(tok[i]) > 0)
					{
						seite = tok[i];
					}
				}
				OW_AddFixedImpl(tok[1], kurz, show[0] ? show : nullptr, pos, static_cast<float>(atof(tok[5])), false,
					tok[6], seite, einzig, -1, -1, -1);
			}
			else if ((!Q_stricmp(word, "held") || !Q_stricmp(word, "wachtrupp")) && OW_EraMatches(section_era))
			{
				// v2.30 (Joel 9.12.: important NPCs on every map, Inquisitor guards where Jedi hide)
				// held TYP[|TYP2] ROLLE SEITE name KURZ [heisst ANZEIGE]: a known figure without a measured place
				//      (stands near the arrival point, always the same spot; ow_platz KURZ moves it)
				// wachtrupp SEITE TYP1 TYP2 TYP3 ...: a guard post, the first stands, the others right next to him
				char copy[256];
				Q_strncpyz(copy, s, sizeof copy);
				char show[48] = { 0 };
				if (char* h = const_cast<char*>(Q_stristr(copy, " heisst ")))
				{
					Q_strncpyz(show, h + 8, sizeof show);
					*h = 0;
				}
				char* tok[16];
				int nt = 0;
				for (char* t2 = strtok(copy, " \t"); t2 && nt < 16; t2 = strtok(nullptr, " \t"))
				{
					tok[nt++] = t2;
				}
				const vec3_t zero = { 0, 0, 0 };
				if (!Q_stricmp(word, "held") && nt >= 4)
				{
					const char* kurz = "";
					const char* bei = nullptr;
					for (int i = 4; i < nt; i++)
					{
						if (!Q_stricmp(tok[i], "name") && i + 1 < nt)
						{
							kurz = tok[++i];
						}
						else if (!Q_stricmp(tok[i], "bei") && i + 1 < nt)
						{
							bei = tok[++i]; // v2.32: stands together with this figure (council, court)
						}
					}
					OW_AddFixedImpl(tok[1], kurz, show[0] ? show : nullptr, zero, 0, true, tok[2], tok[3], false, -1, -1, -1,
						bei);
					if (bei && ow_num_fix > 0 && ow_fix[ow_num_fix - 1].near >= 0)
					{
						ow_fix[ow_num_fix - 1].rat = true;
					}
				}
				else if (!Q_stricmp(word, "wachtrupp") && nt >= 3)
				{
					static int ow_wt_num = 0;
					const char* lead = va("wachtrupp%d", ++ow_wt_num);
					char lead_name[32];
					Q_strncpyz(lead_name, lead, sizeof lead_name);
					OW_AddFixedImpl(tok[2], lead_name, nullptr, zero, 0, true, "wache", tok[1], false, -1, -1, -1);
					for (int i = 3; i < nt; i++)
					{
						OW_AddFixedImpl(tok[i], "", nullptr, zero, 0, true, "wache", tok[1], false, -1, -1, -1, lead_name);
					}
				}
			}
			else if (!Q_stricmp(word, "figurplatz"))
			{
				// written by ow_platz NAME: moves a named figure (quest figure) to this place on this map
				float x, y, z, yw;
				if (sscanf(s, "%*s %*s %f %f %f %f", &x, &y, &z, &yw) == 4)
				{
					for (int i = 0; i < ow_num_fix; i++)
					{
						if (!Q_stricmp(ow_fix[i].name, name))
						{
							VectorSet(ow_fix[i].pos, x, y, z);
							ow_fix[i].yaw = yw;
							ow_fix[i].autopos = false;
						}
					}
				}
			}
			else if (!Q_stricmp(word, "sperre") && OW_EraMatches(section_era))
			{
				float a[6];
				if (sscanf(s, "%*s %f %f %f %f %f %f", &a[0], &a[1], &a[2], &a[3], &a[4], &a[5]) == 6 &&
					ow_num_sperren < OW_MAX_SPERREN)
				{
					for (int k = 0; k < 3; k++)
					{
						ow_sperre_min[ow_num_sperren][k] = a[k] < a[k + 3] ? a[k] : a[k + 3];
						ow_sperre_max[ow_num_sperren][k] = a[k] < a[k + 3] ? a[k + 3] : a[k];
					}
					ow_num_sperren++;
				}
			}
			else if (!Q_stricmp(word, "entferne") && got >= 2 && OW_EraMatches(section_era))
			{
				// entferne TYP  /  entferne npc TYP  /  entferne fahrzeug TYP: the map's own NPCs of this type
				const char* what = name;
				char second[64] = { 0 };
				if ((!Q_stricmp(name, "npc") || !Q_stricmp(name, "fahrzeug")) && sscanf(s, "%*s %*s %63s", second) == 1)
				{
					what = second;
				}
				if (!Q_stricmpn(what, "NPC_", 4))
				{
					what += 4; // NPC_Luke -> Luke
					if (!Q_stricmpn(what, "Monster_", 8))
					{
						what += 8;
					}
				}
				if (ow_num_entferne < OW_MAX_ENTFERNE)
				{
					Q_strncpyz(ow_entferne[ow_num_entferne++], what, sizeof ow_entferne[0]);
				}
			}
			else if (!Q_stricmp(word, "weg"))
			{
				int r;
				float x, y, z;
				if (sscanf(s, "%*s %d %f %f %f", &r, &x, &y, &z) == 4 && r >= 1 && r <= OW_MAX_WEGE)
				{
					ow_weg_t& w = ow_wege[r - 1];
					if (w.n < OW_WEG_PUNKTE)
					{
						VectorSet(w.p[w.n], x, y, z);
						w.n++;
					}
				}
			}
			else if (!Q_stricmp(word, "ruhig"))
			{
				ow_ruhig = true;
			}
			else if (!Q_stricmp(word, "syndikat") && got >= 3 && OW_EraMatches(section_era))
			{
				// syndikat NAME START: influence of a syndicate on this map at the start (0..100)
				const int si = OW_SynIdxEarly(name);
				if (si >= 0)
				{
					ow_syn_start_early[si] = weight < 0 ? 0 : weight > 100 ? 100 : weight;
				}
			}
			else if (!Q_stricmp(word, "planet"))
			{
				// planet KEY: for the star map (who controls the planet), read by OW_SynSternkarte
			}
			else if (!Q_stricmp(word, "hartmax") && got >= 2)
			{
				ow_hartmax = atoi(name);
			}
			else if (!Q_stricmp(word, "streifen") && got >= 2 && OW_EraMatches(section_era)) // v2.62b guards, see g_openworld_wachen.inc
			{
				OWWA_Wort(0, atoi(name));
			}
			else if (!Q_stricmp(word, "formation") && got >= 2 && OW_EraMatches(section_era))
			{
				OWWA_Wort(1, atoi(name));
			}
			else if (!Q_stricmp(word, "unterwelt"))
			{
				OWWA_Wort(2, 1);
			}
			else if (!Q_stricmp(word, "fahrzeughaufen") && got >= 2)
			{
				// v2.37b (Joel 9.12.: Coruscant Streets hat Dutzende Speeder in einer Garage, Ruckler)
				ow_fz_haufen = atoi(name) < 2 ? 2 : atoi(name);
			}
			else if (!Q_stricmp(word, "nurwachen"))
			{
				ow_nur_wachen = true;
			}
			else if (!Q_stricmp(word, "max") && got >= 2 && OW_EraMatches(section_era)) // v2.62b: only in its own era
			{
				ow_list_max = atoi(name);
			}
			else if (!Q_stricmp(word, "begegnung") && got >= 2)
			{
				// begegnung GEWICHT TYP ANZAHL SEITE [gegen TYP ANZAHL SEITE] [einzig]
				char copy[256];
				Q_strncpyz(copy, s, sizeof copy);
				char* tok[16];
				int nt = 0;
				for (char* t2 = strtok(copy, " \t"); t2 && nt < 16; t2 = strtok(nullptr, " \t"))
				{
					tok[nt++] = t2;
				}
				if (nt < 5 || ow_num_kampfe >= OW_MAX_KAMPFE || !OW_EraMatches(section_era))
				{
					continue;
				}
				const bool uniq = Q_stristr(s, " einzig") != nullptr;
				ow_kampf_t& k = ow_kampfe[ow_num_kampfe];
				k.weight = atoi(tok[1]) > 0 ? atoi(tok[1]) : 1;
				k.b = -1;
				k.nb = 0;
				int side_idx[2] = { -1, -1 };
				int counts[2] = { 0, 0 };
				const char* names2[2] = { tok[2], nullptr };
				counts[0] = atoi(tok[3]);
				side_idx[0] = OW_SeiteFromWord(tok[4]);
				if (nt >= 9 && !Q_stricmp(tok[5], "gegen"))
				{
					names2[1] = tok[6];
					counts[1] = atoi(tok[7]);
					side_idx[1] = OW_SeiteFromWord(tok[8]);
				}
				int idx[2] = { -1, -1 };
				for (int g = 0; g < 2 && names2[g]; g++)
				{
					if (ow_num_types >= OW_MAX_TYPES)
					{
						break;
					}
					ow_type_t& t = ow_types[ow_num_types];
					Q_strncpyz(t.name, names2[g], sizeof t.name);
					t.weight = 1;
					t.role = OW_TRUPP;
					t.era = section_era;
					t.group = 1;
					t.unique = uniq && g == 0;
					t.unique_dead = false;
					t.seite = side_idx[g] > 0 ? side_idx[g] : OW_SEITE_KEINE;
					t.hidden = true;
					t.syn1 = 0;
					idx[g] = ow_num_types++;
				}
				if (idx[0] < 0 || (names2[1] && idx[1] < 0))
				{
					continue;
				}
				k.a = idx[0];
				k.na = counts[0] < 1 ? 1 : (counts[0] > 6 ? 6 : counts[0]);
				if (ow_types[k.a].unique)
				{
					k.na = 1;
				}
				if (idx[1] >= 0)
				{
					k.b = idx[1];
					k.nb = counts[1] < 1 ? 1 : (counts[1] > 6 ? 6 : counts[1]);
				}
				ow_num_kampfe++;
			}
			else if (!Q_stricmp(word, "zufall") && got >= 2)
			{
				zuf_n = atoi(name);
				zuf_ab = ow_num_types;
				zuf_da = 0;
			}
			else if (!Q_stricmp(word, "npc") && got >= 2 && ow_num_types < OW_MAX_TYPES)
			{
				ow_type_t& t = ow_types[ow_num_types];
				Q_strncpyz(t.name, name, sizeof t.name);
				t.weight = got >= 3 && weight > 0 ? weight : 1;
				t.role = OW_BUERGER;
				if (!Q_stricmp(role, "wache"))
				{
					t.role = OW_WACHE;
				}
				else if (!Q_stricmp(role, "gegner"))
				{
					t.role = OW_GEGNER;
				}
				else if (!Q_stricmp(role, "trupp"))
				{
					t.role = OW_TRUPP;
				}
				t.era = section_era;
				t.group = got >= 5 && group > 1 ? (group > 8 ? 8 : group) : 1;
				t.unique = Q_stristr(s, " einzig") != nullptr;
				t.unique_dead = false;
				t.hidden = false;
				t.seite = OW_SEITE_KEINE;
				t.clan = false;
				{
					char copy[256];
					Q_strncpyz(copy, s, sizeof copy);
					t.syn1 = 0;
					bool syn_next = false;
					for (char* t2 = strtok(copy, " \t"); t2; t2 = strtok(nullptr, " \t"))
					{
						if (syn_next)
						{
							// "npc TYP ... syndikat NAME": only there while NAME controls the map
							t.syn1 = OW_SynIdxEarly(t2) + 1;
							syn_next = false;
							continue;
						}
						if (!Q_stricmp(t2, "syndikat"))
						{
							syn_next = true;
							continue;
						}
						if (!Q_stricmp(t2, "clan"))
						{
							t.clan = true; // v2.52
							continue;
						}
						const int sd = OW_SeiteFromWord(t2);
						if (sd > 0)
						{
							t.seite = sd;
						}
					}
				}
				if (t.unique)
				{
					t.group = 1;
				}
				if (!OW_EraMatches(t.era))
				{
					continue; // other era: not used on this run
				}
				if (zuf_n > 0 && ++zuf_da > zuf_n)
				{
					// the block is full: the new one takes the place of a random one, or drops out (all equally likely)
					const int k = Q_irand(0, zuf_da - 1);
					if (k < zuf_n)
					{
						ow_total_weight += t.weight - ow_types[zuf_ab + k].weight;
						ow_types[zuf_ab + k] = t;
					}
					continue;
				}
				ow_total_weight += t.weight;
				ow_num_types++;
			}
		}

		gi.FS_FreeFile(buf);
		return ow_num_types > 0;
	}

	// ------------------------------------------------------------------
	// Spawn spots
	// ------------------------------------------------------------------

	bool OW_InKillZone(const vec3_t pos)
	{
		for (int i = 0; i < ow_num_kill; i++)
		{
			if (pos[0] > ow_kill_min[i][0] - 40 && pos[0] < ow_kill_max[i][0] + 40 && pos[1] > ow_kill_min[i][1] - 40 &&
				pos[1] < ow_kill_max[i][1] + 40 && pos[2] > ow_kill_min[i][2] - 80 && pos[2] < ow_kill_max[i][2] + 64)
			{
				return true;
			}
		}
		return false;
	}

	bool OW_SpotFits(const vec3_t pos)
	{
		if (OW_InKillZone(pos))
		{
			return false; // a death zone (pit, shaft, laser): verified cause of troopers dying right after they came
		}
		trace_t tr;
		gi.trace(&tr, pos, ow_mins, ow_maxs, pos, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
		if (tr.startsolid || tr.allsolid)
		{
			return false;
		}
		const int contents = gi.pointcontents(pos, ENTITYNUM_NONE);
		if (contents & (CONTENTS_WATER | CONTENTS_SLIME | CONTENTS_LAVA))
		{
			return false;
		}
		return true;
	}

	// Drops a point to the floor below it. Returns false if there is no good floor.
	bool OW_DropToFloor(const vec3_t from, vec3_t out)
	{
		vec3_t down;
		VectorCopy(from, down);
		down[2] -= 512;

		trace_t tr;
		gi.trace(&tr, from, ow_mins, ow_maxs, down, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
		if (tr.startsolid || tr.allsolid || tr.fraction >= 1.0f)
		{
			return false;
		}
		if (tr.plane.normal[2] < 0.7f)
		{
			return false; // too steep
		}
		if (tr.surfaceFlags & (SURF_SKY | SURF_NODRAW))
		{
			return false; // sky, or an invisible clip brush: NPCs would stand in the air
		}
		VectorCopy(tr.endpos, out);
		out[2] += 1;
		return OW_SpotFits(out);
	}

	// ---- flood fill over the walkable floor of the whole map ----
	constexpr float OW_GRID = 128.0f;
	constexpr int OW_HASH = 16384;
	int ow_hash_key[OW_HASH];
	bool ow_hash_used[OW_HASH];
	short ow_hash_idx[OW_HASH]; // spot index of that cell (-1 = none yet)

	int OW_CellKey(const vec3_t p)
	{
		const int x = static_cast<int>(floorf(p[0] / OW_GRID)) & 0x3ff;
		const int y = static_cast<int>(floorf(p[1] / OW_GRID)) & 0x3ff;
		const int z = static_cast<int>(floorf(p[2] / 96.0f)) & 0x3ff;
		return x | y << 10 | z << 20;
	}

	// returns true if the cell was new
	bool OW_MarkCell(const vec3_t p)
	{
		const int key = OW_CellKey(p);
		unsigned h = static_cast<unsigned>(key) * 2654435761u % OW_HASH;
		for (int i = 0; i < OW_HASH; i++)
		{
			if (!ow_hash_used[h])
			{
				ow_hash_used[h] = true;
				ow_hash_key[h] = key;
				ow_hash_idx[h] = -1;
				return true;
			}
			if (ow_hash_key[h] == key)
			{
				return false;
			}
			h = (h + 1) % OW_HASH;
		}
		return false;
	}

	// spot index of the cell around p, -1 = none
	int OW_CellSpot(const vec3_t p)
	{
		const int key = OW_CellKey(p);
		unsigned h = static_cast<unsigned>(key) * 2654435761u % OW_HASH;
		for (int i = 0; i < OW_HASH; i++)
		{
			if (!ow_hash_used[h])
			{
				return -1;
			}
			if (ow_hash_key[h] == key)
			{
				return ow_hash_idx[h];
			}
			h = (h + 1) % OW_HASH;
		}
		return -1;
	}

	void OW_SetCellSpot(const vec3_t p, const int idx)
	{
		const int key = OW_CellKey(p);
		unsigned h = static_cast<unsigned>(key) * 2654435761u % OW_HASH;
		for (int i = 0; i < OW_HASH; i++)
		{
			if (ow_hash_used[h] && ow_hash_key[h] == key)
			{
				ow_hash_idx[h] = static_cast<short>(idx);
				return;
			}
			if (!ow_hash_used[h])
			{
				return;
			}
			h = (h + 1) % OW_HASH;
		}
	}

	bool OW_StepOnce(const vec3_t from, const float dx, const float dy, vec3_t out);
	// one step of a walk from 'from' in direction (dx,dy): free, not a drop, not too steep.
	// v2.28: if the plain step fails, try it in 4 short steps (stairs: 18 units up each), so floors joined by
	// stairs belong to one walk net
	bool OW_Step(const vec3_t from, const float dx, const float dy, vec3_t out)
	{
		if (OW_StepOnce(from, dx, dy, out))
		{
			return true;
		}
		vec3_t cur;
		VectorCopy(from, cur);
		for (int k = 0; k < 4; k++)
		{
			vec3_t start, target;
			VectorCopy(cur, start);
			start[2] += 18;
			VectorCopy(start, target);
			target[0] += dx * 0.25f;
			target[1] += dy * 0.25f;
			trace_t tr;
			gi.trace(&tr, start, ow_mins, ow_maxs, target, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
			if (tr.startsolid || tr.allsolid || tr.fraction < 1.0f)
			{
				return false;
			}
			vec3_t down;
			VectorCopy(target, down);
			down[2] -= 18 + 20;
			gi.trace(&tr, target, ow_mins, ow_maxs, down, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
			if (tr.startsolid || tr.fraction >= 1.0f || tr.plane.normal[2] < 0.7f || tr.surfaceFlags & (SURF_SKY | SURF_NODRAW))
			{
				return false;
			}
			VectorCopy(tr.endpos, cur);
		}
		if (fabs(cur[2] - from[2]) > 80.0f)
		{
			return false;
		}
		VectorCopy(cur, out);
		out[2] += 1;
		const int contents = gi.pointcontents(out, ENTITYNUM_NONE);
		return !(contents & (CONTENTS_WATER | CONTENTS_SLIME | CONTENTS_LAVA)) && !OW_InKillZone(out);
	}

	bool OW_StepOnce(const vec3_t from, const float dx, const float dy, vec3_t out)
	{
		vec3_t start, target;
		VectorCopy(from, start);
		start[2] += 18; // step height
		{
			// v2.56: a low doorway (80 units) has no room for the 18 units extra: go through on the ground
			trace_t head;
			VectorSet(target, start[0] + dx, start[1] + dy, start[2]);
			gi.trace(&head, start, ow_mins, ow_maxs, target, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
			if (head.startsolid || head.fraction < 1.0f)
			{
				start[2] = from[2] + 2;
			}
		}
		VectorCopy(start, target);
		target[0] += dx;
		target[1] += dy;
		trace_t tr;
		gi.trace(&tr, start, ow_mins, ow_maxs, target, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
		if (tr.startsolid || tr.allsolid || tr.fraction < 1.0f)
		{
			return false;
		}
		vec3_t down;
		VectorCopy(target, down);
		down[2] -= 18 + 48; // a ramp or stairs, never a ledge
		gi.trace(&tr, target, ow_mins, ow_maxs, down, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
		if (tr.startsolid || tr.fraction >= 1.0f || tr.plane.normal[2] < 0.7f || tr.surfaceFlags & (SURF_SKY | SURF_NODRAW))
		{
			return false;
		}
		VectorCopy(tr.endpos, out);
		out[2] += 1;
		const int contents = gi.pointcontents(out, ENTITYNUM_NONE);
		return !(contents & (CONTENTS_WATER | CONTENTS_SLIME | CONTENTS_LAVA)) && !OW_InKillZone(out);
	}

	// v2.56: closed doors cut the walk net in pieces, so missions could only be placed on the first piece, next to
	// the ship (measured on duel_dantooine_enclave: 53 of 493 spots). Doors that open for the player are therefore
	// taken out of the traces while the net is built. The trace skips an entity whose contents do not match the
	// mask, so nothing has to be unlinked.
	constexpr int OW_MAX_TUER = 256;
	int ow_tuer_num;
	int ow_tuer_ent[OW_MAX_TUER];
	int ow_tuer_contents[OW_MAX_TUER];

	bool OW_TuerForm(const gentity_t* e)
	{
		// a door leaf is thin in one direction and as tall as a person. Lifts and bridges are not.
		const float dx = e->absmax[0] - e->absmin[0];
		const float dy = e->absmax[1] - e->absmin[1];
		const float dz = e->absmax[2] - e->absmin[2];
		if (!Q_stricmp(e->classname, "func_static"))
		{
			return dx <= 160.0f && dy <= 160.0f && dz <= 200.0f; // one of up to 13 small pieces of a scripted door
		}
		return dz >= 40.0f && (dx <= 72.0f || dy <= 72.0f) && dx <= 420.0f && dy <= 420.0f;
	}

	bool OW_TuerGehtAuf(const gentity_t* e)
	{
		if (!Q_stricmp(e->classname, "func_door"))
		{
			if (e->spawnflags & 16)
			{
				return false; // locked: only a script or a switch far away opens it
			}
			if (!e->targetname || !e->targetname[0])
			{
				return true; // opens by itself or with the use key
			}
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				const gentity_t* t = &g_entities[i];
				if (t->inuse && t->classname && t->target && !Q_stricmp(t->target, e->targetname) &&
					(!Q_stricmpn(t->classname, "trigger_", 8) || !Q_stricmp(t->classname, "func_button")))
				{
					return true;
				}
			}
			return false;
		}
		if (!Q_stricmp(e->classname, "func_static") && e->script_targetname && e->script_targetname[0])
		{
			// a door moved by a map script (Dantooine enclave): the runner of the script sits in the door frame
			const vec3_t mid = {
				(e->absmin[0] + e->absmax[0]) * 0.5f, (e->absmin[1] + e->absmax[1]) * 0.5f,
				(e->absmin[2] + e->absmax[2]) * 0.5f
			};
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				const gentity_t* t = &g_entities[i];
				if (!t->inuse || !t->classname || Q_stricmp(t->classname, "target_scriptrunner") ||
					Distance(t->currentOrigin, mid) > 220.0f || !t->targetname)
				{
					continue;
				}
				for (int k = MAX_CLIENTS; k < globals.num_entities; k++)
				{
					const gentity_t* tr = &g_entities[k];
					if (tr->inuse && tr->classname && tr->target && !Q_stricmpn(tr->classname, "trigger_", 8) &&
						!Q_stricmp(tr->target, t->targetname))
					{
						return true;
					}
				}
			}
		}
		return false;
	}

	void OW_TuerenAuf()
	{
		ow_tuer_num = 0;
		for (int i = MAX_CLIENTS; i < globals.num_entities && ow_tuer_num < OW_MAX_TUER; i++)
		{
			gentity_t* e = &g_entities[i];
			if (e->inuse && e->classname && e->contents && OW_TuerForm(e) && OW_TuerGehtAuf(e))
			{
				ow_tuer_ent[ow_tuer_num] = i;
				ow_tuer_contents[ow_tuer_num++] = e->contents;
				e->contents = 0;
			}
		}
		gi.Printf("[OpenWorld] %d Tueren zaehlen als Durchgang\n", ow_tuer_num);
	}

	void OW_TuerenZu()
	{
		for (int i = 0; i < ow_tuer_num; i++)
		{
			g_entities[ow_tuer_ent[i]].contents = ow_tuer_contents[i];
		}
		ow_tuer_num = 0;
	}

	// ---- how good is a spot for a person or a scene? (v2.56, points 1.3 and 2.1) ----
	// 0 = never (edge of a cliff, squeezed in), 1 = tight, 2 = fine, 3 = open floor with room around
	signed char ow_spot_guete[OW_MAX_SPOTS]; // -1 = not measured yet
	signed char ow_spot_innen[OW_MAX_SPOTS]; // -1 = not measured yet

	int OW_OrtGuete(const vec3_t pos)
	{
		int wall = 0;
		int edge = 0;
		int cramped = 0;
		for (int d = 0; d < 8; d++)
		{
			const float a = d * static_cast<float>(M_PI) / 4.0f;
			vec3_t start, end;
			VectorCopy(pos, start);
			start[2] += 20;
			VectorSet(end, start[0] + cosf(a) * 72.0f, start[1] + sinf(a) * 72.0f, start[2]);
			trace_t tr;
			gi.trace(&tr, start, nullptr, nullptr, end, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
			if (tr.startsolid)
			{
				return 0;
			}
			if (tr.fraction < 1.0f)
			{
				wall++;
				if (tr.fraction * 72.0f < 30.0f)
				{
					cramped++;
				}
				continue;
			}
			vec3_t down;
			VectorCopy(end, down);
			down[2] -= 20 + 24 + 72;
			gi.trace(&tr, end, nullptr, nullptr, down, ENTITYNUM_NONE, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
			if (tr.fraction >= 1.0f)
			{
				edge++;
			}
		}
		if (edge >= 1 || wall >= 7 || cramped >= 4)
		{
			return 0;
		}
		if (wall >= 5 || cramped >= 2)
		{
			return 1;
		}
		return wall >= 2 ? 2 : 3;
	}

	int OW_SpotGuete(const int spot)
	{
		if (spot < 0 || spot >= ow_num_spots)
		{
			return 0;
		}
		if (ow_spot_guete[spot] < 0)
		{
			ow_spot_guete[spot] = static_cast<signed char>(OW_OrtGuete(ow_spots[spot]));
		}
		return ow_spot_guete[spot];
	}

	// a roof above the head that is not the sky
	bool OW_OrtInnen(const vec3_t pos)
	{
		vec3_t up;
		VectorCopy(pos, up);
		up[2] += 1500;
		trace_t tr;
		gi.trace(&tr, pos, nullptr, nullptr, up, ENTITYNUM_NONE, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
		return tr.fraction < 1.0f && !(tr.surfaceFlags & SURF_SKY);
	}

	bool OW_SpotInnen(const int spot)
	{
		if (spot < 0 || spot >= ow_num_spots)
		{
			return false;
		}
		if (ow_spot_innen[spot] < 0)
		{
			ow_spot_innen[spot] = OW_OrtInnen(ow_spots[spot]) ? 1 : 0;
		}
		return ow_spot_innen[spot] == 1;
	}

	// one link of the walk net: the cell of 'next' gets a spot if it has none, then cur leads there
	void OW_NetzWeg(const int cur, const int di, const vec3_t next)
	{
		if (ow_num_spots < OW_MAX_SPOTS && OW_MarkCell(next) && !OW_InSperre(next))
		{
			OW_SetCellSpot(next, ow_num_spots);
			ow_spot_open[ow_num_spots] = 0;
			VectorCopy(next, ow_spots[ow_num_spots++]);
		}
		const int ni = OW_CellSpot(next);
		if (ni >= 0 && ni != cur)
		{
			ow_nb[cur][di] = static_cast<short>(ni);
		}
	}

	void OW_CollectSpots()
	{
		ow_num_spots = 0;
		memset(ow_hash_used, 0, sizeof ow_hash_used);
		memset(ow_nb, 0xff, sizeof ow_nb);
		memset(ow_rev, 0xff, sizeof ow_rev);
		memset(ow_fdist, 0xff, sizeof ow_fdist);
		ow_fdist_time = 0;
		ow_player_spot = -1;
		OW_TuerenAuf();
		memset(ow_spot_guete, 0xff, sizeof ow_spot_guete);
		memset(ow_spot_innen, 0xff, sizeof ow_spot_innen);
		// death zones first (trigger_hurt brushes): spots in them are never used
		ow_num_kill = 0;
		for (int i = MAX_CLIENTS; i < globals.num_entities && ow_num_kill < OW_MAX_KILL; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && e->classname && !Q_stricmp(e->classname, "trigger_hurt") && e->absmax[0] > e->absmin[0])
			{
				VectorCopy(e->absmin, ow_kill_min[ow_num_kill]);
				VectorCopy(e->absmax, ow_kill_max[ow_num_kill]);
				ow_num_kill++;
			}
		}
		gi.Printf("[OpenWorld] %d Todeszonen gesperrt\n", ow_num_kill);

		// seeds = the player and things that stand on the ground where people go: spawn points, items, weapons.
		// Not sounds, effects or info_null markers, those often float in the air above the city.
		for (int i = 0; i < globals.num_entities && ow_num_spots < OW_MAX_SPOTS; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (!e->inuse || (e->client && i != 0) || e->s.solid == SOLID_BMODEL || e->bmodel)
			{
				continue;
			}
			if (i != 0)
			{
				const char* cn = e->classname ? e->classname : "";
				if (Q_stricmpn(cn, "info_player", 11) && Q_stricmpn(cn, "item_", 5) && Q_stricmpn(cn, "weapon_", 7)
					&& Q_stricmpn(cn, "ammo_", 5) && Q_stricmpn(cn, "NPC_", 4) && Q_stricmpn(cn, "misc_holocron", 13))
				{
					continue;
				}
			}
			if (VectorCompare(e->currentOrigin, vec3_origin))
			{
				continue;
			}
			vec3_t start, floor;
			VectorCopy(e->currentOrigin, start);
			start[2] += 32;
			if (!OW_SpotFits(start) || !OW_DropToFloor(start, floor))
			{
				continue;
			}
			if (OW_MarkCell(floor) && !OW_InSperre(floor))
			{
				OW_SetCellSpot(floor, ow_num_spots);
				ow_spot_open[ow_num_spots] = 0;
				VectorCopy(floor, ow_spots[ow_num_spots++]);
			}
		}

		// walk outwards from every known spot in 8 directions, one grid cell per step (breadth first)
		static const float dirs[8][2] = {
			{1, 0}, {-1, 0}, {0, 1}, {0, -1}, {0.7071f, 0.7071f}, {0.7071f, -0.7071f}, {-0.7071f, 0.7071f},
			{-0.7071f, -0.7071f}
		};
		// v2.56: a second round with finer angles for the directions that were blocked. Narrow doorways and corridors at
		// an angle fall through a 128 grid (measured on cavrilhu: the hangar and the base were separate pieces).
		static bool halb[OW_MAX_SPOTS];
		memset(halb, 0, sizeof halb);
		int voll = 0; // spots that had their full steps
		for (int runde = 0; runde < 2 * OW_MAX_SPOTS; runde++)
		{
			for (int cur = voll; cur < ow_num_spots; cur++)
			{
				int open = 0;
				for (int di = 0; di < 8; di++)
				{
					vec3_t next;
					if (!OW_Step(ow_spots[cur], dirs[di][0] * OW_GRID, dirs[di][1] * OW_GRID, next))
					{
						continue;
					}
					open++;
					OW_NetzWeg(cur, di, next);
				}
				ow_spot_open[cur] = static_cast<unsigned char>(open);
			}
			voll = ow_num_spots;
			bool weiter = false;
			for (int cur = 0; cur < ow_num_spots && !weiter; cur++)
			{
				if (halb[cur])
				{
					continue;
				}
				halb[cur] = true;
				if (ow_spot_open[cur] >= 7)
				{
					continue;
				}
				for (int w = 0; w < 48; w++)
				{
					// 16 directions, three lengths: finds the way around a bend. The link goes into the free slot next to it.
					static const float weit[3] = { 1.0f, 0.75f, 1.35f };
					const float a = (w % 16) * static_cast<float>(M_PI) / 8.0f;
					const float r = OW_GRID * weit[w / 16];
					int di = -1;
					float bd = 0.6f;
					for (int k = 0; k < 8; k++)
					{
						const float dot = dirs[k][0] * cosf(a) + dirs[k][1] * sinf(a);
						if (ow_nb[cur][k] < 0 && dot > bd)
						{
							bd = dot;
							di = k;
						}
					}
					vec3_t next;
					if (di >= 0 && OW_Step(ow_spots[cur], cosf(a) * r, sinf(a) * r, next))
					{
						OW_NetzWeg(cur, di, next);
					}
				}
				weiter = ow_num_spots > voll; // new ground: full steps from there first
			}
			if (!weiter)
			{
				break;
			}
		}
		OW_TuerenZu();
		// reverse links: from where can one walk to a spot
		int links = 0;
		for (int cur = 0; cur < ow_num_spots; cur++)
		{
			for (int di = 0; di < 8; di++)
			{
				const int ni = ow_nb[cur][di];
				if (ni < 0)
				{
					continue;
				}
				links++;
				for (int r = 0; r < 16; r++)
				{
					if (ow_rev[ni][r] < 0)
					{
						ow_rev[ni][r] = static_cast<short>(cur);
						break;
					}
				}
			}
		}
		gi.Printf("[OpenWorld] Laufnetz: %d Punkte, %d Wege\n", ow_num_spots, links);
	}

	// the walk-net spot an entity at pos stands on (or the closest one in reach), -1 = none
	int OW_NearestSpot(const vec3_t pos)
	{
		int best = -1;
		float best_d = 260.0f;
		for (int dz = -1; dz <= 1; dz++)
		{
			for (int dx = -1; dx <= 1; dx++)
			{
				for (int dy = -1; dy <= 1; dy++)
				{
					vec3_t p = { pos[0] + dx * OW_GRID, pos[1] + dy * OW_GRID, pos[2] + dz * 96.0f };
					const int si = OW_CellSpot(p);
					if (si < 0)
					{
						continue;
					}
					const float d = Distance(ow_spots[si], pos) + fabs(ow_spots[si][2] - pos[2]) * 2.0f;
					if (d < best_d)
					{
						best_d = d;
						best = si;
					}
				}
			}
		}
		return best;
	}

	// walking distance (in steps) of every spot to the player, breadth first over the reverse links
	void OW_UpdateFlowField(const gentity_t* player)
	{
		if (level.time < ow_fdist_time)
		{
			return;
		}
		ow_fdist_time = level.time + 1000;
		if (player->client->ps.groundEntityNum == ENTITYNUM_NONE && ow_player_spot >= 0)
		{
			return; // in the air: keep the last field
		}
		const int ps = OW_NearestSpot(player->currentOrigin);
		if (ps < 0)
		{
			return;
		}
		if (ps == ow_player_spot)
		{
			return;
		}
		ow_player_spot = ps;
		static short queue[OW_MAX_SPOTS];
		memset(ow_fdist, 0xff, sizeof ow_fdist);
		int head = 0, tail = 0;
		ow_fdist[ps] = 0;
		queue[tail++] = static_cast<short>(ps);
		while (head < tail)
		{
			const int c = queue[head++];
			for (int r = 0; r < 16; r++)
			{
				const int f = ow_rev[c][r];
				if (f >= 0 && ow_fdist[f] < 0)
				{
					ow_fdist[f] = static_cast<short>(ow_fdist[c] + 1);
					queue[tail++] = static_cast<short>(f);
				}
			}
		}
	}

	bool OW_PlayerCanSee(const gentity_t* player, const vec3_t pos);
	// a spot from where a walker reaches the player in lo..hi steps, out of the player's sight
	bool OW_FlowSpot(const gentity_t* player, const int lo, const int hi, const int min_open, vec3_t out)
	{
		if (ow_player_spot < 0)
		{
			return false;
		}
		for (int attempt = 0; attempt < 160; attempt++)
		{
			const int si = Q_irand(0, ow_num_spots - 1);
			const int fd = ow_fdist[si];
			if (fd < lo || fd > hi || ow_spot_open[si] < min_open || OW_PlayerCanSee(player, ow_spots[si]) ||
				!OW_SpotFits(ow_spots[si]) || OW_SpotGuete(si) <= 0)
			{
				continue;
			}
			VectorCopy(ow_spots[si], out);
			return true;
		}
		// rare: few spots in range. Look at all of them once.
		int pick[64], np = 0;
		for (int si = 0; si < ow_num_spots && np < 64; si++)
		{
			const int fd = ow_fdist[si];
			if (fd >= lo && fd <= hi && !OW_PlayerCanSee(player, ow_spots[si]) && OW_SpotFits(ow_spots[si]) && OW_SpotGuete(si) > 0)
			{
				pick[np++] = si;
			}
		}
		if (!np)
		{
			return false;
		}
		VectorCopy(ow_spots[pick[Q_irand(0, np - 1)]], out);
		return true;
	}

	// ------------------------------------------------------------------
	// Helpers
	// ------------------------------------------------------------------

	bool OW_PlayerCanSee(const gentity_t* player, const vec3_t pos)
	{
		vec3_t eye;
		VectorCopy(player->currentOrigin, eye);
		eye[2] += player->client->ps.viewheight;

		vec3_t head;
		VectorCopy(pos, head);
		head[2] += 40;

		if (!gi.inPVS(eye, head))
		{
			return false;
		}
		trace_t tr;
		gi.trace(&tr, eye, nullptr, nullptr, head, player->s.number, MASK_OPAQUE, static_cast<EG2_Collision>(0), 0);
		return tr.fraction >= 1.0f;
	}

	bool OW_IsOurs(const gentity_t* e)
	{
		return e->inuse && e->client && e->NPC && e->targetname && !Q_stricmp(e->targetname, OW_TAG);
	}

	int OW_SynHerrNow();
	bool OW_TypeAvailable(const int idx)
	{
		const ow_type_t& t = ow_types[idx];
		if (t.weight <= 0)
		{
			return false;
		}
		if (ow_mission_nur_buerger && (t.role != OW_BUERGER || t.unique || t.syn1)) // v2.44: authored mission
		{
			return false;
		}
		if (t.seite == OW_SEITE_SEPARATISTEN && ow_aera && ow_aera->integer == 3)
		{
			return false; // the droid army was shut down after Order 66
		}
		if (t.syn1 && !t.hidden && OW_SynHerrNow() != t.syn1 - 1)
		{
			return false; // people of a syndicate that does not control this map (any more)
		}
		if (!t.unique)
		{
			return true;
		}
		if (t.unique_dead || OW_LegendUsed(t.name))
		{
			return false;
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && e->client && e->health > 0 && ow_type_of[i] == idx && e->targetname &&
				!Q_stricmp(e->targetname, OW_TAG))
			{
				return false; // already walking around somewhere
			}
		}
		return true;
	}

	// weighted random type. mode 0: anyone, 1: busy place (citizens and non-army guards, e.g. cantina guests),
	// 2: standing group (citizens only). Troops never stand around with citizens.
	bool OWWA_Meins(const ow_type_t& t); // v2.62b
	bool OW_TypeFitsMode(const ow_type_t& t, const int mode)
	{
		if (mode == 0)
		{
			return (!ow_nur_wachen || t.role == OW_WACHE) && !OWWA_Meins(t); // "nurwachen": only guards walk the halls, citizens only at orte
		}
		if (t.role == OW_TRUPP || t.role == OW_GEGNER || (t.role == OW_WACHE && OW_IsTroopSeite(t.seite)))
		{
			return false; // patrols, posts and enemies never hang around with citizens
		}
		if (t.seite == OW_SEITE_REPUBLIK || t.seite == OW_SEITE_SEPARATISTEN || t.seite == OW_SEITE_IMPERIUM)
		{
			return false; // soldiers of an army are never cantina guests (Jedi and rebels in their own base may be)
		}
		return mode == 1 ? t.role == OW_BUERGER || t.role == OW_WACHE : t.role == OW_BUERGER;
	}

	int OW_Fraktion();
	// v2.35c (Joel 9.12.): a Separatist in the Clone Wars meets many more clone patrols and posts, but only on maps whose
	// list has clones at all (Coruscant, Kamino ...). Other maps stay as they are.
	int OW_TypeWeight(const ow_type_t& t)
	{
		if (t.seite == OW_SEITE_REPUBLIK && (t.role == OW_TRUPP || t.role == OW_WACHE) && OW_Fraktion() == 7 &&
			(!ow_aera || ow_aera->integer == 1))
		{
			return t.weight * 3;
		}
		return t.weight;
	}

	const ow_type_t* OW_PickType(const int for_ort = 0)
	{
		int total = 0;
		for (int i = 0; i < ow_num_types; i++)
		{
			if (!ow_types[i].hidden && OW_TypeFitsMode(ow_types[i], for_ort) && OW_TypeAvailable(i))
			{
				total += OW_TypeWeight(ow_types[i]);
			}
		}
		if (total <= 0)
		{
			return nullptr;
		}
		int r = Q_irand(1, total);
		for (int i = 0; i < ow_num_types; i++)
		{
			if (!ow_types[i].hidden && OW_TypeFitsMode(ow_types[i], for_ort) && OW_TypeAvailable(i))
			{
				r -= OW_TypeWeight(ow_types[i]);
				if (r <= 0)
				{
					return &ow_types[i];
				}
			}
		}
		return nullptr;
	}

	int OW_WantedCount()
	{
		if (ow_max && ow_max->integer > 0)
		{
			return ow_max->integer;
		}
		return ow_list_max > 3 ? (ow_list_max * OWU_Menge() + 50) / 100 : ow_list_max; // v2.58: the time of day
	}

	// ------------------------------------------------------------------
	// Spawning and behaviour
	// ------------------------------------------------------------------

	const char* OW_RoleName(const ow_role_t role)
	{
		switch (role)
		{
		case OW_GEGNER: return "gegner";
		case OW_WACHE: return "wache";
		case OW_TRUPP: return "trupp";
		case OW_GRUPPE: return "gruppe";
		default: return "buerger";
		}
	}

	// ------------------------------------------------------------------
	// Sides: who is friend or foe of the player
	// ------------------------------------------------------------------

	// 0 = neutral, 1 = light side, 2 = dark side.
	// Automatic: dialogue morality, the player's force powers and the colour of his lightsaber.
	int OW_Fraktion()
	{
		const int k = gi.cvar("ow_fraktion", "0", CVAR_ARCHIVE)->integer;
		return k >= 1 && k <= 7 ? k : 0; // 7 = Separatisten (v2.32)
	}

	// ---- class "Klon" (star map: ow_klasse 1, ow_legion 1..6) ----
	// starts as a cadet on Kamino (quest klon1), the promotion (wert klon_befoerdert) unlocks the chosen legion
	struct ow_legion_t
	{
		const char* name;
		const char* types; // generic troopers of this legion, "a|b"
	};
	const ow_legion_t ow_legionen[] = {
		{ "Kadett", "" },
		{ "501. Legion", "md_clo1_jt|md_clo4_rt|md_clo1_jt" },
		{ "212. Angriffsbataillon", "md_clo_212th|md_clo_212_airborne|md_clo_212th" },
		{ "327. Sternenkorps", "md_clo_327" },
		{ "332. Kompanie", "md_clo_332" },
		{ "Coruscant-Garde", "md_clo_red_player|md_clo6_rt_player|md_clo_red_player" },
		{ "21. Nova-Korps", "md_clonemarine" },
	};
	constexpr int OW_NUM_LEGIONEN = static_cast<int>(sizeof ow_legionen / sizeof ow_legionen[0]);

	bool OW_Klasse()
	{
		return gi.cvar("ow_klasse", "0", CVAR_ARCHIVE)->integer == 1;
	}

	// 0 = cadet (not promoted yet or no legion chosen)
	int OW_Legion()
	{
		if (!OW_Klasse() || OWS_GetWert("klon_befoerdert") <= 0)
		{
			return 0;
		}
		const int l = gi.cvar("ow_legion", "1", CVAR_ARCHIVE)->integer;
		return l >= 1 && l < OW_NUM_LEGIONEN ? l : 1;
	}

	// generic clone troopers that take the colours of the player's legion
	bool OW_IsLegionTrooper(const char* t)
	{
		static const char* generic[] = { "md_clo_ep2", "md_clo1_jt", "md_clo4_rt", "md_clo_212th", "md_clo_212_airborne",
			"md_clo_13th", "md_clo_327", "md_clo_332", "md_clonemarine", "md_clo_red_player", "md_clo6_rt_player" };
		for (const char* g : generic)
		{
			if (!Q_stricmp(t, g))
			{
				return true;
			}
		}
		return false;
	}

	int OW_PlayerSide()
	{
		// a clone serves the Republic in the Clone Wars and (by the chip) the Empire afterwards.
		// v2.35c: not as a member of the Separatists (Joel 9.12.: clones ignored him as Separatist)
		if (OW_Klasse() && !(OW_Fraktion() == 7 && (!ow_aera || ow_aera->integer == 1)))
		{
			if (OWS_GetWert("klon_deserteur") > 0 && ow_aera && ow_aera->integer != 1)
			{
				return 1; // v2.37: refused Order 66 (Rex, Gregor): the army hunts him
			}
			return !ow_aera || ow_aera->integer == 1 ? 1 : 2;
		}
		// a faction decides the side: Imperium, Sith, Inquisitors dark; Rebels and Jedi light
		if (const int k = OW_Fraktion())
		{
			return k == 1 || k == 5 || k == 6 || k == 7 ? 2 : 1;
		}
		if (ow_seite && ow_seite->integer >= 1 && ow_seite->integer <= 3)
		{
			return ow_seite->integer == 3 ? 0 : ow_seite->integer;
		}
		const gentity_t* pl = &g_entities[0];
		if (!pl->inuse || !pl->client)
		{
			return 0;
		}
		const playerState_t& ps = pl->client->ps;
		int light = 0, dark = 0;
		static const int lp[] = { FP_HEAL, FP_PROTECT, FP_ABSORB, FP_TELEPATHY };
		static const int dp[] = { FP_GRIP, FP_LIGHTNING, FP_RAGE, FP_DRAIN };
		for (int i = 0; i < 4; i++)
		{
			if (ps.forcePowersKnown & 1 << lp[i])
			{
				light += ps.forcePowerLevel[lp[i]];
			}
			if (ps.forcePowersKnown & 1 << dp[i] && !(dp[i] == FP_LIGHTNING && OWS_GetWert("mp_jedi") > 0))
			{ // v2.51: the Jedi's lightning is Electric Judgment (light side)
				dark += ps.forcePowerLevel[dp[i]];
			}
		}
		if (ps.weapon == WP_SABER && ps.saber[0].numBlades > 0)
		{
			if (ps.saber[0].blade[0].color == SABER_RED)
			{
				dark += 3;
			}
			else
			{
				light += 1;
			}
		}
		const int moral = ow_moral_cv ? ow_moral_cv->integer : 0;
		if (moral >= 25)
		{
			light += 10;
		}
		else if (moral <= -25)
		{
			dark += 10;
		}
		if (light > dark)
		{
			return 1;
		}
		if (dark > light)
		{
			return 2;
		}
		return 0;
	}

	// +1 friend of the player, -1 attacks the player, 0 does not care
	int OW_Relation(int seite, const int player_side)
	{
		if (player_side == 0)
		{
			return 0;
		}
		if (seite == OW_SEITE_REPUBLIK && ow_aera && ow_aera->integer == 3)
		{
			seite = OW_SEITE_IMPERIUM; // after Order 66 the clones hunt the Jedi
		}
		switch (seite)
		{
		case OW_SEITE_REPUBLIK:
		case OW_SEITE_JEDI:
		case OW_SEITE_REBELLEN:
			return player_side == 1 ? 1 : -1;
		case OW_SEITE_IMPERIUM:
		case OW_SEITE_SEPARATISTEN:
		case OW_SEITE_SITH:
			return player_side == 2 ? 1 : -1;
		default:
			return 0;
		}
	}

	void OW_SetTeam(gentity_t* npc, const team_t team, const bool look)
	{
		// draw or holster the gun of a citizen
		const int g = ow_gun_of[npc->s.number];
		if (g && team != TEAM_NEUTRAL && npc->client->ps.weapon == WP_MELEE)
		{
			G_SetWeapon(npc, g);
		}
		else if (g && team == TEAM_NEUTRAL && npc->client->ps.weapon == g)
		{
			G_SetWeapon(npc, WP_MELEE);
		}
		npc->client->playerTeam = team;
		npc->client->enemyTeam = team == TEAM_ENEMY ? TEAM_PLAYER : team == TEAM_PLAYER ? TEAM_ENEMY : TEAM_NEUTRAL;
		if (look)
		{
			npc->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
			npc->NPC->scriptFlags &= ~SCF_WALKING;
		}
		else
		{
			npc->NPC->scriptFlags &= ~SCF_LOOK_FOR_ENEMIES;
			npc->NPC->scriptFlags |= SCF_WALKING;
		}
	}

	// Troops of a faction turn on the player when he is on the other side (clones vs. Sith, stormtroopers vs. Jedi)
	// does this NPC see the player with an ignited lightsaber close by?
	const char* OW_SeiteWort(const int seite)
	{
		static const char* names[] = { "keine", "republik", "separatisten", "imperium", "rebellen", "jedi", "sith",
			"hutten", "bande" };
		return seite >= 0 && seite <= OW_SEITE_BANDE ? names[seite] : "keine";
	}

	int OW_Ruf(const int seite)
	{
		return seite > 0 ? OWS_GetWert(va("ruf_%s", OW_SeiteWort(seite))) : 0;
	}

	void OW_RufAddSeite(const int seite, const int n)
	{
		if (seite <= 0 || seite == OW_SEITE_BANDE)
		{
			return; // gangs have no reputation
		}
		int r = OW_Ruf(seite) + n;
		r = r > 100 ? 100 : r < -100 ? -100 : r;
		OWS_PutWert(va("ruf_%s", OW_SeiteWort(seite)), r);
	}

	// the faction that hunts criminals: Republic in the Clone Wars (also after Order 66), else the Empire
	int OW_LawSeite()
	{
		if (ow_aera && ow_aera->integer == 2)
		{
			return OW_SEITE_IMPERIUM;
		}
		// Clone Wars: who plays for the Republic (light side, Jedi, clones) is hunted by the droid army instead
		if ((!ow_aera || ow_aera->integer == 1) && OW_PlayerSide() == 1)
		{
			return OW_SEITE_SEPARATISTEN;
		}
		return OW_SEITE_REPUBLIK;
	}

	int OW_Sterne()
	{
		return ow_fahndung / 100;
	}

	int ow_star_lock = 0; // until then the wanted level can't climb past the current star

	void OW_FahndungAdd(const int n)
	{
		// members of the ruling power are not hunted by their own troops
		const int k = OW_Fraktion();
		const bool own = (OW_LawSeite() == OW_SEITE_IMPERIUM && (k == 1 || k == 6)) ||
			(OW_LawSeite() == OW_SEITE_REPUBLIK && ((ow_aera && ow_aera->integer == 3 && (k == 1 || k == 6)) ||
				(ow_aera && ow_aera->integer == 1 && k == 4)));
		if (n > 0 && (own || (OW_Klasse() && OW_LawSeite() != OW_SEITE_SEPARATISTEN && OWS_GetWert("klon_deserteur") <= 0)))
		{
			return; // a clone is never hunted by his own army
		}
		if (n > 0 && level.time < ow_star_lock)
		{
			const int cap = ow_fahndung / 100 * 100 + 99;
			ow_fahndung = ow_fahndung + n > cap ? cap : ow_fahndung + n;
			ow_law_seen = level.time;
			return;
		}
		ow_fahndung += n;
		// 6th (secret) star: Vader, in the Empire era and after Order 66 (Joel 2026-12-08)
		const int top = ow_aera && (ow_aera->integer == 2 || ow_aera->integer == 3) ? 699 : 599;
		ow_fahndung = ow_fahndung < 0 ? 0 : ow_fahndung > top ? top : ow_fahndung;
		if (n > 0)
		{
			ow_law_seen = level.time;
		}
	}

	// the enemy of a faction (killing one makes the other one like you)
	int OW_Gegenseite(const int seite)
	{
		switch (seite)
		{
		case OW_SEITE_REPUBLIK: return OW_SEITE_SEPARATISTEN;
		case OW_SEITE_SEPARATISTEN: return OW_SEITE_REPUBLIK;
		case OW_SEITE_IMPERIUM: return OW_SEITE_REBELLEN;
		case OW_SEITE_REBELLEN: return OW_SEITE_IMPERIUM;
		case OW_SEITE_JEDI: return OW_SEITE_SITH;
		case OW_SEITE_SITH: return OW_SEITE_JEDI;
		default: return 0;
		}
	}

	bool OW_SeesPlayer(const gentity_t* npc, const float range)
	{
		const gentity_t* pl = &g_entities[0];
		return pl->inuse && pl->client && Distance(npc->currentOrigin, pl->currentOrigin) < range &&
			OW_PlayerCanSee(pl, npc->currentOrigin);
	}

	bool OW_SeesSaber(const gentity_t* npc)
	{
		const gentity_t* pl = &g_entities[0];
		if (!pl->inuse || !pl->client)
		{
			return false;
		}
		// "drawn weapon": an ignited lightsaber, or any gun/explosive in hand. Fists (melee) or a switched-off
		// saber count as holstered, so a Mandalorian can walk around peacefully with his fists selected.
		const int w = pl->client->ps.weapon;
		const bool drawn = w == WP_SABER ? pl->client->ps.SaberActive() != qfalse : w != WP_NONE && w != WP_MELEE;
		if (!drawn)
		{
			return false;
		}
		return Distance(npc->currentOrigin, pl->currentOrigin) < 900.0f && OW_PlayerCanSee(pl, npc->currentOrigin);
	}

	// ------------------------------------------------------------------
	// Syndicates (v2.27): influence per map, the owner shows in the world
	// ------------------------------------------------------------------
	// eras bits: 1 = Klonkriege, 2 = nach Order 66, 4 = Imperium
	struct ow_syn_t
	{
		const char* key;
		const char* show;    // "Pyke-Syndikat"
		const char* kurz;    // "Pykes"
		int seite;
		int eras;
		const char* typen;   // guards / members ("a|b": first one that exists)
		const char* kaempfer; // fighters in turf wars
	};
	const ow_syn_t ow_syn[] = {
		{ "hutten", "Hutten-Kartell", "Hutten", OW_SEITE_HUTTEN, 7, "Weequay|Weequay2", "Weequay|Weequay2" }, // v2.40d (Joel: too many Gamorreans on Nar Shaddaa): Gamorreans only at Jabba's palace (list)
		{ "pykes", "Pyke-Syndikat", "Pykes", OW_SEITE_BANDE, 7, "PykeA|PykeC|Rodian", "PykeC|PykeA|Rodian2" },
		{ "blacksun", "Black Sun", "Black Sun", OW_SEITE_BANDE, 7, "~falleen|human_merc_key|human_merc", "human_merc" },
		{ "deathwatch", "Death Watch", "Death Watch", OW_SEITE_BANDE, 1, "md_mando_dw|slk_dw_mando", "slk_dw_mando|md_mando_dw" },
		{ "kollektiv", "Schattenkollektiv", "Mauls Kollektiv", OW_SEITE_BANDE, 1, "md_mando_maul|md_mando_maul2", "md_mando_maul2|md_mando_maul" },
		{ "nachtfalken", "Bo-Katans Nachtfalken", "Nachtfalken", OW_SEITE_BANDE, 7, "war_mando|md_mando_dw", "war_mando|md_mando_dw" },
		{ "superkommandos", "Imperiale Super-Kommandos", "Super-Kommandos", OW_SEITE_BANDE, 6, "md_mando_maul3", "md_mando_maul3" },
		// v2.53 (Joel: Crimson Dawn and Black Sun looked the same): own figures of the game by name part (~crimson, ~dryden,
		// ~qira, ~vos); the old merc only when the game has none of them (missing names are dropped)
		{ "crimsondawn", "Crimson Dawn", "Crimson Dawn", OW_SEITE_BANDE, 6, "~crimson|~dryden|~qira|human_merc_key|human_merc",
			"~crimson|~dryden|human_merc|dev_merc" },
		{ "piraten", "Piraten", "Piraten", OW_SEITE_BANDE, 7, "Weequay2|Weequay", "Weequay|human_merc" },
	};
	constexpr int OW_SYN_N = static_cast<int>(sizeof ow_syn / sizeof ow_syn[0]);
	const char* ow_syn_rang[6] = { "kein Mitglied", "Laufbursche", "Vollstrecker", "Leutnant", "Vertrauter", "Rechte Hand" };

	static_assert(OW_SYN_N == 9, "ow_syn_keys must match ow_syn");
	int* ow_syn_start = ow_syn_start_early; // start value from the map list, -1 = not on this map
	int ow_syn_herr = -1;         // who controls this map
	int ow_syn_krieg = -1;        // second syndicate that fights for this map (turf war)
	int ow_syn_alarm[OW_SYN_N];   // the player attacked this syndicate
	int ow_syn_banner = 0;        // when the arrival banner is shown (0 = done)
	int ow_syn_eintreiber = 0;    // when the protection money collector comes (0 = done)
	char ow_syn_karte_key[32];

	int OW_SynIdx(const char* w)
	{
		for (int i = 0; i < OW_SYN_N; i++)
		{
			if (!Q_stricmp(w, ow_syn[i].key))
			{
				return i;
			}
		}
		return -1;
	}

	int OW_SynEraBit()
	{
		const int a = ow_aera ? ow_aera->integer : 1;
		return a == 2 ? 4 : a == 3 ? 2 : 1;
	}

	bool OW_SynEra(const int s)
	{
		return s >= 0 && s < OW_SYN_N && (ow_syn[s].eras & OW_SynEraBit());
	}

	// rivals: their people go for each other, and for members of the other side
	bool OW_SynRivalen(const int a, const int b)
	{
		if (a < 0 || b < 0 || a == b)
		{
			return false;
		}
		static const char* paare[][2] = {
			{ "hutten", "pykes" }, { "hutten", "crimsondawn" }, { "hutten", "piraten" }, { "pykes", "blacksun" },
			{ "pykes", "piraten" }, { "blacksun", "crimsondawn" }, { "deathwatch", "nachtfalken" },
			{ "kollektiv", "nachtfalken" }, { "superkommandos", "nachtfalken" }, { "blacksun", "piraten" },
		};
		for (const auto& p : paare)
		{
			const int x = OW_SynIdx(p[0]), y = OW_SynIdx(p[1]);
			if ((a == x && b == y) || (a == y && b == x))
			{
				return true;
			}
		}
		return false;
	}

	// short key of a map for saved values: "mp/ffa_ilum" -> "ffa_ilum"
	const char* OW_SynKey(const char* map)
	{
		static char k[32];
		const char* m = strrchr(map, '/');
		Q_strncpyz(k, m ? m + 1 : map, sizeof k);
		for (char* c = k; *c; c++)
		{
			*c = static_cast<char>(tolower(*c));
		}
		return k;
	}

	// e_<map>_<syn>: earned in fights (slowly goes back), f_<map>_<syn> and f_alle_<syn>: story (stays)
	int OW_SynEinflussVon(const char* mapkey, const int s, const int start)
	{
		const int e = OWS_GetWert(va("e_%s_%s", mapkey, ow_syn[s].key));
		const int f = OWS_GetWert(va("f_%s_%s", mapkey, ow_syn[s].key));
		if (start < 0 && !e && !f)
		{
			return -1; // not on this map
		}
		int v = (start < 0 ? 0 : start) + e + f + (start >= 0 ? OWS_GetWert(va("f_alle_%s", ow_syn[s].key)) : 0);
		return v < 0 ? 0 : v > 100 ? 100 : v;
	}

	int OW_SynEinfluss(const int s)
	{
		return OW_SynEra(s) ? OW_SynEinflussVon(ow_syn_karte_key, s, ow_syn_start[s]) : -1;
	}

	// v2.53 (Whiteboard 2, "vier klare Gesichter", Joel: the other syndicates can not be told apart): only the clear
	// faces rule a turf. Clone Wars: Hutten, Pykes, Death Watch, Mauls Kollektiv. Empire: Hutten, Pykes, Crimson Dawn,
	// Mandalorian clans (Nachtfalken). The others stay in the background (cartel missions, story): their influence counts
	// for the face they belong to (Black Sun -> Kollektiv in the Clone Wars (Shadow Collective) / Crimson Dawn later,
	// Piraten -> Hutten), the Imperial Super Commandos rule nothing. ow_syndikate_alle 1 = old behaviour.
	bool OW_SynGesicht(const int s)
	{
		if (gi.cvar("ow_syndikate_alle", "0", CVAR_ARCHIVE)->integer)
		{
			return true;
		}
		const char* k = ow_syn[s].key;
		return !Q_stricmp(k, "hutten") || !Q_stricmp(k, "pykes") || !Q_stricmp(k, "deathwatch") || !Q_stricmp(k, "kollektiv") ||
			!Q_stricmp(k, "crimsondawn") || !Q_stricmp(k, "nachtfalken");
	}

	int OW_SynGesichtVon(const int s)
	{
		const char* k = ow_syn[s].key;
		if (!Q_stricmp(k, "blacksun"))
		{
			const int z = OW_SynIdx(OW_SynEraBit() == 1 ? "kollektiv" : "crimsondawn");
			return OW_SynEra(z) ? z : -1;
		}
		if (!Q_stricmp(k, "piraten"))
		{
			return OW_SynIdx("hutten");
		}
		return -1;
	}

	int OW_SynHerrNeu()
	{
		int sum[OW_SYN_N];
		for (int s = 0; s < OW_SYN_N; s++)
		{
			sum[s] = -1;
		}
		for (int s = 0; s < OW_SYN_N; s++)
		{
			const int v = OW_SynEinfluss(s);
			if (v < 0)
			{
				continue;
			}
			// folded into its face only when that face is on this map too (otherwise it keeps its own turf)
			const int g = OW_SynGesicht(s) ? s : OW_SynGesichtVon(s);
			const int z = g >= 0 && OW_SynEinfluss(g) >= 0 ? g : s;
			sum[z] = (sum[z] < 0 ? 0 : sum[z]) + v;
		}
		int best = -1, bv = 24; // under 25 nobody really controls a map
		for (int s = 0; s < OW_SYN_N; s++)
		{
			const int v = sum[s] > 100 ? 100 : sum[s];
			if (v > bv && OW_SynEra(s))
			{
				bv = v;
				best = s;
			}
		}
		return best;
	}

	int OW_SynMitglied()
	{
		const int m = OWS_GetWert("syn_mitglied") - 1;
		return m >= 0 && m < OW_SYN_N ? m : -1;
	}

	int OW_SynRang()
	{
		if (OW_SynMitglied() < 0)
		{
			return 0;
		}
		static const int ab[] = { 0, 3, 7, 12, 18 };
		const int p = OWS_GetWert("syn_punkte");
		int r = 1;
		for (int i = 1; i < 5; i++)
		{
			r = p >= ab[i] ? i + 1 : r;
		}
		return r;
	}

	int OW_SynSchutzgeld()
	{
		const int v = ow_syn_herr >= 0 ? OW_SynEinfluss(ow_syn_herr) : 0;
		return (50 + v * 2) / 10 * 10;
	}

	// a figure that comes and goes (collector): no saved "gone" mark, gone for this map load
	bool ow_fix_fluechtig[OW_MAX_FIX];
	bool ow_fix_weg[OW_MAX_FIX];
	int ow_fix_sicht_seit[OW_MAX_FIX]; // v2.40c: since when a due figure waits because the player looks at its place
	bool ow_fix_tot[OW_MAX_FIX]; // v2.37: a figure of a fight goal ("kampf") died: gone for this map load

	void OW_SynHerrCheck(const bool melden)
	{
		const int neu = OW_SynHerrNeu();
		if (neu != ow_syn_herr && melden)
		{
			if (neu >= 0)
			{
				OW_Holonetz(va("HOLONETZ: %s uebernehmen dieses Revier (%d %%).", ow_syn[neu].kurz, OW_SynEinfluss(neu)));
			}
			else
			{
				OW_Holonetz("HOLONETZ: Hier hat jetzt kein Syndikat mehr das Sagen.");
			}
		}
		ow_syn_herr = neu;
		gi.cvar_set("ow_syndikat", neu >= 0 ? ow_syn[neu].show : "");
	}

	// influence on this map (or every map of the syndicate with "alle"). dauer: story (stays) or fight (goes back)
	void OW_SynAdd(const int s, const int n, const char* wo, const bool dauer)
	{
		if (s < 0 || s >= OW_SYN_N || !n)
		{
			return;
		}
		const char* mk = wo && wo[0] && Q_stricmp(wo, "hier") ? (!Q_stricmp(wo, "alle") ? "alle" : OW_SynKey(wo))
			: ow_syn_karte_key;
		char name[64];
		Q_strncpyz(name, va("%s_%s_%s", dauer || !Q_stricmp(mk, "alle") ? "f" : "e", mk, ow_syn[s].key), sizeof name);
		int v = OWS_GetWert(name) + n;
		v = v > 100 ? 100 : v < -100 ? -100 : v;
		OWS_PutWert(name, v);
		if (!Q_stricmp(mk, ow_syn_karte_key) || !Q_stricmp(mk, "alle"))
		{
			if (ow_syn_start[s] < 0 && Q_stricmp(mk, "alle"))
			{
				ow_syn_start[s] = 0; // a syndicate moves in
			}
			OW_SynHerrCheck(true);
		}
	}

	// the list was loaded: work out who rules here, put their people on the streets, turf war if two are strong
	void OW_SynSetup()
	{
		Q_strncpyz(ow_syn_karte_key, OW_SynKey(level.mapname), sizeof ow_syn_karte_key);
		memset(ow_syn_alarm, 0, sizeof ow_syn_alarm);
		memset(ow_fix_fluechtig, 0, sizeof ow_fix_fluechtig);
		memset(ow_fix_weg, 0, sizeof ow_fix_weg);
		memset(ow_fix_tot, 0, sizeof ow_fix_tot);
		ow_syn_krieg = -1;
		OW_SynHerrCheck(false);
		ow_syn_banner = 0;
		ow_syn_eintreiber = 0;
		bool any = false;
		for (int s = 0; s < OW_SYN_N; s++)
		{
			any = any || OW_SynEinfluss(s) >= 0;
		}
		if (!any)
		{
			return;
		}
		ow_syn_banner = level.time + 4000;
		if (ow_syn_herr < 0)
		{
			return;
		}
		const int hv = OW_SynEinfluss(ow_syn_herr);
		// the owner's people guard doors and walk the streets (unless the list names its own)
		bool eigene = false;
		for (int i = 0; i < ow_num_types; i++)
		{
			eigene = eigene || (!ow_types[i].hidden && ow_types[i].syn1 == ow_syn_herr + 1);
		}
		if (!eigene && ow_num_types < OW_MAX_TYPES)
		{
			ow_type_t& t = ow_types[ow_num_types];
			memset(&t, 0, sizeof t);
			Q_strncpyz(t.name, OW_Aufloesen(ow_syn[ow_syn_herr].typen), sizeof t.name); // v2.53 "~name"
			int w = ow_total_weight * hv / 250;
			t.weight = w < 2 ? 2 : w;
			t.role = OW_WACHE;
			t.era = OW_ERA_ALLE;
			t.group = 1;
			t.seite = ow_syn[ow_syn_herr].seite;
			t.syn1 = ow_syn_herr + 1;
			ow_total_weight += t.weight;
			ow_num_types++;
		}
		// a second strong syndicate close behind: their people fight in the streets
		int rival = -1, rv = 29;
		for (int s = 0; s < OW_SYN_N; s++)
		{
			const int v = OW_SynEinfluss(s);
			if (s != ow_syn_herr && v > rv && hv - v < 20 && OW_SynGesicht(s)) // v2.53: only the clear faces fight for a turf
			{
				rv = v;
				rival = s;
			}
		}
		if (rival >= 0 && ow_num_kampfe < OW_MAX_KAMPFE && ow_num_types + 2 <= OW_MAX_TYPES)
		{
			int idx[2];
			const int who[2] = { ow_syn_herr, rival };
			for (int g = 0; g < 2; g++)
			{
				ow_type_t& t = ow_types[ow_num_types];
				memset(&t, 0, sizeof t);
				Q_strncpyz(t.name, OW_Aufloesen(ow_syn[who[g]].kaempfer), sizeof t.name); // v2.53 "~name"
				t.weight = 1;
				t.role = OW_TRUPP;
				t.era = OW_ERA_ALLE;
				t.group = 1;
				t.seite = ow_syn[who[g]].seite;
				t.hidden = true;
				t.syn1 = who[g] + 1;
				idx[g] = ow_num_types++;
			}
			ow_kampf_t& k = ow_kampfe[ow_num_kampfe++];
			k.a = idx[0];
			k.na = 3;
			k.b = idx[1];
			k.nb = 3;
			k.weight = 6;
			ow_syn_krieg = rival;
		}
	}

	// one of a syndicate's people died by the player's hand
	void OW_SynKill(const int s)
	{
		if (s < 0 || s >= OW_SYN_N)
		{
			return;
		}
		OW_SynAdd(s, -1, "hier", false);
		const int m = OW_SynMitglied();
		if (m >= 0 && OW_SynRivalen(m, s))
		{
			OW_SynAdd(m, 1, "hier", false); // the player takes the turf for his own syndicate
		}
		if (m == s)
		{
			const int v = OWS_GetWert("syn_verrat") + 1;
			OWS_PutWert("syn_verrat", v);
			if (v >= 3)
			{
				OWS_PutWert("syn_mitglied", 0);
				OWS_PutWert("syn_punkte", 0);
				OWS_PutWert("syn_verrat", 0);
				OW_KopfgeldPlus(s == OW_SynIdx("hutten") ? 0 : 1, 500);
				OW_Holonetz(va("HOLONETZ: Du hast zu viele eigene Leute getoetet. %s werfen dich raus und setzen ein Kopfgeld aus.",
					ow_syn[s].kurz));
			}
			else
			{
				OW_Holonetz(va("HOLONETZ: %s merken, dass du ihre Leute toetest (%d von 3). Noch einmal, und du bist raus.",
					ow_syn[s].kurz, v));
			}
		}
	}

	// arrival banner and the protection money collector
	void OW_SynThink(const gentity_t* player)
	{
		if (ow_syn_banner && level.time >= ow_syn_banner)
		{
			ow_syn_banner = 0;
			const int m = OW_SynMitglied();
			if (ow_syn_herr >= 0)
			{
				const char* zusatz = m == ow_syn_herr ? " Deine Leute. Sie lassen dich in Ruhe und helfen dir."
					: m >= 0 && OW_SynRivalen(m, ow_syn_herr) ? " Rivalen deines Syndikats! Sie erkennen dich."
					: " Wer hier Geschaefte macht, zahlt.";
				// v2.52 "Heute hier": the turf plus a rumour where something happens on this map
				OW_Holonetz(va("^3HEUTE HIER:^7 Revier %s (%d %%).%s%s", ow_syn[ow_syn_herr].show, OW_SynEinfluss(ow_syn_herr), zusatz,
					OWR_HeuteHierZusatz()));
				if (ow_syn_krieg >= 0)
				{
					OW_Holonetz(va("REVIERKRIEG: %s gegen %s (%d %%). Auf den Strassen wird geschossen.", ow_syn[ow_syn_herr].kurz,
						ow_syn[ow_syn_krieg].kurz, OW_SynEinfluss(ow_syn_krieg)));
				}
				// the collector: not for members, not again soon after paying here
				const int bezahlt = OWS_GetWert(va("s_%s", ow_syn_karte_key));
				const int chance = OW_SynEinfluss(ow_syn_herr) / 2;
				if (m != ow_syn_herr && (!bezahlt || OWS_GetWert("reisen") - bezahlt >= 4) && Q_irand(1, 100) <= chance)
				{
					ow_syn_eintreiber = level.time + Q_irand(12000, 25000);
				}
			}
			else
			{
				OW_Holonetz(va("^3HEUTE HIER:^7 Niemandsland. Kein Syndikat hat hier das Sagen.%s", OWR_HeuteHierZusatz()));
			}
		}
		if (ow_syn_eintreiber && level.time >= ow_syn_eintreiber && OWR_Ruhe())
		{
			ow_syn_eintreiber = level.time + 10000; // v2.52: the collector waits until the story moment is over
		}
		if (ow_syn_eintreiber && level.time >= ow_syn_eintreiber && ow_syn_herr >= 0 && ow_num_fix < OW_MAX_FIX)
		{
			ow_syn_eintreiber = 0;
			const int fi = ow_num_fix;
			const vec3_t zero = { 0, 0, 0 };
			OW_AddFixedImpl(ow_syn[ow_syn_herr].typen, "eintreiber", va("Eintreiber (%s)", ow_syn[ow_syn_herr].kurz), zero, 0,
				true, "wache", OW_SeiteWort(ow_syn[ow_syn_herr].seite), false, -1, -1, -1);
			if (ow_num_fix > fi)
			{
				ow_fix_fluechtig[fi] = true;
				ow_types[ow_fix[fi].type].syn1 = ow_syn_herr + 1;
				OW_Holonetz(va("HOLONETZ: Ein Eintreiber der %s ist in der Naehe und will mit dir reden.", ow_syn[ow_syn_herr].kurz));
			}
		}
		// the collector walks up to the player
		for (int i = 0; i < ow_num_fix; i++)
		{
			if (!ow_fix_fluechtig[i] || ow_fix_weg[i] || ow_fix[i].ent < 0)
			{
				continue;
			}
			gentity_t* e = &g_entities[ow_fix[i].ent];
			if (e->inuse && e->NPC && e->health > 0 && !e->enemy &&
				Distance(e->currentOrigin, player->currentOrigin) > 160.0f)
			{
				vec3_t goal;
				VectorCopy(player->currentOrigin, goal);
				NPC_SetMoveGoal(e, goal, 96, qfalse);
				ow_next_roam[e->s.number] = 0x7fffffff;
			}
		}
	}

	int OW_SynHerrNow()
	{
		return ow_syn_herr;
	}

	// turf won or lost in fights slowly goes back to the start: one point per journey
	void OW_SynZerfall()
	{
		const int reisen = OWS_GetWert("reisen");
		if (OWS_GetWert("e_zerfall") == reisen)
		{
			return;
		}
		OWS_PutWert("e_zerfall", reisen);
		OWS_Zerfall("e_", 1);
	}

	// maps on which each syndicate is present (for jobs), filled by OW_SynSternkarte
	char ow_syn_maps[OW_SYN_N][16][40];
	int ow_syn_nmaps[OW_SYN_N];

	// star map: who controls which planet (reads every map list once per map load)
	void OW_SynSternkarte()
	{
		memset(ow_syn_nmaps, 0, sizeof ow_syn_nmaps);
		static char buf[16384];
		const int n = gi.FS_GetFileList("openworld", ".txt", buf, sizeof buf);
		struct planet_t
		{
			char key[24];
			int sum[OW_SYN_N];
			int maps[OW_SYN_N];
		};
		static planet_t pl[24];
		int np = 0;
		const char* name = buf;
		for (int i = 0; i < n; i++, name += strlen(name) + 1)
		{
			char map[64];
			Q_strncpyz(map, name, sizeof map);
			if (char* dot = strrchr(map, '.'))
			{
				*dot = 0;
			}
			if (Q_stristr(map, "_wege") || Q_stristr(map, "_orte") || Q_stristr(map, "_plaetze") ||
				!Q_stricmp(map, "quests") || !Q_stricmp(map, "dialoge") || !Q_stricmp(map, "spielstand"))
			{
				continue;
			}
			char* f = nullptr;
			const long len = gi.FS_ReadFile(va("openworld/%s", name), reinterpret_cast<void**>(&f));
			if (len <= 0 || !f)
			{
				continue;
			}
			int start[OW_SYN_N];
			for (int& s : start)
			{
				s = -1;
			}
			char planet[24] = { 0 };
			int era = OW_ERA_ALLE;
			for (const char* p = f; *p;)
			{
				char line[160];
				int k = 0;
				while (*p && *p != '\n' && *p != '\r' && k < 159)
				{
					line[k++] = *p++;
				}
				line[k] = 0;
				while (*p == '\n' || *p == '\r')
				{
					p++;
				}
				char w1[32] = { 0 }, w2[32] = { 0 };
				int v = 0;
				const int got = sscanf(line, "%31s %31s %d", w1, w2, &v);
				if (got >= 2 && !Q_stricmp(w1, "aera"))
				{
					era = !Q_stricmp(w2, "klon") ? OW_ERA_KLON : !Q_stricmp(w2, "imperium") ? OW_ERA_IMPERIUM
						: !Q_stricmp(w2, "klonkriege") ? OW_ERA_KK : !Q_stricmp(w2, "order66") ? OW_ERA_66 : OW_ERA_ALLE;
				}
				else if (got >= 2 && !Q_stricmp(w1, "planet"))
				{
					Q_strncpyz(planet, w2, sizeof planet);
				}
				else if (got >= 3 && !Q_stricmp(w1, "syndikat") && OW_EraMatches(era))
				{
					const int s = OW_SynIdx(w2);
					if (s >= 0)
					{
						start[s] = v;
					}
				}
			}
			gi.FS_FreeFile(f);
			if (!planet[0])
			{
				// no planet: still a place where syndicates are (for jobs)
				for (int s = 0; s < OW_SYN_N; s++)
				{
					if (start[s] >= 0 && OW_SynEra(s) && ow_syn_nmaps[s] < 16)
					{
						Q_strncpyz(ow_syn_maps[s][ow_syn_nmaps[s]++], map, sizeof ow_syn_maps[0][0]);
					}
				}
				continue;
			}
			int pi = -1;
			for (int j = 0; j < np; j++)
			{
				pi = !Q_stricmp(pl[j].key, planet) ? j : pi;
			}
			if (pi < 0 && np < 24)
			{
				pi = np++;
				memset(&pl[pi], 0, sizeof pl[pi]);
				Q_strncpyz(pl[pi].key, planet, sizeof pl[pi].key);
			}
			if (pi < 0)
			{
				continue;
			}
			for (int s = 0; s < OW_SYN_N; s++)
			{
				const int e = OW_SynEra(s) ? OW_SynEinflussVon(OW_SynKey(map), s, start[s]) : -1;
				if (e >= 0 && ow_syn_nmaps[s] < 16)
				{
					Q_strncpyz(ow_syn_maps[s][ow_syn_nmaps[s]++], map, sizeof ow_syn_maps[0][0]);
				}
				if (e >= 0)
				{
					pl[pi].sum[s] += e;
					pl[pi].maps[s]++;
				}
			}
		}
		static const char* anzeige[][2] = { { "narshaddaa", "Nar Shaddaa" }, { "coruscant", "Coruscant" },
			{ "tatooine", "Tatooine" }, { "corellia", "Corellia" }, { "mandalore", "Mandalore" }, { "kessel", "Kessel" },
			{ "yalara", "Yalara" }, { "piraten", "Piratennest" }, { "taris", "Taris" }, { "bespin", "Bespin" },
			{ "jedha", "Jedha" }, { "onderon", "Onderon" } };
		char line1[256] = { 0 }, line2[256] = { 0 };
		for (int j = 0; j < np; j++)
		{
			int best = -1, bv = 0;
			for (int s = 0; s < OW_SYN_N; s++)
			{
				const int avg = pl[j].maps[s] ? pl[j].sum[s] / pl[j].maps[s] : 0;
				if (avg > bv)
				{
					bv = avg;
					best = s;
				}
			}
			const char* txt = best >= 0 && bv >= 25 ? va("%s %d %%", ow_syn[best].kurz, bv) : "Niemandsland";
			gi.cvar_set(va("ow_k_%s", pl[j].key), txt);
			// v2.66 star map, switch "Unterwelt": the same with a colour per cartel under the name of the planet
			static const char farbe[] = { '1', '3', '2', '6', '5', '4' };
			gi.cvar_set(va("ow_ku_%s", pl[j].key), best >= 0 && bv >= 25 ? va("^%c%s", farbe[best % 6], txt) : "^7Niemandsland");
			const char* pn = pl[j].key;
			for (const auto& a : anzeige)
			{
				pn = !Q_stricmp(a[0], pl[j].key) ? a[1] : pn;
			}
			char* ziel = j < (np + 1) / 2 ? line1 : line2;
			Q_strcat(ziel, sizeof line1, va("%s%s: %s", ziel[0] ? "   " : "", pn, txt));
		}
		gi.cvar_set("ow_kontrolle1", np ? va("REVIERE  %s", line1) : "");
		gi.cvar_set("ow_kontrolle2", line2);
	}

	// v2.32: Palpatine (and his red guards) in the Clone Wars
	bool OW_PalpFrieden(const gentity_t* e)
	{
		if (!e || !e->NPC_type || (ow_aera && ow_aera->integer != 1))
		{
			return false;
		}
		const char* t = e->NPC_type;
		return Q_stristr(t, "palpatine") || Q_stristr(t, "sidious") || Q_stristr(t, "emperor") || Q_stristr(t, "royal");
	}

	void OW_ApplyTeam(gentity_t* npc, const int player_side)
	{
		const int n = npc->s.number;
		const int idx = ow_type_of[n];
		if (idx < 0 || idx >= ow_num_types || ow_kampf_side[n] || !npc->client || !npc->NPC)
		{
			return;
		}
		const ow_type_t& t = ow_types[idx];
		if (t.role == OW_GEGNER || t.seite == OW_SEITE_KEINE)
		{
			return;
		}
		// v2.32 (Joel 9.12.): in the Clone Wars Palpatine plays every side. He and his guards are nobody's enemy:
		// Jedi, clones, Sith and Separatists can all walk up to him. Only an attack makes them fight back.
		// The same while the Emperor lets an exiled Jedi come to him (ow_kaiser_ruhe).
		if ((OW_PalpFrieden(npc) || (ow_kaiser_ruhe && (t.seite == OW_SEITE_IMPERIUM || t.seite == OW_SEITE_SITH))) &&
			!(npc->enemy && npc->enemy->s.number == 0 && ow_player_hurt[n]))
		{
			if (npc->client->playerTeam != TEAM_NEUTRAL)
			{
				OW_SetTeam(npc, TEAM_NEUTRAL, false);
			}
			if (npc->enemy && npc->enemy->s.number == 0)
			{
				G_ClearEnemy(npc);
			}
			ow_hostile_until[n] = 0;
			return;
		}
		const int rel = OW_Relation(t.seite, player_side);
		const gentity_t* pl = &g_entities[0];
		const bool enemy_is_player = npc->enemy && npc->enemy->s.number == 0;
		const float dist = pl->inuse ? Distance(npc->currentOrigin, pl->currentOrigin) : 99999.0f;
		// Being on the other side alone is not enough: troops only attack when they recognise the player
		// (lightsaber ignited close by and in sight), or when he attacked their faction in the last minute.
		const int ruf = OW_Ruf(t.seite);
		const bool law = t.seite == OW_LawSeite();
		// good reputation (50+): guards let the player pass even with a drawn weapon. v2.35c: only without a faction;
		// a member of the enemy faction (Separatist vs. clones) is recognised whatever his old reputation was
		if (rel < 0 && (ruf < 50 || OW_Fraktion() != 0) && OW_SeesSaber(npc))
		{
			if (law && ow_hostile_until[n] < level.time)
			{
				OW_FahndungAdd(10);
			}
			ow_hostile_until[n] = level.time + 6000; // saber away: they calm down after a few seconds
		}
		// very bad reputation (-50 or worse): the faction attacks on sight, weapon or not.
		// Wanted with 2+ stars: the law recognises the player's face.
		if ((ruf <= -50 && OW_SeesPlayer(npc, 1000.0f)) || (law && OW_Sterne() >= 2 && OW_SeesPlayer(npc, 900.0f)))
		{
			ow_hostile_until[n] = level.time + 6000;
		}
		if (law && ow_hostile_until[n] > level.time && OW_SeesPlayer(npc, 1500.0f))
		{
			ow_law_seen = level.time;
		}
		bool alarm = t.seite < 16 && ow_alarm[t.seite] > level.time && dist < 2000.0f;
		const int syn = t.syn1 - 1;
		const int mitglied = OW_SynMitglied();
		if (syn >= 0)
		{
			// syndicates are not one big gang: only an attack on this syndicate alarms it
			alarm = ow_syn_alarm[syn] > level.time && dist < 2000.0f;
			// rivals recognise a known member of the other syndicate (rank 2 and up)
			if (mitglied >= 0 && OW_SynRivalen(mitglied, syn) && OW_SynRang() >= 2 && OW_SeesPlayer(npc, 900.0f))
			{
				ow_hostile_until[n] = level.time + 6000;
			}
		}
		team_t want = TEAM_NEUTRAL;
		// the player attacked this NPC himself: he keeps fighting while the player is close (no green crosshair again)
		const bool hurt = ow_player_hurt[n] && level.time - ow_player_hurt[n] < 60000 && dist < 1800.0f;
		if (OW_ErgebenWaffenruhe())
		{
			// Prototyp Runde 10: the player surrendered (N): nobody shoots until the talk is over
		}
		else if (alarm || hurt || ow_hostile_until[n] > level.time)
		{
			want = TEAM_ENEMY;
		}
		else if (rel > 0 || (syn >= 0 && syn == mitglied))
		{
			want = TEAM_PLAYER; // own syndicate: they fight at the player's side
		}
		if (npc->client->playerTeam != want)
		{
			OW_SetTeam(npc, want, want != TEAM_NEUTRAL);
		}
		if (want != TEAM_ENEMY && enemy_is_player)
		{
			G_ClearEnemy(npc); // not (or no longer) hostile: stops shooting at the player
		}
		if (want == TEAM_ENEMY && pl->inuse && pl->client)
		{
			// hostile troops only notice the player close by, and give up when he is far away
			const float d = Distance(npc->currentOrigin, pl->currentOrigin);
			if (d < 1200.0f)
			{
				npc->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
			}
			else
			{
				npc->NPC->scriptFlags &= ~SCF_LOOK_FOR_ENEMIES;
				if (enemy_is_player && d > 1800.0f)
				{
					G_ClearEnemy(npc);
				}
			}
		}
	}

	// v2.59: who wants the next figure (the rule for known characters, OWN_Erlaubt in g_openworld_kontrollpunkt.inc):
	// 0 = the crowd (era and once per map), 1 = a fixed figure of a list (once per map), 2 = quest, mission, companion
	int ow_spawn_art = 2;
	struct ow_spawn_als_t
	{
		int vorher;
		explicit ow_spawn_als_t(const int art) : vorher(ow_spawn_art)
		{
			ow_spawn_art = art;
		}
		~ow_spawn_als_t()
		{
			ow_spawn_art = vorher;
		}
	};
	bool OWN_Erlaubt(const char* typ, int art);
	const char* ow_spawn_name = nullptr; // v2.62b: this look instead of the type's own (mixed squads)

	// Spawns one NPC of this type at pos. Returns nullptr if it did not work.
	gentity_t* OW_SpawnAt(ow_type_t* type, const vec3_t pos, const float yaw)
	{
		if (!OWN_Erlaubt(type->name, ow_spawn_art))
		{
			return nullptr; // v2.59: this known character is already here, or not of this time
		}
		if (ow_hartmax > 0 && !ow_spawn_vorrang)
		{
			int lebend = 0;
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				const gentity_t* e = &g_entities[i];
				lebend += e->inuse && e->client && e->health > 0 && !ow_begl_slot[i] && OW_IsOurs(e) ? 1 : 0;
			}
			if (lebend >= ow_hartmax)
			{
				return nullptr; // full: no crowd, encounter or event spawns any more (the type stays usable)
			}
		}
		gentity_t* spawner = G_Spawn();
		if (!spawner)
		{
			return nullptr;
		}
		G_SetOrigin(spawner, pos);
		VectorCopy(pos, spawner->s.origin); // NPC_Spawn_Do reads s.origin, G_SetOrigin only sets it for clients
		spawner->s.angles[YAW] = yaw;
		const char* npc_type = type->name;
		const int legion = OW_Legion();
		if (ow_spawn_name && ow_spawn_name[0])
		{
			npc_type = ow_spawn_name;
		}
		else if (legion > 0 && ow_belagerung && !ow_spawn_vorrang && type->seite == OW_SEITE_REPUBLIK && (!ow_aera || ow_aera->integer == 1) &&
			OW_IsLegionTrooper(type->name))
		{
			// siege map, the player is a clone: his brothers here serve in his legion
			char lt[128];
			Q_strncpyz(lt, ow_legionen[legion].types, sizeof lt);
			char* alts[4];
			int na = 0;
			for (char* t = strtok(lt, "|"); t && na < 4; t = strtok(nullptr, "|"))
			{
				alts[na++] = t;
			}
			if (na)
			{
				const char* pick = alts[Q_irand(0, na - 1)];
				if (OW_NpcExists(pick))
				{
					npc_type = va("%s", pick);
				}
			}
		}
		spawner->NPC_type = G_NewString(npc_type);
		spawner->NPC_targetname = G_NewString(OW_TAG);
		spawner->count = 1;
		spawner->delay = 0;
		spawner->wait = 500;
		spawner->NPC_overrideTeam = type->role == OW_GEGNER ? TEAM_ENEMY : TEAM_NEUTRAL;

		gentity_t* npc = NPC_Spawn_Do(spawner, qtrue);
		if (!npc)
		{
			// failed before the spawner was used up: remove it ourselves
			if (spawner->inuse)
			{
				G_FreeEntity(spawner);
			}
			// a wrong name would leak one entity (the NPC's goal) per try, so drop the type for this map
			gi.Printf(S_COLOR_YELLOW "[OpenWorld] NPC-Typ '%s' gibt es nicht, wird ignoriert\n", type->name);
			if (!type->hidden)
			{
				ow_total_weight -= type->weight;
			}
			type->weight = 0;
			return nullptr;
		}
		// on success NPC_Spawn_Do already removed the spawner (count 1)
		if (!npc->client || !npc->NPC)
		{
			return nullptr;
		}
		if (npc->health <= 0 || npc->e_ThinkFunc == thinkF_NPC_Begin)
		{
			// someone stands there: the engine would keep it waiting invisibly, take it away again
			OW_Debug("%s: Platz besetzt, versuche einen anderen", type->name);
			if (npc->NPC->tempGoal)
			{
				G_FreeEntity(npc->NPC->tempGoal);
				npc->NPC->tempGoal = nullptr;
			}
			G_FreeEntity(npc);
			return nullptr;
		}

		owwa_id[npc->s.number] = 0;
		OWCH_Neu(npc->s.number); // v2.63
		ow_role_of[npc->s.number] = type->role;
		ow_type_of[npc->s.number] = static_cast<int>(type - ow_types);
		if (type->unique)
		{
			OW_LegendMark(type->name);
		}
		ow_leader_of[npc->s.number] = -1;
		ow_ort_of[npc->s.number] = -1;
		ow_fix_of[npc->s.number] = -1;
		ow_hostile_until[npc->s.number] = 0;
		ow_leaving[npc->s.number] = 0;
		ow_last_hp[npc->s.number] = npc->health;

		// nobody walks around unarmed (unarmed neutral NPCs also run the droid AI, which never walks to a goal)
		if (npc->client->ps.weapon == WP_NONE || npc->client->ps.weapon == WP_MELEE)
		{
			int wp = WP_BLASTER_PISTOL;
			if (type->role == OW_WACHE || type->role == OW_TRUPP || (type->role == OW_GEGNER && Q_irand(0, 1)))
			{
				wp = WP_BLASTER;
			}
			G_SetWeapon(npc, wp);
		}
		// shock troopers come with rocket launchers from their NPC file: Joel wants blasters
		if (npc->client->ps.weapon == WP_ROCKET_LAUNCHER && npc->NPC_type && Q_stristr(npc->NPC_type, "shock"))
		{
			G_SetWeapon(npc, WP_BLASTER);
		}
		// citizens and non-army guards walk around unarmed (fists) and draw the gun only when they turn hostile.
		// Fists keep the walking AI (only WP_NONE makes a neutral NPC a droid, NPC.cpp NPC_BehaviorSet).
		ow_gun_of[npc->s.number] = 0;
		{
			const int w = npc->client->ps.weapon;
			const bool gun = w != WP_NONE && w != WP_MELEE && w != WP_SABER;
			if (gun && (type->role == OW_BUERGER || type->role == OW_GRUPPE ||
				(type->role == OW_WACHE && !OW_IsTroopSeite(type->seite))))
			{
				ow_gun_of[npc->s.number] = w;
				G_SetWeapon(npc, WP_MELEE);
			}
		}
		ow_dead_seen[npc->s.number] = 0;
		ow_kampf_side[npc->s.number] = 0;
		ow_weg_of[npc->s.number] = -1;
		ow_szene_until[npc->s.number] = 0;
		ow_szene_rolle[npc->s.number] = 0;
		ow_next_geste[npc->s.number] = level.time + Q_irand(3000, 10000);
		ow_kampf_id[npc->s.number] = 0;
		ow_event_npc[npc->s.number] = 0;
		owl_mine[npc->s.number] = false;
		ow_looted[npc->s.number] = 0;
		ow_player_hurt[npc->s.number] = 0;
		ow_corpse_kopf[npc->s.number][0] = 0;
		ow_next_roam[npc->s.number] = level.time + Q_irand(2000, 8000);

		if (type->role != OW_GEGNER)
		{
			npc->NPC->scriptFlags |= SCF_WALKING;
			npc->NPC->scriptFlags &= ~SCF_LOOK_FOR_ENEMIES;
			npc->NPC->behaviorState = npc->NPC->defaultBehavior = BS_DEFAULT;
		}
		if (npc->NPC->stats.visrange > 1500.0f)
		{
			npc->NPC->stats.visrange = 1500.0f; // nobody spots the player from the other end of the city
		}
		npc->s.eFlags2 |= EF2_RADAROBJECT; // v2.28: shows on the minimap (MD radar, cvar ow_minimap)
		OW_ApplyTeam(npc, OW_PlayerSide());
		return npc;
	}

	// A free place for a squad member close to the leader's spot
	bool OW_FindMemberSpot(const gentity_t* player, const vec3_t center, vec3_t out)
	{
		for (int attempt = 0; attempt < 12; attempt++)
		{
			const float ang = Q_flrand(0.0f, 2.0f * M_PI);
			const float dist = Q_flrand(48.0f, 110.0f);
			vec3_t target;
			VectorCopy(center, target);
			target[0] += cos(ang) * dist;
			target[1] += sin(ang) * dist;
			target[2] += 16;

			trace_t tr;
			gi.trace(&tr, center, ow_mins, ow_maxs, target, ENTITYNUM_NONE, MASK_NPCSOLID,
				static_cast<EG2_Collision>(0), 0);
			if (tr.startsolid || tr.fraction < 1.0f)
			{
				continue; // wall between leader and this place
			}
			vec3_t floor;
			if (!OW_DropToFloor(target, floor) || fabs(floor[2] - center[2]) > 48.0f)
			{
				continue;
			}
			if (OW_PlayerCanSee(player, floor))
			{
				continue;
			}
			VectorCopy(floor, out);
			return true;
		}
		return false;
	}

	// v2.52 (Joel 17.12.: "Mandalorianer sollen oefter vorkommen, in Gruppen, in Kantinen und draussen"): a type of the
	// list marked "clan" (Death Watch in the Clone Wars, clan warriors later) that may stand in a group now
	const ow_type_t* OW_PickClanType()
	{
		int total = 0;
		for (int i = 0; i < ow_num_types; i++)
		{
			if (ow_types[i].clan && !ow_types[i].hidden && OW_TypeFitsMode(ow_types[i], 2) && OW_TypeAvailable(i))
			{
				total += OW_TypeWeight(ow_types[i]);
			}
		}
		if (total <= 0)
		{
			return nullptr;
		}
		int r = Q_irand(1, total);
		for (int i = 0; i < ow_num_types; i++)
		{
			if (ow_types[i].clan && !ow_types[i].hidden && OW_TypeFitsMode(ow_types[i], 2) && OW_TypeAvailable(i))
			{
				r -= OW_TypeWeight(ow_types[i]);
				if (r <= 0)
				{
					return &ow_types[i];
				}
			}
		}
		return nullptr;
	}

	// A circle of 3..6 citizens of mixed kinds standing together, facing each other.
	// v2.52: every second group on a map with "clan" types is a clan group of 2..4 (only their own kind).
	int OW_SpawnGroup(const gentity_t* player, const int room)
	{
		const bool clan = OW_PickClanType() != nullptr && Q_irand(1, 100) <= 50;
		const int roll = clan ? Q_irand(2, 4) : Q_irand(3, 6);
		const int want = roll < room ? roll : room;
		if (want < 2)
		{
			return 0;
		}
		for (int attempt = 0; attempt < 80; attempt++)
		{
			const int si = Q_irand(0, ow_num_spots - 1);
			const vec3_t& center = ow_spots[si];
			const float dist = Distance(center, player->currentOrigin);
			if (dist < 500.0f || dist > 2800.0f || ow_spot_open[si] < 5)
			{
				continue;
			}
			// mostly near busy places (cantina, bars): people hang around outside too
			if (ow_num_orte > 0 && attempt < 50)
			{
				bool near_ort = false;
				for (int o = 0; o < ow_num_orte; o++)
				{
					const float d = Distance(center, ow_orte[o].pos);
					if (d > 250.0f && d < 1100.0f)
					{
						near_ort = true;
						break;
					}
				}
				if (!near_ort)
				{
					continue;
				}
			}
			if (OW_PlayerCanSee(player, center))
			{
				continue;
			}

			int count = 0;
			const float base = Q_flrand(0.0f, 2.0f * M_PI);
			for (int m = 0; m < want; m++)
			{
				const float ang = base + m * (2.0f * M_PI / want) + Q_flrand(-0.25f, 0.25f);
				const float r = Q_flrand(46.0f, 64.0f);
				vec3_t target;
				VectorCopy(center, target);
				target[0] += cos(ang) * r;
				target[1] += sin(ang) * r;
				target[2] += 16;
				trace_t tr;
				gi.trace(&tr, center, ow_mins, ow_maxs, target, ENTITYNUM_NONE, MASK_NPCSOLID,
					static_cast<EG2_Collision>(0), 0);
				vec3_t pos;
				if (tr.startsolid || tr.fraction < 1.0f || !OW_DropToFloor(target, pos) ||
					fabs(pos[2] - center[2]) > 32.0f || OW_PlayerCanSee(player, pos) || !OW_SpotFits(pos))
				{
					continue;
				}
				ow_type_t* type = const_cast<ow_type_t*>(clan ? OW_PickClanType() : OW_PickType(2));
				if (!type)
				{
					break;
				}
				// face the middle of the group
				const float yaw = (ang + M_PI) * (180.0f / M_PI);
				gentity_t* npc = OW_SpawnAt(type, pos, yaw);
				if (!npc)
				{
					continue;
				}
				ow_role_of[npc->s.number] = OW_GRUPPE;
				npc->NPC->desiredYaw = yaw;
				count++;
			}
			if (count > 0)
			{
				OW_Debug("Gruppe mit %d Leuten, %.0f Einheiten weg", count, dist);
				return count;
			}
		}
		return 0;
	}

	bool OW_PostFree(const int p)
	{
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && e->client && e->health > 0 && DistanceSquared(e->currentOrigin, ow_posts[p].pos) < 48.0f * 48.0f)
			{
				return false;
			}
		}
		return true;
	}

	// Doors and gates of the map get guard posts: two places beside the opening on each side
	void OW_CollectPosts()
	{
		ow_num_posts = 0;
		for (int i = MAX_CLIENTS; i < globals.num_entities && ow_num_posts < OW_MAX_POSTS - 4; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (!e->inuse || !e->classname || Q_stricmpn(e->classname, "func_door", 9))
			{
				continue;
			}
			vec3_t center, size;
			VectorAdd(e->absmin, e->absmax, center);
			VectorScale(center, 0.5f, center);
			VectorSubtract(e->absmax, e->absmin, size);
			if (size[2] < 64.0f || size[0] > 600.0f || size[1] > 600.0f)
			{
				continue; // lifts, floor hatches, huge hangar gates
			}
			// the thin side of the door is the way through it
			vec3_t n = { 0, 0, 0 }, t = { 0, 0, 0 };
			float half;
			if (size[0] < size[1])
			{
				n[0] = 1;
				t[1] = 1;
				half = size[1] * 0.5f;
			}
			else
			{
				n[1] = 1;
				t[0] = 1;
				half = size[0] * 0.5f;
			}
			vec3_t base;
			VectorCopy(center, base);
			base[2] = e->absmin[2] + 32.0f;
			for (int side = -1; side <= 1; side += 2)
			{
				int first = -1;
				for (int lat = -1; lat <= 1; lat += 2)
				{
					vec3_t in_front, pos, floor;
					VectorMA(base, side * 80.0f, n, in_front);
					VectorMA(in_front, lat * (half + 34.0f), t, pos);
					trace_t tr;
					gi.trace(&tr, in_front, ow_mins, ow_maxs, pos, ENTITYNUM_NONE, MASK_NPCSOLID,
						static_cast<EG2_Collision>(0), 0);
					if (tr.startsolid || tr.fraction < 1.0f || !OW_DropToFloor(pos, floor) ||
						fabs(floor[2] - e->absmin[2]) > 64.0f || OW_InSperre(floor))
					{
						continue;
					}
					ow_post_t& p = ow_posts[ow_num_posts];
					VectorCopy(floor, p.pos);
					vec3_t away;
					VectorScale(n, static_cast<float>(side), away);
					p.yaw = vectoyaw(away);
					p.pair = -1;
					if (first >= 0)
					{
						p.pair = first;
						ow_posts[first].pair = ow_num_posts;
					}
					else
					{
						first = ow_num_posts;
					}
					ow_num_posts++;
				}
			}
		}
	}

	// Finds indoor rooms (roof above, walls around) and makes the biggest ones busy places by itself:
	// cantinas, bars, shops. Rooms are groups of connected floor spots with a ceiling over them.

#include "g_openworld_wachen.inc" // v2.62b Streifen und Formationen

	// Spawns one NPC, or a whole squad. Returns how many appeared.
	int OW_SpawnOne(const gentity_t* player, const int room)
	{
		const ow_spawn_als_t als(0); // v2.59
		if (ow_num_spots <= 0 || room <= 0)
		{
			return 0;
		}

		ow_type_t* type = const_cast<ow_type_t*>(OW_PickType());
		if (!type)
		{
			return 0;
		}
		// guards: troops (stormtroopers, clones) always take a post at a door or gate, inside or outside
		if (type->role == OW_WACHE && ow_num_posts > 0 && (OW_IsTroopSeite(type->seite) || Q_irand(1, 100) <= 75))
		{
			// guards stand at doors and gates, in pairs where there is room
			for (int attempt = 0; attempt < 24; attempt++)
			{
				const int pi = Q_irand(0, ow_num_posts - 1);
				const ow_post_t& post = ow_posts[pi];
				const float dist = Distance(post.pos, player->currentOrigin);
				if (dist < 400.0f || dist > 3200.0f || OW_PlayerCanSee(player, post.pos) || !OW_PostFree(pi) ||
					!OW_SpotFits(post.pos))
				{
					continue;
				}
				gentity_t* g1 = OW_SpawnAt(type, post.pos, post.yaw);
				if (!g1)
				{
					if (type->weight <= 0)
					{
						return 0;
					}
					continue;
				}
				g1->NPC->desiredYaw = post.yaw;
				ow_next_roam[g1->s.number] = 0x7fffffff; // stays at the door
				int count = 1;
				const int pj = post.pair;
				if (pj >= 0 && room > 1 && !type->unique && OW_PostFree(pj) && !OW_PlayerCanSee(player, ow_posts[pj].pos) &&
					OW_SpotFits(ow_posts[pj].pos))
				{
					gentity_t* g2 = OW_SpawnAt(type, ow_posts[pj].pos, ow_posts[pj].yaw);
					if (g2)
					{
						g2->NPC->desiredYaw = ow_posts[pj].yaw;
						ow_next_roam[g2->s.number] = 0x7fffffff;
						count++;
					}
				}
				OW_Debug("%s bewacht eine Tuer (%d), %.0f Einheiten weg", type->name, count, dist);
				return count;
			}
		}
		if (type->role == OW_BUERGER && room >= 3 && Q_irand(1, 100) <= (ow_ruhig ? 75 : ow_gruppen->integer))
		{
			const int n = OW_SpawnGroup(player, room);
			if (n > 0)
			{
				return n;
			}
		}

		for (int attempt = 0; attempt < 96; attempt++)
		{
			const bool relax = attempt >= 64; // nothing good found: take any hidden place
			const int si = Q_irand(0, ow_num_spots - 1);
			const vec3_t& spot = ow_spots[si];
			const float dist = Distance(spot, player->currentOrigin);
			// around the player, so the part of the map you are in is busy
			if (dist < 500.0f || dist > (relax ? 4000.0f : 2800.0f))
			{
				continue;
			}
			// smart places: walkers and squads on open streets and plazas, guards by walls and in corners
			const int open = ow_spot_open[si];
			if (!relax && (type->role == OW_WACHE ? open > 6 : open < 5))
			{
				continue;
			}
			if (OW_PlayerCanSee(player, spot))
			{
				continue;
			}
			if (!OW_SpotFits(spot))
			{
				continue; // something stands there now
			}

			const float yaw = Q_flrand(0.0f, 360.0f);
			gentity_t* leader = OW_SpawnAt(type, spot, yaw);
			if (!leader)
			{
				if (type->weight <= 0)
				{
					return 0; // the name is wrong
				}
				continue;
			}

			int count = 1;
			int want = type->group < room ? type->group : room;
			if (type->role == OW_TRUPP && type->group > 1 && OW_IsTroopSeite(type->seite) && !ow_kampf_side[leader->s.number])
			{
				want = Q_irand(0, 1) ? 4 : 2; // v2.62b (Joel): every army patrols in twos and fours
			}
			for (int m = 1; m < want; m++)
			{
				vec3_t pos;
				if (!OW_FindMemberSpot(player, spot, pos))
				{
					continue;
				}
				gentity_t* member = OW_SpawnAt(type, pos, yaw);
				if (!member)
				{
					continue;
				}
				member->client->leader = leader;
				ow_leader_of[member->s.number] = leader->s.number;
				count++;
			}

			OW_Debug("%s (%s) erscheint, %d Stueck, %.0f Einheiten weg", type->name, OW_RoleName(type->role), count,
				dist);
			return count;
		}
		return 0;
	}


	// ------------------------------------------------------------------
	// Random encounters
	// ------------------------------------------------------------------

	int OW_SpawnKampfGroup(const gentity_t* player, const int type_idx, const vec3_t center, const int n, const float yaw,
		gentity_t** out, const int out_max)
	{
		int count = 0;
		ow_type_t* type = &ow_types[type_idx];
		for (int m = 0; m < n && count < out_max; m++)
		{
			vec3_t pos;
			if (m == 0)
			{
				VectorCopy(center, pos);
			}
			else if (!OW_FindMemberSpot(player, center, pos))
			{
				continue;
			}
			gentity_t* npc = OW_SpawnAt(type, pos, yaw);
			if (!npc)
			{
				if (type->weight <= 0)
				{
					break; // wrong name
				}
				continue;
			}
			npc->NPC->desiredYaw = yaw;
			ow_role_of[npc->s.number] = OW_WACHE;
			ow_next_roam[npc->s.number] = 0x7fffffff;
			out[count++] = npc;
		}
		return count;
	}

	gentity_t* OW_NearestFoe(const gentity_t* e)
	{
		const int id = ow_kampf_id[e->s.number];
		const int side = ow_kampf_side[e->s.number];
		gentity_t* best = nullptr;
		float best_d = 3000.0f;
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* o = &g_entities[i];
			if (!OW_IsOurs(o) || o->health <= 0 || ow_kampf_id[i] != id || !ow_kampf_side[i] || ow_kampf_side[i] == side)
			{
				continue;
			}
			const float d = Distance(o->currentOrigin, e->currentOrigin);
			if (d < best_d)
			{
				best_d = d;
				best = o;
			}
		}
		return best;
	}

	// Troops that see a Jedi NPC with an ignited lightsaber open fire on him (empire era: stormtroopers,
	// after Order 66: clones). Same rule as for the player. Uses the encounter fight logic.
	void OW_JediHunt(const int player_side)
	{
		const int era = ow_aera ? ow_aera->integer : 1;
		if (era != 2 && era != 3)
		{
			return;
		}
		const int hunter_side = era == 2 ? OW_SEITE_IMPERIUM : OW_SEITE_REPUBLIK;
		for (int j = MAX_CLIENTS; j < globals.num_entities; j++)
		{
			gentity_t* jedi = &g_entities[j];
			if (!OW_IsOurs(jedi) || jedi->health <= 0 || !jedi->client || !jedi->NPC || ow_kampf_side[j] || ow_kadett[j] ||
				ow_fix_of[j] >= 0 || ow_type_of[j] < 0 || ow_types[ow_type_of[j]].seite != OW_SEITE_JEDI)
			{
				continue;
			}
			if (jedi->client->ps.weapon != WP_SABER || !jedi->client->ps.SaberActive())
			{
				continue;
			}
			gentity_t* hunters[6];
			int nh = 0;
			for (int i = MAX_CLIENTS; i < globals.num_entities && nh < 6; i++)
			{
				gentity_t* t = &g_entities[i];
				if (!OW_IsOurs(t) || t->health <= 0 || !t->client || !t->NPC || ow_kampf_side[i] || ow_fix_of[i] >= 0 ||
					ow_type_of[i] < 0 || ow_types[ow_type_of[i]].seite != hunter_side)
				{
					continue;
				}
				if (Distance(t->currentOrigin, jedi->currentOrigin) < 900.0f && OW_PlayerCanSee(t, jedi->currentOrigin))
				{
					hunters[nh++] = t;
				}
			}
			if (!nh)
			{
				continue;
			}
			// the side the player likes fights on the player's team
			const bool jedi_friend = OW_Relation(OW_SEITE_JEDI, player_side) >= OW_Relation(hunter_side, player_side);
			const int id = ++ow_kampf_counter;
			OW_SetTeam(jedi, jedi_friend ? TEAM_PLAYER : TEAM_ENEMY, jedi_friend && OW_Relation(OW_SEITE_JEDI, player_side) > 0);
			jedi->NPC->scriptFlags &= ~SCF_WALKING;
			ow_kampf_side[j] = jedi_friend ? 1 : 2;
			ow_kampf_id[j] = id;
			for (int h = 0; h < nh; h++)
			{
				OW_SetTeam(hunters[h], jedi_friend ? TEAM_ENEMY : TEAM_PLAYER,
					!jedi_friend && OW_Relation(hunter_side, player_side) > 0);
				hunters[h]->NPC->scriptFlags &= ~SCF_WALKING;
				ow_kampf_side[hunters[h]->s.number] = jedi_friend ? 2 : 1;
				ow_kampf_id[hunters[h]->s.number] = id;
				G_SetEnemy(hunters[h], jedi);
			}
			G_SetEnemy(jedi, hunters[0]);
			OW_Debug("%d Soldaten sehen einen Jedi mit Lichtschwert und greifen an", nh);
		}
	}

	// v2.59 (Joel): random fights only at fixed places of a map, always the same ones: the most open walk spots, far from
	// each other and from the busy places (cantina, market), so that you get to know them.
	int ow_kampfplatz[4];
	int ow_num_kampfplatz = -1;
	void OW_KampfPlaetze()
	{
		ow_num_kampfplatz = 0;
		for (int offen = 8; offen >= 5 && ow_num_kampfplatz < 4; offen--)
		{
			for (int si = 0; si < ow_num_spots && ow_num_kampfplatz < 4; si++)
			{
				if (ow_spot_open[si] != offen)
				{
					continue;
				}
				bool gut = true;
				for (int k = 0; k < ow_num_kampfplatz && gut; k++)
				{
					gut = Distance(ow_spots[si], ow_spots[ow_kampfplatz[k]]) >= 1200.0f;
				}
				for (int o = 0; o < ow_num_orte && gut; o++)
				{
					for (int m = 0; m < ow_orte[o].num_spots && gut; m++)
					{
						gut = Distance(ow_spots[si], ow_orte[o].spots[m]) >= 500.0f;
					}
				}
				if (gut)
				{
					ow_kampfplatz[ow_num_kampfplatz++] = si;
				}
			}
		}
	}
	float ow_kampf_weit = 0; // how far away the last one was

	bool OW_SpawnKampf(const gentity_t* player, const bool only_fights = false)
	{
		const ow_spawn_als_t als(0); // v2.59
		if (ow_num_kampfplatz < 0)
		{
			OW_KampfPlaetze();
		}
		if (ow_num_kampfplatz <= 0)
		{
			return false; // a small map has no place for it
		}
		// Inquisitors and other Sith come much more often when the player is a Jedi (light side)
		const bool jedi_player = OW_PlayerSide() == 1;
		auto kw = [jedi_player, only_fights](const ow_kampf_t& c)
		{
			if (only_fights && c.b < 0)
			{
				return 0;
			}
			if (!only_fights && ow_ruhig && c.b >= 0)
			{
				return 0; // "ruhig": no random shootouts (the announced arrival event still may bring one)
			}
			const bool sith = ow_types[c.a].seite == OW_SEITE_SITH || (c.b >= 0 && ow_types[c.b].seite == OW_SEITE_SITH);
			return sith && jedi_player ? c.weight * 4 : c.weight;
		};
		int total = 0;
		for (int k = 0; k < ow_num_kampfe; k++)
		{
			const ow_kampf_t& c = ow_kampfe[k];
			if (OW_TypeAvailable(c.a) && (c.b < 0 || OW_TypeAvailable(c.b)))
			{
				total += kw(c);
			}
		}
		if (total <= 0)
		{
			return false;
		}
		int r = Q_irand(1, total);
		const ow_kampf_t* pick = nullptr;
		for (int k = 0; k < ow_num_kampfe && !pick; k++)
		{
			const ow_kampf_t& c = ow_kampfe[k];
			if (OW_TypeAvailable(c.a) && (c.b < 0 || OW_TypeAvailable(c.b)))
			{
				r -= kw(c);
				if (r <= 0)
				{
					pick = &c;
				}
			}
		}
		if (!pick)
		{
			return false;
		}
		ow_last_pick_a = pick->a;
		ow_last_pick_b = pick->b;

		for (int attempt = 0; attempt < 64; attempt++)
		{
			const int si = ow_kampfplatz[Q_irand(0, ow_num_kampfplatz - 1)];
			vec3_t ca;
			VectorCopy(ow_spots[si], ca);
			const float dist = Distance(ca, player->currentOrigin);
			ow_kampf_weit = dist;
			if (dist < 900.0f || dist > 3600.0f || OW_PlayerCanSee(player, ca) ||
				!OW_SpotFits(ca))
			{
				continue;
			}
			vec3_t cb;
			bool have_b = pick->b < 0;
			for (int tries = 0; tries < 16 && !have_b; tries++)
			{
				const float ang = Q_flrand(0.0f, 2.0f * M_PI);
				const float d = Q_flrand(320.0f, 520.0f);
				vec3_t target;
				VectorCopy(ca, target);
				target[0] += cos(ang) * d;
				target[1] += sin(ang) * d;
				target[2] += 16;
				trace_t tr;
				gi.trace(&tr, ca, ow_mins, ow_maxs, target, ENTITYNUM_NONE, MASK_NPCSOLID,
					static_cast<EG2_Collision>(0), 0);
				if (tr.startsolid || tr.fraction < 1.0f || !OW_DropToFloor(target, cb) || fabs(cb[2] - ca[2]) > 64.0f ||
					OW_PlayerCanSee(player, cb) || !OW_SpotFits(cb))
				{
					continue;
				}
				have_b = true;
			}
			if (!have_b)
			{
				continue;
			}

			gentity_t* ga[8];
			gentity_t* gb[8];
			float yaw_a = Q_flrand(0.0f, 360.0f);
			if (pick->b >= 0)
			{
				vec3_t dir;
				VectorSubtract(cb, ca, dir);
				yaw_a = vectoyaw(dir);
			}
			const int na = OW_SpawnKampfGroup(player, pick->a, ca, pick->na, yaw_a, ga, 8);
			if (na <= 0)
			{
				return false;
			}
			if (pick->b < 0)
			{
				// a lone Jedi or Sith, or a patrol: stands there, friend or foe depending on the player's side
				OW_Debug("Begegnung: %s (%d), %.0f Einheiten weg", ow_types[pick->a].name, na, dist);
				return true;
			}
			const int nb = OW_SpawnKampfGroup(player, pick->b, cb, pick->nb, AngleNormalize360(yaw_a + 180.0f), gb, 8);
			if (nb <= 0)
			{
				return true; // the first group stays as a normal patrol
			}

			// the side the player likes more fights on the player's team, the other one against it.
			// Sides that don't care about the player only fight each other (no looking for other enemies).
			const int side = OW_PlayerSide();
			int rel_a = OW_Relation(ow_types[pick->a].seite, side);
			int rel_b = OW_Relation(ow_types[pick->b].seite, side);
			gentity_t** friends = ga;
			gentity_t** foes = gb;
			int nf = na, nf2 = nb;
			if (rel_a < rel_b)
			{
				friends = gb;
				foes = ga;
				nf = nb;
				nf2 = na;
				const int t = rel_a;
				rel_a = rel_b;
				rel_b = t;
			}
			const int id = ++ow_kampf_counter;
			for (int i = 0; i < nf; i++)
			{
				OW_SetTeam(friends[i], TEAM_PLAYER, rel_a > 0);
				friends[i]->NPC->scriptFlags &= ~SCF_WALKING;
				ow_kampf_side[friends[i]->s.number] = 1;
				ow_kampf_id[friends[i]->s.number] = id;
			}
			for (int i = 0; i < nf2; i++)
			{
				OW_SetTeam(foes[i], TEAM_ENEMY, false); // whether they also go for the player: OW_KampfThink
				foes[i]->NPC->scriptFlags &= ~SCF_WALKING;
				ow_kampf_side[foes[i]->s.number] = 2;
				ow_kampf_id[foes[i]->s.number] = id;
			}
			for (int i = 0; i < nf; i++)
			{
				if (gentity_t* f = OW_NearestFoe(friends[i]))
				{
					G_SetEnemy(friends[i], f);
				}
			}
			for (int i = 0; i < nf2; i++)
			{
				if (gentity_t* f = OW_NearestFoe(foes[i]))
				{
					G_SetEnemy(foes[i], f);
				}
			}
			OW_Debug("Begegnung: %s (%d) gegen %s (%d), %.0f Einheiten weg", ow_types[pick->a].name, na,
				ow_types[pick->b].name, nb, dist);
			return true;
		}
		return false;
	}

	// keeps the two groups of an encounter fighting each other; when one side is gone the rest goes back to normal
	void OW_KampfThink(gentity_t* e, const int player_side)
	{
		const int n = e->s.number;
		// The groups fight each other. The player is only attacked by the same rules as everywhere else
		// (lightsaber seen, or he attacked them). Before v2.4 the side that was hostile when the fight started
		// stayed hostile even after the player changed sides.
		{
			const int idx = ow_type_of[n];
			const int seite = idx >= 0 && idx < ow_num_types ? ow_types[idx].seite : OW_SEITE_KEINE;
			const gentity_t* pl = &g_entities[0];
			if (OW_Relation(seite, player_side) < 0 && OW_SeesSaber(e))
			{
				ow_hostile_until[n] = level.time + 6000; // saber away: they calm down after a few seconds
			}
			const bool hostile = (seite < 16 && ow_alarm[seite] > level.time) || ow_hostile_until[n] > level.time;
			if (e->NPC && e->client->playerTeam == TEAM_ENEMY)
			{
				if (hostile)
				{
					e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
				}
				else
				{
					e->NPC->scriptFlags &= ~SCF_LOOK_FOR_ENEMIES;
				}
			}
			if (!hostile && e->enemy == pl)
			{
				G_ClearEnemy(e);
			}
		}
		if (e->enemy && e->enemy->inuse && e->enemy->health > 0)
		{
			return;
		}
		if (gentity_t* f = OW_NearestFoe(e))
		{
			G_SetEnemy(e, f);
			return;
		}
		if (e->enemy)
		{
			G_ClearEnemy(e);
		}
		ow_kampf_side[n] = 0;
		ow_kampf_id[n] = 0;
		OW_SetTeam(e, TEAM_NEUTRAL, false);
		ow_role_of[n] = OW_BUERGER;
		ow_leader_of[n] = -1;
		ow_next_roam[n] = level.time + Q_irand(3000, 8000);
		OW_ApplyTeam(e, player_side);
	}

	void OW_Roam(gentity_t* npc)
	{
		if (npc->enemy || npc->health <= 0)
		{
			return;
		}
		if (ow_ruhig && ow_role_of[npc->s.number] == OW_BUERGER)
		{
			return; // "ruhig": citizens stay where they were placed (they still look around)
		}
		const int num = npc->s.number;
		if (level.time < ow_next_roam[num])
		{
			return;
		}
		const int ort = ow_ort_of[num];
		ow_next_roam[num] = level.time + (ort >= 0 ? Q_irand(10000, 30000) : Q_irand(5000, 14000));

		// pick a nearby spot the NPC can walk to in a straight line.
		// These maps have no SP waypoints, and without them the engine only steers straight to goals
		// closer than 400 units (STEER::SafeToGoTo), so every hop stays below that.
		for (int attempt = 0; attempt < 12; attempt++)
		{
			const vec3_t& spot = ort >= 0 && ow_orte[ort].num_spots > 0
				? ow_orte[ort].spots[Q_irand(0, ow_orte[ort].num_spots - 1)]
				: ow_spots[Q_irand(0, ow_num_spots - 1)];
			const float d = Distance(spot, npc->currentOrigin);
			if (d < (ort >= 0 ? 48.0f : 96.0f) || d > 380.0f)
			{
				continue;
			}
			if (owwa_id[num] > 0 && attempt < 9 && !OWWA_Hell(spot))
			{
				continue; // v2.62b: patrols keep to the light down there
			}
			trace_t tr;
			gi.trace(&tr, npc->currentOrigin, ow_mins, ow_maxs, spot, npc->s.number, MASK_NPCSOLID,
				static_cast<EG2_Collision>(0), 0);
			if (tr.fraction < 1.0f)
			{
				continue;
			}
			vec3_t goal;
			VectorCopy(spot, goal);
			NPC_SetMoveGoal(npc, goal, 32, qfalse);
			return;
		}

		// no listed spot close enough: take a few steps in a free direction
		for (int attempt = 0; attempt < 8; attempt++)
		{
			const float ang = Q_flrand(0.0f, 2.0f * M_PI);
			const float dist = Q_flrand(120.0f, ort >= 0 ? 200.0f : 350.0f);
			vec3_t target;
			VectorCopy(npc->currentOrigin, target);
			target[0] += cos(ang) * dist;
			target[1] += sin(ang) * dist;
			trace_t tr;
			gi.trace(&tr, npc->currentOrigin, ow_mins, ow_maxs, target, npc->s.number, MASK_NPCSOLID,
				static_cast<EG2_Collision>(0), 0);
			if (tr.startsolid || tr.fraction < 0.5f)
			{
				continue;
			}
			vec3_t floor;
			if (!OW_DropToFloor(tr.endpos, floor) || fabs(floor[2] - npc->currentOrigin[2]) > 40.0f)
			{
				continue; // would walk off a ledge
			}
			if (ort >= 0 && Distance(floor, ow_orte[ort].pos) > OW_ORT_RADIUS)
			{
				continue; // cantina guests stay inside
			}
			NPC_SetMoveGoal(npc, floor, 32, qfalse);
			return;
		}
	}

	// ------------------------------------------------------------------
	// Busy places (cantina, bars)
	// ------------------------------------------------------------------

	void OW_BuildOrtSpots(ow_ort_t& o)
	{
		o.num_spots = 0;
		vec3_t center;
		VectorCopy(o.pos, center);
		center[2] += 8;
		vec3_t floor;
		if (OW_DropToFloor(center, floor))
		{
			VectorCopy(floor, o.spots[o.num_spots++]);
			VectorCopy(floor, center);
		}
		for (int t = 0; t < 160 && o.num_spots < OW_ORT_SPOTS; t++)
		{
			const float ang = Q_flrand(0.0f, 2.0f * M_PI);
			const float dist = Q_flrand(40.0f, OW_ORT_RADIUS);
			vec3_t target;
			VectorCopy(center, target);
			target[0] += cos(ang) * dist;
			target[1] += sin(ang) * dist;
			trace_t tr;
			gi.trace(&tr, center, ow_mins, ow_maxs, target, ENTITYNUM_NONE, MASK_NPCSOLID,
				static_cast<EG2_Collision>(0), 0);
			if (tr.startsolid || tr.fraction < 0.3f)
			{
				continue; // behind a wall: not in this room
			}
			if (!OW_DropToFloor(tr.endpos, floor) || fabs(floor[2] - center[2]) > 64.0f || OW_InSperre(floor))
			{
				continue;
			}
			bool close = false;
			for (int i = 0; i < o.num_spots; i++)
			{
				if (DistanceSquared(floor, o.spots[i]) < 40.0f * 40.0f)
				{
					close = true;
					break;
				}
			}
			if (!close)
			{
				VectorCopy(floor, o.spots[o.num_spots++]);
			}
		}
	}

	int OW_CountInOrt(const int ort)
	{
		int n = 0;
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (OW_IsOurs(e) && e->health > 0 && ow_ort_of[i] == ort)
			{
				n++;
			}
		}
		return n;
	}

	// fills one busy place by one NPC, out of the player's sight
	bool OW_FillOrt(const gentity_t* player, const int ort)
	{
		const ow_spawn_als_t als(0); // v2.59
		ow_ort_t& o = ow_orte[ort];
		if (o.num_spots <= 0)
		{
			return false;
		}
		ow_type_t* type = const_cast<ow_type_t*>(OW_PickType(1));
		if (!type)
		{
			return false;
		}
		for (int attempt = 0; attempt < 10; attempt++)
		{
			const vec3_t& spot = o.spots[Q_irand(0, o.num_spots - 1)];
			if (Distance(spot, player->currentOrigin) < 250.0f || OW_PlayerCanSee(player, spot) || !OW_SpotFits(spot))
			{
				continue;
			}
			gentity_t* npc = OW_SpawnAt(type, spot, Q_flrand(0.0f, 360.0f));
			if (!npc)
			{
				if (type->weight <= 0)
				{
					return false;
				}
				continue;
			}
			ow_ort_of[npc->s.number] = ort;
			ow_next_roam[npc->s.number] = level.time + Q_irand(5000, 20000);
			OW_Debug("%s kommt in Ort %d", type->name, ort + 1);
			return true;
		}
		return false;
	}

	void OW_AutoOrte(const int how_many)
	{
		static bool indoor[OW_MAX_SPOTS];
		static int parent[OW_MAX_SPOTS];
		int num_indoor = 0;
		for (int i = 0; i < ow_num_spots; i++)
		{
			vec3_t up;
			VectorCopy(ow_spots[i], up);
			up[2] += 400;
			trace_t tr;
			gi.trace(&tr, ow_spots[i], nullptr, nullptr, up, ENTITYNUM_NONE, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
			indoor[i] = tr.fraction < 1.0f && !(tr.surfaceFlags & SURF_SKY) && !tr.startsolid;
			parent[i] = i;
			if (indoor[i])
			{
				num_indoor++;
			}
		}
		if (num_indoor == 0)
		{
			return;
		}

		auto find = [](int x) {
			while (parent[x] != x)
			{
				parent[x] = parent[parent[x]];
				x = parent[x];
			}
			return x;
		};
		// neighbouring grid cells on the same floor belong to the same room
		for (int i = 0; i < ow_num_spots; i++)
		{
			if (!indoor[i])
			{
				continue;
			}
			for (int j = i + 1; j < ow_num_spots; j++)
			{
				if (!indoor[j] || fabs(ow_spots[i][2] - ow_spots[j][2]) > 40.0f)
				{
					continue;
				}
				const float dx = ow_spots[i][0] - ow_spots[j][0];
				const float dy = ow_spots[i][1] - ow_spots[j][1];
				if (dx * dx + dy * dy < 190.0f * 190.0f)
				{
					parent[find(i)] = find(j);
				}
			}
		}

		static int size[OW_MAX_SPOTS];
		memset(size, 0, sizeof(int) * ow_num_spots);
		for (int i = 0; i < ow_num_spots; i++)
		{
			if (indoor[i])
			{
				size[find(i)]++;
			}
		}

		for (int n = 0; n < how_many && ow_num_orte < OW_MAX_ORTE; n++)
		{
			// biggest room that is still a room (6..150 cells: not a closet, not a whole indoor level)
			int best = -1;
			for (int i = 0; i < ow_num_spots; i++)
			{
				if (indoor[i] && parent[i] == i && size[i] >= 6 && size[i] <= 150 && (best < 0 || size[i] > size[best]))
				{
					best = i;
				}
			}
			if (best < 0)
			{
				break;
			}
			ow_ort_t& o = ow_orte[ow_num_orte];
			o.num_spots = 0;
			vec3_t sum = { 0, 0, 0 };
			for (int i = 0; i < ow_num_spots && o.num_spots < OW_ORT_SPOTS; i++)
			{
				if (indoor[i] && find(i) == best && OW_SpotGuete(i) > 0)
				{
					VectorCopy(ow_spots[i], o.spots[o.num_spots++]);
					VectorAdd(sum, ow_spots[i], sum);
				}
			}
			if (o.num_spots <= 0)
			{
				size[best] = 0;
				continue; // v2.56: only edges and corners, no room for anybody
			}
			VectorScale(sum, 1.0f / o.num_spots, o.pos);
			o.count = size[best] / 2;
			if (o.count < 6)
			{
				o.count = 6;
			}
			if (o.count > 14)
			{
				o.count = 14;
			}
			o.blocked_until = 0;
			OW_Debug("Raum %d gefunden: %d Plaetze bei %.0f %.0f %.0f, %d NPCs", ow_num_orte + 1, size[best], o.pos[0],
				o.pos[1], o.pos[2], o.count);
			ow_num_orte++;
			size[best] = 0; // next round takes the next biggest
		}
	}

	const char* OW_OrteFile()
	{
		return va("openworld/%s_orte.txt", level.mapname);
	}

	const char* OW_PlaetzeFile()
	{
		return va("openworld/%s_plaetze.txt", level.mapname);
	}

	// ------------------------------------------------------------------
	// Fixed NPCs (platz lines, quest figures)
	// ------------------------------------------------------------------

	// figures without a measured place stand near where the player arrived, always the same spot for the same name
	void OW_PlaceAutoFix(const int i, const gentity_t* player)
	{
		ow_fix_t& f = ow_fix[i];
		if (!f.autopos || f.placed)
		{
			return;
		}
		f.placed = true;
		if (f.near >= 0)
		{
			// a guard: right next to the one he guards
			ow_fix_t& boss = ow_fix[f.near];
			OW_PlaceAutoFix(f.near, player);
			int k = 0;
			for (int j = 0; j < i; j++)
			{
				k += ow_fix[j].near == f.near ? 1 : 0;
			}
			if (f.rat)
			{
				// v2.32 (Joel 9.12.: "der Rat sitzt komisch", Ki-Adi-Mundi not to be seen while he spoke). Verified
				// cause: every "held" got its own spot from a hash of its name, so Yoda, Windu and Mundi stood far
				// apart. Now they stand beside the first one in a half circle, all facing the same way.
				const int side = k % 2 ? -1 : 1;
				const int row = k / 2;
				for (int tries = 0; tries < 4; tries++)
				{
					const float a = (boss.yaw + side * (70.0f + row * 35.0f + tries * 15.0f)) * static_cast<float>(M_PI) / 180.0f;
					const float r = 95.0f + row * 45.0f;
					vec3_t c, fl;
					VectorCopy(boss.pos, c);
					c[0] += r * cos(a);
					c[1] += r * sin(a);
					c[2] += 24;
					if (OW_SpotFits(c) && OW_DropToFloor(c, fl) && fabs(fl[2] - boss.pos[2]) < 64.0f)
					{
						VectorCopy(fl, f.pos);
						break;
					}
					VectorCopy(boss.pos, f.pos);
				}
				f.yaw = boss.yaw;
				f.broken = false;
				return;
			}
			const float ang = (30.0f + k * 120.0f) * static_cast<float>(M_PI) / 180.0f;
			vec3_t c, fl;
			VectorCopy(boss.pos, f.pos);
			VectorCopy(boss.pos, c);
			// v2.35b (Joel 9.12.: quest figures stand too close together): guards of a quest figure a bit further out
			const float gr = f.quest >= 0 ? 150.0f : 90.0f;
			c[0] += gr * cos(ang);
			c[1] += gr * sin(ang);
			c[2] += 24;
			if (OW_SpotFits(c) && OW_DropToFloor(c, fl) && fabs(fl[2] - boss.pos[2]) < 64.0f)
			{
				VectorCopy(fl, f.pos);
			}
			f.yaw = boss.yaw;
			f.broken = boss.broken;
			return;
		}
		// v2.39 (Joel 10.12.: "die Karte ist die Mission"): the target of a mission level stands at the far end of the
		// way, behind all stations, not where the player arrives
		if (f.quest >= 0 && OWL_FinalPos(f.quest, f.ab, f.pos, f.yaw, f.name))
		{
			OW_Debug("%s steht am Ende des Einsatz-Levels bei %.0f %.0f %.0f", f.name, f.pos[0], f.pos[1], f.pos[2]);
			return;
		}
		unsigned h = 5381;
		for (const char* c = f.name[0] ? f.name : f.alts; *c; c++)
		{
			h = h * 33 + static_cast<unsigned char>(tolower(*c));
		}
		int cand[256];
		int nc = 0;
		if (f.quest >= 0)
		{
			// v2.35b (Joel 9.12.: "quest NPCs spawnen echt nah bei dir zusammen mit feindlichen Truppen"): quest figures
			// stand 550 to 1400 units away (was from 220), and only where the arriving player can see them
			for (int si = 0; si < ow_num_spots && nc < 256; si++)
			{
				const float d = Distance(ow_spots[si], player->currentOrigin);
				if (d > 550.0f && d < 1400.0f && ow_spot_open[si] >= 3 && OW_SpotGuete(si) >= 2 && OW_PlayerCanSee(player, ow_spots[si]))
				{
					cand[nc++] = si;
				}
			}
			if (nc < 2)
			{
				nc = 0;
			}
		}
		for (float maxd = 900.0f; maxd <= 3200.0f && nc < 6 && !(f.quest >= 0 && nc >= 2); maxd *= 1.6f)
		{
			nc = 0;
			for (int si = 0; si < ow_num_spots && nc < 256; si++)
			{
				const float d = Distance(ow_spots[si], player->currentOrigin);
				if (d > 220.0f && d < maxd && ow_spot_open[si] >= 3 && OW_SpotGuete(si) >= 2)
				{
					cand[nc++] = si;
				}
			}
		}
		if (nc <= 0)
		{
			f.broken = true;
			return;
		}
		const int si = cand[h % nc];
		VectorCopy(ow_spots[si], f.pos);
		vec3_t dir;
		VectorSubtract(player->currentOrigin, f.pos, dir);
		f.yaw = vectoyaw(dir); // looks towards the arrival point
		OW_Debug("%s steht automatisch bei %.0f %.0f %.0f (mit ow_platz %s verschiebbar)", f.name[0] ? f.name : f.alts,
			f.pos[0], f.pos[1], f.pos[2], f.name[0] ? f.name : "TYP");
	}

	void OW_PlaceAutoFixes(const gentity_t* player)
	{
		if (ow_fix_placed)
		{
			return;
		}
		ow_fix_placed = true;
		for (int i = 0; i < ow_num_fix; i++)
		{
			OW_PlaceAutoFix(i, player);
		}
	}

	bool OW_FixGone(const ow_fix_t& f)
	{
		const int fi = static_cast<int>(&f - ow_fix);
		if (fi >= 0 && fi < OW_MAX_FIX && ow_fix_tot[fi])
		{
			return true;
		}
		if (fi >= 0 && fi < OW_MAX_FIX && ow_fix_fluechtig[fi])
		{
			return ow_fix_weg[fi];
		}
		return (f.einzig || f.name[0]) && OWS_IsGone(OW_FixKey(f));
	}

	void OW_FixThink(const gentity_t* player)
	{
		for (int i = 0; i < ow_num_fix; i++)
		{
			ow_fix_t& f = ow_fix[i];
			if (f.broken)
			{
				continue;
			}
			if (f.ent >= 0 && (!OW_IsOurs(&g_entities[f.ent]) || ow_fix_of[f.ent] != i))
			{
				f.ent = -1;
			}
			const bool wanted = OWQ_FigureWanted(f.quest, f.ab, f.bis) && !OW_FixGone(f) && OWL_FixAllowed(f.quest, f.ab);
			if (f.ent >= 0)
			{
				gentity_t* e = &g_entities[f.ent];
				if (e->health <= 0)
				{
					continue; // death is handled in the main loop
				}
				if (!wanted && ow_leaving[f.ent] == 0)
				{
					if (!OW_PlayerCanSee(player, e->currentOrigin))
					{
						G_FreeEntity(e);
						f.ent = -1;
					}
					continue;
				}
				// stays at the post and looks the right way
				if (!e->enemy && ow_leaving[f.ent] == 0 && ow_talk_until[f.ent] < level.time && e->NPC)
				{
					const float d = Distance(e->currentOrigin, f.pos);
					if (d > 40.0f && d < 380.0f && !e->NPC->goalEntity)
					{
						vec3_t goal;
						VectorCopy(f.pos, goal);
						NPC_SetMoveGoal(e, goal, 16, qfalse);
					}
					else if (d <= 40.0f)
					{
						e->NPC->desiredYaw = f.yaw;
					}
				}
				continue;
			}
			if (!wanted || level.time < f.next_try)
			{
				continue;
			}
			const bool at_start = level.time - ow_level_start < 5000;
			// v2.40c (Joel: the quest marker shows the place, but the target only comes 4-5 s later): verified cause
			// was this wait, retried once a second for as long as the player looks there (he looks, because the
			// marker points there). Now: the target of a level that just reached its end comes at once, everybody
			// else waits at most 2 s, and only when the player is close (under 1200 units).
			const bool sieht = !at_start && OW_PlayerCanSee(player, f.pos) && Distance(player->currentOrigin, f.pos) < 1200.0f;
			if (!sieht || OWL_ZielJetzt(f.quest, f.ab))
			{
				ow_fix_sicht_seit[i] = 0;
			}
			else
			{
				if (!ow_fix_sicht_seit[i])
				{
					ow_fix_sicht_seit[i] = level.time;
				}
				if (level.time - ow_fix_sicht_seit[i] < 600)
				{
					f.next_try = level.time + 250;
					continue; // does not pop up right in front of the player (short wait only)
				}
				ow_fix_sicht_seit[i] = 0;
			}
			ow_type_t& t = ow_types[f.type];
			// measured places are floor height + a little: find the floor there, or a free place right next to it
			vec3_t at;
			VectorCopy(f.pos, at);
			{
				bool found = false;
				for (int r = 0; r <= 96 && !found; r += 32)
				{
					for (int k = 0; k < (r ? 8 : 1) && !found; k++)
					{
						vec3_t c, fl;
						VectorCopy(f.pos, c);
						c[0] += r * cos(k * M_PI / 4);
						c[1] += r * sin(k * M_PI / 4);
						c[2] += 24;
						if (OW_SpotFits(c) && OW_DropToFloor(c, fl) && fabs(fl[2] - f.pos[2]) < 96.0f)
						{
							VectorCopy(fl, at);
							found = true;
						}
					}
				}
			}
			ow_spawn_vorrang = true; // quest and story figures always come
			gentity_t* npc;
			{
				const ow_spawn_als_t als(f.quest < 0 ? 1 : 2); // v2.59
				npc = OW_SpawnAt(&t, at, f.yaw);
			}
			ow_spawn_vorrang = false;
			if (!npc)
			{
				if (t.weight <= 0)
				{
					// this NPC type does not exist: try the next one of "a|b|c"
					f.alt++;
					const char* p = f.alts;
					for (int k = 0; k < f.alt && p; k++)
					{
						p = strchr(p, '|');
						if (p)
						{
							p++;
						}
					}
					if (!p || !*p)
					{
						f.broken = true;
						gi.Printf(S_COLOR_YELLOW "[OpenWorld] Figur '%s': keiner der Typen '%s' existiert\n",
							f.name[0] ? f.name : "?", f.alts);
						continue;
					}
					char next[64];
					Q_strncpyz(next, p, sizeof next);
					if (char* bar = strchr(next, '|'))
					{
						*bar = 0;
					}
					Q_strncpyz(t.name, next, sizeof t.name);
					NPC_PrecacheByClassName(t.name);
					t.weight = 1;
				}
				f.next_try = level.time + 1500;
				continue;
			}
			ow_fix_of[npc->s.number] = i;
			f.ent = npc->s.number;
			VectorCopy(at, f.pos); // the post is where it really stands
			ow_next_roam[npc->s.number] = 0x7fffffff;
			npc->NPC->desiredYaw = f.yaw;
			if (f.show[0])
			{
				npc->fullName = G_NewString(f.show);
			}
			if (ow_fix_knie[i])
			{
				ow_fix_knie[i] = false;
				OW_KnienJetzt(npc->s.number);
			}
			OW_Debug("Feste Figur %s (%s) steht bei %.0f %.0f %.0f", f.name[0] ? f.name : "-", t.name, f.pos[0], f.pos[1],
				f.pos[2]);
		}
	}

	// v2.40 (Joel: stormtroopers in the Clone Wars on Tatooine, Sith campaign): stormtroopers and Imperial officers
	// did not exist before Order 66. The map's own NPCs of these types go in era 1 on every map, like an "entferne" line.
	// Inquisitors, Vader, Royal Guards and Sith stay (heroes and guards of the Senate exist in the Clone Wars).
	bool OW_IstImperialerTruppler(const char* typ)
	{
		if (!typ || !typ[0])
		{
			return false;
		}
		char t[64];
		Q_strncpyz(t, typ, sizeof t);
		Q_strlwr(t);
		if (strstr(t, "clo") || strstr(t, "clone"))
		{
			return false; // clone troopers (md_clo_*, shadowclone) belong to the Clone Wars
		}
		static const char* keys[] = { "storm", "stofficer", "stcommander", "stshock", "scouttrooper", "snowtrooper",
			"sandtrooper", "deathtrooper", "shoretrooper", "tanktrooper", "swamptrooper", "rockettrooper", "evotrooper",
			"shadowtrooper", "purge", "impofficer", "impcommander", "impworker", "imperial", "501st_st", "tiepilot",
			"tie_pilot", "atatpilot", "atat_pilot" };
		for (const char* k : keys)
		{
			if (strstr(t, k))
			{
				return true;
			}
		}
		const size_t len = strlen(t);
		if (len > 3 && !strcmp(t + len - 3, "_ts"))
		{
			return true; // Triton Squad
		}
		// Joel's MatGaunt stormtrooper models: ST, ST_shock, ST_sandtrooper, ST_Officer
		return !strcmp(t, "st") || !strncmp(t, "st_", 3);
	}

	bool OW_KlonkriegsRegel()
	{
		return ow_aera && ow_aera->integer == 1;
	}

	// the map's own NPCs that don't fit (entferne lines), also vehicles that are rented later
	void OW_EntferneThink()
	{
		if ((ow_num_entferne <= 0 && ow_fz_haufen <= 0 && !OW_KlonkriegsRegel()) || level.time < ow_next_entferne)
		{
			return;
		}
		ow_next_entferne = level.time + 1000;
		if (ow_fz_haufen > 0 && level.time - ow_level_start < 30000)
		{
			// a heap of parked vehicles (garage): every unridden vehicle with ow_fz_haufen or more others
			// within 600 units goes. Single speeders and small parking places stay.
			static bool weg[MAX_GENTITIES];
			int n_weg = 0;
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				weg[i] = false;
				const gentity_t* e = &g_entities[i];
				if (!e->inuse || !e->client || e->client->NPC_class != CLASS_VEHICLE || OW_IsOurs(e) ||
					(e->m_pVehicle && e->m_pVehicle->m_pPilot))
				{
					continue;
				}
				int nah = 0;
				for (int j = MAX_CLIENTS; j < globals.num_entities; j++)
				{
					const gentity_t* o = &g_entities[j];
					if (j != i && o->inuse && o->client && o->client->NPC_class == CLASS_VEHICLE &&
						DistanceSquared(o->currentOrigin, e->currentOrigin) < 600.0f * 600.0f)
					{
						nah++;
					}
				}
				weg[i] = nah >= ow_fz_haufen;
			}
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				if (weg[i] && g_entities[i].inuse)
				{
					gentity_t* e = &g_entities[i];
					if (e->NPC && e->NPC->tempGoal)
					{
						G_FreeEntity(e->NPC->tempGoal);
						e->NPC->tempGoal = nullptr;
					}
					G_FreeEntity(e);
					n_weg++;
				}
			}
			if (n_weg)
			{
				gi.Printf("[OpenWorld] %d geparkte Fahrzeuge aus einem Haufen entfernt\n", n_weg);
			}
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (!e->inuse || !e->NPC_type || OW_IsOurs(e) || OW_HoloIs(i))
			{
				continue;
			}
			if (e->m_pVehicle && e->m_pVehicle->m_pPilot)
			{
				continue; // somebody rides it
			}
			if (OW_KlonkriegsRegel() && e->client && OW_IstImperialerTruppler(e->NPC_type))
			{
				gi.Printf("[OpenWorld] Klonkriege: karteneigener %s entfernt (keine Sturmtruppler vor Order 66)\n", e->NPC_type);
				if (e->NPC && e->NPC->tempGoal)
				{
					G_FreeEntity(e->NPC->tempGoal);
					e->NPC->tempGoal = nullptr;
				}
				G_FreeEntity(e);
				continue;
			}
			for (int k = 0; k < ow_num_entferne; k++)
			{
				if (!Q_stricmp(e->NPC_type, ow_entferne[k]))
				{
					OW_Debug("Karten-Figur %s entfernt", e->NPC_type);
					if (e->NPC && e->NPC->tempGoal)
					{
						G_FreeEntity(e->NPC->tempGoal);
						e->NPC->tempGoal = nullptr;
					}
					G_FreeEntity(e);
					break;
				}
			}
		}
	}

	const char* OW_SeiteText(const int seite)
	{
		const bool imp = ow_aera && ow_aera->integer == 2;
		switch (seite)
		{
		case OW_SEITE_REPUBLIK: return ow_aera && ow_aera->integer == 3 ? "Klontruppen des Imperiums" : "Klontruppen";
		case OW_SEITE_SEPARATISTEN: return "Droiden der Separatisten";
		case OW_SEITE_IMPERIUM: return "imperiale Truppen";
		case OW_SEITE_REBELLEN: return "Rebellen";
		case OW_SEITE_JEDI: return "ein Jedi";
		case OW_SEITE_SITH: return imp ? "Inquisitoren" : "Sith";
		case OW_SEITE_HUTTEN: return "Soeldner der Hutten";
		case OW_SEITE_BANDE: return "eine Bande";
		default: return "Unbekannte";
		}
	}

	// somewhere near the player, out of sight
	bool OW_EventSpot(const gentity_t* player, vec3_t out)
	{
		// v2.28: by walking distance over the walk net (the straight distance said nothing about whether they
		// can get to the player at all)
		if (ow_player_spot >= 0)
		{
			if (OW_FlowSpot(player, ow_event_near ? 4 : 7, ow_event_near ? 7 : 14, 3, out) ||
				OW_FlowSpot(player, 3, 22, 0, out))
			{
				return true;
			}
		}
		for (int attempt = 0; attempt < 96; attempt++)
		{
			const int si = Q_irand(0, ow_num_spots - 1);
			const float d = Distance(ow_spots[si], player->currentOrigin);
			if (d < (ow_event_near ? 450.0f : 1000.0f) || d > (ow_event_near ? 900.0f : 2200.0f) || ow_spot_open[si] < 4 || OW_PlayerCanSee(player, ow_spots[si]) ||
				!OW_SpotFits(ow_spots[si]) || OW_SpotGuete(si) <= 0)
			{
				continue;
			}
			VectorCopy(ow_spots[si], out);
			return true;
		}
		return false;
	}

	int OW_EventType(const char* name, const bool unique, const int seite = OW_SEITE_KEINE)
	{
		for (int i = 0; i < ow_num_types; i++)
		{
			const ow_type_t& t = ow_types[i];
			if (t.hidden && t.role == OW_GEGNER && t.unique == unique && t.seite == seite &&
				!Q_stricmp(t.name, name))
			{
				return t.weight > 0 ? i : -1; // used before on this map
			}
		}
		if (ow_num_types >= OW_MAX_TYPES)
		{
			return -1;
		}
		ow_type_t& t = ow_types[ow_num_types];
		memset(&t, 0, sizeof t);
		Q_strncpyz(t.name, name, sizeof t.name);
		t.weight = 1;
		t.role = OW_GEGNER;
		t.group = 1;
		t.unique = unique;
		t.seite = seite;
		t.hidden = true;
		NPC_PrecacheByClassName(t.name);
		return ow_num_types++;
	}

	// attackers that come for the player
	int OW_EventAttack(const gentity_t* player, const char* type, const int n, const bool unique, const int flag,
		const int seite = OW_SEITE_KEINE)
	{
		vec3_t at;
		if (!OW_EventSpot(player, at))
		{
			return 0;
		}
		const int ti = OW_EventType(type, unique, seite);
		if (ti < 0)
		{
			return 0;
		}
		vec3_t dir;
		VectorSubtract(player->currentOrigin, at, dir);
		gentity_t* got[8];
		const int k = OW_SpawnKampfGroup(player, ti, at, n, vectoyaw(dir), got, 8);
		if (unique && k > 0)
		{
			OW_LegendMark(type);
		}
		for (int i = 0; i < k; i++)
		{
			OW_SetTeam(got[i], TEAM_ENEMY, true);
			OW_MakeHostile(got[i]->s.number);
			got[i]->NPC->scriptFlags &= ~SCF_WALKING;
			ow_event_npc[got[i]->s.number] = flag;
			G_SetEnemy(got[i], const_cast<gentity_t*>(player));
		}
		return k;
	}

	// a pursuit squad in formation: leader in front, the others in a wedge behind him, all hunting the player.
	// types: "a|b|c" (leader = first, members cycle through the rest)
	int OW_SpawnTrupp(const gentity_t* player, const char* types, const int n, const int seite)
	{
		char list[8][48];
		int nt = 0;
		char buf[256];
		Q_strncpyz(buf, OW_Aufloesen(types), sizeof buf); // v2.47 "~teil"
		for (char* t = strtok(buf, "|"); t && nt < 8; t = strtok(nullptr, "|"))
		{
			if (OW_NpcExists(t)) // a model pack that is not installed just drops out of the squad
			{
				Q_strncpyz(list[nt++], t, sizeof list[0]);
			}
		}
		if (!nt)
		{
			return 0;
		}
		vec3_t at;
		if (!OW_EventSpot(player, at))
		{
			return 0;
		}
		vec3_t dir;
		VectorSubtract(player->currentOrigin, at, dir);
		dir[2] = 0;
		VectorNormalize(dir);
		const float yaw = vectoyaw(dir);
		const int lt = OW_EventType(list[0], false, seite);
		if (lt < 0)
		{
			return 0;
		}
		gentity_t* leader = OW_SpawnAt(&ow_types[lt], at, yaw);
		if (!leader)
		{
			return 0;
		}
		gentity_t* all[8];
		int k = 0;
		all[k++] = leader;
		vec3_t right = { dir[1], -dir[0], 0 };
		for (int m = 1; m < n && m < 8; m++)
		{
			// wedge: rows of two behind the leader, 70 units apart
			const int row = (m + 1) / 2;
			const float side = m % 2 ? -1.0f : 1.0f;
			vec3_t c, fl, pos;
			VectorMA(at, -70.0f * row, dir, c);
			VectorMA(c, side * 60.0f * row, right, c);
			c[2] += 24;
			if (!(OW_SpotFits(c) && OW_DropToFloor(c, fl) && fabs(fl[2] - at[2]) < 64.0f))
			{
				if (!OW_FindMemberSpot(player, at, fl))
				{
					continue;
				}
			}
			VectorCopy(fl, pos);
			const int mt = OW_EventType(list[nt > 1 ? 1 + (m - 1) % (nt - 1) : 0], false, seite);
			if (mt < 0)
			{
				continue;
			}
			gentity_t* e = OW_SpawnAt(&ow_types[mt], pos, yaw);
			if (!e)
			{
				continue;
			}
			e->client->leader = leader;
			ow_leader_of[e->s.number] = leader->s.number;
			all[k++] = e;
		}
		for (int i = 0; i < k; i++)
		{
			ow_role_of[all[i]->s.number] = OW_TRUPP;
			ow_next_roam[all[i]->s.number] = 0x7fffffff;
			OW_SetTeam(all[i], TEAM_ENEMY, true);
			OW_MakeHostile(all[i]->s.number);
			all[i]->NPC->scriptFlags &= ~SCF_WALKING;
			ow_event_npc[all[i]->s.number] = 3; // pursuer
			G_SetEnemy(all[i], const_cast<gentity_t*>(player));
			ow_last_trupp[i] = all[i];
		}
		ow_last_trupp_n = k;
		return k;
	}

	int OW_EraBit()
	{
		return ow_aera && ow_aera->integer == 2 ? 4 : ow_aera && ow_aera->integer == 3 ? 2 : 1;
	}

	bool OW_LegendUsed(const char* type)
	{
		for (int i = 0; i < ow_num_legend; i++)
		{
			if (!Q_stricmp(ow_legend[i], type))
			{
				return true;
			}
		}
		return false;
	}

	void OW_LegendMark(const char* type)
	{
		if (!OW_LegendUsed(type) && ow_num_legend < 32)
		{
			Q_strncpyz(ow_legend[ow_num_legend++], type, sizeof ow_legend[0]);
		}
	}

	// known bounty hunters (rivals, nemesis, hunters at 4 wanted stars). eras: 1 Klonkriege, 2 nach Order 66, 4 Imperium
	struct ow_rivale_t
	{
		const char* type;
		const char* name;
		int eras;
	};
	const ow_rivale_t ow_rivalen[] = {
		{ "md_cadbane", "Cad Bane", 7 },
		{ "md_bossk", "Bossk", 7 },
		{ "md_embo", "Embo", 3 },
		{ "md_ven_bh", "Asajj Ventress", 1 },
		{ "md_durge", "Durge", 1 },
		{ "md_greedo", "Greedo", 7 },
		{ "md_fennec", "Fennec Shand", 6 },
		{ "md_krrsantan", "Black Krrsantan", 4 },
		{ "boba_fett_esb", "Boba Fett", 4 },
	};

	bool OW_RivalFree(const ow_rivale_t& r)
	{
		if (!(r.eras & OW_EraBit()) || OW_LegendUsed(r.type))
		{
			return false;
		}
		for (int i = 0; i < ow_num_types; i++)
		{
			if (!Q_stricmp(ow_types[i].name, r.type))
			{
				return false; // lives on this map anyway
			}
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && e->NPC_type && !Q_stricmp(e->NPC_type, r.type))
			{
				return false;
			}
		}
		return true;
	}

	// the law type of this map's list (troops that hunt the player), -1 = no law here (Hutt space)
	int OW_LawType()
	{
		int pick[32], np = 0;
		for (int i = 0; i < ow_num_types && np < 32; i++)
		{
			const ow_type_t& t = ow_types[i];
			if (!t.hidden && !t.unique && t.seite == OW_LawSeite() && (t.role == OW_TRUPP || t.role == OW_WACHE) &&
				OW_TypeAvailable(i))
			{
				pick[np++] = i;
			}
		}
		return np ? pick[Q_irand(0, np - 1)] : -1;
	}

	void OW_FahndungThinkImpl(const gentity_t* player)
	{
		if (level.time >= ow_next_decay)
		{
			ow_next_decay = level.time + 1000;
			// pursuers that see the player count as activity too
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				const gentity_t* e = &g_entities[i];
				if (ow_event_npc[i] == 3 && OW_IsOurs(e) && e->health > 0 && OW_SeesPlayer(e, 1500.0f))
				{
					ow_law_seen = level.time;
					break;
				}
			}
			// one minute without activity: one star less, then the next one after another minute
			if (ow_fahndung > 0 && level.time - ow_law_seen > 60000)
			{
				ow_fahndung = ow_fahndung % 100 ? ow_fahndung / 100 * 100 : ow_fahndung - 100;
				ow_fahndung = ow_fahndung < 0 ? 0 : ow_fahndung;
				ow_law_seen = level.time;
			}
		}
		const int st = OW_Sterne();
		if (st != ow_fahndung_sterne)
		{
			OWS_PutWert("fahndung", ow_fahndung);
			if (st > ow_fahndung_sterne)
			{
				if (st >= 4)
				{
					OW_KopfgeldPlus(3, 250); // the state pays hunters for the most wanted
				}
				ow_next_verfolger = level.time + 3000; // a squad comes right away
				ow_star_lock = level.time + 60000;     // the next star needs at least a minute more
				static const char* was[6] = { "", "Eine Patrouille sucht dich.", "Die Truppen kennen jetzt dein Gesicht.",
					"Sie suchen dich. Noch kannst du entkommen.", "Truppen der Inquisition sind unterwegs.",
					"Die Inquisitoren selbst jagen dich." };
				static const char* was_kk[6] = { "", "Eine Klon-Patrouille sucht dich.", "Klon-Kommandos kennen jetzt dein Gesicht.",
					"Der Jedi-Orden schickt Ritter. Noch kannst du entkommen.", "Anakin Skywalker ist hinter dir her.",
					"Captain Rex und die 501. jagen dich." };
				static const char* was_66[6] = { "", "Eine Klon-Patrouille sucht dich.", "Klon-Kommandos kennen jetzt dein Gesicht.",
					"Der Elite-Trupp des Imperiums jagt dich. Noch kannst du entkommen.", "Purge Trooper sind unterwegs.",
					"Die Inquisitoren selbst jagen dich." };
				static const char* was_cis[6] = { "", "Kampfdroiden suchen dich.", "Superkampfdroiden kennen jetzt dein Gesicht.",
					"Kommando-Droiden jagen dich. Noch kannst du entkommen.", "MagnaGuards sind unterwegs.",
					"Dooku schickt seine Besten." };
				const char** w = OW_LawSeite() == OW_SEITE_SEPARATISTEN ? was_cis : OW_EraBit() == 1 ? was_kk : OW_EraBit() == 2 ? was_66 : was;
				OW_Holonetz(va("FAHNDUNG: %d Stern%s. %s", st, st == 1 ? "" : "e", w[st > 5 ? 5 : st]));
			}
			else if (st == 0)
			{
				OW_Holonetz("FAHNDUNG: Sie haben deine Spur verloren.");
			}
			ow_fahndung_sterne = st;
		}
		if (st <= 0 || level.time < ow_next_verfolger)
		{
			return;
		}
		if (OWR_Ruhe())
		{
			// v2.52 Welt-Regisseur: no new wave during a dialogue, cutscene or mission scene, nor in the quiet window
			// after it. The stars stay; the wave comes when the story moment is over.
			ow_next_verfolger = level.time + 2000;
			return;
		}
		// clean fights instead of a massacre: a new wave only when the last one is gone,
		// then 20 s to breathe; always far away and out of sight (never into the crossfire)
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (ow_event_npc[i] == 3 && OW_IsOurs(e) && e->health > 0)
			{
				ow_next_verfolger = level.time + 20000;
				return;
			}
		}
		ow_next_verfolger = level.time + 60000;
		ow_event_near = false;
		const int era = OW_EraBit(); // 1 Klonkriege, 2 nach Order 66, 4 Imperium
		// Same logic in every era, different faces (plan section 3, approved by Joel 2026-12-08):
		//      Klonkriege (Republik jagt)   Klonkriege (Droiden jagen)  nach Order 66        Imperium
		//  1   clone patrol of 2 (map)       2 B1                        clone patrol of 2    2 stormtroopers (map)
		//  2   3 clone commandos             3 B2                        clone patrol of 3    3 stormtroopers (map)
		//  3   2 Jedi Knights                3 commando droids           3 of the 501st       3 Death Troopers
		//  4   Anakin Skywalker 5000 HP      2 MagnaGuards               3 Purge Troopers     1 hunter, then 3 Purge
		//  5   Rex, 2 of the 501st, Ahsoka   Grievous or Ventress        2 Inquisitors        2 Inquisitors
		//  6   -                             -                           -                    Vader 5000 HP (secret)
		auto boss = [&](const char* vt, const char* msg, const int hp)
		{
			if (OW_LegendUsed(vt) || OW_EventAttack(player, vt, 1, true, 3) <= 0)
			{
				return false;
			}
			for (int i = MAX_CLIENTS; hp > 0 && i < globals.num_entities; i++)
			{
				gentity_t* e = &g_entities[i];
				if (OW_IsOurs(e) && e->health > 0 && e->NPC_type && !Q_stricmp(e->NPC_type, vt))
				{
					e->health = e->max_health = hp;
					e->client->ps.stats[STAT_HEALTH] = e->client->ps.stats[STAT_MAX_HEALTH] = hp;
				}
			}
			OW_Holonetz(msg);
			return true;
		};
		const int law = OW_LawSeite();
		if (era == 2 && law != OW_SEITE_SEPARATISTEN)
		{
			// after Order 66 (Joel 2026-12-08): 1 clones, 2 "ARC" (no ARC model exists: clone commandos and
			// clone commanders), 3 the Elite Squad of "The Bad Batch", 4 Purge Troopers, 5 Inquisitors, 6 Vader
			if (st >= 6 && !ow_vader_kam)
			{
				ow_vader_kam = true;
				if (boss("md_vader_ep3", "HOLONETZ: ... Lord Vader jagt dich persoenlich.", 5000))
				{
					return;
				}
			}
			if (st >= 5 && !ow_inquisitor_kam)
			{
				ow_inquisitor_kam = true;
				static const char* inq[] = { "md_inquisitor_rebels", "md_2ndsister", "md_5thbrother", "md_9thsister", "md_7thsister" };
				int got = 0;
				for (int t = 0, k = Q_irand(0, 4); t < 5 && got < 2; t++, k = (k + 1) % 5)
				{
					if (!OW_LegendUsed(inq[k]) && OW_EventAttack(player, inq[k], 1, true, 3) > 0)
					{
						got++;
					}
				}
				if (got)
				{
					OW_Holonetz("HOLONETZ: Die Inquisition hat deine Spur aufgenommen.");
					return;
				}
			}
			if (st >= 4)
			{
				OW_SpawnTrupp(player, "purge_trooper_comm|purge_trooper|purge_trooper_hammer|purge_trooper_dual", 3, law);
				return;
			}
			if (st == 3)
			{
				OW_SpawnTrupp(player, "bb_shadowclone|md_clo_shadow|bb_shadowclone", 3, law);
				return;
			}
			if (st == 2)
			{
				OW_SpawnTrupp(player, "md_clo_rc|md_clo2_jt|md_clo_rc", 3, law);
				return;
			}
			// 1 star: two clones of this map (never the elite, that is star 3), else two of the 501st
			const int lt = OW_LawType();
			const bool plain = lt >= 0 && !Q_stristr(ow_types[lt].name, "shadow") && !Q_stristr(ow_types[lt].name, "_rc");
			OW_SpawnTrupp(player, plain ? ow_types[lt].name : "md_clo1_jt", 2, law);
			return;
		}
		if (law == OW_SEITE_SEPARATISTEN)
		{
			if (st >= 5 && !ow_inquisitor_kam)
			{
				ow_inquisitor_kam = true;
				if (boss(Q_irand(0, 1) ? "md_grievous" : "md_ventress", "HOLONETZ: Graf Dooku hat einen seiner Besten auf dich angesetzt.", 0))
				{
					return;
				}
			}
			static const char* wave[5] = { "battledroid_comm|battledroid", "md_sbd_am", "bxdroid|bxdroid_vibrosword|bxdroid",
				"md_magnaguard_tcw", "md_magnaguard_tcw" };
			static const int size[5] = { 2, 3, 3, 2, 2 };
			const int w = st > 5 ? 4 : st - 1;
			OW_SpawnTrupp(player, wave[w], size[w], law);
			return;
		}
		if (era == 1)
		{
			if (st >= 5 && !ow_inquisitor_kam)
			{
				ow_inquisitor_kam = true;
				// Captain Rex with two men of the 501st, and Ahsoka Tano (Siege of Mandalore, end of the war)
				int got = OW_LegendUsed("md_clo_rex") ? 0 : OW_EventAttack(player, "md_clo_rex", 1, true, 3);
				if (got > 0)
				{
					OW_SpawnTrupp(player, "md_clo1_jt", 2, law);
				}
				if (!OW_LegendUsed("md_ahsoka_s7"))
				{
					got += OW_EventAttack(player, "md_ahsoka_s7", 1, true, 3);
				}
				if (got > 0)
				{
					OW_Holonetz("HOLONETZ: Captain Rex und Ahsoka Tano sind dir auf der Spur.");
					return;
				}
			}
			if (st >= 4 && !ow_vader_kam)
			{
				ow_vader_kam = true;
				if (boss("md_ani_tcw", "HOLONETZ: Anakin Skywalker hat den Auftrag, dich zu stellen.", 5000))
				{
					return;
				}
			}
			if (st >= 3)
			{
				// two Jedi Knights, always different faces
				static const char* jedi[] = { "md_jed4", "md_jed8", "md_jed9", "md_jed15", "md_jed16", "md_jed6", "md_jed11", "md_jed13",
					"md_jed1", "md_jed2", "md_jed3", "md_jed5", "md_jed10", "md_jed_nikto", "md_jedi_warrior", "md_jediknight2_jt" };
				const int a = Q_irand(0, 15);
				const int b2 = (a + Q_irand(1, 15)) % 16;
				const int got = OW_EventAttack(player, jedi[a], 1, false, 3) + OW_EventAttack(player, jedi[b2], 1, false, 3);
				if (got && !ow_jaeger_kam)
				{
					ow_jaeger_kam = true;
					OW_Holonetz("HOLONETZ: Der Jedi-Orden hat Ritter geschickt, um dich festzunehmen.");
				}
				return;
			}
			if (st == 2)
			{
				OW_SpawnTrupp(player, "md_clo_rc", 3, law);
				return;
			}
		}
		else
		{
			if (st >= 6 && era == 4 && !ow_vader_kam)
			{
				ow_vader_kam = true;
				if (boss("md_vader", "HOLONETZ: ... Darth Vader jagt dich.", 5000))
				{
					return;
				}
			}
			if (st >= 5 && !ow_inquisitor_kam)
			{
				ow_inquisitor_kam = true;
				static const char* inq3[] = { "md_inquisitor_rebels", "md_2ndsister", "md_reva", "md_5thbrother" };
				static const char* inq2[] = { "md_inquisitor_rebels", "md_5thbrother", "md_7thsister", "md_8thbrother", "md_2ndsister", "md_reva" };
				const char** list = era == 2 ? inq3 : inq2;
				const int n = era == 2 ? 4 : 6;
				int got = 0;
				for (int t = 0, k = Q_irand(0, n - 1); t < n && got < 2; t++, k = (k + 1) % n)
				{
					if (!OW_LegendUsed(list[k]) && OW_EventAttack(player, list[k], 1, true, 3) > 0)
					{
						got++;
					}
				}
				if (got)
				{
					OW_Holonetz("HOLONETZ: Die Inquisition hat deine Spur aufgenommen.");
					return;
				}
			}
			// Empire era: exactly ONE known bounty hunter once per map load, alone (Joel: never a whole faction)
			if (st >= 4 && era == 4 && !ow_jaeger_kam)
			{
				ow_jaeger_kam = true;
				int c[16], nc = 0;
				for (int r = 0; r < static_cast<int>(sizeof ow_rivalen / sizeof ow_rivalen[0]); r++)
				{
					if (OW_RivalFree(ow_rivalen[r]))
					{
						c[nc++] = r;
					}
				}
				if (nc)
				{
					const ow_rivale_t& r = ow_rivalen[c[Q_irand(0, nc - 1)]];
					if (OW_EventAttack(player, r.type, 1, true, 3) > 0)
					{
						OW_Holonetz(va("HOLONETZ: Ein Kopfgeld ist auf dich ausgesetzt. %s ist allein hinter dir her.", r.name));
						return;
					}
				}
			}
			if (st >= 4)
			{
				OW_SpawnTrupp(player, "purge_trooper_comm|purge_trooper|purge_trooper_hammer|purge_trooper_dual", 3, law);
				return;
			}
			if (st == 3)
			{
				OW_SpawnTrupp(player, era == 4 ? "md_deathtrooper_commander|md_deathtrooper" : "md_clo2_jt|md_clo1_jt|md_clo4_rt", 3, law);
				return;
			}
		}
		// 1-2: a patrol of 2, then 3 soldiers of this map's law
		const int lt = OW_LawType();
		if (lt >= 0)
		{
			OW_SpawnTrupp(player, ow_types[lt].name, 1 + st, law);
		}
	}

	// v2.28: a wave that could not be placed tries again after 5 s (before: a full minute of nothing)
	void OW_FahndungThink(const gentity_t* player)
	{
		if (OWC_Schonzeit())
		{
			return; // v2.59: he just woke up in the sick bay
		}
		const int before = ow_next_verfolger;
		OW_FahndungThinkImpl(player);
		if (ow_next_verfolger != before && ow_next_verfolger - level.time > 50000)
		{
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				if (ow_event_npc[i] == 3 && OW_IsOurs(&g_entities[i]) && g_entities[i].health > 0)
				{
					return;
				}
			}
			ow_next_verfolger = level.time + 5000;
			OW_Debug("Fahndung: keine Welle platziert, neuer Versuch in 5 s");
		}
	}

	// ==================================================================
	// v2.32 Nemesis 2.0 (Joel 9.12., Gemini N1-N6, mindmap "rein"):
	// - known hunters (Cad Bane, Bossk ...) stay bounty hunters forever, only RANDOM nemeses change
	// - a random nemesis is built from a seed: name, species, title (era), character
	// - how you beat him leaves a scar (name + armour); humans may awaken in the Force -> dark acolyte
	// - he remembers how you beat him; the 5th time he gives up and you decide (prisoner, spare, hire, end)
	// - a chronicle in openworld/nemesis.txt; pause 15 min after each appearance, max 2 per hour, never on story maps
	// - if he dies, a brother may swear revenge
	// Values (spielstand "wert"): nemesis (100 = random), nem_seed, nem_aera, nem_stufe, nem_narben, nem_macht,
	// nem_letzte, nem_rache, nem_t1, nem_t2, nem_zahl
	// ==================================================================
	struct ow_nemgen_t
	{
		char name[40];
		char titel[48];
		char typ[32];
		int charakter; // 0 stolz 1 feige 2 ehrenhaft 3 grausam 4 gierig 5 verbissen
		bool mensch;
		bool latent;   // can awaken in the Force (humans only)
	};
	const char* ow_nm_vor[] = { "Dax", "Korvin", "Rehn", "Teral", "Vosk", "Jorrin", "Kade", "Marek", "Brask", "Orrin", "Sevrik", "Halvar" };
	const char* ow_nm_nach[] = { "Tarrow", "Kesh", "Moran", "Drell", "Haskin", "Corvax", "Rusk", "Telmar", "Branik", "Osse", "Vantor", "Dravic" };
	const char* ow_nm_tran[] = { "Gharrsk", "Vossk", "Krassk", "Ssorvak", "Thrassk", "Grakkos", "Sszarn", "Hrovsk" };
	const char* ow_nm_weq[] = { "Kahdor", "Rokkar", "Treevo", "Sorrok", "Mosk", "Gorrin", "Taldo", "Brikka" };
	const char* ow_nm_gran[] = { "Mak Ruul", "Seeb Tarno", "Ruun Kaal", "Teeb Ossa", "Grakk Mulo", "Neeb Varra" };
	struct ow_nemtitel_t
	{
		const char* t;
		int eras;     // 1 Klonkriege, 2 nach Order 66, 4 Imperium
		bool mensch;  // only for humans
	};
	const ow_nemtitel_t ow_nm_titel[] = {
		{ "der Vollstrecker der Hutten", 7, false }, { "der Gewuerzjaeger", 7, false }, { "der Schatten von Mos Eisley", 7, false },
		{ "der Gildenjaeger", 7, false }, { "der Jaeger aus der Unterstadt", 7, false }, { "der Soeldner der Black Sun", 7, false },
		{ "der Soeldner der Separatisten", 1, false }, { "der Klon-Deserteur", 3, true }, { "der Jaeger mit imperialer Lizenz", 6, false },
		{ "der Pyke-Vollstrecker", 7, false }, { "der Agent von Crimson Dawn", 6, false }, { "der Sklavenjaeger", 7, false },
	};
	constexpr int OW_NM_TITEL = static_cast<int>(sizeof ow_nm_titel / sizeof ow_nm_titel[0]);
	// character lines: 0 first meeting, 1 back again, 2 flees, 3 gives up
	const char* ow_nm_satz[6][4] = {
		{ "Merk dir meinen Namen. Es ist der letzte, den du hoerst.", "Du hast meinen Stolz verletzt. Heute hole ich ihn mir zurueck.",
			"Das ist nicht vorbei! Hoerst du? NICHT VORBEI!", "...Du hast gewonnen. Sag es niemandem." },
		{ "Ich, aeh... das Kopfgeld ist einfach zu hoch, um es liegen zu lassen!", "Diesmal bin ich vorbereitet! ...Glaube ich.",
			"Nicht heute! Nicht heute!", "Nicht schiessen! Ich ergebe mich! Bitte!" },
		{ "Ich jage offen, nicht aus dem Schatten. Zieh deine Waffe.", "Wir sind noch nicht fertig miteinander. Ein ehrlicher Kampf.",
			"Ein guter Kampf. Der naechste wird besser.", "Du bist der Bessere. Ich beuge mich deinem Urteil." },
		{ "Ich habe deine Spur gelesen. Jetzt lese ich deine Angst.", "Ich habe von dir getraeumt. Jede Nacht.",
			"Lauf ruhig. Ich finde dich. Immer.", "Na los. Tu es. Oder hast du nicht den Mut?" },
		{ "Nichts Persoenliches. Du bist nur sehr viele Credits wert.", "Dein Preis ist gestiegen. Meiner auch.",
			"Der Preis fuer dich hat sich gerade verdoppelt!", "Lass uns reden. Ueber Geld. Ich habe welches." },
		{ "Ich habe nichts anderes mehr als diese Jagd. Bringen wir es zu Ende.", "Ich gebe nicht auf. Ich gebe nie auf.",
			"Ich komme wieder. Ich komme IMMER wieder.", "...Genug. Ich kann nicht mehr." },
	};
	// scars by how you beat him (1 lightsaber, 2 blaster, 3 fire/explosion, 4 lightning, 5 grip/drain, 6 fall/fists)
	const char* ow_nm_narbe_name[7] = { "", "mit der Kunsthand", "das Narbengesicht", "der Verbrannte", "der Gezeichnete",
		"mit der heiseren Stimme", "der Hinkende" };
	const char* ow_nm_narbe_text[7] = { "", "Dein Lichtschwert hat ihm die Hand genommen. Jetzt traegt er eine Prothese.",
		"Dein Blasterschuss hat eine Narbe quer ueber sein Gesicht gebrannt.", "Das Feuer hat ihn gezeichnet. Er atmet durch eine Maske.",
		"Blitznarben ziehen sich ueber seine Haut. Seine Hand zittert.", "Seit deinem Wuergegriff spricht er nur noch heiser.",
		"Seit dem Sturz hinkt er. Vergessen hat er ihn nicht." };
	const char* ow_nm_rache[7] = { "", "Du hast mir die Hand genommen. Heute nehme ich mir deine.",
		"Siehst du die Narbe? Ich sehe sie jeden Morgen. Und dich darin.", "Ich atme durch eine Maske, deinetwegen. Du wirst gar nicht mehr atmen.",
		"Meine Hand zittert noch. Aber nicht, wenn ich abdruecke.", "(Heiser) Erinnerst du dich an meine Kehle? Ich an deine.",
		"Ich hinke. Du wirst kriechen." };

	int OW_NemArt(const int mod)
	{
		switch (mod)
		{
		case MOD_SABER:
			return 1;
		case MOD_ROCKET: case MOD_ROCKET_ALT: case MOD_THERMAL: case MOD_THERMAL_ALT: case MOD_DETPACK: case MOD_LASERTRIP:
		case MOD_LASERTRIP_ALT: case MOD_FLECHETTE_ALT: case MOD_CONC: case MOD_CONC_ALT: case MOD_EXPLOSIVE:
		case MOD_EXPLOSIVE_SPLASH: case MOD_LAVA: case MOD_BURNING: case MOD_EMPLACED:
			return 3;
		case MOD_FORCE_LIGHTNING: case MOD_ELECTROCUTE: case MOD_LIGHTNING_STRIKE: case MOD_DEMP2: case MOD_DEMP2_ALT:
			return 4;
		case MOD_FORCE_GRIP: case MOD_FORCE_DRAIN:
			return 5;
		case MOD_MELEE: case MOD_FALLING: case MOD_CRUSH: case MOD_IMPACT: case MOD_KNOCKOUT: case MOD_TRIGGER_HURT:
			return 6;
		case MOD_UNKNOWN:
			return 0;
		default:
			return mod > MOD_SABER && mod <= MOD_FLECHETTE ? 2 : mod == MOD_HEADSHOT || mod == MOD_BODYSHOT ? 2 : 0;
		}
	}

	unsigned OW_NemHash(const unsigned seed, const unsigned k)
	{
		unsigned h = seed * 2654435761u + k * 40503u;
		h ^= h >> 15;
		h *= 2246822519u;
		h ^= h >> 13;
		return h;
	}

	void OW_NemGenFrom(const int seed, const int rache, const int aera, ow_nemgen_t& g)
	{
		memset(&g, 0, sizeof g);
		const unsigned s0 = static_cast<unsigned>(rache > 0 ? rache : seed);
		const unsigned art = OW_NemHash(s0, 1) % 10; // the brother has the same species
		const unsigned h = static_cast<unsigned>(seed);
		g.mensch = art < 5;
		if (g.mensch)
		{
			static const char* typen[] = { "human_merc", "human_merc_bow", "human_merc_rep", "human_merc_cnc", "human_merc_flc" };
			Q_strncpyz(g.typ, typen[OW_NemHash(h, 2) % 5], sizeof g.typ);
			if (!OW_NpcExists(g.typ))
			{
				Q_strncpyz(g.typ, "human_merc", sizeof g.typ);
			}
			Q_strncpyz(g.name, va("%s %s", ow_nm_vor[OW_NemHash(h, 3) % 12], ow_nm_nach[OW_NemHash(s0, 4) % 12]), sizeof g.name);
		}
		else if (art < 7)
		{
			Q_strncpyz(g.typ, "Trandoshan", sizeof g.typ);
			Q_strncpyz(g.name, ow_nm_tran[OW_NemHash(h, 3) % 8], sizeof g.name);
		}
		else if (art < 9)
		{
			Q_strncpyz(g.typ, "Weequay", sizeof g.typ);
			Q_strncpyz(g.name, ow_nm_weq[OW_NemHash(h, 3) % 8], sizeof g.name);
		}
		else
		{
			Q_strncpyz(g.typ, OW_NpcExists("GranShooter") ? "GranShooter" : "Gran", sizeof g.typ);
			Q_strncpyz(g.name, ow_nm_gran[OW_NemHash(h, 3) % 6], sizeof g.name);
		}
		if (rache > 0)
		{
			ow_nemgen_t alt;
			OW_NemGenFrom(rache, 0, aera, alt);
			if (!Q_stricmp(alt.name, g.name))
			{
				Q_strncpyz(g.name, g.mensch ? va("%s %s", ow_nm_vor[(OW_NemHash(h, 3) + 1) % 12], ow_nm_nach[OW_NemHash(s0, 4) % 12])
					: va("%s der Juengere", alt.name), sizeof g.name);
			}
			Q_strncpyz(g.titel, va("Bruder von %s", alt.name), sizeof g.titel);
		}
		else
		{
			int pick[OW_NM_TITEL], np = 0;
			for (int i = 0; i < OW_NM_TITEL; i++)
			{
				if (ow_nm_titel[i].eras & (aera ? aera : 7) && (g.mensch || !ow_nm_titel[i].mensch))
				{
					pick[np++] = i;
				}
			}
			Q_strncpyz(g.titel, np ? ow_nm_titel[pick[OW_NemHash(h, 5) % np]].t : "der Kopfgeldjaeger", sizeof g.titel);
		}
		g.charakter = static_cast<int>(OW_NemHash(h, 6) % 6);
		g.latent = g.mensch && OW_NemHash(h, 7) % 100 < 50;
	}

	void OW_NemGen(ow_nemgen_t& g)
	{
		OW_NemGenFrom(OWS_GetWert("nem_seed"), OWS_GetWert("nem_rache"), OWS_GetWert("nem_aera"), g);
	}

	bool OW_NemZufall()
	{
		return OWS_GetWert("nemesis") == 100 && OWS_GetWert("nem_seed") > 0;
	}

	// the dark side robe he wears after he awakened, by era
	const char* OW_NemMachtTyp()
	{
		static const char* kw[] = { "cultist_saber_all", "cultist_saber2", "reborn" };
		static const char* sp[] = { "rebornforceuser", "reborn", "rebornfencer" };
		const bool kk = OWS_GetWert("nem_aera") == 1;
		for (const char* t : kk ? kw : sp)
		{
			if (OW_NpcExists(t))
			{
				return t;
			}
		}
		return nullptr;
	}

	const char* OW_NemMachtTitel()
	{
		return OWS_GetWert("nem_aera") == 1 ? "Dunkler Akolyth" : "Dunkler Jedi";
	}

	// "Gharrsk der Verbrannte", "Dax Tarrow, Dunkler Akolyth"
	const char* OW_NemAnzeige()
	{
		ow_nemgen_t g;
		OW_NemGen(g);
		const int letzte = OWS_GetWert("nem_letzte");
		const int narben = OWS_GetWert("nem_narben");
		const char* n = g.name;
		if (letzte > 0 && letzte < 7 && narben & 1 << letzte)
		{
			n = va("%s %s", g.name, ow_nm_narbe_name[letzte]);
		}
		if (OWS_GetWert("nem_macht"))
		{
			n = va("%s, %s", n, OW_NemMachtTitel());
		}
		return n;
	}

	void OW_NemChronik(const char* text)
	{
		fileHandle_t f = 0;
		gi.FS_FOpenFile("openworld/nemesis.txt", &f, FS_APPEND);
		if (f)
		{
			const char* l = va("%s: %s\n", OW_KartenTitel(), text);
			gi.FS_Write(l, strlen(l), f);
			gi.FS_FCloseFile(f);
		}
	}

	// story maps where no nemesis turns up, and the pause between two appearances (real time)
	bool OW_NemDarf()
	{
		static const char* story[] = { "duel_emperor", "md_ch_palp", "md_ch_palp_ep9", "the_academy_v3", "duel_jabba", "yt2000e" };
		for (const char* m : story)
		{
			if (!Q_stricmp(level.mapname, m))
			{
				return false;
			}
		}
		const int now = static_cast<int>(time(nullptr));
		return now - OWS_GetWert("nem_t1") >= 900 && now - OWS_GetWert("nem_t2") >= 3600;
	}

	void OW_NemZeit()
	{
		OWS_PutWert("nem_t2", OWS_GetWert("nem_t1"));
		OWS_PutWert("nem_t1", static_cast<int>(time(nullptr)));
	}

	// the current random nemesis is finished (caught, spared, hired, dead)
	void OW_NemEnde(const bool bruder)
	{
		const int seed = OWS_GetWert("nem_seed");
		OWS_PutWert("nemesis", 0);
		OWS_PutWert("nem_seed", 0);
		OWS_PutWert("nem_stufe", 0);
		OWS_PutWert("nem_narben", 0);
		OWS_PutWert("nem_macht", 0);
		OWS_PutWert("nem_letzte", 0);
		OWS_PutWert("nem_rache", bruder ? seed : 0);
		ow_nem_any = -1;
		ow_nem_kapitul = -1;
		ow_nemesis_ent = -1;
	}

	// the nemesis flees at low health and comes back stronger; the 5th time he gives up
	void OW_NemesisThink(const gentity_t* player)
	{
		if (ow_nemesis_ent < 0)
		{
			return;
		}
		gentity_t* e = &g_entities[ow_nemesis_ent];
		if (!OW_IsOurs(e) || ow_event_npc[ow_nemesis_ent] != 2 || e->health <= 0)
		{
			ow_nemesis_ent = -1;
			return;
		}
		if (e->health > e->max_health * 25 / 100)
		{
			return;
		}
		const int n = ow_nemesis_ent;
		ow_nemesis_ent = -1;
		ow_event_npc[n] = 0;
		ow_hostile_until[n] = 0;
		OW_SetTeam(e, TEAM_NEUTRAL, false);
		G_ClearEnemy(e);
		if (OW_NemZufall())
		{
			ow_nemgen_t g;
			OW_NemGen(g);
			const int art = OW_NemArt(ow_nem_mod);
			ow_nem_mod = 0;
			if (ow_nemesis_stufe >= 4)
			{
				// the 5th time: he gives up, the player decides (dialog figur nemesis)
				ow_nem_kapitul = n;
				OW_HoldNpc(n);
				if (e->NPC)
				{
					e->NPC->scriptFlags &= ~SCF_LOOK_FOR_ENEMIES;
					NPC_SetMoveGoal(e, e->currentOrigin, 16, qfalse);
				}
				OW_Holonetz(va("NEMESIS: %s wirft die Waffe weg. \"%s\" Sprich mit ihm: gefangen nehmen, verschonen, anheuern - oder es beenden.",
					ow_nem_name, ow_nm_satz[g.charakter][3]));
				OW_NemChronik(va("%s gibt beim 5. Kampf auf.", ow_nem_name));
				return;
			}
			int narben = OWS_GetWert("nem_narben");
			const char* narbe = "";
			if (art > 0 && !(narben & 1 << art))
			{
				narben |= 1 << art;
				OWS_PutWert("nem_narben", narben);
				narbe = ow_nm_narbe_text[art];
			}
			OWS_PutWert("nem_letzte", art);
			OWS_PutWert("nem_stufe", ow_nemesis_stufe + 1);
			if (g.latent && !OWS_GetWert("nem_macht") && ow_nemesis_stufe >= 1 && OW_NemMachtTyp())
			{
				// Joel: a random one suddenly becomes Force-sensitive
				OWS_PutWert("nem_macht", 1);
				OW_Holonetz(va("NEMESIS: Ein Machtstoss bricht aus %s heraus - Kisten fliegen, Glas zerspringt. Er starrt auf seine Haende. Dann flieht er.",
					g.name));
				OW_NemChronik(va("%s entkommt. Etwas ist in ihm erwacht: die Macht. %s", g.name, narbe));
			}
			else
			{
				OW_Holonetz(va("NEMESIS: %s flieht. \"%s\" %s (Er kommt wieder: Stufe %d von 5.)", ow_nem_name, ow_nm_satz[g.charakter][2],
					narbe, ow_nemesis_stufe + 2));
				OW_NemChronik(va("%s entkommt (Kampf %d). %s", ow_nem_name, ow_nemesis_stufe + 1, narbe));
			}
		}
		else
		{
			const ow_rivale_t& r = ow_rivalen[ow_nemesis_ri];
			if (ow_nemesis_stufe >= 4)
			{
				// caught: off to Jabba (gone from the galaxy for good)
				OWS_SetGone(r.type);
				OWS_AddDing(va("Gefangener_%s", !Q_stricmpn(r.type, "md_", 3) ? r.type + 3 : r.type), 1);
				OWS_PutWert("nemesis", 0);
				OWS_PutWert("nemesis_gefangen", OWS_GetWert("nemesis_gefangen") + 1);
				OW_Holonetz(va("NEMESIS: %s gibt auf und ergibt sich! Bring ihn zu Jabbas Vermittler, er zahlt 2000 Credits.", r.name));
				OW_NemChronik(va("%s ergibt sich und wird dein Gefangener.", r.name));
				ow_nem_any = -1;
			}
			else
			{
				// known hunters keep their look: they come back with better gear, never with scars or the Force
				OWS_PutWert(va("nemesis_%s", r.type), ow_nemesis_stufe + 1);
				OW_Holonetz(va("NEMESIS: %s entkommt und schwoert Rache. Er kommt wieder, besser ausgeruestet (Stufe %d von 5).", r.name,
					ow_nemesis_stufe + 2));
				OW_NemChronik(va("%s entkommt (Kampf %d).", r.name, ow_nemesis_stufe + 1));
			}
		}
		// walks off and vanishes
		ow_leaving[n] = level.time + 3000;
		ow_next_roam[n] = 0x7fffffff;
		vec3_t dir, target;
		VectorSubtract(e->currentOrigin, player->currentOrigin, dir);
		dir[2] = 0;
		VectorNormalize(dir);
		VectorMA(e->currentOrigin, 400.0f, dir, target);
		trace_t tr;
		gi.trace(&tr, e->currentOrigin, ow_mins, ow_maxs, target, n, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
		if (e->NPC)
		{
			e->NPC->scriptFlags &= ~(SCF_WALKING | SCF_LOOK_FOR_ENEMIES);
			NPC_SetMoveGoal(e, tr.endpos, 16, qfalse);
		}
	}

	// sets the nemesis entity up: name, health, armour from scars
	void OW_NemSetup(const int stufe, const char* name, const int extra_hp, const int armor)
	{
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (ow_event_npc[i] == 2 && OW_IsOurs(e) && e->health > 0 && i != ow_nem_any)
			{
				e->fullName = G_NewString(name);
				const int hp = 300 + stufe * 150 + extra_hp;
				e->health = e->max_health = hp;
				e->client->ps.stats[STAT_HEALTH] = e->client->ps.stats[STAT_MAX_HEALTH] = hp;
				e->client->ps.stats[STAT_ARMOR] = armor;
				ow_nemesis_ent = i;
				ow_nem_any = i;
				ow_nemesis_stufe = stufe;
				return;
			}
		}
	}

	bool OW_NemRandomKommt(const gentity_t* player, const bool neu)
	{
		ow_nemgen_t g;
		OW_NemGen(g);
		const int stufe = OWS_GetWert("nem_stufe");
		const int macht = OWS_GetWert("nem_macht");
		const int narben = OWS_GetWert("nem_narben");
		const char* typ = g.typ;
		if (macht && OW_NemMachtTyp())
		{
			typ = OW_NemMachtTyp();
		}
		ow_event_near = stufe >= 4;
		const int got = OW_EventAttack(player, typ, 1, false, 2);
		ow_event_near = false;
		if (got <= 0)
		{
			return false;
		}
		int nn = 0;
		for (int b = 1; b < 7; b++)
		{
			nn += narben & 1 << b ? 1 : 0;
		}
		Q_strncpyz(ow_nem_name, OW_NemAnzeige(), sizeof ow_nem_name);
		OW_NemSetup(stufe, ow_nem_name, macht ? 150 : 0, nn * 40 > 200 ? 200 : nn * 40);
		if (stufe >= 3)
		{
			OW_EventAttack(player, "human_merc", stufe >= 4 ? 3 : 2, false, 0); // his helpers
		}
		const int letzte = OWS_GetWert("nem_letzte");
		if (neu && OWS_GetWert("nem_rache") > 0)
		{
			OW_Holonetz(va("NEMESIS: %s, %s. Er hat geschworen, seinen Bruder zu raechen. \"%s\"", g.name, g.titel, ow_nm_satz[g.charakter][0]));
			OW_NemChronik(va("Neue Nemesis: %s, %s.", g.name, g.titel));
		}
		else if (neu)
		{
			OW_Holonetz(va("NEMESIS: %s, %s, hat es auf dich abgesehen. \"%s\"", g.name, g.titel, ow_nm_satz[g.charakter][0]));
			OW_NemChronik(va("Neue Nemesis: %s, %s.", g.name, g.titel));
		}
		else if (macht == 1)
		{
			OWS_PutWert("nem_macht", 2);
			OW_Holonetz(va("NEMESIS: %s ist zurueck - in der Robe eines %s. Rote Klinge. Dieselben Augen. \"Jetzt verstehe ich, was in mir war.\"",
				g.name, OW_NemMachtTitel()));
			OW_NemChronik(va("%s kehrt als %s zurueck.", g.name, OW_NemMachtTitel()));
		}
		else
		{
			const char* satz = letzte > 0 && letzte < 7 && narben & 1 << letzte ? ow_nm_rache[letzte] : ow_nm_satz[g.charakter][1];
			OW_Holonetz(va("NEMESIS: %s ist zurueck (zum %d. Mal). \"%s\"%s", ow_nem_name, stufe + 1, satz,
				stufe >= 4 ? " Ein Hinterhalt!" : ""));
			OW_NemChronik(va("%s taucht wieder auf (Kampf %d).", ow_nem_name, stufe + 1));
		}
		return true;
	}

	// the nemesis comes: introduced on the screen (name + health bar), stronger each time, flees at 25 %
	bool OW_NemesisKommt(const gentity_t* player, int ri)
	{
		if (!OW_NemDarf())
		{
			return false;
		}
		int wert = OWS_GetWert("nemesis");
		const bool neu = wert <= 0;
		if (neu)
		{
			// a new one: random (60 %, a brother out for revenge always) or a known hunter of the era
			if (OWS_GetWert("nem_rache") > 0 || Q_irand(1, 100) <= 60)
			{
				OWS_PutWert("nem_seed", Q_irand(1, 0x3fffffff));
				OWS_PutWert("nem_aera", OW_EraBit());
				OWS_PutWert("nem_stufe", 0);
				OWS_PutWert("nem_narben", 0);
				OWS_PutWert("nem_macht", 0);
				OWS_PutWert("nem_letzte", 0);
				wert = 100;
			}
			else
			{
				wert = ri + 1;
			}
			OWS_PutWert("nemesis", wert);
			OWS_PutWert("nem_zahl", OWS_GetWert("nem_zahl") + 1);
		}
		if (wert == 100)
		{
			if (!OW_NemRandomKommt(player, neu))
			{
				return false;
			}
			OW_NemZeit();
			return true;
		}
		ri = wert - 1;
		if (ri < 0 || ri >= static_cast<int>(sizeof ow_rivalen / sizeof ow_rivalen[0]))
		{
			return false;
		}
		const ow_rivale_t& r = ow_rivalen[ri];
		const int stufe = OWS_GetWert(va("nemesis_%s", r.type));
		ow_event_near = stufe >= 4; // from level 4 on: an ambush close by
		const int got = OW_EventAttack(player, r.type, 1, true, 2);
		ow_event_near = false;
		if (got <= 0)
		{
			return false;
		}
		Q_strncpyz(ow_nem_name, r.name, sizeof ow_nem_name);
		OW_NemSetup(stufe, r.name, 0, stufe * 25); // better gear every time
		ow_nemesis_ri = ri;
		if (stufe >= 3)
		{
			OW_EventAttack(player, "human_merc", stufe >= 4 ? 3 : 2, false, 0); // his helpers
		}
		if (stufe >= 4)
		{
			OW_Holonetz(va("NEMESIS: \"Ich hab ihn - zuschlagen!\" Das ist %s. Ein Hinterhalt!", r.name));
		}
		else if (stufe > 0)
		{
			OW_Holonetz(va("NEMESIS: %s ist zurueck (zum %d. Mal), mit besserer Ausruestung. Er will Rache.", r.name, stufe + 1));
		}
		else
		{
			OW_Holonetz(va("NEMESIS: %s hat es auf dich abgesehen. Besiege ihn - oder er kommt immer wieder.", r.name));
		}
		OW_NemChronik(neu ? va("Neue Nemesis: %s.", r.name) : va("%s taucht wieder auf (Kampf %d).", r.name, stufe + 1));
		OW_NemZeit();
		return true;
	}

	// ---- bounty ON the player (Joel 2026-12-08: separate from the wanted stars) ----
	// Organisations pay hunters: Hutten, Syndikate (gangs), Separatisten (Dooku pays hunters), the state at 4+ stars.
	// It never fades by hiding: only paying at Jabba's broker clears it. Hunters come when you ARRIVE on a map.
	const char* ow_kg_wer[4] = { "kg_hutten", "kg_syndikate", "kg_separatisten", "kg_staat" };
	const char* ow_kg_name[4] = { "Hutten", "Syndikate", "Separatisten", "Regierung" };

	// v2.36 (Joel 9.12.): Inquisitorius (6) and Empire (1) are never hunted for a bounty.
	// Values stay saved: switch to another faction and the old bounty is back.
	bool OW_KopfgeldFrei()
	{
		const int f = OW_Fraktion();
		return f == 1 || f == 6;
	}

	// v2.56 (Joel, 1.10): nobody pays hunters for one of his own. Member of the Hutts = no Hutt bounty, member of a gang
	// syndicate = none of the syndicates. The old value stays saved: leave them and it counts again.
	bool OW_KopfgeldEigene(const int k)
	{
		const int m = OW_SynMitglied();
		if (k == 0 && OW_Fraktion() == 0 && OWB_GildenRang() >= 1)
		{
			return true; // v2.66 (12.4): a hunter of the guild works for the Hutts, they do not pay for his head
		}
		return m >= 0 && (k == 0 ? m == OW_SynIdx("hutten") : k == 1 && m != OW_SynIdx("hutten"));
	}

	int OW_KopfgeldSumme()
	{
		if (OW_KopfgeldFrei())
		{
			return 0;
		}
		int n = 0;
		for (int k = 0; k < 4; k++)
		{
			n += OW_KopfgeldEigene(k) ? 0 : OWS_GetWert(ow_kg_wer[k]);
		}
		return n;
	}

	const char* OW_KopfgeldVon()
	{
		int best = 0, bi = 0;
		for (int k = 0; k < 4; k++)
		{
			if (!OW_KopfgeldEigene(k) && OWS_GetWert(ow_kg_wer[k]) > best)
			{
				best = OWS_GetWert(ow_kg_wer[k]);
				bi = k;
			}
		}
		if (bi == 3)
		{
			return ow_aera && ow_aera->integer == 1 ? "Republik" : "Imperium";
		}
		return ow_kg_name[bi];
	}

	void OW_KopfgeldPlus(const int k, const int n)
	{
		if (OW_KopfgeldFrei() || OW_KopfgeldEigene(k)) // v2.66: also what missions and talks add
		{
			return;
		}
		const int vorher = OW_KopfgeldSumme();
		OWS_PutWert(ow_kg_wer[k], OWS_GetWert(ow_kg_wer[k]) + n);
		const int jetzt = OW_KopfgeldSumme();
		// tell the player when it passes a step (500, 1500, 2000 ...)
		static const int stufen[] = { 500, 1500, 2000, 4000 };
		for (const int st : stufen)
		{
			if (vorher < st && jetzt >= st)
			{
				OW_Holonetz(va("KOPFGELD AUF DICH: %d Credits (%s). Jaeger werden kommen, wo du auch landest.", jetzt, OW_KopfgeldVon()));
				break;
			}
		}
	}

	// kills on one map visit add at most 600 Cr to the bounty on the player (v2.32)
	void OW_KopfgeldKill(const int k, const int n)
	{
		if (OW_KopfgeldEigene(k))
		{
			return;
		}
		static char map[64] = "";
		static int gain = 0;
		static int t0 = 0;
		if (Q_stricmp(map, level.mapname) || level.time < t0)
		{
			Q_strncpyz(map, level.mapname, sizeof map);
			gain = 0;
		}
		t0 = level.time;
		const int add = gain + n > 600 ? 600 - gain : n;
		if (add > 0)
		{
			gain += add;
			OW_KopfgeldPlus(k, add);
		}
	}

	int ow_jaeger_zeit = 0;  // when hunters try to come on this map (0 = done)
	bool ow_jaeger_warn = false;

	void OW_KopfgeldJaeger(const gentity_t* player)
	{
		if (!ow_jaeger_zeit || level.time < ow_jaeger_zeit - 10000 || OWC_Schonzeit())
		{
			return;
		}
		const int kg = OW_KopfgeldSumme();
		if (kg < 500 || !Q_stricmp(level.mapname, "duel_jabba") || !Q_stricmp(level.mapname, "yt2000e"))
		{
			ow_jaeger_zeit = 0;
			return;
		}
		if (!ow_jaeger_warn)
		{
			// decided once per arrival: chance grows with the bounty (500 = 30 %, 2000 = 60 %, more = 80 %)
			const int chance = kg >= 4000 ? 80 : kg >= 2000 ? 60 : kg >= 1500 ? 45 : 30;
			const bool erster_nemesis = kg >= 2000 && OWS_GetWert("nemesis") <= 0;
			if (!erster_nemesis && Q_irand(1, 100) > chance + OWFU_Wirkung("kopfgeld") / 3)
			{
				ow_jaeger_zeit = 0;
				return;
			}
			ow_jaeger_warn = true;
			if (ow_jaeger_zeit < level.time + 10000)
			{
				ow_jaeger_zeit = level.time + 10000; // v2.52: after a quiet window the 10 s warning still holds
			}
			if (!erster_nemesis && !OW_DialogOffen() && OWFU_Kennt("kg_jaeger"))
			{
				// v2.66: a professional calls first. Pay, threaten, lie, or let it ring
				ow_jaeger_zeit = level.time + 34000;
				OWBE_JaegerRuf();
				OW_Holonetz(va("^3FUNK:^7 Jemand kennt dein Kopfgeld (%d Credits) und ruft an. Mit H rangehen.", kg));
				return;
			}
			OW_Holonetz(va("FUNKSPRUCH ABGEFANGEN: \"Ziel gelandet. Kopfgeld %d Credits.\" Jaeger kommen - in 10 Sekunden.", kg));
			return;
		}
		if (level.time < ow_jaeger_zeit || OW_DialogOffen())
		{
			return;
		}
		ow_jaeger_zeit = 0;
		// a nemesis: the first one is sure at 2000 Credits, later he comes back 3 times out of 10
		const int nem = OWS_GetWert("nemesis") - 1;
		int frei[16], nf = 0;
		for (int r = 0; r < static_cast<int>(sizeof ow_rivalen / sizeof ow_rivalen[0]); r++)
		{
			if (OW_RivalFree(ow_rivalen[r]) && !OWS_IsGone(ow_rivalen[r].type))
			{
				frei[nf++] = r;
			}
		}
		if (nem < 0 && kg >= 2000 && nf && OW_NemesisKommt(player, frei[Q_irand(0, nf - 1)]))
		{
			return;
		}
		// v2.32: 5 wanted stars = he comes for sure (after his pause); a random nemesis has no entry in the list
		const bool sicher = OW_FahndungSterne() >= 5;
		if (nem == 99 && (sicher || Q_irand(1, 100) <= 30) && OW_NemesisKommt(player, 0))
		{
			return;
		}
		if (nem >= 0 && nem != 99 && (sicher || Q_irand(1, 100) <= 30))
		{
			for (int k = 0; k < nf; k++)
			{
				if (frei[k] == nem && OW_NemesisKommt(player, nem))
				{
					return;
				}
			}
		}
		// nameless hunters of the guild: 1, from 1500 Credits 2
		const int n = kg >= 1500 ? 2 : 1;
		const char* typ = Q_irand(0, 2) == 0 ? "Trandoshan" : Q_irand(0, 1) ? "human_merc_bow" : "Weequay";
		ow_event_near = false;
		const int got = OW_EventAttack(player, typ, n, false, 0);
		for (int i = MAX_CLIENTS; got > 0 && i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (OW_IsOurs(e) && e->health > 0 && e->NPC_type && !Q_stricmp(e->NPC_type, typ) && e->enemy == player &&
				!e->fullName)
			{
				e->fullName = G_NewString("Kopfgeldjaeger");
			}
		}
		if (got > 0)
		{
			OW_Holonetz(va("HOLONETZ: %s fuer das Kopfgeld der %s.", got > 1 ? "Zwei Kopfgeldjaeger kommen" : "Ein Kopfgeldjaeger kommt",
				OW_KopfgeldVon()));
		}
	}

	// ==================================================================
	// v2.28: the guide ("Lotse"). These maps have no SP waypoints, so the engine moves an NPC only to goals
	// closer than 400 units. Verified 2026-12-08: pursuers spawned 1000-2200 units away stood still for good,
	// and because a new wave only comes when the old one is gone, nothing came any more.
	// Now: spawn by walking distance on the walk net, steer hunters hop by hop down the walk net, and if they
	// still haven't seen the player for a while, move them closer while nobody looks.
	// Squads (verified cause of the "queue": every member steered straight to its leader and they lined up)
	// walk in a wedge and stand in a half circle.
	// ==================================================================
	int ow_seen_at[MAX_GENTITIES];
	int ow_fehde_until[MAX_GENTITIES]; // fighting someone who hit him until then
	int ow_lotse_next[MAX_GENTITIES];
	int ow_hop_next[MAX_GENTITIES];
	int ow_form_next[MAX_GENTITIES];
	int ow_leash_next[MAX_GENTITIES];

	void OW_MoveNpcTo(gentity_t* e, const vec3_t pos)
	{
		if (e->NPC && e->NPC->tempGoal)
		{
			G_FreeEntity(e->NPC->tempGoal);
			e->NPC->tempGoal = nullptr;
		}
		if (e->NPC)
		{
			e->NPC->goalEntity = nullptr;
		}
		G_SetOrigin(e, pos);
		VectorCopy(pos, e->client->ps.origin);
		VectorClear(e->client->ps.velocity);
		gi.linkentity(e);
	}

	bool OW_GefolgePlatz(const gentity_t* player, vec3_t out, bool verdeckt); // v2.61 (below)

	// next hops down the walk net towards the player, straight walkable, below the 400 units the engine steers
	bool OW_HopToward(const gentity_t* e, vec3_t goal)
	{
		int cur = OW_NearestSpot(e->currentOrigin);
		if (cur < 0 || ow_fdist[cur] <= 0)
		{
			return false;
		}
		int best = -1;
		for (int hop = 0; hop < 3; hop++)
		{
			int next = -1;
			for (int d = 0; d < 8; d++)
			{
				const int n = ow_nb[cur][d];
				if (n >= 0 && ow_fdist[n] >= 0 && ow_fdist[n] < ow_fdist[cur] && (next < 0 || ow_fdist[n] < ow_fdist[next]))
				{
					next = n;
				}
			}
			if (next < 0 || Distance(ow_spots[next], e->currentOrigin) > 370.0f)
			{
				break;
			}
			trace_t tr;
			gi.trace(&tr, e->currentOrigin, ow_mins, ow_maxs, ow_spots[next], e->s.number, MASK_NPCSOLID,
				static_cast<EG2_Collision>(0), 0);
			if (tr.fraction < 1.0f && hop > 0)
			{
				break;
			}
			best = next;
			cur = next;
		}
		if (best < 0)
		{
			return false;
		}
		VectorCopy(ow_spots[best], goal);
		return true;
	}

	int ow_begl_fix_next[MAX_GENTITIES];
	int ow_seen_next[MAX_GENTITIES];
	bool ow_seen_cache[MAX_GENTITIES];

	void OW_LotseThink(gentity_t* player)
	{
		OW_UpdateFlowField(player);
		const bool on_ground = player->client->ps.groundEntityNum != ENTITYNUM_NONE;
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (!OW_IsOurs(e) || e->health <= 0 || ow_leaving[i])
			{
				continue;
			}
			const float dist = Distance(e->currentOrigin, player->currentOrigin);
			// v2.29: the sight trace ran for every NPC in every frame; now every 300 ms per NPC (spread out)
			if (level.time >= ow_seen_next[i])
			{
				ow_seen_next[i] = level.time + 250 + (i % 5) * 20;
				ow_seen_cache[i] = OW_SeesPlayer(e, 2600.0f);
			}
			const bool seen = ow_seen_cache[i];
			if (seen || !ow_seen_at[i])
			{
				ow_seen_at[i] = level.time;
			}
			// v2.49 (P1): troop radio from the game's own voice sets ("There he is!", "Roger roger"): the first time a
			// soldier gets you as his enemy, at most one call in 10 s on the whole map (more is annoying)
			{
				static bool funk[MAX_GENTITIES];
				static int funk_naechst = 0;
				if (e->enemy == &g_entities[0] && e->health > 0)
				{
					if (!funk[i] && level.time >= funk_naechst && !ow_kadett[i] && gi.cvar("ow_funk", "1", CVAR_ARCHIVE)->integer)
					{
						G_AddVoiceEvent(e, Q_irand(EV_DETECTED1, EV_DETECTED5), 3000);
						funk_naechst = level.time + 10000;
					}
					funk[i] = true;
				}
				else if (!e->enemy)
				{
					funk[i] = false;
				}
			}
			// ---- followers of the player (cadets, companions): never left behind ----
			if (ow_kadett[i])
			{
				if (ow_begl_slot[i] && e->client->playerTeam != TEAM_PLAYER)
				{
					OW_SetTeam(e, TEAM_PLAYER, true);
				}
				// v2.29: companions always come back to following. Verified: a saber user that follows switches to
				// the temporary behaviour "hunt and kill" when he gets an enemy (NPC_BSFollowLeader_AttackEnemy),
				// and "folgen" did not reset it. Now: no live enemy close by, or the player far away -> follow again.
				if (ow_begl_slot[i] && !ow_begl_wait[i] && !OW_CrewStill(i) && e->NPC && level.time >= ow_begl_fix_next[i])
				{
					ow_begl_fix_next[i] = level.time + 500;
					const gentity_t* en = e->enemy;
					const bool fight = en && en->inuse && en->health > 0 &&
						Distance(en->currentOrigin, e->currentOrigin) < 700.0f && dist < 700.0f;
					if (!fight)
					{
						if (en)
						{
							e->svFlags &= ~SVF_LOCKEDENEMY;
							G_ClearEnemy(e);
						}
						e->NPC->tempBehavior = BS_DEFAULT;
					}
					ow_kampf_side[i] = 0;
					ow_kampf_id[i] = 0;
					e->client->leader = player;
					e->NPC->behaviorState = e->NPC->defaultBehavior = BS_FOLLOW_LEADER;
					e->NPC->scriptFlags &= ~SCF_WALKING;
					e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
					if (!fight && e->NPC->goalEntity && e->NPC->goalEntity != player)
					{
						e->NPC->goalEntity = nullptr;
					}
				}
				if (e->client->leader == player && on_ground && OW_Steckt(player, e, dist, seen) && level.time >= ow_leash_next[i])
				{
					ow_leash_next[i] = level.time + 3000;
					vec3_t pos;
					if (OW_GefolgePlatz(player, pos, true)) // v2.61
					{
						OW_MoveNpcTo(e, pos);
					}
				}
				continue;
			}
			// ---- hunters: pursuers, bounty hunters, rivals, event attackers ----
			const bool hunter = ow_event_npc[i] != 0 && e->client->playerTeam == TEAM_ENEMY;
			if (hunter)
			{
				if (e->enemy != player && (!e->enemy || e->enemy->health <= 0))
				{
					G_SetEnemy(e, player);
				}
				// fighting someone else (a feud): leave him to it
				if (e->enemy && e->enemy != player && e->enemy->health > 0 && level.time < ow_fehde_until[i])
				{
					continue;
				}
				if (!seen && dist > 160.0f && level.time >= ow_hop_next[i] && e->client->ps.weapon != WP_SABER)
				{
					ow_hop_next[i] = level.time + 1500;
					vec3_t goal;
					if (OW_HopToward(e, goal))
					{
						NPC_SetMoveGoal(e, goal, 40, qfalse);
						e->NPC->scriptFlags &= ~SCF_WALKING;
					}
				}
				// the engine cannot walk them around corners here (no waypoints): while nobody sees them they
				// advance along the walk net themselves, 3 steps every 2 s (about running speed)
				if (!seen && level.time - ow_seen_at[i] > 2500 && dist > 300.0f && level.time >= ow_lotse_next[i] &&
					!OW_PlayerCanSee(player, e->currentOrigin))
				{
					ow_lotse_next[i] = level.time + 2000;
					int cur = OW_NearestSpot(e->currentOrigin);
					if (cur >= 0 && ow_fdist[cur] < 0)
					{
						// cut off from the player's part of the map: start again on his side
						vec3_t pos;
						if (OW_FlowSpot(player, 4, 8, 0, pos))
						{
							OW_MoveNpcTo(e, pos);
						}
						continue;
					}
					int target = -1;
					for (int step = 0; step < 3 && cur >= 0; step++)
					{
						int next = -1;
						for (int d = 0; d < 8; d++)
						{
							const int nb = ow_nb[cur][d];
							if (nb >= 0 && ow_fdist[nb] >= 0 && ow_fdist[nb] < ow_fdist[cur] &&
								(next < 0 || ow_fdist[nb] < ow_fdist[next]))
							{
								next = nb;
							}
						}
						if (next < 0 || ow_fdist[next] < 2 || OW_PlayerCanSee(player, ow_spots[next]))
						{
							break; // stop around the corner, the last bit they walk (and the player sees them come)
						}
						target = next;
						cur = next;
					}
					if (target >= 0 && OW_SpotFits(ow_spots[target]))
					{
						OW_MoveNpcTo(e, ow_spots[target]);
						vec3_t to;
						VectorSubtract(player->currentOrigin, ow_spots[target], to);
						e->client->ps.viewangles[YAW] = e->currentAngles[YAW] = vectoyaw(to);
						e->NPC->desiredYaw = vectoyaw(to);
					}
				}
				// a pursuer that never finds the player in two minutes gives up (frees the next wave)
				if (ow_event_npc[i] == 3 && level.time - ow_seen_at[i] > 120000 && !OW_PlayerCanSee(player, e->currentOrigin))
				{
					G_FreeEntity(e);
				}
				continue;
			}
			// ---- squad members: wedge while the leader walks, half circle while he stands ----
			if (ow_role_of[i] != OW_TRUPP || ow_leader_of[i] < MAX_CLIENTS || e->enemy || level.time < ow_form_next[i])
			{
				continue;
			}
			ow_form_next[i] = level.time + 700;
			const gentity_t* l = &g_entities[ow_leader_of[i]];
			if (!OW_IsOurs(l) || l->health <= 0)
			{
				continue;
			}
			if (l->enemy && l->enemy->health > 0)
			{
				G_SetEnemy(e, l->enemy); // the squad fights together
				continue;
			}
			e->client->leader = nullptr; // our formation, not the engine's single file
			int m = 0, n = 0;
			for (int j = MAX_CLIENTS; j < globals.num_entities; j++)
			{
				if (j != ow_leader_of[i] && ow_leader_of[j] == ow_leader_of[i] && OW_IsOurs(&g_entities[j]) &&
					g_entities[j].health > 0)
				{
					if (j < i)
					{
						m++;
					}
					n++;
				}
			}
			const float lsp = VectorLength(l->client->ps.velocity);
			const bool moving = lsp > 30.0f;
			const float yaw = moving ? vectoyaw(l->client->ps.velocity) : l->currentAngles[YAW];
			vec3_t fwd, right, slot;
			const vec3_t ang = { 0, yaw, 0 };
			AngleVectors(ang, fwd, right, nullptr);
			VectorCopy(l->currentOrigin, slot);
			if (moving)
			{
				const int row = m / 2 + 1;
				const float side = m % 2 ? -1.0f : 1.0f;
				VectorMA(slot, -75.0f * row, fwd, slot);
				VectorMA(slot, side * 55.0f * row, right, slot);
			}
			else
			{
				// standing: they gather in front of the leader, a loose half circle, and face him
				const float a = DEG2RAD(yaw + (n > 1 ? (m - (n - 1) * 0.5f) * 50.0f : 0.0f));
				slot[0] += cos(a) * 90.0f;
				slot[1] += sin(a) * 90.0f;
			}
			slot[2] += 16;
			bool ok = false;
			{
				trace_t tr;
				gi.trace(&tr, l->currentOrigin, ow_mins, ow_maxs, slot, l->s.number, MASK_NPCSOLID,
					static_cast<EG2_Collision>(0), 0);
				vec3_t fl;
				if (!tr.startsolid && tr.fraction >= 1.0f && OW_DropToFloor(slot, fl) && fabs(fl[2] - l->currentOrigin[2]) < 40.0f)
				{
					VectorCopy(fl, slot);
					ok = true;
				}
			}
			if (!ok && moving)
			{
				// narrow alley: single file is right here
				VectorCopy(l->currentOrigin, slot);
				VectorMA(slot, -80.0f * (m + 1), fwd, slot);
				ok = true;
			}
			const float ld = Distance(e->currentOrigin, l->currentOrigin);
			if (ld > 650.0f && !OW_PlayerCanSee(player, e->currentOrigin) && level.time >= ow_leash_next[i])
			{
				ow_leash_next[i] = level.time + 4000;
				vec3_t pos;
				if (OW_FindMemberSpot(player, l->currentOrigin, pos))
				{
					OW_MoveNpcTo(e, pos);
				}
				continue;
			}
			if (!ok)
			{
				continue;
			}
			if (Distance(e->currentOrigin, slot) > 40.0f)
			{
				if (Distance(e->currentOrigin, slot) > 360.0f)
				{
					// too far for one move: walk towards the leader first
					vec3_t mid;
					VectorSubtract(slot, e->currentOrigin, mid);
					VectorNormalize(mid);
					VectorMA(e->currentOrigin, 300.0f, mid, mid);
					VectorCopy(mid, slot);
				}
				if (ld > 220.0f)
				{
					e->NPC->scriptFlags &= ~SCF_WALKING;
				}
				else
				{
					e->NPC->scriptFlags |= SCF_WALKING;
				}
				NPC_SetMoveGoal(e, slot, 24, qfalse);
			}
			else if (!moving)
			{
				vec3_t to;
				VectorSubtract(l->currentOrigin, e->currentOrigin, to);
				e->NPC->desiredYaw = vectoyaw(to);
			}
		}
	}

	// ==================================================================
	// v2.28: companions (Joel 2026-12-08). Recruited in a dialogue ("begleiter"), they follow the player
	// like "npc follow close", fight on his side and travel with him to every map. At most 2.
	// Saved in the archived cvar ow_begleiter: "type,name,art;type,name,art".
	// art: j Jedi, s Sith, k Klon, r Rebell, i Imperium, y0..y8 syndicate, n other
	// ==================================================================
	constexpr int OW_BEGL_MAX = 4; // v2.30: 2 companions + 2 faction troops (art ends with 't')
	struct ow_begl_t
	{
		char type[48];
		char name[48];
		char art[8];
	};
	ow_begl_t ow_begl[OW_BEGL_MAX];
	int ow_num_begl = 0;
	int ow_begl_zeit = 0; // spawned on this map at
	int ow_begl_check = 0;

	bool OW_BeglIsTruppe(const char* art)
	{
		return art[0] && art[strlen(art) - 1] == 't';
	}

	int OW_BeglCount(bool truppe);

	void OW_BeglLoad()
	{
		ow_num_begl = 0;
		char buf[256];
		Q_strncpyz(buf, gi.cvar("ow_begleiter", "", CVAR_ARCHIVE)->string, sizeof buf);
		char* p = buf;
		while (p && *p && ow_num_begl < OW_BEGL_MAX)
		{
			char* next = strchr(p, ';');
			if (next)
			{
				*next++ = 0;
			}
			char* c1 = strchr(p, ',');
			char* c2 = c1 ? strchr(c1 + 1, ',') : nullptr;
			if (c1 && c2)
			{
				*c1 = 0;
				*c2 = 0;
				ow_begl_t& b = ow_begl[ow_num_begl++];
				Q_strncpyz(b.type, p, sizeof b.type);
				Q_strncpyz(b.name, c1 + 1, sizeof b.name);
				Q_strncpyz(b.art, c2 + 1, sizeof b.art);
			}
			p = next;
		}
	}

	void OW_BeglSave()
	{
		char buf[256] = { 0 };
		for (int k = 0; k < ow_num_begl; k++)
		{
			Q_strcat(buf, sizeof buf, va("%s%s,%s,%s", k ? ";" : "", ow_begl[k].type, ow_begl[k].name, ow_begl[k].art));
		}
		gi.cvar_set("ow_begleiter", buf);
	}

	int OW_BeglFindSaved(const char* name)
	{
		for (int k = 0; k < ow_num_begl; k++)
		{
			if (!Q_stricmp(ow_begl[k].name, name))
			{
				return k;
			}
		}
		return -1;
	}

	// v2.61 (Joel 22.12.: a companion never once came along, always "auf der naechsten Karte versuchen sie es wieder").
	// Proven in the code: OW_FindMemberSpot traces from the middle of the group with ENTITYNUM_NONE and MASK_NPCSOLID. For
	// a companion that middle is the player himself, his own body (CONTENTS_BODY) blocks the trace at its start, so every
	// try failed, on every map. It also refused each place in his line of sight, which is every place around him on open
	// ground. Followers now have their own search: the player is no obstacle, behind him comes first, and if nothing fits,
	// they step onto ground he has walked on himself.
	constexpr int OW_SPUR_N = 24;
	vec3_t ow_spur[OW_SPUR_N]; // where the player stood, every 64 units
	int ow_spur_n = 0;

	void OW_SpurMerken(const gentity_t* player)
	{
		if (player->client->ps.groundEntityNum == ENTITYNUM_NONE || player->health <= 0)
		{
			return;
		}
		if (ow_spur_n > 0 && Distance(ow_spur[(ow_spur_n - 1) % OW_SPUR_N], player->currentOrigin) < 64.0f)
		{
			return;
		}
		VectorCopy(player->currentOrigin, ow_spur[ow_spur_n % OW_SPUR_N]);
		ow_spur_n++;
	}

	// verdeckt: only where he does not see them appear (behind his back is enough)
	bool OW_GefolgePlatzOk(const gentity_t* player, const vec3_t p, const bool verdeckt)
	{
		if (!OW_SpotFits(p))
		{
			return false;
		}
		if (!verdeckt)
		{
			return true;
		}
		vec3_t d, fwd;
		VectorSubtract(p, player->currentOrigin, d);
		d[2] = 0;
		VectorNormalize(d);
		const vec3_t ya = { 0, player->client->ps.viewangles[YAW], 0 };
		AngleVectors(ya, fwd, nullptr, nullptr);
		return DotProduct(d, fwd) < 0.1f || !OW_PlayerCanSee(player, p);
	}

	bool OW_GefolgePlatz(const gentity_t* player, vec3_t out, const bool verdeckt)
	{
		static const float radien[5] = { 80.0f, 120.0f, 170.0f, 240.0f, 56.0f };
		static const float winkel[12] = { 150, 210, 180, 120, 240, 90, 270, 60, 300, 30, 330, 0 };
		for (const float r : radien)
		{
			for (const float hoch : { 2.0f, 34.0f }) // level ground, then up a stair
			{
				for (const float w : winkel)
				{
					const float a = DEG2RAD(player->client->ps.viewangles[YAW] + w);
					vec3_t von, nach, fl;
					VectorCopy(player->currentOrigin, von);
					von[2] += hoch;
					VectorCopy(von, nach);
					nach[0] += cos(a) * r;
					nach[1] += sin(a) * r;
					trace_t tr;
					gi.trace(&tr, von, ow_mins, ow_maxs, nach, player->s.number, MASK_NPCSOLID & ~CONTENTS_BODY,
						static_cast<EG2_Collision>(0), 0);
					if (tr.startsolid || tr.allsolid || tr.fraction < 1.0f)
					{
						continue;
					}
					if (OW_DropToFloor(nach, fl) && fabs(fl[2] - player->currentOrigin[2]) < 72.0f &&
						OW_GefolgePlatzOk(player, fl, verdeckt))
					{
						VectorCopy(fl, out);
						return true;
					}
				}
			}
		}
		// narrow or crowded: his own way here, the newest free place first
		for (int k = 1; k <= OW_SPUR_N && k <= ow_spur_n; k++)
		{
			const float* q = ow_spur[(ow_spur_n - k) % OW_SPUR_N];
			const float d = Distance(q, player->currentOrigin);
			if (d > 44.0f && d < 1200.0f && OW_GefolgePlatzOk(player, q, verdeckt))
			{
				VectorCopy(q, out);
				return true;
			}
		}
		return false;
	}

	// v2.62b (Joel: "erst wenn er wirklich feststeckt"): a follower is lost when he has hardly moved for four seconds
	// although you are far away, or when you left him behind completely (a jump, a lift, a door that closed)
	bool OW_Steckt(const gentity_t* player, const gentity_t* e, const float dist, const bool sieht)
	{
		static vec3_t ort[MAX_GENTITIES];
		static int seit[MAX_GENTITIES];
		static int weit[MAX_GENTITIES];
		const int n = e->s.number;
		if (seit[n] > level.time || weit[n] > level.time)
		{
			seit[n] = weit[n] = level.time; // new map
		}
		if (dist < 1300.0f)
		{
			weit[n] = level.time;
		}
		if (dist < 260.0f || Distance(ort[n], e->currentOrigin) > 70.0f || (e->enemy && e->enemy->health > 0 && dist < 700.0f))
		{
			VectorCopy(e->currentOrigin, ort[n]);
			seit[n] = level.time;
		}
		if (level.time - weit[n] > 2500)
		{
			return !sieht;
		}
		// in plain sight he gets twice the time before he comes up behind you
		return level.time - seit[n] > (sieht ? 8000 : 4000);
	}

	void OW_BeglFollow(gentity_t* e, const int slot)
	{
		gentity_t* player = &g_entities[0];
		const int n = e->s.number;
		ow_kadett[n] = true; // the spawner leaves followers alone (no roaming, no recycling)
		ow_begl_slot[n] = slot;
		ow_begl_wait[n] = false;
		ow_role_of[n] = OW_TRUPP;
		ow_next_roam[n] = 0x7fffffff;
		ow_leader_of[n] = 0;
		ow_event_npc[n] = 0;
		if (ow_fix_of[n] >= 0 && ow_fix_of[n] < OW_MAX_FIX)
		{
			ow_fix_weg[ow_fix_of[n]] = true; // v2.37: a figure that joins you is not spawned a second time here
		}
		ow_fix_of[n] = -1;
		ow_hostile_until[n] = 0;
		e->client->leader = player;
		OW_SetTeam(e, TEAM_PLAYER, true);
		e->NPC->scriptFlags &= ~SCF_WALKING;
		static const float dist[5] = { 150.0f, 90.0f, 150.0f, 120.0f, 190.0f };
		e->NPC->followDist = dist[slot >= 0 && slot <= 4 ? slot : 0]; // side by side, not in a row
		e->NPC->behaviorState = e->NPC->defaultBehavior = BS_FOLLOW_LEADER;
		if (e->NPC->tempGoal)
		{
			G_FreeEntity(e->NPC->tempGoal);
			e->NPC->tempGoal = nullptr;
		}
		e->NPC->goalEntity = nullptr;
	}

	const char* OW_BeglArt(const int entnum)
	{
		const int ti = ow_type_of[entnum];
		const int seite = ti >= 0 && ti < ow_num_types ? ow_types[ti].seite : OW_SEITE_KEINE;
		const int syn = ti >= 0 && ti < ow_num_types ? ow_types[ti].syn1 : 0;
		if (syn)
		{
			return va("y%d", syn - 1);
		}
		const char* t = g_entities[entnum].NPC_type ? g_entities[entnum].NPC_type : "";
		switch (seite)
		{
		case OW_SEITE_JEDI: return "j";
		case OW_SEITE_SITH: return "s";
		case OW_SEITE_REPUBLIK: return Q_stristr(t, "clo") || Q_stristr(t, "trooper") ? "k" : "n";
		case OW_SEITE_REBELLEN: return "r";
		case OW_SEITE_IMPERIUM: return "i";
		default: return "n";
		}
	}

	int OW_BeglSeite(const char* art)
	{
		switch (art[0])
		{
		case 'j': return OW_SEITE_JEDI;
		case 's': return OW_SEITE_SITH;
		case 'k': return OW_SEITE_REPUBLIK;
		case 'r': return OW_SEITE_REBELLEN;
		case 'i': return OW_SEITE_IMPERIUM;
		default: return OW_SEITE_BANDE;
		}
	}

	// names for companions who have none (no known characters: Joel's lore rule)
	const char* OW_BeglName(const char* art, const int entnum)
	{
		static const char* jedi[] = { "Jedi-Ritter Kaeden Orr", "Jedi-Ritterin Sela Varn", "Jedi-Ritter Tobin Dral",
			"Jedi-Ritterin Ysanne Korr", "Jedi-Ritter Haldo Venn", "Jedi-Ritterin Mira Solus", "Jedi-Ritter Arcan Teel",
			"Jedi-Ritterin Nyssa Fel" };
		static const char* sith[] = { "Sith-Akolyth Varek", "Sith-Akolythin Kaira", "Sith-Akolyth Dross", "Sith-Akolythin Neyra" };
		static const char* klon[] = { "CT-7719 'Brick'", "CT-4410 'Sparks'", "CT-2286 'Tally'", "CT-9050 'Hook'", "CT-6634 'Grit'" };
		static const char* rebell[] = { "Rebellin Lysa Taren", "Rebell Corwin Dace", "Rebellin Hala Brenn", "Rebell Jory Kast" };
		static const char* sonst[] = { "Vollstrecker Krell", "Vollstreckerin Tasha", "Soeldner Darro", "Soeldnerin Vex" };
		const unsigned h = static_cast<unsigned>(entnum * 2654435761u + level.time);
		switch (art[0])
		{
		case 'j': return jedi[h % 8];
		case 's': return sith[h % 4];
		case 'k': return klon[h % 5];
		case 'r': return rebell[h % 4];
		default: return sonst[h % 4];
		}
	}

	void OW_BeglLeave(const int k, const char* why)
	{
		if (k < 0 || k >= ow_num_begl)
		{
			return;
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (ow_begl_slot[i] && OW_IsOurs(e) && e->fullName && !Q_stricmp(e->fullName, ow_begl[k].name))
			{
				ow_begl_slot[i] = 0;
				ow_kadett[i] = false;
				e->client->leader = nullptr;
				e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
				OW_SendAway(i);
			}
		}
		if (why && why[0])
		{
			OW_Holonetz(va("BEGLEITER: %s %s", ow_begl[k].name, why));
		}
		for (int j = k; j < ow_num_begl - 1; j++)
		{
			ow_begl[j] = ow_begl[j + 1];
		}
		ow_num_begl--;
		OW_BeglSave();
	}

	// map start: the companions arrive with the player
	void OW_BeglThink(gentity_t* player)
	{
		// v2.37b (Joel 9.12.: Magnaguards fehlten nach dem Kartenwechsel): bisher gab es nur EINEN Versuch 3 s nach
		// der Ankunft. Klappte der Platz oder das Erscheinen nicht, blieb der Begleiter auf dieser Karte weg (er ist
		// aber nicht tot und bleibt gespeichert). Jetzt: hoechstens 20 weitere Versuche (alle 3 s), dann Schluss.
		static int begl_retry = 0;
		static bool begl_meldung = false;
		static char begl_hier[OW_BEGL_MAX][48];
		static int begl_n = 0;
		if (!ow_begl_zeit)
		{
			begl_retry = 0;
			begl_meldung = false;
			begl_n = 0;
		}
		const bool erster = !ow_begl_zeit && level.time - ow_level_start > 3000;
		// at most 20 more tries per map (every 3 s), then it stops for good: nothing piles up
		static int begl_versuche = 0;
		if (!ow_begl_zeit)
		{
			begl_versuche = 0;
		}
		const bool nochmal = ow_begl_zeit && level.time >= begl_retry && begl_versuche < 20;
		if (erster || nochmal)
		{
			if (erster)
			{
				ow_begl_zeit = level.time;
			}
			begl_retry = level.time + 3000;
			if (!erster)
			{
				begl_versuche++;
			}
			OW_BeglLoad();
			int got = 0;
			int fehlt = 0;
			char begl_wer[48] = { 0 };
			for (int k = 0; k < ow_num_begl; k++)
			{
				const ow_begl_t& b = ow_begl[k];
				if (b.art[0] == 'c')
				{
					continue; // v2.61: the crew brings itself (g_openworld_crew.inc)
				}
				bool da = false; // already came to this map (alive, fallen or wounded: then not again here)
				for (int j = 0; j < begl_n && !da; j++)
				{
					da = !Q_stricmp(begl_hier[j], b.name);
				}
				for (int n = 1; n < MAX_GENTITIES && !da; n++)
				{
					// recruited right here (or waiting here): already with you
					const gentity_t* x = &g_entities[n];
					da = ow_begl_slot[n] && x->inuse && x->fullName && !Q_stricmp(x->fullName, b.name);
				}
				if (da)
				{
					continue;
				}
				fehlt++;
				if (!OW_NpcExists(b.type))
				{
					continue;
				}
				vec3_t pos;
				if (!OW_GefolgePlatz(player, pos, !erster)) // v2.61: on arrival they simply stand beside him
				{
					continue;
				}
				const int ti = OW_EventType(b.type, false, OW_BeglSeite(b.art));
				if (ti < 0)
				{
					continue;
				}
				ow_spawn_vorrang = true;
				gentity_t* e = OW_SpawnAt(&ow_types[ti], pos, player->client->ps.viewangles[YAW]);
				ow_spawn_vorrang = false;
				if (!e)
				{
					continue;
				}
				e->fullName = G_NewString(b.name);
				OW_BeglFollow(e, k + 1);
				Q_strncpyz(begl_wer, b.name, sizeof begl_wer);
				if (begl_n < OW_BEGL_MAX)
				{
					Q_strncpyz(begl_hier[begl_n++], b.name, sizeof begl_hier[0]);
				}
				got++;
				fehlt--;
			}
			if (got && erster)
			{
				OW_Holonetz(got == 1 ? va("BEGLEITER: %s ist bei dir.", begl_wer) : "BEGLEITER: Deine Gefaehrten sind bei dir.");
			}
			else if (got)
			{
				OW_Holonetz("BEGLEITER: Deine Gefaehrten haben dich eingeholt.");
			}
			if (fehlt > 0 && !begl_meldung && begl_versuche >= 20)
			{
				begl_meldung = true; // a test hint: which one could not appear here, and why
				for (int k = 0; k < ow_num_begl; k++)
				{
					gi.Printf(S_COLOR_YELLOW "[OpenWorld] Begleiter %s (%s): %s\n", ow_begl[k].name, ow_begl[k].type,
						OW_NpcExists(ow_begl[k].type) ? "kein Platz frei oder Erscheinen blockiert" : "Figur nicht installiert");
				}
				OW_Holonetz("BEGLEITER: Hier ist kein Platz fuer deine Gefaehrten. Sie warten am Schiff auf dich.");
			}
		}
		if (level.time < ow_begl_check || !ow_num_begl)
		{
			return;
		}
		ow_begl_check = level.time + 2000;
		// loyalty: a Jedi leaves a fallen master, a Sith a soft one, a syndicate man when you leave his syndicate
		const int moral = gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer;
		const int fk = OW_Fraktion();
		for (int k = ow_num_begl - 1; k >= 0; k--)
		{
			const char* art = ow_begl[k].art;
			if (art[0] == 'c')
			{
				continue; // v2.61: the crew has its own loyalty (g_openworld_crew.inc)
			}
			if (art[0] == 'j' && (moral < -30 || fk == 5 || fk == 6 || fk == 7))
			{
				OW_BeglLeave(k, "verlaesst dich: \"Ich spuere die Dunkelheit in dir. Hier trennen sich unsere Wege.\"");
			}
			else if (art[0] == 's' && (moral > 30 || fk == 3 || fk == 4))
			{
				OW_BeglLeave(k, "verlaesst dich: \"Du bist schwach. Ich diene keinem Schwaechling.\"");
			}
			else if (art[0] == 'y' && OWS_GetWert("syn_mitglied") != atoi(art + 1) + 1)
			{
				OW_BeglLeave(k, "geht: \"Du gehoerst nicht mehr zu uns.\"");
			}
			else if (art[0] == 'k' && fk != 0 && fk != 4 && !OW_Klasse())
			{
				OW_BeglLeave(k, "meldet sich bei seiner Einheit zurueck.");
			}
			else if (ow_aera && ow_aera->integer != 1 && (Q_stristr(ow_begl[k].type, "droid") ||
				Q_stristr(ow_begl[k].type, "magnaguard") || Q_stristr(ow_begl[k].type, "sbd")))
			{
				// v2.40c (Joel: Clone Wars droids kept trying to follow him after Order 66). Lore: after the war the
				// Separatist droid army was shut down by Sidious' order.
				OW_BeglLeave(k, "ist abgeschaltet. Nach dem Ende der Klonkriege wurde die Droidenarmee deaktiviert.");
			}
		}
	}

	int OW_BeglCount(const bool truppe)
	{
		int n = 0;
		for (int k = 0; k < ow_num_begl; k++)
		{
			n += OW_BeglIsTruppe(ow_begl[k].art) == truppe ? 1 : 0;
		}
		return n;
	}

	// a companion fell: badly hurt, he comes back on the next map
	void OW_BeglDied(const int entnum)
	{
		if (!ow_begl_slot[entnum])
		{
			return;
		}
		const gentity_t* e = &g_entities[entnum];
		{
			// v2.30: a soldier of your faction who falls is gone (a new one can be recruited)
			OW_BeglLoad();
			for (int k = 0; k < ow_num_begl; k++)
			{
				if (OW_BeglIsTruppe(ow_begl[k].art) && e->fullName && !Q_stricmp(e->fullName, ow_begl[k].name))
				{
					OW_Holonetz(va("TRUPPE: %s ist gefallen.", ow_begl[k].name));
					for (int j = k; j < ow_num_begl - 1; j++)
					{
						ow_begl[j] = ow_begl[j + 1];
					}
					ow_num_begl--;
					OW_BeglSave();
					ow_begl_slot[entnum] = 0;
					return;
				}
			}
		}
		OW_Holonetz(va("BEGLEITER: %s ist schwer verwundet und zieht sich zurueck. Auf der naechsten Karte ist er wieder bei dir.",
			e->fullName ? e->fullName : "Dein Begleiter"));
		ow_begl_slot[entnum] = 0;
	}

	// class Klon, still a cadet: on Kamino the training squad goes with you (TCW "Cadets": you learn as a team)
	int ow_kadetten_zeit = 0; // when the squad was called (0 = not yet on this map)

	bool ow_klon_start_done = false;

	void OW_KadettenThink(gentity_t* player)
	{
		// a new clone starts as a cadet: the training on Kamino goes into the quest log by itself
		if (!ow_klon_start_done && level.time - ow_level_start > 6000)
		{
			ow_klon_start_done = true;
			if (OW_Klasse() && (!ow_aera || ow_aera->integer == 1) && OWQ_Check("klon1", "offen"))
			{
				OWQ_Command("klon1", "1", "");
				OW_Holonetz("KADETT: Deine Ausbildung beginnt. Melde dich bei Meisterin Shaak Ti in Tipoca City auf Kamino (Sternkarte, Mehr Planeten).");
			}
		}
		if (ow_kadetten_zeit || level.time - ow_level_start < 4000 || !OW_Klasse() || OW_Legion() > 0 ||
			(ow_aera && ow_aera->integer != 1) ||
			(Q_stricmp(level.mapname, "the_citadel") && Q_stricmp(level.mapname, "duel_kamino")))
		{
			return;
		}
		ow_kadetten_zeit = level.time;
		// Joel's cadet pack (Zclonetrainees.pk3), else phase 1 clones
		static const char* namen[3] = { "Kadett Hevy", "Kadett Cutup", "Kadett Droidbait" };
		static const char* typen[3] = { "Domino", "Bravo", "Joker" };
		int got = 0;
		for (int k = 0; k < 3; k++)
		{
			const char* t = OW_NpcExists(typen[k]) ? typen[k] : OW_NpcExists("Domino") ? "Domino" : "md_clo_ep2";
			vec3_t pos;
			if (!OW_GefolgePlatz(player, pos, false)) // v2.61
			{
				continue;
			}
			const int ti = OW_EventType(t, false, OW_SEITE_REPUBLIK);
			if (ti < 0)
			{
				continue;
			}
			gentity_t* e = OW_SpawnAt(&ow_types[ti], pos, player->client->ps.viewangles[YAW]);
			if (!e)
			{
				continue;
			}
			const int n = e->s.number;
			ow_kadett[n] = true;
			ow_role_of[n] = OW_TRUPP;
			ow_next_roam[n] = 0x7fffffff;
			ow_leader_of[n] = 0; // the player leads
			e->client->leader = player;
			OW_SetTeam(e, TEAM_PLAYER, true);
			e->NPC->scriptFlags &= ~SCF_WALKING;
			e->NPC->behaviorState = e->NPC->defaultBehavior = BS_FOLLOW_LEADER;
			e->fullName = G_NewString(namen[k]);
			got++;
		}
		if (got)
		{
			OW_Holonetz("KAMINO: Dein Kadetten-Trupp ist bei dir. Ihr besteht die Ausbildung nur zusammen.");
		}
	}

	// v2.32: entity of a named figure on this map (-1 if none or dead)
	int OW_FixEnt(const char* name)
	{
		for (int i = 0; i < ow_num_fix; i++)
		{
			const int n = ow_fix[i].ent;
			if (n >= MAX_CLIENTS && n < MAX_GENTITIES && !Q_stricmp(ow_fix[i].name, name) && g_entities[n].inuse &&
				g_entities[n].health > 0)
			{
				return n;
			}
		}
		return -1;
	}

	// v2.34: the player killed NPC i. A citizen spreads fear; a Jedi who came to help leaves a trail in the Force.
	void OW_AngstTod(const int i)
	{
		const int fk = OW_Fraktion();
		const bool dunkel = fk == 1 || fk == 5 || fk == 6; // Imperium, Sith, Inquisitorius (Joel 9.12.)
		if (ow_helfer[i])
		{
			ow_helfer[i] = false;
			if (dunkel)
			{
				OWQ_SpurAdd(level.mapname, 30);
			}
			if (g_entities[i].client && g_entities[i].client->ps.weapon == WP_SABER)
			{
				OWS_AddDing("Lichtschwert_eines_Jedi", 1);
				OW_Holonetz("JAGD: Der Jedi, der den Leuten helfen wollte, ist gefallen. Du nimmst sein Lichtschwert an dich (Trophaee).");
			}
			return;
		}
		if (ow_role_of[i] != OW_BUERGER || !dunkel)
		{
			return;
		}
		ow_angst = ow_angst + 20 > 100 ? 100 : ow_angst + 20;
		if (ow_angst >= 60 && !ow_angst_helfer && !ow_angst_ruf_zeit)
		{
			ow_angst_ruf_zeit = level.time;
			OW_Holonetz("ANGST: Schreie hallen durch die Strassen. Irgendwo hat jemand sie gehoert... und kommt, um zu helfen.");
		}
		if (ow_angst >= 100 && !ow_angst_flucht)
		{
			ow_angst_flucht = true;
			OW_Holonetz("ANGST: Die Leute fliehen vor dir. Hier wird dir heute niemand mehr etwas erzaehlen.");
		}
	}

	// v2.34: some seconds after the cries the helpers come: Jedi help where they can (Klonkriege: Jedi of the Order,
	// after Order 66: survivors, Imperium: a Jedi with Rebels)
	void OW_AngstThink(const gentity_t* player)
	{
		if (!ow_angst_ruf_zeit || ow_angst_helfer || level.time - ow_angst_ruf_zeit < 9000)
		{
			return;
		}
		ow_angst_helfer = true;
		const int era = OW_EraBit();
		const char* jedi = "md_jed1|md_jed2|md_jed3|md_jed4|md_jed5|md_jed6|md_jed8|md_jed9|md_jed10|md_jed11|md_jed13|"
			"md_jed15|md_jedi_warrior|md_jediknight2_jt|md_jediveteran2_jt";
		ow_last_trupp_n = 0;
		OW_SpawnTrupp(player, jedi, era == 1 ? 2 : 1, OW_SEITE_JEDI);
		for (int k = 0; k < ow_last_trupp_n; k++)
		{
			ow_helfer[ow_last_trupp[k]->s.number] = true;
		}
		if (era == 4)
		{
			ow_last_trupp_n = 0;
			OW_SpawnTrupp(player, "rebel2|rebel", 2, OW_SEITE_REBELLEN);
			for (int k = 0; k < ow_last_trupp_n; k++)
			{
				ow_helfer[ow_last_trupp[k]->s.number] = true;
			}
		}
		OW_Holonetz(era == 1 ? "ANGST: Zwei Jedi des Ordens stellen sich vor die Leute. \"Das endet hier.\""
			: era == 2 ? "ANGST: Ein Jedi wirft seine Tarnung ab, um die Leute zu schuetzen. Er hat Order 66 ueberlebt."
			: "ANGST: Ein Jedi und zwei Rebellen stellen sich dir in den Weg. \"Lauft! Wir halten ihn auf!\"");
	}

	// v2.32 (Joel 9.12.): Palpatine does not fight to the death in the open world. Hurt badly, he withdraws.
	void OW_PalpRueckzug(const char* name)
	{
		const int n = OW_FixEnt(name);
		if (n < 0 || ow_kaiser_weg)
		{
			return;
		}
		gentity_t* e = &g_entities[n];
		if (e->health >= e->max_health * 70 / 100)
		{
			return;
		}
		ow_kaiser_weg = true;
		OW_SetTeam(e, TEAM_NEUTRAL, false);
		G_ClearEnemy(e);
		OW_SendAway(n);
		OW_Holonetz(!Q_stricmp(name, "kanzler")
			? "CORUSCANT: \"Wachen!\" Der Kanzler zieht sich hinter seine Rotgardisten zurueck. Das wird Folgen haben."
			: "CORUSCANT: (Ein kaltes Laecheln.) \"Ihr seid nicht der Erste, der es versucht.\" Der Imperator verschwindet in seinem Shuttle.");
	}

	// v2.32 surprise: an exiled Jedi walks up to the Emperor. The guards step aside, because he WANTS to see him.
	void OW_KaiserThink(const gentity_t* player)
	{
		// the nemesis who gave up waits for the player's decision
		if (ow_nem_kapitul >= 0)
		{
			const gentity_t* k = &g_entities[ow_nem_kapitul];
			if (OW_IsOurs(k) && k->health > 0)
			{
				OW_HoldNpc(ow_nem_kapitul);
			}
			else
			{
				ow_nem_kapitul = -1;
			}
		}
		OW_PalpRueckzug("kanzler");
		OW_PalpRueckzug("kaiser");
		OW_AngstThink(player);
		const int szene = OWS_GetWert("kaiser_szene");
		if (!ow_kaiser_checked && OW_Fraktion() == 3 && szene != 2 && szene != 4)
		{
			const int k = OW_FixEnt("kaiser");
			if (k >= 0 && Distance(player->currentOrigin, g_entities[k].currentOrigin) < 1600.0f)
			{
				ow_kaiser_checked = true;
				ow_kaiser_ruhe = true;
				OW_Holonetz("CORUSCANT: Die Rotgardisten senken ihre Lanzen und treten zur Seite. Eine Stimme in deinem Kopf, alt und "
					"freundlich: \"Komm naeher, junger Jedi. Ich habe lange auf dich gewartet.\"");
			}
		}
		// Vader's duel: at 35 % he breaks it off (a legend never dies here)
		if (ow_kaiser_vader >= 0)
		{
			gentity_t* v = &g_entities[ow_kaiser_vader];
			if (!v->inuse || !v->client)
			{
				ow_kaiser_vader = -1;
				return;
			}
			if (v->health > 0 && v->health > v->max_health * 35 / 100)
			{
				return;
			}
			const int n = ow_kaiser_vader;
			ow_kaiser_vader = -1;
			OWS_PutWert("kaiser_szene", 4);
			OW_RufWortAdd("jedi", 25);
			OW_RufWortAdd("exil", 25);
			int m = gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer + 10;
			gi.cvar_set("ow_moral", va("%d", m > 100 ? 100 : m));
			OW_FahndungDialog(150);
			OWS_AddDing("Vaders_Umhangfetzen", 1);
			if (v->health > 0)
			{
				ow_event_npc[n] = 0;
				ow_hostile_until[n] = 0;
				OW_SetTeam(v, TEAM_NEUTRAL, false);
				G_ClearEnemy(v);
				OW_SendAway(n);
				OW_Holonetz("CORUSCANT: Vader taumelt zurueck. Sein Atem rasselt. \"Das ist... noch nicht vorbei.\" Er zieht sich zurueck. "
					"Du hast Darth Vader standgehalten. Im ganzen Untergrund fluestern die Ueberlebenden deinen Namen. (+25 Ruf bei den Jedi, Fahndung steigt)");
			}
			else
			{
				OW_Holonetz("CORUSCANT: Vader sinkt auf ein Knie. Dann erhebt er sich wieder und zieht sich zurueck. Doch heute hat ein Jedi "
					"standgehalten. (+25 Ruf bei den Jedi, Fahndung steigt)");
			}
		}
	}

	// the Vader of the surprise: spawned close, much stronger than a wanted-level Vader
	int OW_KaiserVader(const gentity_t* player)
	{
		const char* typ = OW_NpcExists("md_vader_ep3") ? "md_vader_ep3" : "md_vader";
		bool vorher[MAX_GENTITIES];
		for (int i = 0; i < globals.num_entities; i++)
		{
			vorher[i] = g_entities[i].inuse;
		}
		ow_event_near = true;
		const int got = OW_EventAttack(player, typ, 1, false, 4);
		ow_event_near = false;
		if (got <= 0)
		{
			return -1;
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (e->inuse && !vorher[i] && e->client && e->NPC_type && Q_stristr(e->NPC_type, "vader"))
			{
				e->health = e->max_health = 2000;
				e->client->ps.stats[STAT_HEALTH] = e->client->ps.stats[STAT_MAX_HEALTH] = 2000;
				e->flags |= FL_UNDYING; // lore: Vader does not die here. At 35 % he breaks the duel off.
				return i;
			}
		}
		return -1;
	}

	void OW_EventThink(const gentity_t* player)
	{
		OW_KadettenThink(const_cast<gentity_t*>(player));
		const bool ruhe = OWL_Ruhe() || OWR_Ruhe(); // v2.41 mission calm, v2.52 + the director (story first, then 75 s quiet)
		if (!ruhe)
		{
			OW_KopfgeldJaeger(player);
		}
		OW_FahndungThink(player);
		if (!ruhe)
		{
			OW_NemesisThink(player);
		}
		OW_KaiserThink(player);
		OW_SynThink(player);
		// reward for an event fight: paid when all attackers / enemies of the event are gone
		if (ow_event_pay > 0)
		{
			bool left = false;
			for (int i = MAX_CLIENTS; i < globals.num_entities && !left; i++)
			{
				left = ow_event_npc[i] == 1 && OW_IsOurs(&g_entities[i]) && g_entities[i].health > 0;
			}
			if (!left)
			{
				gi.cvar_set("ow_credits", va("%d", gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer + ow_event_pay));
				OW_Holonetz(va("HOLONETZ: Danke fuer dein Eingreifen. Belohnung: %d Credits.", ow_event_pay));
				ow_event_pay = 0;
			}
		}
		if (!ow_event_time || level.time < ow_event_time)
		{
			return;
		}
		if (ruhe)
		{
			ow_event_time = level.time + 20000; // v2.41: the random event waits until the mission is over
			return;
		}
		ow_event_time = 0;
		if (!ow_ereignis || Q_irand(1, 100) > ow_ereignis->integer || !Q_stricmp(level.mapname, "duel_jabba"))
		{
			return;
		}
		const bool wueste = !Q_stricmp(level.mapname, "tatooine_rpg") || !Q_stricmp(level.mapname, "duel_tatooine_outpost");
		const int rang = OWB_GildenRang();
		bool fight = false;
		for (int k = 0; k < ow_num_kampfe; k++)
		{
			fight = fight || (ow_kampfe[k].b >= 0 && OW_TypeAvailable(ow_kampfe[k].a) && OW_TypeAvailable(ow_kampfe[k].b));
		}
		int rivals[16], nr = 0;
		for (int r = 0; r < static_cast<int>(sizeof ow_rivalen / sizeof ow_rivalen[0]); r++)
		{
			if (OW_RivalFree(ow_rivalen[r]))
			{
				rivals[nr++] = r;
			}
		}
		// weights: 0 fight, 1 rival, 2 wanted person, 3 Tusken raid
		// the informant of the hideout finds more wanted people
		int w[4] = { fight ? 3 : 0, rang >= 1 && nr ? 1 + rang / 2 : 0, OWS_GetWert("v_informant") > 0 ? 7 : 3, wueste ? 2 : 0 };
		int total = w[0] + w[1] + w[2] + w[3];
		int pick = -1;
		for (int r = Q_irand(1, total), k = 0; k < 4 && total > 0; k++)
		{
			r -= w[k];
			if (r <= 0)
			{
				pick = k;
				break;
			}
		}
		if (pick == 0 && OW_SpawnKampf(player, true))
		{
			ow_event_reward = 30;
			for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
			{
				if (ow_kampf_id[i] == ow_kampf_counter && ow_kampf_side[i] == 2 && OW_IsOurs(&g_entities[i]))
				{
					ow_event_npc[i] = 1;
				}
			}
			OW_Holonetz(va("HOLONETZ: Schusswechsel, etwa %d m von dir: %s gegen %s. Wer eingreift, wird belohnt.",
				static_cast<int>(ow_kampf_weit / 40.0f + 0.5f), OW_SeiteText(ow_types[ow_last_pick_a].seite),
				OW_SeiteText(ow_types[ow_last_pick_b].seite)));
		}
		else if (pick == 1)
		{
			// the nemesis: always the same hunter until he is caught or dead
			int ri = rivals[Q_irand(0, nr - 1)];
			const int nem = OWS_GetWert("nemesis") - 1;
			for (int k = 0; k < nr; k++)
			{
				ri = rivals[k] == nem ? nem : ri;
			}
			OW_NemesisKommt(player, ri);
		}
		else if (pick == 2)
		{
			if (const char* t = OWB_Spontan())
			{
				OW_Holonetz(va("HOLONETZ: %s", t));
			}
		}
		else if (pick == 3)
		{
			ow_event_reward = 25;
			if (OW_EventAttack(player, "md_tus1_tc", Q_irand(3, 4), false, 1) > 0)
			{
				OW_Holonetz("HOLONETZ: Tusken-Raeuber ueberfallen Reisende ganz in der Naehe. Die Siedler zahlen fuer jeden Tusken, den du vertreibst.");
			}
		}
	}
}

// ----------------------------------------------------------------------
// Called from G_InitGame after the map's entities are spawned
// ----------------------------------------------------------------------
void OW_Init()
{
	extern void OW_DialogInit();
	OW_DialogInit();
	ow_aktiv = gi.cvar("ow_aktiv", "1", CVAR_ARCHIVE);
	ow_max = gi.cvar("ow_max", "0", CVAR_ARCHIVE);
	ow_respawn = gi.cvar("ow_respawn", "20", CVAR_ARCHIVE);
	ow_debug = gi.cvar("ow_debug", "0", 0);
	ow_aera = gi.cvar("ow_aera", "1", CVAR_ARCHIVE);
	gi.cvar("ow_klasse", "0", CVAR_ARCHIVE); // star map: class (1 = Klon)
	gi.cvar("ow_legion", "1", CVAR_ARCHIVE); // star map: legion of a promoted clone
	ow_md_team = gi.cvar("ui_char_team_select", "0", CVAR_ARCHIVE);
	ow_spieler_done = false;
	ow_spieler_ersatz = false;
	memset(ow_menu_swapped, 0, sizeof ow_menu_swapped);
	ow_auto_orte = gi.cvar("ow_raeume", "4", CVAR_ARCHIVE);
	ow_gruppen = gi.cvar("ow_gruppen", "40", CVAR_ARCHIVE);
	ow_seite = gi.cvar("ow_seite", "0", CVAR_ARCHIVE);
	{
		// v2.28: small minimap (Movie Duels' own radar) top right, on unless ow_minimap 0
		const cvar_t* mm = gi.cvar("ow_minimap", "1", CVAR_ARCHIVE);
		gi.cvar_set("cg_drawRadar", mm->integer ? "1" : "0");
	}
	ow_begegnung = gi.cvar("ow_begegnung", "60", CVAR_ARCHIVE);
	ow_ereignis = gi.cvar("ow_ereignis", "60", CVAR_ARCHIVE);
	ow_moral_cv = gi.cvar("ow_moral", "0", CVAR_ARCHIVE); // percent of citizen spawns that become a standing group // how many indoor rooms get filled by themselves // 1 = Klonkriege, 2 = Imperium (original trilogy)

	ow_num_types = 0;
	memset(ow_types, 0, sizeof ow_types); // v2.52: every new field starts at 0 (clan)
	ow_num_spots = 0;
	ow_nur_wachen = false;
	ow_ruhig = false;
	ow_list_max = 12;
	ow_num_fix = 0;
	ow_fix_placed = false;
	memset(ow_fix_sicht_seit, 0, sizeof ow_fix_sicht_seit); // v2.40c
	OWL_Reset(); // v2.39
	OWES_Reset(); // v2.57
	OWZ_Reset(); // v2.42
	ow_num_sperren = 0;
	ow_num_entferne = 0;
	ow_fz_haufen = 0;
	ow_hartmax = 0;
	OWWA_Reset(); // v2.62b
	ow_next_entferne = 0;
	memset(ow_alarm, 0, sizeof ow_alarm);
	memset(ow_hostile_until, 0, sizeof ow_hostile_until);
	memset(ow_leaving, 0, sizeof ow_leaving);
	memset(ow_talk_until, 0, sizeof ow_talk_until);
	for (auto& f : ow_fix_of)
	{
		f = -1;
	}
	ow_level_start = level.time;
	ow_next_think = level.time + 3000;
	ow_next_spawn = level.time + 3000;
	memset(ow_dead_seen, 0, sizeof ow_dead_seen);
	ow_num_deaths = 0;
	OWV_Reset(); // v2.38 interrogation state belongs to this map
	memset(ow_next_roam, 0, sizeof ow_next_roam);
	memset(ow_kampf_side, 0, sizeof ow_kampf_side);
	memset(ow_kampf_id, 0, sizeof ow_kampf_id);
	memset(ow_event_npc, 0, sizeof ow_event_npc);
	memset(ow_looted, 0, sizeof ow_looted);
	memset(ow_player_hurt, 0, sizeof ow_player_hurt);
	// a journey cools things down by one star
	ow_fahndung = OWS_GetWert("fahndung") - 100;
	ow_fahndung = ow_fahndung < 0 ? 0 : ow_fahndung;
	ow_fahndung_sterne = OW_Sterne();
	ow_law_seen = 0;
	ow_next_decay = level.time + 1000;
	ow_next_verfolger = level.time + 40000;
	ow_jaeger_kam = ow_inquisitor_kam = false;
	ow_belagerung = false;
	ow_jaeger_zeit = level.time + 25000;
	ow_jaeger_warn = false;
	memset(ow_kadett, 0, sizeof ow_kadett);
	ow_kadetten_zeit = 0;
	ow_spur_n = 0;
	memset(ow_begl_slot, 0, sizeof ow_begl_slot);
	memset(ow_begl_wait, 0, sizeof ow_begl_wait);
	ow_begl_zeit = 0;
	ow_begl_check = 0;
	memset(ow_seen_at, 0, sizeof ow_seen_at);
	memset(ow_fehde_until, 0, sizeof ow_fehde_until);
	memset(ow_seen_next, 0, sizeof ow_seen_next);
	memset(ow_begl_fix_next, 0, sizeof ow_begl_fix_next);
	memset(ow_lotse_next, 0, sizeof ow_lotse_next);
	memset(ow_hop_next, 0, sizeof ow_hop_next);
	memset(ow_form_next, 0, sizeof ow_form_next);
	memset(ow_leash_next, 0, sizeof ow_leash_next);
	ow_klon_start_done = false;
	ow_nemesis_ent = -1;
	ow_nem_any = -1;
	ow_nem_kapitul = -1;
	ow_nem_mod = 0;
	ow_kaiser_ruhe = false;
	ow_kaiser_checked = false;
	ow_angst = 0;
	ow_angst_ruf_zeit = 0;
	ow_angst_helfer = false;
	ow_angst_flucht = false;
	memset(ow_helfer, 0, sizeof ow_helfer);
	ow_kaiser_vader = -1;
	ow_kaiser_weg = false;
	ow_num_legend = 0;
	ow_vader_kam = false;
	ow_star_lock = 0;
	memset(ow_gun_of, 0, sizeof ow_gun_of);
	memset(ow_step_until, 0, sizeof ow_step_until);
	memset(ow_wege, 0, sizeof ow_wege);
	memset(ow_weg_of, -1, sizeof ow_weg_of);
	memset(ow_next_geste, 0, sizeof ow_next_geste);
	memset(ow_szene_until, 0, sizeof ow_szene_until);
	memset(ow_szene_rolle, 0, sizeof ow_szene_rolle);
	ow_weg_cur = 0;
	ow_next_weg_assign = 0;
	ow_next_szene = level.time + Q_irand(60000, 120000);
	memset(ow_corpse_kopf, 0, sizeof ow_corpse_kopf);
	ow_event_pay = 0;
	ow_event_time = level.time + Q_irand(15000, 30000);
	ow_num_kampfe = 0;
	ow_num_kampfplatz = -1; // v2.59
	ow_kampf_counter = 0;
	ow_next_kampf = level.time + 25000;
	ow_next_side_check = 0;
	ow_last_side = -1;
	for (auto& l : ow_leader_of)
	{
		l = -1;
	}
	for (auto& o : ow_ort_of)
	{
		o = -1;
	}
	for (auto& t : ow_type_of)
	{
		t = -1;
	}
	for (auto& r : ow_role_of)
	{
		r = OW_BUERGER;
	}

	if (!ow_aktiv->integer)
	{
		return;
	}

	// only maps with their own list get life (duel maps stay as they are)
	ow_num_orte = 0;
	ow_total_weight = 0;
	OWH_InfoAlle(); // v2.36 star map hero places
	OWQ_Init(); // saved progress + quests.txt; the quest figures of this map become fixed NPCs
	OWG_MapInit(); // v2.46: the holding block (only on its map, only while in custody)
	OWSch_MapInit(); // v2.47: the apprentice comes along if she was with you
	OWMP_MapInit(); // v2.51: a trial map (alone)
	OWGR_MapInit(); // v2.61: a tomb (alone)
	OWCR_MapInit(); // v2.61: the crew
	OWRL_MapInit(); // v2.64: a life for every role
	OWLA_MapInit(); // v2.65: shops, services, things
	OWGD_MapInit(); // v2.63: characters, thoughts
	OWF_MapInit(); // v2.49: arrival title after a hyperspace jump, first steps of a new hero
	OWC_MapInit(); // v2.59: the doctor, if he wakes up here
	OWI_MapInit(); // v2.60: the fortress of the Inquisitors
	OWRS_MapInit(); // v2.62: Venator, space battle, Moff
	OWX_MapInit(); // Projekt Schwarzer Stern: its map, or its people on the other maps
	OWFU_MapInit(); // v2.66: calls and news
	OWRB_MapInit(); // v2.66: a flight
	OWBE_MapInit(); // v2.66: the prisoner
	OW_NpcListeSchreiben(false); // v2.47: openworld/npc_liste.txt once
	for (int& st : ow_syn_start_early)
	{
		st = -1;
	}
	ow_syn_herr = -1;
	ow_syn_banner = ow_syn_eintreiber = 0;
	OW_SynZerfall();
	OW_SynSternkarte();
	const char* rh_liste = OWRH_ListeDatei(); // v2.55: at the spaceport of a journey the port's own population
	const char* hq_liste = rh_liste[0] ? "" : OWES_ListeDatei(); // v2.58: headquarters of the Pykes, wherever Joel puts it
	if (!OW_LoadListFile(rh_liste[0] ? rh_liste : hq_liste[0] ? hq_liste : va("openworld/%s.txt", level.mapname)))
	{
		OW_SynSetup(); // story can move a syndicate onto a map without a list: no people, but the value counts
		return;
	}
	if (!rh_liste[0] && !hq_liste[0])
	{
		OW_LoadListFile(va("openworld/zivil/%s.txt", level.mapname)); // civilians pack (own pk3): more faces for this map
	}
	OWFU_Figuren(); // v2.66: a legend somebody has seen here
	OWRH_Figuren(); // v2.55 check-in, security, wardrobe (before the saved places: ow_platz moves them)
	OW_LoadListFile(OW_OrteFile()); // places Joel marked in game with ow_hier (only "ort" lines)
	OW_LoadListFile(OW_PlaetzeFile()); // fixed NPCs and figure places set in game with ow_platz
	OW_LoadListFile(va("openworld/%s_wege.txt", level.mapname)); // walking routes set in game with ow_weg
	for (int i = 0; i < ow_num_orte; i++)
	{
		OW_BuildOrtSpots(ow_orte[i]);
	}

	OW_SynSetup();
	for (int i = 0; i < ow_num_types; i++)
	{
		// "npc A|B": the first type that exists in the installed NPC files (B is the fallback without the pack)
		if (strchr(ow_types[i].name, '|'))
		{
			char alts[64];
			Q_strncpyz(alts, ow_types[i].name, sizeof alts);
			const char* pick = nullptr;
			char* last = nullptr;
			for (char* t = strtok(alts, "|"); t; t = strtok(nullptr, "|"))
			{
				last = t;
				if (!pick && OW_NpcExists(t))
				{
					pick = t;
				}
			}
			Q_strncpyz(ow_types[i].name, pick ? pick : last ? last : ow_types[i].name, sizeof ow_types[i].name);
		}
		NPC_PrecacheByClassName(ow_types[i].name);
	}

	OW_CollectSpots();
	ow_karte_wann = level.time + 6000; // v2.56: record the map once it stands
	OW_CollectPosts();
	OW_Debug("%d Wachposten an Tueren gefunden", ow_num_posts);
	if (ow_auto_orte->integer > 0)
	{
		OW_AutoOrte(ow_auto_orte->integer);
	}
	OWES_MapInit(); // v2.57: before the crowd, so that every scene gets its place
	OWLE_MapInit(); // v2.63: after the scenes (the table on the ship is one of them)
	int open_spots = 0;
	for (int i = 0; i < ow_num_spots; i++)
	{
		if (ow_spot_open[i] >= 5)
		{
			open_spots++;
		}
	}
	OW_Debug("%d von %d Plaetzen sind offene Strassen/Plaetze", open_spots, ow_num_spots);
	gi.Printf("[OpenWorld] %s: %d NPC-Typen, %d Plaetze, max %d, %d belebte Orte, Aera %s\n", level.mapname,
		ow_num_types, ow_num_spots, OW_WantedCount(), ow_num_orte, ow_aera->integer == 2 ? "Imperium" : ow_aera->integer == 3 ? "Klonkriege nach Order 66" : "Klonkriege");
}

// ----------------------------------------------------------------------
// Called every frame from G_RunFrame
// ----------------------------------------------------------------------
// The open world keeps the player on TEAM_PLAYER. If he chose team "enemy" (dark side) in the Movie Duels menu,
// NPCs that are not ours (spawned from the Movie Duels menu or placed by the map) take that same menu team.
// Mirror them so they stay friends/foes exactly as in plain Movie Duels: enemy <-> player.
// Joel: all Empire people are one camp: stormtroopers never attack inquisitors, purge troopers, Vader, officers.
static bool OW_IsEmpire(const gentity_t* e)
{
	const int era = ow_aera ? ow_aera->integer : 1;
	const int n = e->s.number;
	if (OW_IsOurs(e) && ow_type_of[n] >= 0)
	{
		const int s = ow_types[ow_type_of[n]].seite;
		if (s == OW_SEITE_IMPERIUM || (s == OW_SEITE_REPUBLIK && era == 3))
		{
			return true;
		}
	}
	if (!e->NPC_type)
	{
		return false;
	}
	char t[64];
	Q_strncpyz(t, e->NPC_type, sizeof t);
	Q_strlwr(t);
	static const char* keys[] = { "inquisitor", "sister", "brother", "purge", "vader", "storm", "stofficer", "stcommander",
		"stshock", "scouttrooper", "snowtrooper", "deathtrooper", "shoretrooper", "tanktrooper", "imperial", "impofficer",
		"impcommander", "impworker", "501st_st", "royalguard", "shadowguard", "royalcombat", "evotrooper", "shadowclone", "shadowtrooper", "md_ani_sith",
		"md_barriss_inq" };
	for (const char* k : keys)
	{
		if (strstr(t, k))
		{
			return true;
		}
	}
	const size_t len = strlen(t);
	if (!strcmp(t, "md_reva") || (len > 3 && !strcmp(t + len - 3, "_ts")))
	{
		return true; // Third Sister (not Revan), Triton Squad
	}
	// Joel's MatGaunt stormtrooper models: ST, ST_shock, ST_sandtrooper, ST_Officer
	return !Q_stricmp(t, "st") || !Q_stricmpn(t, "st_", 3);
}

// which camp an NPC belongs to, for "never fight each other": 1 = Empire, 2 = Republic (Clone Wars), 0 = none
static int OW_CampOf(const gentity_t* e)
{
	const int era = ow_aera ? ow_aera->integer : 1;
	const int n = e->s.number;
	if (OW_IsOurs(e) && ow_type_of[n] >= 0)
	{
		const int s = ow_types[ow_type_of[n]].seite;
		if (s == OW_SEITE_IMPERIUM || (s == OW_SEITE_REPUBLIK && era == 3))
		{
			return 1;
		}
		if (era == 1 && (s == OW_SEITE_REPUBLIK || s == OW_SEITE_JEDI))
		{
			return 2;
		}
	}
	if (OW_IsEmpire(e))
	{
		return 1;
	}
	if (e->NPC_type && !Q_stricmpn(e->NPC_type, "md_clo", 6))
	{
		return era == 3 ? 1 : era == 1 ? 2 : 0;
	}
	if (era == 1 && e->client && e->client->NPC_class != CLASS_STORMTROOPER && e->client->ps.stats[STAT_WEAPONS] & 1 << WP_SABER &&
		e->client->ps.saber[0].blade[0].color != SABER_RED)
	{
		return 2; // a Jedi in the Clone Wars fights with the clones, not against them
	}
	return 0;
}

// true = these two must not fight each other (called from G_ValidEnemy / G_SetEnemy)
bool OW_SameCamp(const gentity_t* a, const gentity_t* b)
{
	if (!ow_aktiv || !ow_aktiv->integer || !a || !b || !a->client || !b->client || !a->NPC || !b->NPC ||
		a->s.number < MAX_CLIENTS || b->s.number < MAX_CLIENTS)
	{
		return false;
	}
	// v2.62b (Joel: Ila waited, ran into his duel all the same and the whole fortress turned on him): "warten" only
	// stopped her feet, she still looked for enemies. A companion who holds still takes nobody as an enemy, and nobody him
	if (OW_CrewStill(a->s.number) || OW_CrewStill(b->s.number))
	{
		return true;
	}
	const int ca = OW_CampOf(a);
	return ca && ca == OW_CampOf(b);
}

// name of the secret 6th star for the HUD
const char* OW_GeheimStern()
{
	return "VADER";
}

// camp of an NPC that is not ours (spawned from the Movie Duels menu or placed by the map): 0 = unknown
static int OW_ForeignCamp(const gentity_t* e)
{
	if (OW_IsEmpire(e))
	{
		return OW_SEITE_IMPERIUM;
	}
	if (e->NPC_type && !Q_stricmpn(e->NPC_type, "md_clo", 6))
	{
		return OW_SEITE_REPUBLIK; // clones: Republic, after Order 66 they count as Empire (OW_Relation)
	}
	const playerState_t& ps = e->client->ps;
	if (ps.weapon == WP_SABER || ps.stats[STAT_WEAPONS] & 1 << WP_SABER)
	{
		return ps.saber[0].blade[0].color == SABER_RED ? OW_SEITE_SITH : OW_SEITE_JEDI;
	}
	return 0;
}

int ow_foreign_key[MAX_GENTITIES];   // what we last decided for this NPC (side and menu team), 0 = not yet
int ow_foreign_angry[MAX_GENTITIES]; // until then this NPC fights the player because he attacked it

// The open world keeps the player on TEAM_PLAYER. NPCs that are not ours (menu or map) follow the same rules as ours:
// Empire, Jedi, Sith and clones are friends of the player's side and enemies of the other side.
// Others keep the Movie Duels menu team: if the player chose "enemy" there, their teams are mirrored.
static void OW_ForeignTeams(const int player_side)
{
	if (level.time < 2000)
	{
		memset(ow_foreign_key, 0, sizeof ow_foreign_key);
		memset(ow_foreign_angry, 0, sizeof ow_foreign_angry);
	}
	const bool mirror = ow_md_team && ow_md_team->integer == 2;
	const gentity_t* pl = &g_entities[0];
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		gentity_t* e = &g_entities[i];
		if (!e->inuse || !e->client || !e->NPC || e->health <= 0 || OW_HoloIs(i))
		{
			ow_menu_swapped[i] = false;
			ow_foreign_key[i] = 0;
			ow_foreign_angry[i] = 0;
			continue;
		}
		if (OW_IsOurs(e))
		{
			continue;
		}
		team_t& pt = e->client->playerTeam;
		if (OW_PalpFrieden(e) && ow_foreign_angry[i] <= level.time)
		{
			// v2.32: Palpatine in the Clone Wars is nobody's enemy (he plays every side)
			if (pt != TEAM_NEUTRAL)
			{
				pt = TEAM_NEUTRAL;
				e->client->enemyTeam = TEAM_NEUTRAL;
			}
			if (e->enemy == pl)
			{
				G_ClearEnemy(e);
			}
			continue;
		}
		if (pt != TEAM_ENEMY && pt != TEAM_PLAYER)
		{
			continue;
		}
		if (ow_foreign_angry[i] > level.time)
		{
			if (pt != TEAM_ENEMY)
			{
				OW_SetTeam(e, TEAM_ENEMY, true);
			}
			continue;
		}
		const int key = 1 + player_side * 2 + (mirror ? 1 : 0);
		if (ow_foreign_key[i] == key)
		{
			continue;
		}
		ow_foreign_key[i] = key;
		const int camp = OW_ForeignCamp(e);
		const int rel = camp ? OW_Relation(camp, player_side) : 0;
		team_t want = pt;
		if (rel > 0)
		{
			want = TEAM_PLAYER;
		}
		else if (rel < 0)
		{
			want = TEAM_ENEMY;
		}
		else if (ow_menu_swapped[i] != mirror)
		{
			want = pt == TEAM_ENEMY ? TEAM_PLAYER : TEAM_ENEMY;
			ow_menu_swapped[i] = mirror;
		}
		if (want != pt)
		{
			pt = want;
			e->client->enemyTeam = want == TEAM_PLAYER ? TEAM_ENEMY : TEAM_PLAYER;
			if (want == TEAM_ENEMY)
			{
				e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
			}
			if (e->enemy && e->enemy->client && e->enemy->client->playerTeam == want)
			{
				G_ClearEnemy(e); // was fighting a new friend
			}
			if (e->enemy == pl && want == TEAM_PLAYER)
			{
				G_ClearEnemy(e);
			}
		}
	}
}

// Called by the game when the player keeps hitting an ally. In the open world this never means "mission failed":
// the NPC (and for our NPCs his faction) simply turns on the player.
bool OW_AllyTurns(gentity_t* self)
{
	if (!ow_aktiv || !ow_aktiv->integer || !self || self->s.number < MAX_CLIENTS)
	{
		return false;
	}
	const int n = self->s.number;
	if (OW_IsOurs(self) && OW_Duellruhe(n))
	{
		return true; // v2.62b: a hit that went wide in a training duel is nobody's reason for a war
	}
	ow_player_hurt[n] = level.time;
	if (OW_IsOurs(self))
	{
		ow_hostile_until[n] = level.time + 60000;
		const int ti = ow_type_of[n];
		if (ti >= 0 && ti < ow_num_types && ow_types[ti].seite != OW_SEITE_KEINE && ow_types[ti].seite < 16)
		{
			ow_alarm[ow_types[ti].seite] = level.time + 30000;
		}
	}
	else
	{
		ow_foreign_angry[n] = level.time + 60000;
	}
	OW_SetTeam(self, TEAM_ENEMY, true);
	return true;
}

// A calm NPC in the player's way (corridors, doors) steps aside instead of blocking him.
static void OW_StepAside(gentity_t* e, const gentity_t* pl)
{
	const int n = e->s.number;
	if (e->enemy || e->health <= 0 || !e->NPC || ow_step_until[n] > level.time || !pl->client)
	{
		return;
	}
	vec3_t to, vel;
	VectorSubtract(e->currentOrigin, pl->currentOrigin, to);
	to[2] = 0;
	const float d = VectorNormalize(to);
	if (d > 90.0f || fabs(e->currentOrigin[2] - pl->currentOrigin[2]) > 60.0f)
	{
		return;
	}
	VectorCopy(pl->client->ps.velocity, vel);
	vel[2] = 0;
	if (VectorNormalize(vel) < 80.0f || DotProduct(vel, to) < 0.6f)
	{
		return; // the player is not walking into him
	}
	ow_step_until[n] = level.time + 2500;
	const vec3_t right = { vel[1], -vel[0], 0 };
	const float side = DotProduct(to, right) >= 0 ? 1.0f : -1.0f; // the side he already leans to
	const float dirs[3][2] = { { side, 0 }, { -side, 0 }, { 0, 1 } };
	for (const auto& dd : dirs)
	{
		vec3_t target;
		VectorCopy(e->currentOrigin, target);
		VectorMA(target, dd[0] * 110.0f, right, target);
		VectorMA(target, dd[1] * 110.0f, vel, target);
		trace_t tr;
		gi.trace(&tr, e->currentOrigin, ow_mins, ow_maxs, target, n, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
		if (tr.startsolid || tr.fraction < 0.6f)
		{
			continue;
		}
		vec3_t floor;
		if (!OW_DropToFloor(tr.endpos, floor) || fabs(floor[2] - e->currentOrigin[2]) > 40.0f)
		{
			continue;
		}
		NPC_SetMoveGoal(e, floor, 16, qfalse);
		ow_next_roam[n] = level.time + Q_irand(8000, 15000);
		return;
	}
}

void OW_SendAway(int entnum);

// ---- walking routes ----
static const char* OW_WegeFile()
{
	return va("openworld/%s_wege.txt", level.mapname);
}

// an NPC on a route walks to its next point; long legs are cut into hops below 350 units
// (these maps have no SP waypoints, the engine only steers straight over short distances)
static void OW_WegThink(gentity_t* e)
{
	const int n = e->s.number;
	const int r = ow_weg_of[n];
	if (r < 0 || e->enemy || !e->NPC)
	{
		return;
	}
	ow_weg_t& w = ow_wege[r];
	if (w.n < 2)
	{
		ow_weg_of[n] = -1;
		return;
	}
	int& k = ow_weg_idx[n];
	vec3_t d;
	VectorSubtract(w.p[k], e->currentOrigin, d);
	d[2] = 0;
	float len = VectorLength(d);
	if (len < 48.0f)
	{
		// next point; a closed ring keeps going round, an open path is walked there and back
		const bool ring = w.n > 2 && Distance(w.p[0], w.p[w.n - 1]) < 200.0f;
		if (ring)
		{
			k = (k + ow_weg_dir[n] + w.n) % w.n;
		}
		else
		{
			if (k + ow_weg_dir[n] < 0 || k + ow_weg_dir[n] >= w.n)
			{
				ow_weg_dir[n] = -ow_weg_dir[n];
			}
			k += ow_weg_dir[n];
		}
		VectorSubtract(w.p[k], e->currentOrigin, d);
		d[2] = 0;
		len = VectorLength(d);
	}
	vec3_t goal;
	if (len > 350.0f)
	{
		VectorScale(d, 300.0f / len, d);
		VectorAdd(e->currentOrigin, d, goal);
		vec3_t fl;
		goal[2] = w.p[k][2] + 24;
		if (OW_DropToFloor(goal, fl))
		{
			VectorCopy(fl, goal);
		}
	}
	else
	{
		VectorCopy(w.p[k], goal);
	}
	e->NPC->scriptFlags |= SCF_WALKING;
	NPC_SetMoveGoal(e, goal, 32, qfalse);
	ow_next_roam[n] = 0x7fffffff;
}

// every few seconds: free citizens and patrol leaders near a route start walking it (2 per route + 1 per 6 points)
static void OW_WegAssign(const gentity_t* player)
{
	if (level.time < ow_next_weg_assign)
	{
		return;
	}
	ow_next_weg_assign = level.time + 3000;
	for (auto& w : ow_wege)
	{
		w.walkers = 0;
	}
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		const gentity_t* e = &g_entities[i];
		if (ow_weg_of[i] >= 0)
		{
			if (!OW_IsOurs(e) || e->health <= 0)
			{
				ow_weg_of[i] = -1;
			}
			else
			{
				ow_wege[ow_weg_of[i]].walkers++;
			}
		}
	}
	for (int r = 0; r < OW_MAX_WEGE; r++)
	{
		ow_weg_t& w = ow_wege[r];
		if (w.n < 2 || w.walkers >= 2 + w.n / 6)
		{
			continue;
		}
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (!OW_IsOurs(e) || e->health <= 0 || e->enemy || ow_weg_of[i] >= 0 || ow_fix_of[i] >= 0 || ow_ort_of[i] >= 0 ||
				ow_leaving[i] || ow_kampf_side[i] || ow_event_npc[i] || ow_szene_until[i] > level.time || owl_mine[i] ||
				!(ow_role_of[i] == OW_BUERGER || (ow_role_of[i] == OW_TRUPP && ow_leader_of[i] < 0)))
			{
				continue;
			}
			int best = -1;
			float bd = 1200.0f;
			for (int k = 0; k < w.n; k++)
			{
				const float d = Distance(w.p[k], e->currentOrigin);
				if (d < bd)
				{
					bd = d;
					best = k;
				}
			}
			if (best < 0)
			{
				continue;
			}
			ow_weg_of[i] = r;
			ow_weg_idx[i] = best;
			ow_weg_dir[i] = Q_irand(0, 1) ? 1 : -1;
			if (++w.walkers >= 2 + w.n / 6)
			{
				break;
			}
		}
	}
}

// ---- little scenes ----
static bool OW_Calm(const gentity_t* e)
{
	return e->health > 0 && !e->enemy && e->client && VectorLength(e->client->ps.velocity) < 20.0f;
}

// people standing together talk with their hands; citizens cower when shots are fired close by
static void OW_GestenThink(gentity_t* e)
{
	const int n = e->s.number;
	if (level.time < ow_next_geste[n] || ow_szene_until[n] > level.time || ow_role_of[n] == OW_TRUPP)
	{
		return;
	}
	ow_next_geste[n] = level.time + Q_irand(5000, 12000);
	if ((ow_role_of[n] == OW_BUERGER || ow_role_of[n] == OW_GRUPPE) && OW_ZucktVorDir(n))
	{
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* o = &g_entities[i];
			if (o->inuse && o->client && o->health > 0 && o->enemy && o->client->ps.weapon > WP_MELEE &&
				Distance(o->currentOrigin, e->currentOrigin) < 700.0f && o->enemy != e)
			{
				if (!e->enemy)
				{
					NPC_SetAnim(e, SETANIM_BOTH, BOTH_COWER1, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
					e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 3000;
					ow_next_geste[n] = level.time + 3000;
				}
				return;
			}
		}
	}
	if (!OW_Calm(e))
	{
		return;
	}
	// someone close to talk to?
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		const gentity_t* o = &g_entities[i];
		if (i == n || !OW_IsOurs(o) || o->health <= 0 || Distance(o->currentOrigin, e->currentOrigin) > 140.0f)
		{
			continue;
		}
		static const int talk[] = { BOTH_TALK1, BOTH_TALK2, BOTH_TALKGESTURE1, BOTH_TALKGESTURE2, BOTH_TALKGESTURE3,
			BOTH_TALKGESTURE9, BOTH_TALKGESTURE10, BOTH_TALKGESTURE12, BOTH_TALKGESTURE14, BOTH_TALKGESTURE16 };
		vec3_t dir;
		VectorSubtract(o->currentOrigin, e->currentOrigin, dir);
		e->NPC->desiredYaw = vectoyaw(dir);
		NPC_SetAnim(e, SETANIM_TORSO, talk[Q_irand(0, 9)], SETANIM_FLAG_NORMAL);
		return;
	}
}

// an arrest: a patrol of the ruling power stops a civilian, who stands with his hands up (all eras: clones,
// stormtroopers, droids when the map has them). After a while he may go.
static void OW_SzeneArrest(const gentity_t* player)
{
	if (level.time < ow_next_szene || OW_Sterne() > 0 || ow_num_spots <= 0)
	{
		return;
	}
	ow_next_szene = level.time + Q_irand(120000, 240000);
	const int lt = OW_LawType();
	int civ[32], nc = 0;
	for (int i = 0; i < ow_num_types && nc < 32; i++)
	{
		if (!ow_types[i].hidden && !ow_types[i].unique && ow_types[i].role == OW_BUERGER && OW_TypeAvailable(i))
		{
			civ[nc++] = i;
		}
	}
	if (lt < 0 || !nc)
	{
		return;
	}
	ow_event_near = false;
	vec3_t at;
	if (!OW_EventSpot(player, at))
	{
		return;
	}
	gentity_t* c = OW_SpawnAt(&ow_types[civ[Q_irand(0, nc - 1)]], at, 0);
	if (!c)
	{
		return;
	}
	const int cn = c->s.number;
	const float yaw = Q_flrand(0, 360);
	c->client->ps.viewangles[YAW] = yaw;
	c->NPC->desiredYaw = yaw;
	ow_szene_until[cn] = level.time + 50000;
	ow_szene_rolle[cn] = 1;
	ow_next_roam[cn] = 0x7fffffff;
	vec3_t fwd, right;
	const vec3_t ang = { 0, yaw, 0 };
	AngleVectors(ang, fwd, right, nullptr);
	for (int t = 0; t < 2; t++)
	{
		vec3_t pos, fl;
		VectorMA(at, 110.0f, fwd, pos);
		VectorMA(pos, t ? 45.0f : -45.0f, right, pos);
		pos[2] += 24;
		if (!OW_SpotFits(pos) || !OW_DropToFloor(pos, fl))
		{
			continue;
		}
		gentity_t* s2 = OW_SpawnAt(&ow_types[lt], fl, AngleNormalize360(yaw + 180));
		if (!s2)
		{
			continue;
		}
		ow_szene_until[s2->s.number] = level.time + 50000;
		ow_szene_rolle[s2->s.number] = 2;
		ow_szene_ziel[s2->s.number] = cn;
		ow_next_roam[s2->s.number] = 0x7fffffff;
	}
	OW_Debug("Szene: Festnahme bei %.0f %.0f", at[0], at[1]);
}

static void OW_SzeneThink(gentity_t* e)
{
	const int n = e->s.number;
	if (!ow_szene_rolle[n])
	{
		return;
	}
	if (ow_szene_until[n] < level.time || e->enemy)
	{
		// over: the civilian walks off, the troopers go back on patrol
		if (ow_szene_rolle[n] == 1 && !e->enemy)
		{
			OW_SendAway(n);
		}
		ow_szene_rolle[n] = 0;
		ow_next_roam[n] = level.time + 2000;
		return;
	}
	if (ow_szene_rolle[n] == 1)
	{
		NPC_SetAnim(e, SETANIM_BOTH, PLAYER_SURRENDER_START, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
		e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 1500;
		e->NPC->goalEntity = nullptr;
	}
	else
	{
		const gentity_t* c = &g_entities[ow_szene_ziel[n]];
		if (c->inuse && c->health > 0)
		{
			vec3_t dir;
			VectorSubtract(c->currentOrigin, e->currentOrigin, dir);
			e->NPC->desiredYaw = vectoyaw(dir);
			NPC_SetLookTarget(e, c->s.number, level.time + 1500);
		}
		e->NPC->goalEntity = nullptr;
	}
}

// ---- the player keeps his character over map loads (Joel: the game always started as Kyle) ----

extern char NPCParms[];
// civilians pack: its people wear parts of Movie Duels' own figures. A missing model or skin would be a white shape,
// so such a name only counts when every file is there (otherwise the fallback of "A|B" is used).
static bool OW_ZivilDa(const char* p)
{
	char modell[MAX_QPATH] = {}, skin[MAX_QPATH] = {};
	COM_BeginParseSession();
	const char* token = COM_ParseExt(&p, qtrue); // {
	while (p && token[0] && token[0] != '}')
	{
		token = COM_ParseExt(&p, qtrue);
		char* ziel = !Q_stricmp(token, "playerModel") ? modell : !Q_stricmp(token, "customSkin") ? skin : nullptr;
		if (ziel)
		{
			Q_strncpyz(ziel, COM_ParseExt(&p, qfalse), MAX_QPATH);
			token = "-";
		}
	}
	COM_EndParseSession();
	const auto da = [](const char* datei)
	{
		fileHandle_t f = 0;
		gi.FS_FOpenFile(datei, &f, FS_READ);
		if (f)
		{
			gi.FS_FCloseFile(f);
		}
		return f != 0;
	};
	if (!modell[0] || !da(va("models/players/%s/model.glm", modell)))
	{
		return false;
	}
	if (!strchr(skin, '|'))
	{
		return da(va("models/players/%s/model_%s.skin", modell, skin[0] ? skin : "default"));
	}
	for (char* teil = skin; teil;)
	{
		char* ende = strchr(teil, '|');
		if (ende)
		{
			*ende++ = 0;
		}
		if (teil[0] && !da(va("models/players/%s/%s.skin", modell, teil)))
		{
			return false;
		}
		teil = ende;
	}
	return true;
}

static bool OW_NpcExists(const char* name)
{
	const char* p = NPCParms;
	COM_BeginParseSession();
	while (p)
	{
		const char* token = COM_ParseExt(&p, qtrue);
		if (!token[0])
		{
			break;
		}
		if (!Q_stricmp(token, name))
		{
			COM_EndParseSession();
			return Q_stricmpn(name, "ow_z_", 5) != 0 || OW_ZivilDa(p);
		}
		SkipBracedSection(&p);
	}
	COM_EndParseSession();
	return false;
}

// ======================================================================
// v2.47 (Joel 16.12.): figures found by a part of their name. Movie Duels names its NPC files itself and I can not
// read them from here (the pack is too big to copy). "~teil" in a type list = the first NPC whose name or player
// model contains "teil" ("~eradicator", "~nrsd"); "~a+b" = contains a and b. Exact names keep working as before.
// openworld/npc_liste.txt: all NPC names with model and skin, written once (when the file is missing), so the next
// version can use the exact names.
// ======================================================================
namespace
{
	bool OW_NpcTeilPasst(const char* text, const char* muster)
	{
		// "a+b": every part must be in the text (no strtok: callers split their own lists with it)
		const char* m = muster;
		while (*m)
		{
			char teil[48];
			int n = 0;
			while (*m && *m != '+' && n < 47)
			{
				teil[n++] = *m++;
			}
			teil[n] = 0;
			if (*m == '+')
			{
				m++;
			}
			if (teil[0] && !Q_stristr(text, teil))
			{
				return false;
			}
		}
		return true;
	}

	// walks all NPC files: cb(name, model, skin, fullName) returns true to stop
	template <typename F>
	void OW_NpcAlle(F cb)
	{
		const char* p = NPCParms;
		COM_BeginParseSession();
		while (p)
		{
			const char* token = COM_ParseExt(&p, qtrue);
			if (!token[0])
			{
				break;
			}
			char name[64], model[64] = "", skin[64] = "", voll[64] = "";
			Q_strncpyz(name, token, sizeof name);
			const char* t = COM_ParseExt(&p, qtrue);
			if (Q_stricmp(t, "{"))
			{
				continue;
			}
			int depth = 1;
			while (p && depth > 0)
			{
				t = COM_ParseExt(&p, qtrue);
				if (!t[0])
				{
					break;
				}
				if (!Q_stricmp(t, "{"))
				{
					depth++;
				}
				else if (!Q_stricmp(t, "}"))
				{
					depth--;
				}
				else if (depth == 1 && (!Q_stricmp(t, "playerModel") || !Q_stricmp(t, "customSkin") || !Q_stricmp(t, "fullName")))
				{
					char* ziel = !Q_stricmp(t, "playerModel") ? model : !Q_stricmp(t, "customSkin") ? skin : voll;
					t = COM_ParseExt(&p, qfalse);
					Q_strncpyz(ziel, t, 64);
				}
			}
			if (cb(name, model, skin, voll))
			{
				break;
			}
		}
		COM_EndParseSession();
	}

	char ow_aufl_buf[8][256];
	int ow_aufl_n = 0;
	char ow_teil_muster[32][48];
	char ow_teil_name[32][64];
	int ow_teil_num = 0;
}

// "~teil" -> the NPC name (cached per map run), "" if none
const char* OW_NpcTeil(const char* muster)
{
	for (int i = 0; i < ow_teil_num; i++)
	{
		if (!Q_stricmp(ow_teil_muster[i], muster))
		{
			return ow_teil_name[i];
		}
	}
	char found[64] = "";
	OW_NpcAlle([&](const char* name, const char* model, const char* skin, const char*) {
		if (OW_NpcTeilPasst(name, muster) || (model[0] && OW_NpcTeilPasst(model, muster)))
		{
			Q_strncpyz(found, name, sizeof found);
			return true;
		}
		return false;
	});
	static char last[64];
	Q_strncpyz(last, found, sizeof last);
	if (ow_teil_num < 32)
	{
		Q_strncpyz(ow_teil_muster[ow_teil_num], muster, sizeof ow_teil_muster[0]);
		Q_strncpyz(ow_teil_name[ow_teil_num], found, sizeof ow_teil_name[0]);
		ow_teil_num++;
	}
	if (!found[0])
	{
		gi.Printf(S_COLOR_YELLOW "[OpenWorld] Keine Figur passt zu ~%s\n", muster);
	}
	return last;
}

// a type list with "~teil" entries -> the same list with real names (missing ones dropped). Ring of 8 buffers.
const char* OW_Aufloesen(const char* types)
{
	if (!types || !strchr(types, '~'))
	{
		return types ? types : "";
	}
	char* out = ow_aufl_buf[ow_aufl_n++ % 8];
	out[0] = 0;
	const char* p = types;
	while (*p)
	{
		char t[64];
		int n = 0;
		while (*p && *p != '|' && n < 63)
		{
			t[n++] = *p++;
		}
		t[n] = 0;
		if (*p == '|')
		{
			p++;
		}
		const char* name = t[0] == '~' ? OW_NpcTeil(t + 1) : t;
		if (name[0])
		{
			if (out[0])
			{
				Q_strcat(out, 256, "|");
			}
			Q_strcat(out, 256, name);
		}
	}
	return out;
}

// v2.54 (Joel 17.12.: "Senatoren sollen wie Senatoren aussehen"). "$senator|rest" -> the game's own generic senators:
// every NPC whose name, model or full name contains "senat", without the named ones (Padme, Bail Organa, Mon Mothma,
// Palpatine, Riyo Chuchi ...) and without guards. At most 4 (the order code rotates the list, 128 chars).
// Console "ow_senator NAME" puts that NPC first. None found: the rest of the list (the old merchant look).
const char* OW_SenatorTypen(const char* types)
{
	static char gefunden[112];
	static bool gesucht = false;
	if (!gesucht)
	{
		gesucht = true;
		gefunden[0] = 0;
		int n = 0;
		static const char* const benannt[] = { "padme", "amidala", "naberrie", "organa", "bail", "mothma", "palp", "sidious",
			"amedda", "binks", "jarjar", "chuchi", "riyo", "bonteri", "farr", "onaconda", "orn_free", "taa", "burtoni",
			"lott", "clovis", "deechi", "kharrus", "garde", "guard", "wache", "droid", "kanzler", "chancellor", "valorum" };
		OW_NpcAlle([&](const char* name, const char* model, const char* skin, const char* voll) {
			char text[200];
			Com_sprintf(text, sizeof text, "%s %s %s %s", name, model, skin, voll);
			if (!Q_stristr(text, "senat"))
			{
				return false;
			}
			for (const char* b : benannt)
			{
				if (Q_stristr(text, b))
				{
					return false;
				}
			}
			if (strlen(gefunden) + strlen(name) + 2 >= sizeof gefunden)
			{
				return true;
			}
			if (gefunden[0])
			{
				Q_strcat(gefunden, sizeof gefunden, "|");
			}
			Q_strcat(gefunden, sizeof gefunden, name);
			return ++n >= 4;
		});
		gi.Printf("[OpenWorld] Senatoren aus dem Spiel: %s\n", gefunden[0] ? gefunden : "keine gefunden (Haendler-Aussehen bleibt)");
	}
	static char out[128];
	const char* rest = strchr(types, '|') ? strchr(types, '|') + 1 : "";
	const char* eigen = gi.cvar("ow_senator", "", CVAR_ARCHIVE)->string;
	out[0] = 0;
	if (eigen[0] && OW_NpcExists(eigen))
	{
		Q_strncpyz(out, eigen, sizeof out);
	}
	if (gefunden[0])
	{
		Q_strcat(out, sizeof out, out[0] ? "|" : "");
		Q_strcat(out, sizeof out, gefunden);
	}
	if (!out[0])
	{
		Q_strncpyz(out, rest, sizeof out);
	}
	return out;
}

// openworld/npc_liste.txt once (when missing): every NPC the game knows, with model and skin
void OW_NpcListeSchreiben(const bool immer)
{
	fileHandle_t f = 0;
	const char* datei = "openworld/npc_liste.txt";
	if (!immer)
	{
		const int len = gi.FS_FOpenFile(datei, &f, FS_READ);
		if (f)
		{
			gi.FS_FCloseFile(f);
		}
		if (len > 0)
		{
			return;
		}
	}
	f = 0;
	gi.FS_FOpenFile(datei, &f, FS_WRITE);
	if (!f)
	{
		return;
	}
	auto put = [f](const char* s) { gi.FS_Write(s, strlen(s), f); };
	put("# Alle NPC-Namen im Spiel: Name | Modell | Skin | Anzeigename (Open World v2.47, fuer Claude)\r\n");
	int n = 0;
	OW_NpcAlle([&](const char* name, const char* model, const char* skin, const char* voll) {
		put(va("%s | %s | %s | %s\r\n", name, model, skin, voll));
		n++;
		return false;
	});
	gi.FS_FCloseFile(f);
	gi.Printf("[OpenWorld] %s geschrieben (%d Figuren)\n", datei, n);
}

// ======================================================================
// v2.40e (Joel 10.12.): the player's OWN equipment. Force powers and saber setups added by hand (console, MD menus)
// used to be lost on every map start: the character is rebuilt from its NPC file there (playermodel). Now the
// current equipment is noted in openworld/ausruestung.txt (only when it changes, checked every 2 s) and laid on top
// of the freshly spawned character again. It belongs to one character: another character starts with its defaults.
// Not noted: while a borrowed Order-66 role runs, while the stormtrooper safety net runs, right after a map start.
// ======================================================================
extern void WP_SetSaber(gentity_t* ent, int saberNum, const char* saber_name);
extern void WP_RemoveSaber(gentity_t* ent, int saberNum);
extern void G_SetWeapon(gentity_t* self, int wp);
namespace
{
	constexpr int OW_GEAR_MAX = 2048;
	const char* OW_GEAR_FILE = "openworld/ausruestung.txt";
	char ow_gear_last[OW_GEAR_MAX];
	bool ow_gear_gelesen = false;
	bool ow_gear_bereit = false;  // the restore of this map is done: changes may be noted
	bool ow_gear_ersatz = false;  // stormtrooper safety net: never note that
	int ow_gear_apply_at = 0;     // lay the equipment on at (0 = nothing planned)
	int ow_gear_next = 0;
	bool ow_spieler_zwingen = false; // hero switch: build the character fresh even if the model is the same

	void OW_GearLesen()
	{
		if (ow_gear_gelesen)
		{
			return;
		}
		ow_gear_gelesen = true;
		ow_gear_last[0] = 0;
		char* buf = nullptr;
		const long len = gi.FS_ReadFile(OW_GEAR_FILE, reinterpret_cast<void**>(&buf));
		if (len > 0 && buf)
		{
			const int n = len < OW_GEAR_MAX - 1 ? static_cast<int>(len) : OW_GEAR_MAX - 1;
			memcpy(ow_gear_last, buf, n);
			ow_gear_last[n] = 0;
		}
		if (buf)
		{
			gi.FS_FreeFile(buf);
		}
	}

	void OW_GearSchreiben(const char* text)
	{
		Q_strncpyz(ow_gear_last, text ? text : "", sizeof ow_gear_last);
		ow_gear_gelesen = true;
		fileHandle_t f = 0;
		gi.FS_FOpenFile(OW_GEAR_FILE, &f, FS_WRITE);
		if (!f)
		{
			return;
		}
		const int len = static_cast<int>(strlen(ow_gear_last));
		if (len > 0)
		{
			gi.FS_Write(ow_gear_last, len, f);
		}
		gi.FS_FCloseFile(f);
	}

	void OW_GearAdd(char* out, const char* s)
	{
		Q_strcat(out, OW_GEAR_MAX, s);
	}

	// the equipment of the player right now, as "gear ..." lines
	void OW_GearText(char* out)
	{
		out[0] = 0;
		const gentity_t* pl = &g_entities[0];
		if (!pl->client)
		{
			return;
		}
		const playerState_t& ps = pl->client->ps;
		char sp[MAX_CVAR_VALUE_STRING] = { 0 };
		gi.Cvar_VariableStringBuffer("ow_spieler", sp, sizeof sp);
		OW_GearAdd(out, va("gear fuer %s\r\n", sp[0] ? sp : "-"));
		OW_GearAdd(out, va("gear kraft %d %d", ps.forcePowersKnown, ps.forcePowerMax));
		for (int i = 0; i < NUM_FORCE_POWERS; i++)
		{
			OW_GearAdd(out, va(" %d", ps.forcePowerLevel[i]));
		}
		OW_GearAdd(out, "\r\n");
		OW_GearAdd(out, va("gear stil %d %d\r\n", ps.saberStylesKnown, ps.saberAnimLevel));
		for (int s = 0; s < 2; s++)
		{
			const bool hat = s == 0 ? ps.saber[0].name && ps.saber[0].name[0] : ps.dualSabers && ps.saber[1].name && ps.saber[1].name[0];
			OW_GearAdd(out, va("gear saber %d %s", s, hat ? ps.saber[s].name : "none"));
			for (int b = 0; b < MAX_BLADES; b++)
			{
				OW_GearAdd(out, va(" %d", static_cast<int>(ps.saber[s].blade[b].color)));
			}
			OW_GearAdd(out, "\r\n");
		}
		OW_GearAdd(out, "gear waffen");
		for (int w = 0; w < MAX_WEAPONS; w++)
		{
			if (ps.weapons[w])
			{
				OW_GearAdd(out, va(" %d", w));
			}
		}
		OW_GearAdd(out, "\r\ngear munition");
		for (int a = 0; a < MAX_AMMO; a++)
		{
			OW_GearAdd(out, va(" %d", ps.ammo[a]));
		}
		OW_GearAdd(out, "\r\ngear inventar");
		for (int v = 0; v < MAX_INVENTORY; v++)
		{
			OW_GearAdd(out, va(" %d", ps.inventory[v]));
		}
		OW_GearAdd(out, "\r\n");
	}

	// split one line into words (no strtok: other code may be inside a strtok run)
	int OW_GearWorte(const char* line, char w[][64], const int max)
	{
		int n = 0;
		const char* p = line;
		while (*p && n < max)
		{
			while (*p == ' ' || *p == '\t')
			{
				p++;
			}
			if (!*p)
			{
				break;
			}
			int k = 0;
			while (*p && *p != ' ' && *p != '\t')
			{
				if (k < 63)
				{
					w[n][k++] = *p;
				}
				p++;
			}
			w[n][k] = 0;
			n++;
		}
		return n;
	}

	// lay saved equipment on the player. Only when it belongs to the character he is now.
	bool OW_GearAnwenden(const char* text)
	{
		gentity_t* pl = &g_entities[0];
		if (!text || !text[0] || !pl->inuse || !pl->client)
		{
			return false;
		}
		char sp[MAX_CVAR_VALUE_STRING] = { 0 };
		gi.Cvar_VariableStringBuffer("ow_spieler", sp, sizeof sp);
		static char w[96][64];
		// first pass: whose equipment is it?
		bool passt = false;
		const char* p = text;
		char line[1024];
		while (*p)
		{
			int k = 0;
			while (*p && *p != '\n')
			{
				if (*p != '\r' && k < static_cast<int>(sizeof line) - 1)
				{
					line[k++] = *p;
				}
				p++;
			}
			line[k] = 0;
			if (*p)
			{
				p++;
			}
			const int n = OW_GearWorte(line, w, 96);
			if (n >= 3 && !Q_stricmp(w[0], "gear") && !Q_stricmp(w[1], "fuer"))
			{
				passt = sp[0] && !Q_stricmp(w[2], sp);
			}
		}
		if (!passt)
		{
			return false;
		}
		playerState_t& ps = pl->client->ps;
		int stile = -1, anim = -1;
		bool waffen_da = false;
		char neue_waffen[MAX_WEAPONS] = { 0 };
		p = text;
		while (*p)
		{
			int k = 0;
			while (*p && *p != '\n')
			{
				if (*p != '\r' && k < static_cast<int>(sizeof line) - 1)
				{
					line[k++] = *p;
				}
				p++;
			}
			line[k] = 0;
			if (*p)
			{
				p++;
			}
			const int n = OW_GearWorte(line, w, 96);
			if (n < 2 || Q_stricmp(w[0], "gear"))
			{
				continue;
			}
			if (!Q_stricmp(w[1], "kraft") && n >= 4)
			{
				ps.forcePowersKnown = atoi(w[2]);
				ps.forcePowerMax = atoi(w[3]);
				for (int i = 0; i < NUM_FORCE_POWERS && 4 + i < n; i++)
				{
					ps.forcePowerLevel[i] = atoi(w[4 + i]);
				}
				ps.forcePower = ps.forcePowerMax;
			}
			else if (!Q_stricmp(w[1], "stil") && n >= 4)
			{
				stile = atoi(w[2]);
				anim = atoi(w[3]);
			}
			else if (!Q_stricmp(w[1], "saber") && n >= 4)
			{
				const int s = atoi(w[2]) == 1 ? 1 : 0;
				if (Q_stricmp(w[3], "none"))
				{
					if (!ps.saber[s].name || Q_stricmp(ps.saber[s].name, w[3]) || (s == 1 && !ps.dualSabers))
					{
						WP_SetSaber(pl, s, w[3]);
					}
					gi.cvar_set(s ? "g_saber2" : "g_saber", w[3]);
				}
				else if (s == 1 && ps.dualSabers)
				{
					WP_RemoveSaber(pl, 1);
					gi.cvar_set("g_saber2", "");
				}
				if (Q_stricmp(w[3], "none"))
				{
					for (int b = 0; b < MAX_BLADES && 4 + b < n; b++)
					{
						ps.saber[s].blade[b].color = static_cast<saber_colors_t>(atoi(w[4 + b]));
					}
				}
			}
			else if (!Q_stricmp(w[1], "waffen"))
			{
				waffen_da = true;
				for (int i = 2; i < n; i++)
				{
					const int x = atoi(w[i]);
					if (x > 0 && x < MAX_WEAPONS)
					{
						neue_waffen[x] = 1;
					}
				}
			}
			else if (!Q_stricmp(w[1], "munition"))
			{
				for (int a = 0; a < MAX_AMMO && 2 + a < n; a++)
				{
					ps.ammo[a] = atoi(w[2 + a]);
				}
			}
			else if (!Q_stricmp(w[1], "inventar"))
			{
				for (int v = 0; v < MAX_INVENTORY && 2 + v < n; v++)
				{
					ps.inventory[v] = atoi(w[2 + v]);
				}
			}
		}
		if (stile > 0)
		{
			// after the sabers: setting a saber adds its own styles
			ps.saberStylesKnown = stile;
			if (anim > 0 && anim < SS_NUM_SABER_STYLES && stile & 1 << anim)
			{
				ps.saberAnimLevel = anim;
			}
		}
		if (waffen_da)
		{
			for (int x = 0; x < MAX_WEAPONS; x++)
			{
				ps.weapons[x] = neue_waffen[x];
			}
			if (ps.weapon <= 0 || ps.weapon >= MAX_WEAPONS || !ps.weapons[ps.weapon])
			{
				int nimm = ps.weapons[WP_SABER] ? static_cast<int>(WP_SABER) : 0;
				for (int x = 1; x < MAX_WEAPONS && !nimm; x++)
				{
					if (ps.weapons[x])
					{
						nimm = x;
					}
				}
				if (nimm)
				{
					G_SetWeapon(pl, nimm);
				}
			}
		}
		return true;
	}

	void OW_GearPlan(const int delay)
	{
		ow_gear_bereit = false;
		ow_gear_apply_at = level.time + delay;
	}

	void OW_GearTick()
	{
		const gentity_t* pl = &g_entities[0];
		if (ow_gear_apply_at)
		{
			if (level.time < ow_gear_apply_at)
			{
				return;
			}
			ow_gear_apply_at = 0;
			OW_GearLesen();
			if (OW_GearAnwenden(ow_gear_last))
			{
				gi.Printf("[OpenWorld] Eigene Ausruestung (Kraefte, Lichtschwert) wieder angelegt\n");
			}
			ow_gear_bereit = true;
			ow_gear_next = level.time + 2000;
			return;
		}
		if (!ow_gear_bereit || ow_gear_ersatz || level.time < ow_gear_next || !pl->inuse || !pl->client || pl->health <= 0
			|| OWG_Haft()) // v2.46: in custody the gear is taken, never note that
		{
			return;
		}
		ow_gear_next = level.time + 2000;
		char rolle[64] = { 0 };
		gi.Cvar_VariableStringBuffer("ow_rolle", rolle, sizeof rolle);
		if (rolle[0])
		{
			return; // a borrowed role (Anakin, clone): your own equipment stays as it was
		}
		static char jetzt[OW_GEAR_MAX];
		OW_GearText(jetzt);
		OW_GearLesen();
		if (jetzt[0] && strcmp(jetzt, ow_gear_last))
		{
			OW_GearSchreiben(jetzt);
		}
	}
}

// hero profiles (g_openworld_quest.cpp): the current equipment as text, and setting a loaded one
void OW_GearAktuell(char* out, const int size)
{
	static char t[OW_GEAR_MAX];
	if (ow_gear_bereit && !ow_gear_ersatz && g_entities[0].inuse && g_entities[0].client)
	{
		char rolle[64] = { 0 };
		gi.Cvar_VariableStringBuffer("ow_rolle", rolle, sizeof rolle);
		if (!rolle[0])
		{
			OW_GearText(t);
			OW_GearSchreiben(t);
		}
	}
	OW_GearLesen();
	Q_strncpyz(out, ow_gear_last, size);
}

void OW_GearSetzen(const char* text)
{
	OW_GearSchreiben(text);
}

// Order-66 role ends: your own character comes back, then his equipment
void OW_GearNachModell()
{
	OW_GearPlan(500);
}

// v2.40g: only the figure and its equipment change (hero slots 1-8). Nothing else of the world.
void OW_FigurWechsel()
{
	ow_spieler_done = false;
	ow_spieler_ersatz = false;
	ow_gear_ersatz = false;
	ow_spieler_zwingen = true;
	ow_gear_bereit = false;
}

// v2.40e (Joel 10.12.): switch hero ON THE SPOT. No travel, no reload: the old companions leave, the level
// engine starts fresh, the character is rebuilt and the saved equipment laid on. Quest figures follow the
// loaded progress by themselves (the figure check runs every frame).
void OW_HeldWechsel()
{
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		gentity_t* e = &g_entities[i];
		if (ow_begl_slot[i] && e->inuse && e->client && e->NPC && OW_IsOurs(e))
		{
			ow_begl_slot[i] = 0;
			ow_kadett[i] = false;
			e->client->leader = nullptr;
			e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
			OW_SendAway(i);
		}
	}
	ow_begl_zeit = 0; // the companions of the loaded hero come in 3 s
	OWL_Reset();
	ow_spieler_done = false;
	ow_spieler_ersatz = false;
	ow_gear_ersatz = false;
	ow_spieler_zwingen = true;
	ow_gear_bereit = false;
}

// called by G_ChangePlayerModel for the player
void OW_RememberPlayer(const char* model)
{
	if (!ow_spieler)
	{
		ow_spieler = gi.cvar("ow_spieler", "", CVAR_ARCHIVE);
	}
	if (ow_spieler_ersatz)
	{
		ow_spieler_ersatz = false;
		return;
	}
	if (model && model[0])
	{
		gi.cvar_set("ow_spieler", model);
	}
}

static void OW_RestorePlayer(const gentity_t* pl)
{
	if (ow_spieler_done || level.time < 500 || !pl->inuse || !pl->client || pl->health <= 0)
	{
		return;
	}
	ow_spieler_done = true;
	ow_gear_ersatz = false;
	const bool zwingen = ow_spieler_zwingen;
	ow_spieler_zwingen = false;
	if (!ow_spieler)
	{
		ow_spieler = gi.cvar("ow_spieler", "", CVAR_ARCHIVE);
	}
	const char* want = ow_spieler->string;
	if (!want[0])
	{
		ow_gear_bereit = true;
		ow_gear_next = level.time + 2000;
		return;
	}
	if (!zwingen && pl->NPC_type && !Q_stricmp(pl->NPC_type, want))
	{
		OW_GearPlan(200); // same character: only lay the own equipment on again (v2.40e)
		return;
	}
	if (Q_stricmp(want, "player") && !strchr(want, '|') && !OW_NpcExists(want))
	{
		// the mod with this character is gone: a stormtrooper, just as a safety net (the choice stays remembered)
		gi.Printf("[OpenWorld] Charakter '%s' gibt es nicht mehr, nehme stormtrooper\n", want);
		ow_spieler_ersatz = true;
		ow_gear_ersatz = true;
		ow_gear_bereit = true;
		want = "stormtrooper";
		gi.SendConsoleCommand(va("playermodel %s\n", want));
		return;
	}
	gi.Printf("[OpenWorld] Spielfigur wiederhergestellt: %s\n", want);
	gi.SendConsoleCommand(va("playermodel %s\n", want));
	OW_GearPlan(500); // v2.40e: then the own force powers and sabers on top of the fresh character
}

// v2.56 (Joel, 1.1: "wenn eine Zwischensequenz startet und ich laufe, loopt sich das durch"). Proven cause: ClientThink
// returns before Pmove while a camera runs (g_active.cpp), so the last animation and speed simply stay. Now the figure
// stands. Looking around and the blade on or off stay as they were.
void OW_SzeneStehen()
{
	static bool stand = false;
	gentity_t* pl = &g_entities[0];
	if (!pl->inuse || !pl->client || pl->health <= 0 || !in_camera || !(OWZ_Kino() || OWLD_Kamera() || OWR_KameraLaeuft()))
	{
		if (stand && pl->inuse && pl->client)
		{
			pl->client->ps.legsAnimTimer = pl->client->ps.torsoAnimTimer = 0;
		}
		stand = false;
		return;
	}
	playerState_t& ps = pl->client->ps;
	if (pl->s.m_iVehicleNum || OWZ_HaltSpieler() || ps.eFlags & (EF_HELD_BY_RANCOR | EF_HELD_BY_WAMPA | EF_HELD_BY_SAND_CREATURE))
	{
		return; // sits in a vehicle, or the scene itself gives him a posture
	}
	VectorClear(ps.velocity);
	VectorClear(pl->s.pos.trDelta);
	if (!stand)
	{
		stand = true;
		ps.saberMove = ps.saberMoveNext = LS_READY;
		ps.saberBlocked = BLOCKED_NONE;
		ps.weaponTime = 0;
		// caught in the air: down to the floor, he does not hang there for the whole scene
		vec3_t down;
		VectorCopy(pl->currentOrigin, down);
		down[2] -= 1200.0f;
		trace_t tr;
		gi.trace(&tr, pl->currentOrigin, pl->mins, pl->maxs, down, pl->s.number, pl->clipmask, static_cast<EG2_Collision>(0), 0);
		if (!tr.startsolid && !tr.allsolid && tr.fraction < 1.0f && tr.plane.normal[2] >= 0.7f && !OW_InKillZone(tr.endpos) &&
			pl->currentOrigin[2] - tr.endpos[2] > 2.0f)
		{
			G_SetOrigin(pl, tr.endpos);
			VectorCopy(tr.endpos, ps.origin);
			gi.linkentity(pl);
		}
	}
	const bool klinge = ps.weapon == WP_SABER && ps.SaberActive();
	int anim = BOTH_STAND1;
	if (pl->maxs[2] < 30)
	{
		anim = BOTH_CROUCH1IDLE;
	}
	else if (klinge)
	{
		anim = ps.dualSabers ? BOTH_SABERDUAL_STANCE : ps.saber[0].type == SABER_STAFF ? BOTH_SABERSTAFF_STANCE : BOTH_STAND2;
	}
	if (!PM_HasAnimation(pl, anim))
	{
		anim = BOTH_STAND1;
	}
	if (ps.legsAnim != anim || ps.torsoAnim != anim)
	{
		NPC_SetAnim(pl, SETANIM_BOTH, anim, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
	}
	ps.legsAnimTimer = ps.torsoAnimTimer = 500;
}

// v2.61: the companions used to depend on the walk net of the map (OW_EventThink). They follow the player, not the city.
static void OW_GefolgeFrame(gentity_t* player)
{
	static int naechst = 0;
	if (naechst > level.time + 1000)
	{
		naechst = 0; // new map
	}
	if (level.time < naechst || !player->inuse || !player->client || player->health <= 0)
	{
		return;
	}
	naechst = level.time + 250;
	OW_SpurMerken(player);
	if (OWG_Haft() || OWZ_Kino())
	{
		return; // in custody nobody comes along; in a scene nobody walks into the picture
	}
	OW_BeglThink(player);
	OW_CrewStillFrame(player);
	if (ow_num_types > 0 && ow_num_spots > 0)
	{
		return; // the city loop keeps them close
	}
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		gentity_t* e = &g_entities[i];
		if (!ow_begl_slot[i] || ow_begl_wait[i] || !OW_IsOurs(e) || e->health <= 0 || !e->NPC || level.time < ow_begl_fix_next[i])
		{
			continue;
		}
		ow_begl_fix_next[i] = level.time + 500;
		const float dist = Distance(e->currentOrigin, player->currentOrigin);
		const gentity_t* en = e->enemy;
		if (!en || !en->inuse || en->health <= 0 || Distance(en->currentOrigin, e->currentOrigin) > 700.0f || dist > 700.0f)
		{
			if (en)
			{
				e->svFlags &= ~SVF_LOCKEDENEMY;
				G_ClearEnemy(e);
			}
			e->NPC->tempBehavior = BS_DEFAULT;
			e->client->leader = player;
			e->NPC->behaviorState = e->NPC->defaultBehavior = BS_FOLLOW_LEADER;
		}
		vec3_t pos;
		if (player->client->ps.groundEntityNum != ENTITYNUM_NONE &&
			OW_Steckt(player, e, dist, OW_PlayerCanSee(player, e->currentOrigin)) && level.time >= ow_leash_next[i])
		{
			ow_leash_next[i] = level.time + 3000;
			if (OW_GefolgePlatz(player, pos, true))
			{
				OW_MoveNpcTo(e, pos);
			}
		}
	}
}

// v2.64c (Joel, station: "wenn man jemanden toetet, steckt man fest, teilweise rennen die Gegner in dich rein"):
// the game keeps a dead body solid for five seconds, and somebody who stands inside the player holds him there for good.
// Now a dead body never blocks, and a living one lets the player through as long as they are inside each other or as
// long as the player pushes against him without getting anywhere. Shots and blades still hit him (MASK_SHOT has corpses).
bool OW_DialogOffen(); // g_openworld_dialog.cpp
static void OW_Entklemmen(const gentity_t* pl)
{
	static int offen[8] = {}; // people the player may pass through right now
	static int offen_seit[8] = {};
	static int druck_seit = 0;
	if (!pl->client || pl->health <= 0)
	{
		return;
	}
	const auto drin = [pl](const gentity_t* e, const float luft)
	{
		for (int k = 0; k < 3; k++)
		{
			if (pl->currentOrigin[k] + pl->mins[k] >= e->currentOrigin[k] + e->maxs[k] + luft ||
				pl->currentOrigin[k] + pl->maxs[k] <= e->currentOrigin[k] + e->mins[k] - luft)
			{
				return false;
			}
		}
		return true;
	};
	const auto oeffnen = [](gentity_t* e)
	{
		for (int k = 0; k < 8; k++)
		{
			if (!offen[k])
			{
				offen[k] = e->s.number;
				offen_seit[k] = level.time;
				e->contents = CONTENTS_CORPSE;
				gi.linkentity(e);
				return;
			}
		}
	};
	for (int k = 0; k < 8; k++)
	{
		if (!offen[k])
		{
			continue;
		}
		gentity_t* e = &g_entities[offen[k]];
		if (level.time < offen_seit[k] || !e->inuse || !e->client || !e->NPC || e->health <= 0 || e->contents != CONTENTS_CORPSE)
		{
			offen[k] = 0; // gone, dead, or somebody else decides about him now
		}
		else if (level.time - offen_seit[k] > 400 && !drin(e, 3.0f))
		{
			e->contents = CONTENTS_BODY;
			gi.linkentity(e);
			offen[k] = 0;
		}
	}
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		gentity_t* e = &g_entities[i];
		if (!e->inuse || !e->client || !e->NPC || e->contents != CONTENTS_BODY || e->maxs[0] > 24.0f ||
			DistanceSquared(e->currentOrigin, pl->currentOrigin) > 160.0f * 160.0f)
		{
			continue;
		}
		if (e->health <= 0)
		{
			e->contents = CONTENTS_CORPSE;
			gi.linkentity(e);
		}
		else if (drin(e, -0.25f))
		{
			oeffnen(e);
		}
	}
	// pushes, and nothing moves
	const usercmd_t& c = pl->client->usercmd;
	const float* v = pl->client->ps.velocity;
	if ((!c.forwardmove && !c.rightmove) || v[0] * v[0] + v[1] * v[1] > 50.0f * 50.0f || pl->client->ps.saberLockTime > level.time ||
		OW_DialogOffen())
	{
		druck_seit = level.time;
		return;
	}
	if (level.time < druck_seit)
	{
		druck_seit = level.time;
	}
	if (level.time - druck_seit < 250)
	{
		return;
	}
	const vec3_t gier = { 0, pl->client->ps.viewangles[YAW], 0 };
	vec3_t vorn, rechts, ziel;
	AngleVectors(gier, vorn, rechts, nullptr);
	for (int k = 0; k < 3; k++)
	{
		ziel[k] = vorn[k] * c.forwardmove + rechts[k] * c.rightmove;
	}
	VectorNormalize(ziel);
	VectorMA(pl->currentOrigin, 20.0f, ziel, ziel);
	trace_t tr;
	gi.trace(&tr, pl->currentOrigin, pl->mins, pl->maxs, ziel, pl->s.number, pl->clipmask, static_cast<EG2_Collision>(0), 0);
	if (tr.entityNum >= MAX_CLIENTS && tr.entityNum < ENTITYNUM_WORLD)
	{
		gentity_t* e = &g_entities[tr.entityNum];
		if (e->inuse && e->client && e->NPC && e->health > 0 && e->contents == CONTENTS_BODY && e->maxs[0] <= 24.0f &&
			(e->client->playerTeam != TEAM_NEUTRAL || level.time - druck_seit > 900)) // who just stands there is not walked through at once
		{
			oeffnen(e);
		}
	}
}

// v2.64c (Joel, station: "wenn man jemanden toetet, steckt man fest, teilweise rennen die Gegner in dich rein"):
// the game keeps a dead body solid for five seconds, and somebody who stands inside the player holds him there for good.
// Now a dead body never blocks, and a living one lets the player through as long as they are inside each other or as
// long as the player pushes against him without getting anywhere. Shots and blades still hit him (MASK_SHOT has corpses).
bool OW_DialogOffen(); // g_openworld_dialog.cpp


void OW_RunFrame()
{
	OWZ_Frame(); // v2.42 scenes: every frame (camera cuts, lines)
	OW_SzeneStehen(); // v2.56
	if (ow_karte_wann && level.time > ow_karte_wann)
	{
		ow_karte_wann = 0;
		OWK_KarteSchreiben();
	}
	if (ow_aktiv && ow_aktiv->integer)
	{
		OWQ_Frame(); // quest goals "ort" (works on every map)
		OW_Entklemmen(&g_entities[0]); // v2.64c
		{
			static int naechst = 0; // for absturz.txt
			const gentity_t* pl = &g_entities[0];
			if (pl->client && (level.time >= naechst || level.time < naechst - 500))
			{
				naechst = level.time + 200;
				const gentity_t* f = pl->enemy;
				OWAB_Jetzt(va("%s, Zeit %d, Ort %d %d %d, Waffe %d, Leben %d, Gegner %s, Figuren %d", level.mapname, level.time,
					static_cast<int>(pl->currentOrigin[0]), static_cast<int>(pl->currentOrigin[1]), static_cast<int>(pl->currentOrigin[2]),
					pl->client->ps.weapon, pl->health, f && f->inuse && f->NPC_type ? f->NPC_type : "keiner", globals.num_entities));
			}
		}
		OWC_Frame(&g_entities[0]); // v2.59 checkpoints, sick bay
		OWI_Frame(&g_entities[0]); // v2.60 the way home to Nur
		OWRS_Frame(&g_entities[0]); // v2.62 Venator, space battle
		OWX_Frame(&g_entities[0]); // Projekt Schwarzer Stern
		OWMP_Frame(&g_entities[0]); // v2.51 Macht-Pruefungen + abilities (self-throttled)
		OWGR_Frame(&g_entities[0]); // v2.61 tombs: echoes, riddle, duel with the spirit, holocron (self-throttled)
		OWR_Frame(&g_entities[0]); // v2.52 Welt-Regisseur: Vorrang, Ruhefenster, Haken, Folgezeile (self-throttled)
		OWSK_Frame(); // v2.54 Sternkarte v29: hooks, marks, wanted line for the galaxy map (self-throttled)
		if (OWX_Hier())
		{
			OW_GefolgeFrame(&g_entities[0]); // the station has its own director; only the people with him come along
			OWSch_Frame(&g_entities[0]);
			OWCR_Frame(&g_entities[0]);
		}
		else if (!OWMP_Aktiv()) // v2.51: on a trial map you are alone (no world scenes, apprentice, reactions)
		{
			OWLD_Frame(&g_entities[0]); // v2.53 landing (ship + camera), landing guards, turf voices, heat
			OWU_Frame(&g_entities[0]); // v2.58: the clock
			OWSD_Frame(&g_entities[0]); // v2.62b small talks over the heads
			OWGD_Frame(&g_entities[0]); // v2.63 thoughts
			OWES_Frame(&g_entities[0]); // v2.57 silent scenes (self-throttled)
			OWRH_Frame(&g_entities[0]); // v2.55 spaceport check-in, wardrobe menus
			OWW_Frame(&g_entities[0]); // v2.43 Weltszenen director (self-throttled)
			OWG_Frame(&g_entities[0]); // v2.46 Gefaengnis (self-throttled)
			OW_GefolgeFrame(&g_entities[0]); // v2.61 companions: on every map, also without a walk net
			OWSch_Frame(&g_entities[0]); // v2.47 Schueler (self-throttled)
			OWCR_Frame(&g_entities[0]); // v2.61 the crew
			OWRL_Frame(&g_entities[0]); // v2.64 a life for every role
			OWLA_Frame(&g_entities[0]); // v2.65 shops, services, things
			OWLE_Frame(&g_entities[0]); // v2.63 places that talk, the bridge, the ship
			OWFU_Frame(&g_entities[0]); // v2.66 calls and news
			OWRB_Frame(&g_entities[0]); // v2.66 the flight, the spaceport
			OWBE_Frame(&g_entities[0]); // v2.66 the prisoner
			OWP_Frame(&g_entities[0]); // v2.50 clock, dark side reactions, visions
		}
		OWF_Frame(); // v2.49 hyperspace jump, new hero
		{
			// v2.49 (P1): the boss theme of the map's own music while a duel with a named enemy runs (Vader, legends,
			// mission bosses); back to the normal music after it. Off: ow_musik 0
			static bool boss = false;
			const bool soll = (OW_DuellLaeuft() || OWL_Hoehepunkt()) && gi.cvar("ow_musik", "1", CVAR_ARCHIVE)->integer;
			if (soll && level.dmState != DM_BOSS && level.dmState != DM_DEATH)
			{
				level.dmState = DM_BOSS;
				boss = true;
			}
			else if (!soll && boss)
			{
				boss = false;
				if (level.dmState == DM_BOSS)
				{
					level.dmState = DM_EXPLORE;
				}
			}
		}
		// v2.30 (Joel: Trilla loads the ship and is Kyle): the character used to come back only further down, after
		// the check for walk spots and NPC types. On a map without either it never came back. Now it always does.
		if (g_entities[0].inuse && g_entities[0].client)
		{
			if (!ow_spieler_done && level.time >= 500 && (ow_num_types <= 0 || ow_num_spots <= 0))
			{
				gi.Printf("[OpenWorld] %s: %d NPC-Typen, %d Laufpunkte\n", level.mapname, ow_num_types, ow_num_spots);
			}
			OW_RestorePlayer(&g_entities[0]);
			if (ow_spieler_done)
			{
				OW_GearTick(); // v2.40e
			}
		}
		if ((ow_num_types <= 0 || ow_num_spots <= 0) && !OWX_Hier() && OW_KlonkriegsRegel())
		{
			OW_EntferneThink(); // v2.40: also on maps without our lists (mission maps): no stormtroopers before Order 66
		}
	}
	if (!ow_aktiv || !ow_aktiv->integer || ow_num_types <= 0 || ow_num_spots <= 0 || OWMP_Aktiv() || OWX_Hier())
	{
		return; // v2.51: no life on a trial map
	}
	if (level.time < ow_next_think)
	{
		return;
	}
	ow_next_think = level.time + 250;

	gentity_t* player = &g_entities[0];
	if (!player->inuse || !player->client || player->health <= 0)
	{
		return;
	}

	int alive = 0;
	int waiting_dead = 0;
	int kampf_alive = 0;
	const int player_side = OW_PlayerSide();
	const bool side_check = level.time >= ow_next_side_check;
	if (side_check && g_entities[0].inuse && g_entities[0].client &&
		(g_entities[0].client->playerTeam != TEAM_PLAYER || g_entities[0].client->enemyTeam != TEAM_ENEMY))
	{
		// The character menu (team enemy/solo/neutral) or the dark side check can put the player on another team.
		// Then the game's own AI attacks him no matter what our rules say. In the open world our sides decide.
		g_entities[0].client->playerTeam = TEAM_PLAYER;
		g_entities[0].client->enemyTeam = TEAM_ENEMY;
		OW_Debug("Spieler-Team auf PLAYER gesetzt (die Open World entscheidet, wer angreift)");
	}
	if (side_check)
	{
		OW_ForeignTeams(player_side);
	}
	if (side_check)
	{
		OW_JediHunt(player_side);
	}
	if (side_check)
	{
		ow_next_side_check = level.time + 1000;
		if (player_side != ow_last_side)
		{
			// new side: nobody holds a grudge from before (except someone the player started a fight with in a dialogue)
			memset(ow_alarm, 0, sizeof ow_alarm);
			for (auto& h : ow_hostile_until)
			{
				if (h != 0x7fffffff)
				{
					h = 0;
				}
			}
			gi.Printf("[OpenWorld] Deine Seite: %s\n", player_side == 1 ? "Helle Seite" : player_side == 2 ? "Dunkle Seite" : "Neutral");
			ow_last_side = player_side;
		}
		{
			static int last_fraktion = -1;
			const int k = OW_Fraktion();
			if (last_fraktion < 0 && !OWS_GetWert("moral_v232"))
			{
				// first start with v2.32: until now there was one moral for all factions. A light faction (Rebellen,
				// Jedi) starting dark got that darkness from another faction: it goes to the Inquisitorius / Sith.
				OWS_PutWert("moral_v232", 1);
				const int m = gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer;
				if ((k == 2 || k == 3 || k == 4) && m < 0)
				{
					OWS_PutWert("moral_f6", m);
					OWS_PutWert("moral_f6_da", 1);
					gi.cvar_set("ow_moral", "0");
				}
				OWS_PutWert(va("moral_f%d_da", k), 1);
			}
			if (k != last_fraktion && last_fraktion >= 0)
			{
				// v2.32 (Joel 9.12.: as Jedi im Exil a Jedi refused to join "too much darkness in you" because of
				// the hours played as inquisitor). Moral (light/dark) is kept per faction now, like the orders:
				// leaving a faction stores its moral, joining one brings back what you had there (new: 0).
				OWS_PutWert(va("moral_f%d", last_fraktion), gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer);
				const int had = OWS_GetWert(va("moral_f%d_da", k));
				gi.cvar_set("ow_moral", va("%d", had ? OWS_GetWert(va("moral_f%d", k)) : 0));
				OWS_PutWert(va("moral_f%d_da", last_fraktion), 1);
				OWS_PutWert(va("moral_f%d_da", k), 1);
				gi.Printf("[OpenWorld] Moral dieser Fraktion: %d\n", gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer);
			}
			if (k != last_fraktion && last_fraktion >= 0 && k > 0)
			{
				// joining: your own faction trusts you
				static const int fs[8] = { 0, OW_SEITE_IMPERIUM, OW_SEITE_REBELLEN, OW_SEITE_JEDI, OW_SEITE_JEDI, OW_SEITE_SITH,
					OW_SEITE_IMPERIUM, OW_SEITE_SEPARATISTEN };
				if (OW_Ruf(fs[k]) < 50)
				{
					OWS_PutWert(va("ruf_%s", OW_SeiteWort(fs[k])), 50);
				}
				gi.Printf("[OpenWorld] Neue Fraktion: %d\n", k);
			}
			const int fsk = k == 2 ? OW_SEITE_REBELLEN : k == 3 || k == 4 ? OW_SEITE_JEDI : k == 5 ? OW_SEITE_SITH :
				k == 7 ? OW_SEITE_SEPARATISTEN : OW_SEITE_IMPERIUM;
			if (k > 0 && OW_Ruf(fsk) < 50 && last_fraktion < 0)
			{
				// first check after loading: same rule
				OWS_PutWert(va("ruf_%s", OW_SeiteWort(fsk)), 50);
			}
			last_fraktion = k;
		}
	}
	const int respawn_ms = (ow_respawn ? ow_respawn->integer : 20) * 1000;

	OW_RestorePlayer(player);
	OW_WegAssign(player);
	// v2.43: the old ambient arrest (OW_SzeneArrest) is replaced by the Weltszenen director (OWW_Frame)
	OWL_Think(player); // v2.39 mission level: stations one after the other (builds the way before the figures are placed)
	OW_PlaceAutoFixes(player);
	OW_FixThink(player);
	OW_EntferneThink();
	OW_EventThink(player);
	OW_LotseThink(player);

	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		gentity_t* e = &g_entities[i];
		if (!OW_IsOurs(e))
		{
			continue;
		}
		// the player hurt someone of a faction: that faction fights him for a minute
		// v2.62b (Joel: "purge trooper steht wieder auf und greift an, andere auch"): never in a training duel
		if (OW_Duellruhe(i))
		{
			ow_last_hp[i] = e->health; // a hit that went wide in a duel is not counted later either
		}
		else
		{
			const int ti = ow_type_of[i];
			if (ti >= 0 && ti < ow_num_types && ow_types[ti].seite != OW_SEITE_KEINE && e->health < ow_last_hp[i] &&
				e->enemy == player)
			{
				if (ow_alarm[ow_types[ti].seite] < level.time)
				{
					OW_Debug("Alarm: du hast %s angegriffen", ow_types[ti].name);
					if (ow_types[ti].seite == OW_LawSeite())
					{
						OW_FahndungAdd(15);
					}
				}
				if (ow_types[ti].syn1)
				{
					ow_syn_alarm[ow_types[ti].syn1 - 1] = level.time + 30000;
				}
				else
				{
					ow_alarm[ow_types[ti].seite] = level.time + 30000;
				}
			}
			if (e->health < ow_last_hp[i] && e->enemy == player)
			{
				ow_player_hurt[i] = level.time;
			}
			ow_last_hp[i] = e->health;
		}
		// a citizen who walks unarmed draws his gun as soon as he fights anyone (any reason, any team),
		// otherwise he punches with his fists and his gun AI stands still
		if (ow_gun_of[i] && e->health > 0 && e->client && e->client->ps.weapon == WP_MELEE && e->enemy &&
			e->enemy->inuse && e->enemy->health > 0)
		{
			G_SetWeapon(e, ow_gun_of[i]);
		}
		if (!OWES_Ist(i)) OW_StepAside(e, player);
		if (ow_leaving[i] && level.time > ow_leaving[i] &&
			(!OW_PlayerCanSee(player, e->currentOrigin) || level.time > ow_leaving[i] + 6000))
		{
			// "abgang": walked off, now gone
			if (e->NPC && e->NPC->tempGoal)
			{
				G_FreeEntity(e->NPC->tempGoal);
				e->NPC->tempGoal = nullptr;
			}
			G_FreeEntity(e);
			continue;
		}
		if (e->health <= 0)
		{
			if (!ow_dead_seen[i])
			{
				ow_dead_seen[i] = 1;
				OW_BeglDied(i);
				OWV_Tot(i); // v2.38 interrogation: friend / favour target down?
				ow_kadett[i] = false;
				if (ow_type_of[i] >= 0 && ow_type_of[i] < ow_num_types && ow_types[ow_type_of[i]].unique)
				{
					// a known character is gone until the next map load (Joel 2026-12-04: no longer dead for good)
					ow_types[ow_type_of[i]].unique_dead = true;
				}
				if (ow_player_hurt[i] && level.time - ow_player_hurt[i] < 10000 && ow_type_of[i] >= 0 &&
					ow_type_of[i] < ow_num_types)
				{
					// the player killed him: his faction likes the player less, their enemies more
					const int ks = ow_types[ow_type_of[i]].seite;
					if (ow_types[ow_type_of[i]].syn1)
					{
						OW_SynKill(ow_types[ow_type_of[i]].syn1 - 1);
					}
					OW_RufAddSeite(ks, -5);
					OW_RufAddSeite(OW_Gegenseite(ks), 2);
					OW_AngstTod(i);
					OW_KyberBeute(); // v2.36
					// organisations put a price on your head (not the law: that is the wanted level)
					// v2.32 (Joel 9.12.: "das Kopfgeld fuellt sich zu schnell", 3950 Cr from droids): far less per
					// kill, and at most 600 Cr per map visit from kills (OW_KopfgeldKill)
					if (ks == OW_SEITE_HUTTEN)
					{
						OW_KopfgeldKill(0, 120);
					}
					else if (ks == OW_SEITE_BANDE)
					{
						OW_KopfgeldKill(1, 30);
					}
					else if (ks == OW_SEITE_SEPARATISTEN && ow_aera && ow_aera->integer == 1 && OW_Fraktion() != 7)
					{
						OW_KopfgeldKill(2, 25);
					}
					if (ks == OW_LawSeite())
					{
						OW_FahndungAdd(ow_event_npc[i] == 3 ? 10 : 25); // pursuers count little: no endless chain
					}
				}
				ow_player_hurt[i] = 0;
				if (ow_event_npc[i] == 1 && Distance(e->currentOrigin, player->currentOrigin) < 1500.0f)
				{
					ow_event_pay += ow_event_reward;
				}
				else if (ow_event_npc[i] == 2)
				{
					OWS_PutWert("rivalen_besiegt", OWS_GetWert("rivalen_besiegt") + 1);
					if (i == ow_nem_any && OW_NemZufall())
					{
						// v2.32: a random nemesis is dead. Sometimes his brother swears revenge.
						const bool bruder = Q_irand(1, 100) <= 50;
						OW_NemChronik(va("%s ist gefallen.%s", ow_nem_name, bruder ? " Man sagt, er hatte einen Bruder..." : ""));
						OW_NemEnde(bruder);
					}
					else if (i == ow_nem_any)
					{
						OW_NemChronik(va("%s ist gefallen.", ow_nem_name));
					}
					OWS_PutWert("nemesis", 0); // a new nemesis may come
					ow_nemesis_ent = -1;
					ow_nem_any = -1;
					gi.cvar_set("ow_credits", va("%d", gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer + 250));
					OW_Holonetz(va("HOLONETZ: Die Gilde meldet: %s ist gefallen. Seine Beute gehoert dir: 250 Credits.",
						e->fullName ? e->fullName : "Dein Rivale"));
				}
				ow_event_npc[i] = 0;
				if (ow_fix_of[i] >= 0)
				{
					ow_fix_t& f = ow_fix[ow_fix_of[i]];
					if (ow_fix_fluechtig[ow_fix_of[i]])
					{
						ow_fix_weg[ow_fix_of[i]] = true;
						if (ow_syn_herr >= 0 && ow_player_hurt[i])
						{
							OW_SynAdd(ow_syn_herr, -3, "hier", false); // a collector less: the owner looks weak
						}
					}
					if (f.einzig)
					{
						OWS_SetGone(OW_FixKey(f));
					}
					if (f.quest >= 0 && OWQ_HatKampf(f.quest))
					{
						ow_fix_tot[ow_fix_of[i]] = true; // v2.37: stays dead until the next map load
					}
					if (!Q_stricmpn(f.name, "auftrag", 7) && f.show[0])
					{
						// "Kopf_Neeto_Raal": the proof for Jabba
						char k[40];
						Q_strncpyz(k, va("Kopf_%s", f.show), sizeof k);
						for (char* c = k; *c; c++)
						{
							*c = *c == ' ' ? '_' : *c;
						}
						Q_strncpyz(ow_corpse_kopf[i], k, sizeof ow_corpse_kopf[0]);
					}
					if (f.name[0])
					{
						// v2.35: did the player land the last blows? (rival inquisitor race)
						ow_tod_spieler = ow_player_hurt[i] && level.time - ow_player_hurt[i] < 10000;
						OWQ_FigureDied(f.name, f.einzig);
					}
					f.ent = -1;
					f.next_try = level.time + respawn_ms;
					// v2.56 (Joel: Bespin, Dantooine, Hondo end with "gescheitert" or hang): whoever still has to talk in
					// an authored mission does not stay dead. He is found beaten, at the place where he fell.
					if (const int z = f.name[0] && f.quest >= 0 ? OWQ_FigurZurueck(f.quest, f.name, true) : 0)
					{
						const int fi = ow_fix_of[i];
						ow_fix_tot[fi] = false;
						ow_fix_knie[fi] = z == 2;
						const int sp = OW_NearestSpot(e->currentOrigin);
						if (sp >= 0 && OW_SpotGuete(sp) > 0)
						{
							VectorCopy(ow_spots[sp], f.pos);
						}
						f.next_try = level.time + 500;
						gi.Printf("[OpenWorld] Figur '%s' wird noch gebraucht und kommt zurueck\n", f.name);
						ow_fix_of[i] = -1;
						G_FreeEntity(e); // no second body beside him
						continue;
					}
					ow_fix_of[i] = -1;
					continue;
				}
				if (ow_ort_of[i] >= 0)
				{
					ow_orte[ow_ort_of[i]].blocked_until = level.time + respawn_ms;
				}
				else if (ow_num_deaths < OW_MAX_DEATHS && !owwa_id[i])
				{
					ow_deaths[ow_num_deaths++] = level.time;
				}
				OW_Debug("NPC gestorben, Ersatz in %d s", respawn_ms / 1000);
			}
			continue;
		}
		ow_dead_seen[i] = 0;
		if (ow_ort_of[i] < 0 && ow_fix_of[i] < 0 && !owwa_id[i])
		{
			alive++;
		}
		if (ow_kampf_side[i])
		{
			kampf_alive++;
			OW_KampfThink(e, player_side);
		}
		else if (side_check && !ow_begl_slot[i])
		{
			OW_ApplyTeam(e, player_side);
		}
		if (ow_kadett[i])
		{
			continue; // cadets only follow the player (their own JKA follow behaviour)
		}
		if (ow_role_of[i] == OW_TRUPP && ow_leader_of[i] >= 0)
		{
			const gentity_t* l = &g_entities[ow_leader_of[i]];
			if (!OW_IsOurs(l) || l->health <= 0)
			{
				ow_leader_of[i] = -1; // leader is gone: this one leads now
				e->client->leader = nullptr;
			}
		}
		OW_SzeneThink(e);
		OW_GestenThink(e);
		if (ow_weg_of[i] >= 0)
		{
			OW_WegThink(e);
		}
		else if (ow_fix_of[i] < 0 && !ow_leaving[i] && ow_szene_until[i] < level.time && !owl_mine[i] &&
			(ow_role_of[i] == OW_BUERGER || (ow_role_of[i] == OW_TRUPP && ow_leader_of[i] < 0)))
		{
			OW_Roam(e);
		}
	}

	// deaths younger than the respawn delay still hold their place
	for (int d = 0; d < ow_num_deaths;)
	{
		if (level.time - ow_deaths[d] >= respawn_ms)
		{
			ow_deaths[d] = ow_deaths[--ow_num_deaths];
			continue;
		}
		waiting_dead++;
		d++;
	}

	// NPCs far away and out of sight make room for new ones near the player
	{
		int far_one = -1;
		float far_dist = 4200.0f;
		for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (!OW_IsOurs(e) || e->health <= 0 || ow_ort_of[i] >= 0 || ow_fix_of[i] >= 0 || ow_leaving[i] || e->enemy ||
				ow_kadett[i] || owl_mine[i] || OWES_Ist(i) || owwa_id[i])
			{
				continue;
			}
			const float d = Distance(e->currentOrigin, player->currentOrigin);
			if (d > far_dist && !OW_PlayerCanSee(player, e->currentOrigin))
			{
				far_dist = d;
				far_one = i;
			}
		}
		if (far_one >= 0)
		{
			gentity_t* e = &g_entities[far_one];
			OW_Debug("%s ist weit weg (%.0f), kommt naeher wieder", e->NPC_type, far_dist);
			if (e->NPC && e->NPC->tempGoal)
			{
				G_FreeEntity(e->NPC->tempGoal);
				e->NPC->tempGoal = nullptr;
			}
			G_FreeEntity(e);
			alive--;
		}
	}

	// v2.42e: an authored mission plays here: its own people. v2.44: plus at most 5 civilians of the MISSION's era
	// (no guards, troops, known faces or random fights), so the world still looks like its time.
	const bool ow_autor = OWL_AutorHier();
	ow_mission_aera = ow_autor ? OWL_AutorAera() : 0;
	ow_mission_nur_buerger = ow_autor;
	if (ow_autor)
	{
		const int want = OW_WantedCount() < 5 ? OW_WantedCount() : 5;
		if (ow_mission_aera > 0 && alive + waiting_dead < want && level.time >= ow_next_spawn)
		{
			OW_SpawnOne(player, 1);
			ow_next_spawn = level.time + 900;
		}
		return;
	}
	// busy places first: one NPC per place and think
	for (int o = 0; o < ow_num_orte; o++)
	{
		if (level.time >= ow_orte[o].blocked_until && OW_CountInOrt(o) < ow_orte[o].count)
		{
			OW_FillOrt(player, o);
		}
	}

	// random encounters: a lone Jedi or Sith, or two groups in a fight, somewhere near but out of sight
	if (ow_num_kampfe > 0 && ow_begegnung && ow_begegnung->integer > 0 && level.time >= ow_next_kampf && !OWR_Ruhe())
	{
		const int gap = ow_begegnung->integer * 1000;
		if (kampf_alive < 8 && OW_SpawnKampf(player))
		{
			ow_next_kampf = level.time + Q_irand(gap * 2 / 3, gap * 4 / 3);
		}
		else
		{
			ow_next_kampf = level.time + 5000;
		}
	}

	const int stadt = OW_WantedCount() - OWWA_Think(player, OW_WantedCount(), respawn_ms); // v2.62b: the guards come extra
	if (alive + waiting_dead < stadt && level.time >= ow_next_spawn)
	{
		if (OW_SpawnOne(player, stadt - alive - waiting_dead) > 0)
		{
			// fill the city quickly at the start, then one by one
			ow_next_spawn = level.time + (level.time - ow_level_start < 20000 ? 250 : 700);
		}
		else
		{
			ow_next_spawn = level.time + 500;
		}
	}
}

// ----------------------------------------------------------------------
// Console: "ow_hier 12" marks a busy place (cantina, bar) where the player stands,
// "ow_orte_loeschen" removes all marked places of this map.
// Called from ConsoleCommand (g_svcmds.cpp). Returns true if it was ours.
// ----------------------------------------------------------------------
bool OW_ConsoleCommand(const char* cmd)
{
	extern bool OW_HoloKonsole(const char* c);
	if (OW_HoloKonsole(cmd))
	{
		return true; // Prototyp Runde 10: ow_holo
	}
	if (OWLD_Konsole(cmd)) // v2.53 ow_landung_test
	{
		return true;
	}
	if (OWRH_Konsole(cmd)) // v2.55 ow_rh (spaceports)
	{
		return true;
	}
	if (OWW_Konsole(cmd))
	{
		return true; // v2.43: ow_ereignis
	}
	if (OWP_Konsole(cmd))
	{
		return true;
	}
	if (OWF_Konsole(cmd))
	{
		return true;
	}
	if (OWX_Konsole(cmd)) // ow_stern
	{
		return true;
	}
	if (OWRS_Konsole(cmd)) // v2.62: ow_ort, ow_schlacht
	{
		return true;
	}
	if (OWFU_Konsole(cmd) || OWRB_Konsole(cmd) || OWBE_Konsole(cmd)) // v2.66: ow_funk, ow_flug, ow_gefangener
	{
		return true;
	}
	if (OWLA_Konsole(cmd) || OWRL_Konsole(cmd) || OWLE_Konsole(cmd) || OWCR_Konsole(cmd) || OWGR_Konsole(cmd)) // v2.61: ow_crew, ow_grab_test
	{
		return true;
	}
	if (OWSch_Konsole(cmd))
	{
		return true; // v2.47: ow_schueler
	}
	if (OWMP_Konsole(cmd))
	{
		return true; // v2.51: ow_pruefung
	}
	if (OWL_Konsole(cmd))
	{
		return true;
	}
	if (OWT_Test(cmd)) return true;
	if (!Q_stricmp(cmd, "ow_hier"))
	{
		const gentity_t* player = &g_entities[0];
		if (!player->client)
		{
			return true;
		}
		int n = gi.argc() > 1 ? atoi(gi.argv(1)) : 10;
		if (n <= 0)
		{
			n = 10;
		}
		if (n > OW_ORT_SPOTS)
		{
			n = OW_ORT_SPOTS;
		}
		const char* line = va("ort %.0f %.0f %.0f %d\r\n", player->currentOrigin[0], player->currentOrigin[1],
			player->currentOrigin[2], n);
		fileHandle_t f = 0;
		gi.FS_FOpenFile(OW_OrteFile(), &f, FS_APPEND);
		if (!f)
		{
			gi.Printf(S_COLOR_RED "[OpenWorld] Konnte %s nicht schreiben\n", OW_OrteFile());
			return true;
		}
		gi.FS_Write(line, strlen(line), f);
		gi.FS_FCloseFile(f);

		if (ow_num_orte < OW_MAX_ORTE)
		{
			ow_ort_t& o = ow_orte[ow_num_orte];
			VectorCopy(player->currentOrigin, o.pos);
			o.count = n;
			o.blocked_until = 0;
			OW_BuildOrtSpots(o);
			ow_num_orte++;
			gi.Printf(S_COLOR_GREEN "[OpenWorld] Belebter Ort %d gespeichert: %d NPCs, %d Plaetze gefunden\n",
				ow_num_orte, n, o.num_spots);
		}
		return true;
	}
	if (!Q_stricmp(cmd, "ow_platz"))
	{
		// ow_platz TYP [ROLLE] [SEITE]: a fixed NPC here, looking where you look.
		// ow_platz NAME: moves the named figure (e.g. a quest figure) of this map here.
		const gentity_t* player = &g_entities[0];
		if (!player->client || gi.argc() < 2)
		{
			gi.Printf("ow_platz TYP [wache|buerger] [SEITE]  oder  ow_platz FIGURNAME\n");
			return true;
		}
		const char* what = gi.argv(1);
		const float yaw = player->client->ps.viewangles[YAW];
		const vec3_t& o = player->currentOrigin;
		int fig = -1;
		for (int i = 0; i < ow_num_fix; i++)
		{
			if (ow_fix[i].name[0] && !Q_stricmp(ow_fix[i].name, what))
			{
				fig = i;
			}
		}
		const char* line;
		if (fig >= 0)
		{
			line = va("figurplatz %s %.0f %.0f %.0f %.0f\r\n", ow_fix[fig].name, o[0], o[1], o[2], yaw);
		}
		else
		{
			const char* role = gi.argc() > 2 ? gi.argv(2) : "wache";
			const char* seite = gi.argc() > 3 ? gi.argv(3) : "";
			line = va("platz %s %.0f %.0f %.0f %.0f %s %s\r\n", what, o[0], o[1], o[2], yaw, role, seite);
		}
		fileHandle_t f = 0;
		gi.FS_FOpenFile(OW_PlaetzeFile(), &f, FS_APPEND);
		if (!f)
		{
			gi.Printf(S_COLOR_RED "[OpenWorld] Konnte %s nicht schreiben\n", OW_PlaetzeFile());
			return true;
		}
		gi.FS_Write(line, strlen(line), f);
		gi.FS_FCloseFile(f);
		gi.Printf(S_COLOR_GREEN "[OpenWorld] Gespeichert in %s: %s", OW_PlaetzeFile(), line);
		if (fig >= 0)
		{
			ow_fix_t& fx = ow_fix[fig];
			VectorCopy(o, fx.pos);
			fx.yaw = yaw;
			fx.autopos = false;
			if (fx.ent >= 0 && OW_IsOurs(&g_entities[fx.ent]) && g_entities[fx.ent].health > 0)
			{
				G_FreeEntity(&g_entities[fx.ent]); // comes back at the new place
				fx.ent = -1;
			}
			fx.next_try = level.time + 1500;
			gi.Printf("Geh ein paar Schritte weg, dann steht %s hier.\n", fx.name);
		}
		return true;
	}
	if (!Q_stricmp(cmd, "ow_hierher"))
	{
		// v2.37b (Joel 9.12.: Palpatine steht am Empfang statt im Buero). Sternkarte-Knopf:
		// ow_hierher NAME1 [NAME2 ...]: the first figure stands where you stand, the others beside and behind you.
		// Saved for this map (also for figures that are not here right now). Unknown names do nothing.
		const gentity_t* player = &g_entities[0];
		if (!player->client || gi.argc() < 2)
		{
			return true;
		}
		const float yaw = player->client->ps.viewangles[YAW];
		vec3_t fwd, right;
		const vec3_t ang = { 0, yaw, 0 };
		AngleVectors(ang, fwd, right, nullptr);
		static const float off[6][2] = { { 0, 0 }, { -40, -90 }, { -40, 90 }, { -120, -60 }, { -120, 60 }, { -160, 0 } };
		fileHandle_t f = 0;
		gi.FS_FOpenFile(OW_PlaetzeFile(), &f, FS_APPEND);
		int moved = 0;
		for (int a = 1; a < gi.argc() && a <= 6; a++)
		{
			const char* nm = gi.argv(a);
			vec3_t o;
			VectorCopy(player->currentOrigin, o);
			VectorMA(o, off[a - 1][0], fwd, o);
			VectorMA(o, off[a - 1][1], right, o);
			if (f)
			{
				const char* line = va("figurplatz %s %.0f %.0f %.0f %.0f\r\n", nm, o[0], o[1], o[2], yaw);
				gi.FS_Write(line, strlen(line), f);
			}
			for (int i = 0; i < ow_num_fix; i++)
			{
				if (!ow_fix[i].name[0] || Q_stricmp(ow_fix[i].name, nm))
				{
					continue;
				}
				ow_fix_t& fx = ow_fix[i];
				VectorCopy(o, fx.pos);
				fx.yaw = yaw;
				fx.autopos = false;
				if (fx.ent >= 0 && OW_IsOurs(&g_entities[fx.ent]) && g_entities[fx.ent].health > 0)
				{
					G_FreeEntity(&g_entities[fx.ent]); // comes back at the new place
					fx.ent = -1;
				}
				fx.next_try = level.time + 1500;
				moved++;
			}
		}
		if (f)
		{
			gi.FS_FCloseFile(f);
		}
		OW_Holonetz(moved ? "Gespeichert. Geh ein paar Schritte weg, dann stehen sie hier." : "Gespeichert fuer diese Karte. Sie stehen ab jetzt hier, wenn sie erscheinen.");
		return true;
	}
	if (!Q_stricmp(cmd, "ow_befehl"))
	{
		OWF_Befehl();
		return true;
	}
	if (!Q_stricmp(cmd, "ow_auftrag"))
	{
		extern void OWF_FreierAuftrag();
		OWF_FreierAuftrag(); // v2.35c
		return true;
	}
	if (!Q_stricmp(cmd, "ow_syndikat_auftrag"))
	{
		// star map button: a job of the player's syndicate
		extern const char* OW_SynCommand(const char* w2, const char* w3, int npc);
		if (OW_SynMitglied() < 0)
		{
			OW_Holonetz("Du gehoerst keinem Syndikat an. Kontakte: Jabbas Palast, Coruscant-Unterwelt (Nacht), Coruscant Heights, Nar Shaddaa Versteck (Klonkriege), Dex Diner und Sundari (Imperium).");
		}
		else
		{
			OW_SynCommand("auftrag", "", -1);
		}
		return true;
	}
	if (!Q_stricmp(cmd, "ow_fahndung_weg"))
	{
		// also forgives bad reputation (factions that attack on sight)
		for (int k = 1; k < OW_SEITE_BANDE; k++)
		{
			if (OW_Ruf(k) < 0)
			{
				OWS_PutWert(va("ruf_%s", OW_SeiteWort(k)), 0);
			}
		}
		OW_Holonetz("Fahndung geloescht. Alle Fraktionen haben dir vergeben.");
		ow_fahndung = 0;
		ow_law_seen = 0;
		for (auto& h : ow_hostile_until)
		{
			if (h != 0x7fffffff)
			{
				h = 0;
			}
		}
		memset(ow_alarm, 0, sizeof ow_alarm);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_weg") || !Q_stricmp(cmd, "ow_weg_neu"))
	{
		// ow_weg: this spot becomes the next point of the route; ow_weg_neu: start a new route here
		const gentity_t* player = &g_entities[0];
		if (!player->client)
		{
			return true;
		}
		if (!Q_stricmp(cmd, "ow_weg_neu") || ow_weg_cur <= 0 || ow_wege[ow_weg_cur - 1].n >= OW_WEG_PUNKTE)
		{
			ow_weg_cur = 0;
			for (int r = 0; r < OW_MAX_WEGE; r++)
			{
				if (ow_wege[r].n == 0)
				{
					ow_weg_cur = r + 1;
					break;
				}
			}
			if (!ow_weg_cur)
			{
				gi.Printf(S_COLOR_RED "[OpenWorld] Diese Karte hat schon %d Wege\n", OW_MAX_WEGE);
				return true;
			}
		}
		ow_weg_t& w = ow_wege[ow_weg_cur - 1];
		VectorCopy(player->currentOrigin, w.p[w.n]);
		w.n++;
		const char* line = va("weg %d %.0f %.0f %.0f\r\n", ow_weg_cur, player->currentOrigin[0], player->currentOrigin[1],
			player->currentOrigin[2]);
		fileHandle_t f = 0;
		gi.FS_FOpenFile(va("openworld/%s_wege.txt", level.mapname), &f, FS_APPEND);
		if (f)
		{
			gi.FS_Write(line, strlen(line), f);
			gi.FS_FCloseFile(f);
		}
		gi.Printf(S_COLOR_GREEN "[OpenWorld] Weg %d: Punkt %d gesetzt\n", ow_weg_cur, w.n);
		OW_Holonetz(va("Weg %d: Punkt %d gesetzt", ow_weg_cur, w.n));
		return true;
	}
	if (!Q_stricmp(cmd, "ow_wege_loeschen"))
	{
		fileHandle_t f = 0;
		gi.FS_FOpenFile(va("openworld/%s_wege.txt", level.mapname), &f, FS_WRITE);
		if (f)
		{
			const char* head = "# Laufwege, mit ow_weg gesetzt\r\n";
			gi.FS_Write(head, strlen(head), f);
			gi.FS_FCloseFile(f);
		}
		memset(ow_wege, 0, sizeof ow_wege);
		memset(ow_weg_of, -1, sizeof ow_weg_of);
		ow_weg_cur = 0;
		gi.Printf(S_COLOR_GREEN "[OpenWorld] Alle Laufwege dieser Karte geloescht\n");
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tagebuch"))
	{
		OW_OpenJournal();
		return true;
	}
	// v2.36 hero loadouts (star map page "Helden")
	if (!Q_stricmp(cmd, "ow_held_speichern"))
	{
		OWH_Speichern(gi.argc() > 1 ? atoi(gi.argv(1)) : 0);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_held_laden"))
	{
		OWH_Laden(gi.argc() > 1 ? atoi(gi.argv(1)) : 0);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_o66"))
	{
		OWO_Start(gi.argc() > 1 ? gi.argv(1) : "");
		return true;
	}
	if (!Q_stricmp(cmd, "ow_haken"))
	{
		OWSK_Haken(gi.argc() > 1 ? atoi(gi.argv(1)) : 1); // v2.54 star map: start a next step
		return true;
	}
	if (!Q_stricmp(cmd, "ow_mission"))
	{
		OWM_Start(gi.argc() > 1 ? gi.argv(1) : ""); // v2.42 authored missions (star map)
		return true;
	}
	if (!Q_stricmp(cmd, "ow_kartell"))
	{
		extern void OWK_Start(const char* key, const char* arg);
		OWK_Start(gi.argc() > 1 ? gi.argv(1) : "", gi.argc() > 2 ? gi.argv(2) : ""); // v2.46 Unterwelt
		return true;
	}
	if (!Q_stricmp(cmd, "ow_gefaengnis"))
	{
		extern void OWG_Befehl(const char* what);
		OWG_Befehl(gi.argc() > 1 ? gi.argv(1) : ""); // v2.46 Gefaengnis (test / dialogue)
		return true;
	}
	if (!Q_stricmp(cmd, "ow_szene") && gi.argc() > 1)
	{
		extern bool OWZ_Play(const char* name, int station);
		OWZ_Play(gi.argv(1), -1); // v2.42 test a scene
		return true;
	}
	if (!Q_stricmp(cmd, "ow_held_neu"))
	{
		OWH_Neu();
		return true;
	}
	if (!Q_stricmp(cmd, "ow_neustart"))
	{
		OWQ_Reset();
		gi.Printf(S_COLOR_GREEN "[OpenWorld] Quests, Quest-Gegenstaende und tote Figuren zurueckgesetzt. Karte neu laden.\n");
		return true;
	}
	if (!Q_stricmp(cmd, "ow_orte_loeschen"))
	{
		fileHandle_t f = 0;
		gi.FS_FOpenFile(OW_OrteFile(), &f, FS_WRITE);
		if (f)
		{
			const char* head = "# belebte Orte, mit ow_hier gesetzt\r\n";
			gi.FS_Write(head, strlen(head), f);
			gi.FS_FCloseFile(f);
		}
		ow_num_orte = 0;
		for (auto& o : ow_ort_of)
		{
			o = -1;
		}
		gi.Printf(S_COLOR_GREEN "[OpenWorld] Alle belebten Orte dieser Karte geloescht\n");
		return true;
	}
	return false;
}

// ----------------------------------------------------------------------
// For the dialogue system (g_openworld_dialog.cpp)
// ----------------------------------------------------------------------
// role name of one of our living NPCs ("buerger", "wache", "gegner", "trupp", "gruppe"), nullptr if not ours
const char* OW_NpcRoleName(const int entnum)
{
	if (entnum < MAX_CLIENTS || entnum >= MAX_GENTITIES)
	{
		return nullptr;
	}
	const gentity_t* e = &g_entities[entnum];
	if (!OW_IsOurs(e) || e->health <= 0)
	{
		return nullptr;
	}
	if (ow_begl_slot[entnum])
	{
		return "begleiter";
	}
	return OW_RoleName(ow_role_of[entnum]);
}

// v2.28: the NPC's side as a word ("jedi", "republik" ...) for dialogues per side ("dialog jedi")
const char* OW_NpcSeiteName(const int entnum)
{
	if (entnum < MAX_CLIENTS || entnum >= MAX_GENTITIES || !OW_IsOurs(&g_entities[entnum]))
	{
		return "";
	}
	const int ti = ow_type_of[entnum];
	if (ti < 0 || ti >= ow_num_types || ow_types[ti].seite == OW_SEITE_KEINE)
	{
		return "";
	}
	return OW_SeiteWort(ow_types[ti].seite);
}

// v2.28: the player's dialogue styles, most fitting first (dialoge.txt "stil NAME | text")
int OW_StilListe(char out[][16], const int max)
{
	int n = 0;
	auto add = [&](const char* w)
	{
		if (n < max)
		{
			Q_strncpyz(out[n++], w, 16);
		}
	};
	const int fk = OW_Fraktion();
	const int side = OW_PlayerSide();
	if (OW_Klasse())
	{
		add("klon");
	}
	else if (fk == 1)
	{
		add("imperium");
	}
	else if (fk == 2)
	{
		add("rebell");
	}
	else if (fk == 3)
	{
		add("exil");
		add("jedi");
	}
	else if (fk == 4)
	{
		add("orden");
		add("jedi");
	}
	else if (fk == 5)
	{
		add("sith");
	}
	else if (fk == 6)
	{
		add("inquisitor");
		add("sith");
	}
	else if (fk == 7)
	{
		add("separatist"); // v2.32: Konfoederation unabhaengiger Systeme
	}
	else
	{
		const gentity_t* pl = &g_entities[0];
		const bool saber = pl->client && (pl->client->ps.weapons[WP_SABER] || pl->client->ps.weapon == WP_SABER);
		if (OWS_GetWert("syn_mitglied") > 0)
		{
			add("syndikat");
		}
		if (saber && side == 1)
		{
			add("jedi");
		}
		else if (saber && side == 2)
		{
			add("sith");
		}
		add("jaeger");
	}
	add(side == 1 ? "hell" : side == 2 ? "dunkel" : "neutral");
	return n;
}

// "braucht fraktion NAME": jaeger imperium rebellen exil orden sith inquisitor (also "jedi" = exil or orden)
bool OW_FraktionIs(const char* w)
{
	static const char* names[8] = { "jaeger", "imperium", "rebellen", "exil", "orden", "sith", "inquisitor", "separatisten" };
	if (!Q_stricmp(w, "kus") || !Q_stricmp(w, "separatist"))
	{
		return OW_Fraktion() == 7;
	}
	const int fk = OW_Fraktion();
	if (!Q_stricmp(w, "jedi"))
	{
		return fk == 3 || fk == 4;
	}
	return !Q_stricmp(w, names[fk]) || (!Q_stricmp(w, "rebell") && fk == 2);
}

bool OW_SeiteIs(const char* w)
{
	const int side = OW_PlayerSide();
	return (!Q_stricmp(w, "hell") && side == 1) || (!Q_stricmp(w, "dunkel") && side == 2) ||
		(!Q_stricmp(w, "neutral") && side == 0);
}

bool OW_AeraIs(const char* w)
{
	const int a = ow_aera ? ow_aera->integer : 1;
	return (!Q_stricmp(w, "klonkriege") && a == 1) || (!Q_stricmp(w, "imperium") && a == 2) ||
		(!Q_stricmp(w, "order66") && a == 3);
}

// is the NPC one of those a Jedi mind trick does not work on (Hutts, Toydarians: Episode I and VI)
bool OW_NpcTrickImmun(const int entnum)
{
	if (entnum < 0 || entnum >= MAX_GENTITIES || !g_entities[entnum].NPC_type)
	{
		return false;
	}
	const char* t = g_entities[entnum].NPC_type;
	return Q_stristr(t, "hutt") || Q_stristr(t, "jabba") || Q_stristr(t, "toydar") || Q_stristr(t, "watto");
}

// v2.30: is this a plain soldier of the player's own faction? (no known characters, no citizens)
static bool OW_TruppePasst(const int npc)
{
	if (npc < MAX_CLIENTS || npc >= MAX_GENTITIES || !OW_IsOurs(&g_entities[npc]) || ow_begl_slot[npc] ||
		ow_fix_of[npc] >= 0)
	{
		return false;
	}
	const int ti = ow_type_of[npc];
	if (ti < 0 || ti >= ow_num_types || ow_types[ti].unique || ow_types[ti].syn1)
	{
		return false;
	}
	const int r = ow_role_of[npc];
	if (r != OW_WACHE && r != OW_TRUPP)
	{
		return false;
	}
	const int s = ow_types[ti].seite;
	const int a = ow_aera ? ow_aera->integer : 1;
	if (OW_Klasse())
	{
		return s == OW_SEITE_REPUBLIK || (a == 3 && s == OW_SEITE_IMPERIUM);
	}
	switch (OW_Fraktion())
	{
	case 1: return s == OW_SEITE_IMPERIUM;
	case 2: return s == OW_SEITE_REBELLEN;
	case 3: return s == OW_SEITE_JEDI;
	case 4: return s == OW_SEITE_JEDI || s == OW_SEITE_REPUBLIK;
	case 5: return s == OW_SEITE_SITH || (a == 1 ? s == OW_SEITE_SEPARATISTEN : s == OW_SEITE_IMPERIUM);
	case 6: return s == OW_SEITE_IMPERIUM || s == OW_SEITE_SITH;
	case 7: return s == OW_SEITE_SEPARATISTEN && a == 1;
	default: return false;
	}
}

static const char* OW_TruppeName(const int npc)
{
	const char* t = g_entities[npc].NPC_type ? g_entities[npc].NPC_type : "";
	const int ti = ow_type_of[npc];
	const int s = ti >= 0 && ti < ow_num_types ? ow_types[ti].seite : 0;
	const int nr = 1000 + static_cast<int>((static_cast<unsigned>(npc) * 2654435761u + static_cast<unsigned>(level.time)) % 9000u);
	char lt[64];
	Q_strncpyz(lt, t, sizeof lt);
	Q_strlwr(lt);
	if (strstr(lt, "purge"))
	{
		return va("Purge Trooper %d", nr);
	}
	if (strstr(lt, "droid") || s == OW_SEITE_SEPARATISTEN)
	{
		return va("Kampfdroide B1-%d", nr);
	}
	switch (s)
	{
	case OW_SEITE_IMPERIUM: return va("Sturmtruppler TK-%d", nr);
	case OW_SEITE_REPUBLIK: return va("Klon CT-%d", nr);
	case OW_SEITE_REBELLEN: return va("Rebellensoldat %d", nr);
	case OW_SEITE_SITH: return va("Sith-Akolyth %d", nr);
	case OW_SEITE_JEDI: return strstr(lt, "templeguard") ? va("Tempelwache %d", nr) : OW_BeglName("j", npc);
	default: return va("Soldat %d", nr);
	}
}

// companions: conditions and commands from dialogues
bool OW_BeglCheck(const char* what, const int npc)
{
	if (!Q_stricmp(what, "begleiterplatz"))
	{
		OW_BeglLoad();
		return OW_BeglCount(false) < 2;
	}
	if (!Q_stricmp(what, "truppenplatz"))
	{
		// v2.30 (Joel): a member of a faction may take up to 2 of its soldiers along
		OW_BeglLoad();
		return OW_BeglCount(true) < 2 && OW_TruppePasst(npc);
	}
	if (!Q_stricmp(what, "begleiter"))
	{
		return npc >= 0 && npc < MAX_GENTITIES && ow_begl_slot[npc] != 0;
	}
	if (!Q_stricmp(what, "begleiterwartet"))
	{
		return npc >= 0 && npc < MAX_GENTITIES && ow_begl_wait[npc];
	}
	if (!Q_stricmp(what, "eigenerleute"))
	{
		// the NPC belongs to the player's own syndicate
		if (npc < MAX_CLIENTS || npc >= MAX_GENTITIES || !OW_IsOurs(&g_entities[npc]))
		{
			return false;
		}
		const int ti = ow_type_of[npc];
		return ti >= 0 && ti < ow_num_types && ow_types[ti].syn1 > 0 && ow_types[ti].syn1 - 1 == OW_SynMitglied();
	}
	return false;
}

bool OW_BeglIsCheck(const char* what)
{
	return !Q_stricmp(what, "begleiterplatz") || !Q_stricmp(what, "truppenplatz") || !Q_stricmp(what, "begleiter") ||
		!Q_stricmp(what, "begleiterwartet") ||
		!Q_stricmp(what, "eigenerleute");
}

// "begleiter" / "begleiter aufnehmen" / "begleiter warten" / "begleiter folgen" / "begleiter entlassen"
const char* OW_BeglCmd(const char* w2, const int npc)
{
	if (npc < MAX_CLIENTS || npc >= MAX_GENTITIES || !OW_IsOurs(&g_entities[npc]))
	{
		return "";
	}
	gentity_t* e = &g_entities[npc];
	gentity_t* player = &g_entities[0];
	if (!w2[0] || !Q_stricmp(w2, "aufnehmen"))
	{
		if (ow_begl_slot[npc])
		{
			return "";
		}
		OW_BeglLoad();
		const int ti = ow_type_of[npc];
		if (OW_BeglCount(false) >= 2)
		{
			return "Du hast schon zwei Begleiter.";
		}
		if (ti >= 0 && ti < ow_num_types && ow_types[ti].unique)
		{
			return "Bekannte Figuren gehen ihren eigenen Weg."; // lore: never a permanent companion
		}
		const char* art = OW_BeglArt(npc);
		const char* name = e->fullName && e->fullName[0] && Q_stricmp(e->fullName, e->NPC_type) ? e->fullName : OW_BeglName(art, npc);
		ow_begl_t& b = ow_begl[ow_num_begl++];
		Q_strncpyz(b.type, e->NPC_type, sizeof b.type);
		Q_strncpyz(b.name, name, sizeof b.name);
		Q_strncpyz(b.art, art, sizeof b.art);
		OW_BeglSave();
		e->fullName = G_NewString(b.name);
		OW_BeglFollow(e, ow_num_begl);
		OW_Holonetz(va("BEGLEITER: %s folgt dir jetzt.", b.name));
		return "Begleiter";
	}
	if (!Q_stricmp(w2, "truppe"))
	{
		if (ow_begl_slot[npc])
		{
			return "";
		}
		OW_BeglLoad();
		if (OW_BeglCount(true) >= 2 || ow_num_begl >= OW_BEGL_MAX)
		{
			return "Du hast schon zwei Soldaten dabei.";
		}
		if (!OW_TruppePasst(npc))
		{
			return "";
		}
		char art[8];
		Q_strncpyz(art, va("%st", OW_BeglArt(npc)), sizeof art);
		ow_begl_t& b = ow_begl[ow_num_begl++];
		Q_strncpyz(b.type, e->NPC_type, sizeof b.type);
		Q_strncpyz(b.name, OW_TruppeName(npc), sizeof b.name);
		Q_strncpyz(b.art, art, sizeof b.art);
		OW_BeglSave();
		e->fullName = G_NewString(b.name);
		OW_BeglFollow(e, ow_num_begl);
		OW_Holonetz(va("TRUPPE: %s folgt dir jetzt.", b.name));
		return "Soldat";
	}
	if (!ow_begl_slot[npc])
	{
		return "";
	}
	if (!Q_stricmp(w2, "warten"))
	{
		ow_begl_wait[npc] = true;
		e->client->leader = nullptr;
		e->NPC->behaviorState = e->NPC->defaultBehavior = BS_DEFAULT;
		NPC_SetMoveGoal(e, e->currentOrigin, 16, qfalse);
		return "wartet";
	}
	if (!Q_stricmp(w2, "folgen"))
	{
		e->NPC->tempBehavior = BS_DEFAULT;
		OW_BeglFollow(e, ow_begl_slot[npc]);
		e->client->leader = player;
		return "folgt";
	}
	if (!Q_stricmp(w2, "entlassen"))
	{
		OW_BeglLoad();
		const int k = OW_BeglFindSaved(e->fullName ? e->fullName : "");
		if (k >= 0)
		{
			OW_BeglLeave(k, "geht seinen eigenen Weg.");
		}
		return "entlassen";
	}
	return "";
}

// keeps an NPC from walking off while the player talks to him
void OW_HoldNpc(const int entnum)
{
	if (entnum >= 0 && entnum < MAX_GENTITIES)
	{
		ow_talk_until[entnum] = level.time + 1000;
		if (ow_next_roam[entnum] < level.time + 4000)
		{
			ow_next_roam[entnum] = level.time + 4000;
		}
	}
}

// for quests.txt: a figure of a quest on this map (g_openworld_quest.cpp)
void OW_AddFixed(const char* types, const char* name, const char* show, const vec3_t pos, const float yaw,
	const bool autopos, const char* role, const char* seite, const bool einzig, const int quest, const int ab,
	const int bis)
{
	OW_AddFixedImpl(types, name, show, pos, yaw, autopos, role, seite, einzig, quest, ab, bis);
}

// use key at a corpse of ours: search it. Fills the lines for the box, 0 = no corpse there.
int OW_Loot(const gentity_t* player, char lines[][200], const int max_lines)
{
	if (!ow_aktiv || !ow_aktiv->integer)
	{
		return 0;
	}
	vec3_t fwd;
	AngleVectors(player->client->ps.viewangles, fwd, nullptr, nullptr);
	fwd[2] = 0;
	VectorNormalize(fwd);
	int best = -1;
	float best_d = 130.0f;
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		const gentity_t* e = &g_entities[i];
		if (!OW_IsOurs(e) || e->health > 0)
		{
			continue;
		}
		vec3_t dir;
		VectorSubtract(e->currentOrigin, player->currentOrigin, dir);
		dir[2] = 0;
		const float d = VectorNormalize(dir);
		if (d < best_d && DotProduct(dir, fwd) > 0.3f)
		{
			best_d = d;
			best = i;
		}
	}
	if (best < 0)
	{
		return 0;
	}
	int n = 0;
	auto add = [&](const char* t)
	{
		if (n < max_lines)
		{
			Q_strncpyz(lines[n++], t, 200);
		}
	};
	const gentity_t* e = &g_entities[best];
	add(va("^5%s", e->fullName ? e->fullName : e->NPC_type ? e->NPC_type : "Leiche"));
	add("");
	if (ow_looted[best])
	{
		add("Hier ist nichts mehr zu holen.");
		return n;
	}
	ow_looted[best] = 1;
	const int ti = ow_type_of[best];
	const int seite = ti >= 0 && ti < ow_num_types ? ow_types[ti].seite : OW_SEITE_KEINE;
	if (ow_corpse_kopf[best][0])
	{
		OWS_AddDing(ow_corpse_kopf[best], 1);
		char shown[40];
		Q_strncpyz(shown, ow_corpse_kopf[best], sizeof shown);
		for (char* c = shown; *c; c++)
		{
			*c = *c == '_' ? ' ' : *c;
		}
		add(va("^3+1 %s ^7(Beweis fuer Jabbas Vermittler)", shown));
	}
	const bool droid = e->NPC_type && (Q_stristr(e->NPC_type, "droid") != nullptr);
	int cr = droid ? 0 : Q_irand(3, 30);
	if (seite == OW_SEITE_HUTTEN || seite == OW_SEITE_BANDE)
	{
		cr += Q_irand(5, 25);
	}
	if (ow_event_npc[best] == 2 || (ti >= 0 && ti < ow_num_types && ow_types[ti].unique))
	{
		cr += 150;
	}
	if (cr > 0)
	{
		gi.cvar_set("ow_credits", va("%d", gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer + cr));
		add(va("+%d Credits", cr));
	}
	// a few things that fit who it was (text items, they show up in the journal)
	static const char* truppe[] = { "Energiezelle", "Rationspack", "Ausweiskarte", "Medipack" };
	static const char* unterwelt[] = { "Spice", "Datenkarte", "Schmuckstueck", "Energiezelle", "Medipack" };
	static const char* droide[] = { "Ersatzteile", "Energiezelle", "Datenchip" };
	static const char* macht[] = { "Kyberkristall", "Holocron-Splitter", "Medipack" };
	const char** pool = unterwelt;
	int np = 5;
	if (droid)
	{
		pool = droide;
		np = 3;
	}
	else if (seite == OW_SEITE_JEDI || seite == OW_SEITE_SITH)
	{
		pool = macht;
		np = 3;
	}
	else if (OW_IsTroopSeite(seite))
	{
		pool = truppe;
		np = 4;
	}
	const int items = Q_irand(0, 100) < 55 ? 1 : Q_irand(0, 100) < 30 ? 2 : 0;
	for (int k = 0; k < items; k++)
	{
		const char* it = pool[Q_irand(0, np - 1)];
		OWS_AddDing(it, 1);
		add(va("+1 %s", it));
	}
	if (n <= 2)
	{
		add("Nichts Brauchbares.");
	}
	return n;
}

// reputation / wanted level for dialogues ("ruf hutten +5", "fahndung -100", "braucht ruf ...", "braucht fahndung N")
int OW_RufWort(const char* seite)
{
	return OW_Ruf(OW_SeiteFromWord(seite));
}

void OW_RufWortAdd(const char* seite, const int n)
{
	OW_RufAddSeite(OW_SeiteFromWord(seite), n);
}

void OW_FahndungDialog(const int n)
{
	OW_FahndungAdd(n);
	if (n < 0)
	{
		ow_law_seen = 0;
	}
}

int OW_FahndungSterne()
{
	return OW_Sterne();
}

// for the screen: factions that attack on sight because of bad reputation ("" = none)
const char* OW_HassText()
{
	static char buf[128];
	buf[0] = 0;
	static const char* names[] = { "", "Republik", "Separatisten", "Imperium", "Rebellen", "Jedi", "Sith", "Hutten" };
	for (int k = 1; k < OW_SEITE_BANDE; k++)
	{
		if (OW_Ruf(k) <= -50)
		{
			Q_strcat(buf, sizeof buf, buf[0] ? ", " : "");
			Q_strcat(buf, sizeof buf, names[k]);
		}
	}
	return buf;
}

// bounty targets and their guards (g_openworld_quest.cpp): placed by themselves, never come back after death
void OW_AddFixedNear(const char* types, const char* name, const char* show, const char* role, const char* seite,
	const int quest, const int ab, const int bis, const char* near)
{
	const vec3_t zero = { 0, 0, 0 };
	// Joel 2026-12-08: special NPCs (targets, Jedi in exile...) must not all look the same. "a|b|c" here is a pool:
	// every figure starts with another installed type (fixed per figure name, so it looks the same after a reload)
	char pool[32][48];
	int np = 0;
	char buf[512];
	Q_strncpyz(buf, types, sizeof buf);
	for (char* t = strtok(buf, "|"); t && np < 32; t = strtok(nullptr, "|"))
	{
		if (OW_NpcExists(t))
		{
			Q_strncpyz(pool[np++], t, sizeof pool[0]);
		}
	}
	if (np > 1)
	{
		unsigned h = 2166136261u;
		for (const char* c = name; c && *c; c++)
		{
			h = (h ^ static_cast<unsigned char>(*c)) * 16777619u;
		}
		h += static_cast<unsigned>(OWS_GetWert("naechster")) * 7u;
		char out[512] = { 0 };
		for (int k = 0; k < np; k++)
		{
			Q_strcat(out, sizeof out, va("%s%s", k ? "|" : "", pool[(h + k) % np]));
		}
		OW_AddFixedImpl(out, name, show, zero, 0, true, role, seite, true, quest, ab, bis, near);
		return;
	}
	OW_AddFixedImpl(types, name, show, zero, 0, true, role, seite, true, quest, ab, bis, near);
}

// short name of a named figure ("" if none), for "dialog figur NAME"
const char* OW_FixName(const int entnum)
{
	if (OW_HoloIs(entnum))
	{
		return ""; // Prototyp: the hologram is nobody's quest figure
	}
	if (const char* l = OWL_FigName(entnum))
	{
		return l; // v2.39 a station figure of the mission level (lvl_posten, lvl_zeuge ...)
	}
	if (entnum >= MAX_CLIENTS && entnum == ow_nem_kapitul)
	{
		return "nemesis"; // v2.32: the nemesis gave up, "dialog figur nemesis"
	}
	if (entnum < MAX_CLIENTS || entnum >= MAX_GENTITIES)
	{
		return "";
	}
	if (ow_fix_of[entnum] < 0)
	{
		// v2.40 (Joel: Darth Sidious in the Order 66 mission talked like a normal NPC): a figure that is not ours
		// (placed by the map or by the Movie Duels menu) but has the model of a quest figure that is due now on this
		// map gets that figure's dialogue.
		const gentity_t* e = &g_entities[entnum];
		if (!e->inuse || !e->NPC_type || !e->NPC_type[0] || OW_IsOurs(e))
		{
			return "";
		}
		for (int i = 0; i < ow_num_fix; i++)
		{
			const ow_fix_t& f = ow_fix[i];
			if (!f.name[0] || f.quest < 0 || !OWQ_FigureWanted(f.quest, f.ab, f.bis))
			{
				continue;
			}
			bool passt = false;
			const size_t tl = strlen(e->NPC_type);
			for (const char* t = f.alts; *t && !passt;)
			{
				const char* bar = strchr(t, '|');
				const size_t n = bar ? static_cast<size_t>(bar - t) : strlen(t);
				passt = n == tl && !Q_stricmpn(t, e->NPC_type, static_cast<int>(n));
				t = bar ? bar + 1 : t + n;
			}
			{
				if (passt)
				{
					static int gemeldet = -1;
					if (gemeldet != entnum)
					{
						gemeldet = entnum;
						gi.Printf("[OpenWorld] %s (%s) gehoert nicht zur Open World, bekommt den Dialog von %s\n", e->NPC_type,
							e->fullName ? e->fullName : "", f.name);
					}
					return f.name;
				}
			}
		}
		return "";
	}
	return ow_fix[ow_fix_of[entnum]].name;
}

// v2.38 interrogation: the friend who shows up, or the rival / thief / patrol of a favour. At most 2, they come
// like pursuers (from out of sight, hunting the player), always allowed (like quest figures), never more than once
// per answer. Returns how many came; out gets their entity numbers.
int OW_VerhoerSpawn(const char* types, const int n, const char* seite, int out[2])
{
	const gentity_t* player = &g_entities[0];
	if (!player->inuse || !player->client || n <= 0)
	{
		return 0;
	}
	ow_spawn_vorrang = true;
	ow_last_trupp_n = 0;
	const int k = OW_SpawnTrupp(player, types, n > 2 ? 2 : n, OW_SeiteFromWord(seite));
	ow_spawn_vorrang = false;
	for (int i = 0; i < k && i < 2; i++)
	{
		out[i] = ow_last_trupp[i]->s.number;
	}
	return k < 2 ? k : 2;
}

// "abgang": the NPC walks away and disappears. A named or known figure does not come back.
void OW_SendAway(const int entnum)
{
	if (entnum == ow_besiegt_ent)
	{
		OW_BesiegtLos(); // v2.43: the beaten enemy gets up and goes
	}
	if (entnum < MAX_CLIENTS || entnum >= MAX_GENTITIES)
	{
		return;
	}
	gentity_t* e = &g_entities[entnum];
	if (!OW_IsOurs(e) || e->health <= 0)
	{
		return;
	}
	if (ow_fix_of[entnum] >= 0)
	{
		ow_fix_t& f = ow_fix[ow_fix_of[entnum]];
		if (ow_fix_fluechtig[ow_fix_of[entnum]])
		{
			ow_fix_weg[ow_fix_of[entnum]] = true;
		}
		else if (f.einzig || f.name[0])
		{
			OWS_SetGone(OW_FixKey(f));
		}
		else
		{
			f.next_try = level.time + 120000;
		}
		f.ent = -1;
		ow_fix_of[entnum] = -1;
	}
	else if (ow_type_of[entnum] >= 0 && ow_types[ow_type_of[entnum]].unique)
	{
		ow_types[ow_type_of[entnum]].unique_dead = true; // back after the next map load
	}
	ow_leaving[entnum] = level.time + 3000;
	ow_next_roam[entnum] = 0x7fffffff;
	const gentity_t* pl = &g_entities[0];
	// walk away from the player
	vec3_t dir, target;
	VectorSubtract(e->currentOrigin, pl->currentOrigin, dir);
	dir[2] = 0;
	VectorNormalize(dir);
	VectorMA(e->currentOrigin, 350.0f, dir, target);
	trace_t tr;
	gi.trace(&tr, e->currentOrigin, ow_mins, ow_maxs, target, entnum, MASK_NPCSOLID, static_cast<EG2_Collision>(0), 0);
	vec3_t goal;
	VectorCopy(tr.endpos, goal);
	if (e->NPC)
	{
		e->NPC->scriptFlags &= ~SCF_WALKING;
		NPC_SetMoveGoal(e, goal, 16, qfalse);
	}
}

// "kampf": this NPC fights the player and does not calm down by itself
void OW_MakeHostile(const int entnum)
{
	if (entnum >= MAX_CLIENTS && entnum < MAX_GENTITIES)
	{
		gentity_t* e = &g_entities[entnum];
		if (entnum == ow_besiegt_ent)
		{
			// v2.56: the talk ended in a fight after all: he gets up and fights with half his strength
			ow_kein_knie = entnum;
			OW_BesiegtLos();
			if (e->health > 0 && e->health < e->max_health / 2)
			{
				e->health = e->client->ps.stats[STAT_HEALTH] = e->max_health / 2;
			}
		}
		if (ow_gun_of[entnum] && e->client && e->client->ps.weapon == WP_MELEE)
		{
			G_SetWeapon(e, ow_gun_of[entnum]);
		}
		ow_hostile_until[entnum] = 0x7fffffff;
	}
}

// v2.30: a meeting was a trap: the figure and everyone standing with him attack
void OW_FixGroupHostile(const char* lead)
{
	int li = -1;
	for (int i = 0; i < ow_num_fix; i++)
	{
		if (lead && lead[0] && !Q_stricmp(ow_fix[i].name, lead))
		{
			li = i;
		}
	}
	if (li < 0)
	{
		return;
	}
	gentity_t* player = &g_entities[0];
	for (int i = 0; i < ow_num_fix; i++)
	{
		const int n = ow_fix[i].ent;
		if ((i != li && ow_fix[i].near != li) || n < MAX_CLIENTS || n >= MAX_GENTITIES)
		{
			continue;
		}
		gentity_t* e = &g_entities[n];
		if (!e->inuse || !e->client || !e->NPC || e->health <= 0)
		{
			continue;
		}
		OW_MakeHostile(n);
		e->client->playerTeam = TEAM_ENEMY;
		e->client->enemyTeam = TEAM_PLAYER;
		e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
		e->NPC->scriptFlags &= ~SCF_WALKING;
		G_SetEnemy(e, player);
	}
}

// class Klon for dialogues and the quest log
bool OW_KlasseKlon()
{
	return OW_Klasse();
}

int OW_LegionNow()
{
	return OW_Legion();
}

const char* OW_LegionName(const int l)
{
	return l >= 0 && l < OW_NUM_LEGIONEN ? ow_legionen[l].name : "";
}

// dialogue command "legion N": promotion into legion N (1..6)
void OW_SetLegion(const int l)
{
	if (l < 1 || l >= OW_NUM_LEGIONEN)
	{
		return;
	}
	gi.cvar_set("ow_legion", va("%d", l));
	OWS_PutWert("klon_befoerdert", 1);
	OW_Holonetz(va("BEFOERDERUNG: Du dienst jetzt in der %s. Die Legion kannst du in der Sternkarte wechseln.", ow_legionen[l].name));
}

// HUD and quest log: bounty on the player and the nemesis
int OW_KopfgeldAufDich()
{
	return OW_KopfgeldSumme();
}

const char* OW_KopfgeldAuftraggeber()
{
	return OW_KopfgeldVon();
}

// dialogue "kopfgeld bezahlen": Jabba's broker settles it (costs the full bounty)
bool OW_KopfgeldBezahlen()
{
	const int kg = OW_KopfgeldSumme();
	cvar_t* cr = gi.cvar("ow_credits", "0", CVAR_ARCHIVE);
	if (kg <= 0 || cr->integer < kg)
	{
		return false;
	}
	gi.cvar_set("ow_credits", va("%d", cr->integer - kg));
	for (const char* w : ow_kg_wer)
	{
		OWS_PutWert(w, 0);
	}
	OW_Holonetz("KOPFGELD: Jabbas Leute haben bezahlt. Niemand jagt dich mehr fuer Geld.");
	return true;
}

// nemesis on this map: name, health 0..1 and level (1..5); false = none here
bool OW_NemesisHud(char* name, const int size, float* frac, int* stufe)
{
	if (ow_nemesis_ent < 0)
	{
		return false;
	}
	const gentity_t* e = &g_entities[ow_nemesis_ent];
	if (!e->inuse || e->health <= 0 || !e->client)
	{
		return false;
	}
	Q_strncpyz(name, ow_nem_name[0] ? ow_nem_name : ow_rivalen[ow_nemesis_ri].name, size);
	*frac = e->max_health > 0 ? static_cast<float>(e->health) / static_cast<float>(e->max_health) : 0.0f;
	*stufe = ow_nemesis_stufe + 1;
	return true;
}

// for the quest log: the current nemesis (name, level), "" = none yet
const char* OW_NemesisText()
{
	if (OW_NemZufall())
	{
		ow_nemgen_t g;
		OW_NemGen(g);
		char narben[200] = { 0 };
		const int nb = OWS_GetWert("nem_narben");
		for (int b = 1; b < 7; b++)
		{
			if (nb & 1 << b)
			{
				Q_strcat(narben, sizeof narben, va("%s%s", narben[0] ? ", " : "", ow_nm_narbe_name[b]));
			}
		}
		return va("%s, %s. Kampf %d von 5.%s%s%s Beim 5. Mal gibt er auf.", OW_NemAnzeige(), g.titel, OWS_GetWert("nem_stufe") + 1,
			narben[0] ? " Narben: " : "", narben, OWS_GetWert("nem_macht") ? " Die Macht ist in ihm erwacht." : "");
	}
	const int nem = OWS_GetWert("nemesis") - 1;
	if (nem < 0 || nem >= static_cast<int>(sizeof ow_rivalen / sizeof ow_rivalen[0]))
	{
		return "";
	}
	const ow_rivale_t& r = ow_rivalen[nem];
	return va("%s, Stufe %d von 5. Flieht er, kommt er staerker wieder. Lebend zu Jabbas Vermittler: 2000 Credits.", r.name,
		OWS_GetWert(va("nemesis_%s", r.type)) + 1);
}

// ----------------------------------------------------------------------
// Syndicates for dialogues and quests (v2.27)
// ----------------------------------------------------------------------
// "braucht mitglied NAME|irgendein", "braucht kontrolle NAME|irgendein", "braucht syndikatsrang N"
bool OW_SynCheck(const char* what, const char* arg)
{
	if (!Q_stricmp(what, "mitglied"))
	{
		const int m = OW_SynMitglied();
		return !Q_stricmp(arg, "irgendein") ? m >= 0 : !Q_stricmp(arg, "herr") ? m >= 0 && m == ow_syn_herr // v2.53 landing guards
			: m >= 0 && m == OW_SynIdx(arg);
	}
	if (!Q_stricmp(what, "kontrolle"))
	{
		return !Q_stricmp(arg, "irgendein") ? ow_syn_herr >= 0 : ow_syn_herr >= 0 && ow_syn_herr == OW_SynIdx(arg);
	}
	if (!Q_stricmp(what, "syndikatsrang"))
	{
		return OW_SynRang() >= atoi(arg);
	}
	if (!Q_stricmp(what, "syndikatsaera"))
	{
		return OW_SynEra(OW_SynIdx(arg));
	}
	return false;
}

bool OW_SynIsCheck(const char* what)
{
	return !Q_stricmp(what, "mitglied") || !Q_stricmp(what, "kontrolle") || !Q_stricmp(what, "syndikatsrang") ||
		!Q_stricmp(what, "syndikatsaera");
}

// "einfluss NAME +N [hier|alle|KARTE]": story moves a syndicate's influence for good
void OW_SynEinflussCmd(const char* name, const char* n, const char* wo)
{
	const int s = !Q_stricmp(name, "herr") ? ow_syn_herr : OW_SynIdx(name);
	OW_SynAdd(s, atoi(n), wo, true);
}

extern void OWS_SynAuftrag(int s);
extern bool OWS_SynAuftragAktiv();

// "syndikat beitreten NAME | austreten | punkte +N | schutzgeld | bluff | auftrag"
const char* OW_SynCommand(const char* w2, const char* w3, const int npc)
{
	const int m = OW_SynMitglied();
	if (!Q_stricmp(w2, "beitreten"))
	{
		const int s = OW_SynIdx(w3);
		if (s < 0 || m == s)
		{
			return nullptr;
		}
		OWS_PutWert("syn_mitglied", s + 1);
		OWS_PutWert("syn_punkte", 0);
		OWS_PutWert("syn_verrat", 0);
		OW_Holonetz(va("SYNDIKAT: Du gehoerst jetzt zu %s. Rang: Laufbursche. In ihrem Revier bist du sicher, ihre Rivalen merken sich dein Gesicht.",
			ow_syn[s].show));
		OW_SynHerrCheck(false);
		return va("Mitglied: %s", ow_syn[s].kurz);
	}
	if (!Q_stricmp(w2, "wechsel"))
	{
		// story: the syndicate merges into another or the player follows a leader (Death Watch -> Kollektiv,
		// Death Watch -> Bo-Katan). Rank and points stay, no bounty.
		const int s = OW_SynIdx(w3);
		if (s < 0 || m == s)
		{
			return nullptr;
		}
		OWS_PutWert("syn_mitglied", s + 1);
		OWS_PutWert("syn_verrat", 0);
		OW_Holonetz(va("SYNDIKAT: Du kaempfst jetzt fuer %s. Dein Rang bleibt: %s.", ow_syn[s].show, ow_syn_rang[OW_SynRang()]));
		OW_SynHerrCheck(false);
		return va("Mitglied: %s", ow_syn[s].kurz);
	}
	if (!Q_stricmp(w2, "austreten") && m >= 0)
	{
		OWS_PutWert("syn_mitglied", 0);
		OWS_PutWert("syn_punkte", 0);
		OW_RufAddSeite(ow_syn[m].seite, -20);
		OW_KopfgeldPlus(m == OW_SynIdx("hutten") ? 0 : 1, 500);
		OW_Holonetz(va("SYNDIKAT: Du hast %s verlassen. So etwas vergisst man dort nicht: ein Kopfgeld ist auf dich ausgesetzt.",
			ow_syn[m].show));
		return "Syndikat verlassen";
	}
	if (!Q_stricmp(w2, "punkte") && m >= 0)
	{
		const int vorher = OW_SynRang();
		OWS_PutWert("syn_punkte", OWS_GetWert("syn_punkte") + atoi(w3));
		const int nachher = OW_SynRang();
		if (nachher > vorher)
		{
			OW_Holonetz(va("SYNDIKAT: Befoerdert! Du bist jetzt %s bei %s.", ow_syn_rang[nachher], ow_syn[m].kurz));
			// the higher the rank, the more the rivals want the player dead
			if (nachher >= 3)
			{
				OW_KopfgeldPlus(1, 150 * (nachher - 2));
			}
		}
		return va("Syndikat %+d", atoi(w3));
	}
	if (!Q_stricmp(w2, "schutzgeld"))
	{
		OWS_PutWert(va("s_%s", ow_syn_karte_key), OWS_GetWert("reisen") > 0 ? OWS_GetWert("reisen") : 1);
		if (ow_syn_herr >= 0)
		{
			OW_SynAdd(ow_syn_herr, 1, "hier", false);
		}
		return "Schutzgeld bezahlt";
	}
	if (!Q_stricmp(w2, "bluff"))
	{
		// a known face scares him off: rank in a rival syndicate, guild rank or a dark reputation help
		int chance = 35 + OW_SynRang() * 10 + OWB_GildenRang() * 5 + (gi.cvar("ow_moral", "0", CVAR_ARCHIVE)->integer <= -30 ? 15 : 0);
		chance = chance > 90 ? 90 : chance;
		if (Q_irand(1, 100) <= chance)
		{
			OWS_PutWert(va("s_%s", ow_syn_karte_key), OWS_GetWert("reisen") > 0 ? OWS_GetWert("reisen") : 1);
			OW_SendAway(npc);
			return "Bluff gelungen";
		}
		OW_MakeHostile(npc);
		if (npc >= MAX_CLIENTS && npc < MAX_GENTITIES && g_entities[npc].client && g_entities[npc].NPC)
		{
			gentity_t* e = &g_entities[npc];
			e->client->playerTeam = TEAM_ENEMY;
			e->client->enemyTeam = TEAM_PLAYER;
			e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
			G_SetEnemy(e, &g_entities[0]);
		}
		return "Bluff durchschaut!";
	}
	if (!Q_stricmp(w2, "auftrag"))
	{
		if (m < 0)
		{
			return "Kein Mitglied";
		}
		OWS_SynAuftrag(m);
		return nullptr;
	}
	return nullptr;
}

// $syndikat $schutzgeld $einfluss $mitglied $srang
const char* OW_SynPlatzhalter(const char* p, int* len)
{
	static const char* namen[] = { "$syndikat", "$schutzgeld", "$einfluss", "$mitglied", "$srang" };
	for (int i = 0; i < 5; i++)
	{
		const int l = static_cast<int>(strlen(namen[i]));
		if (Q_stricmpn(p, namen[i], l))
		{
			continue;
		}
		*len = l;
		const int m = OW_SynMitglied();
		switch (i)
		{
		case 0: return ow_syn_herr >= 0 ? ow_syn[ow_syn_herr].show : "niemand";
		case 1: return va("%d", OW_SynSchutzgeld());
		case 2: return va("%d", ow_syn_herr >= 0 ? OW_SynEinfluss(ow_syn_herr) : 0);
		case 3: return m >= 0 ? ow_syn[m].show : "kein Syndikat";
		default: return ow_syn_rang[OW_SynRang()];
		}
	}
	return nullptr;
}

// Holo-Questlog (v2.29): syndicate membership and companions as one line each
const char* OW_JournalSyndikat()
{
	const int m = OW_SynMitglied();
	return m >= 0 ? va("%s (Rang: %s)", ow_syn[m].show, ow_syn_rang[OW_SynRang()]) : "";
}

const char* OW_JournalBegleiter()
{
	static char buf[200];
	buf[0] = 0;
	for (int k = 0; k < ow_num_begl; k++)
	{
		Q_strcat(buf, sizeof buf, va("%s%s", k ? ", " : "", ow_begl[k].name[0] ? ow_begl[k].name : ow_begl[k].type));
	}
	return buf;
}

// for syndicate jobs (g_openworld_quest.cpp)
const char* OW_SynShow(const int s)
{
	return s >= 0 && s < OW_SYN_N ? ow_syn[s].show : "";
}

const char* OW_SynKurz(const int s)
{
	return s >= 0 && s < OW_SYN_N ? ow_syn[s].kurz : "";
}

const char* OW_SynKeyOf(const int s)
{
	return s >= 0 && s < OW_SYN_N ? ow_syn[s].key : "";
}

const char* OW_SynTypen(const int s, const bool kaempfer)
{
	return s >= 0 && s < OW_SYN_N ? OW_Aufloesen(kaempfer ? ow_syn[s].kaempfer : ow_syn[s].typen) : "human_merc"; // v2.53 "~name"
}

int OW_SynRivaleVon(const int s, const unsigned seed)
{
	int r[OW_SYN_N], n = 0;
	for (int i = 0; i < OW_SYN_N; i++)
	{
		if (OW_SynRivalen(s, i) && OW_SynEra(i))
		{
			r[n++] = i;
		}
	}
	return n ? r[seed % n] : -1;
}

void OW_SynAuftragFertig(const int s, const char* map)
{
	OW_SynAdd(s, 8, map, false);
	OW_SynCommand("punkte", "+1", -1);
}

int OW_SynRangNow()
{
	return OW_SynRang();
}

const char* OW_SynKarteFuer(const int s, const unsigned seed)
{
	if (s >= 0 && s < OW_SYN_N && ow_syn_nmaps[s] > 0)
	{
		return ow_syn_maps[s][(seed >> 3) % ow_syn_nmaps[s]];
	}
	return "2010_16";
}

// v2.28: reactions. Whoever hits one of ours becomes his target for 20 s if that one is closer or the old target is
// out of sight; up to 2 friends of the victim who see the attacker help. Nobody else joins: no street massacre.
void OW_OnPain(gentity_t* self, gentity_t* attacker)
{
	if (!ow_aktiv || !ow_aktiv->integer || !self || !attacker || attacker == self || !attacker->client ||
		attacker->health <= 0 || !OW_IsOurs(self) || self->health <= 0 || ow_kadett[self->s.number] && attacker->s.number == 0)
	{
		return;
	}
	if (self->enemy == attacker)
	{
		ow_fehde_until[self->s.number] = level.time + 20000;
		return;
	}
	if (OW_SameCamp(self, attacker) || attacker->client->playerTeam == self->client->playerTeam)
	{
		return; // crossfire among friends
	}
	const gentity_t* old = self->enemy;
	bool take = !old || old->health <= 0;
	if (!take)
	{
		const float da = Distance(self->currentOrigin, attacker->currentOrigin);
		const float dold = Distance(self->currentOrigin, old->currentOrigin);
		trace_t tr;
		gi.trace(&tr, self->currentOrigin, nullptr, nullptr, old->currentOrigin, self->s.number, MASK_SHOT,
			static_cast<EG2_Collision>(0), 0);
		const bool old_visible = tr.fraction >= 1.0f || tr.entityNum == old->s.number;
		take = da < dold * 0.8f || !old_visible;
	}
	if (!take)
	{
		return;
	}
	self->svFlags &= ~SVF_LOCKEDENEMY;
	G_ClearEnemy(self);
	G_SetEnemy(self, attacker);
	ow_fehde_until[self->s.number] = level.time + 20000;
	if (self->NPC)
	{
		self->NPC->scriptFlags &= ~SCF_WALKING;
	}
	// friends of the victim nearby who see it
	const int ti = ow_type_of[self->s.number];
	const int seite = ti >= 0 && ti < ow_num_types ? ow_types[ti].seite : OW_SEITE_KEINE;
	if (seite == OW_SEITE_KEINE || attacker->s.number == 0)
	{
		return; // the player's own fights are handled by the alarm rules
	}
	int helpers = 0;
	for (int i = MAX_CLIENTS; i < globals.num_entities && helpers < 2; i++)
	{
		gentity_t* f = &g_entities[i];
		if (f == self || !OW_IsOurs(f) || f->health <= 0 || f->enemy || ow_kadett[i])
		{
			continue;
		}
		const int fi = ow_type_of[i];
		if (fi < 0 || fi >= ow_num_types || ow_types[fi].seite != seite ||
			Distance(f->currentOrigin, self->currentOrigin) > 700.0f)
		{
			continue;
		}
		trace_t tr;
		gi.trace(&tr, f->currentOrigin, nullptr, nullptr, attacker->currentOrigin, f->s.number, MASK_SHOT,
			static_cast<EG2_Collision>(0), 0);
		if (tr.fraction < 1.0f && tr.entityNum != attacker->s.number)
		{
			continue;
		}
		G_SetEnemy(f, attacker);
		ow_fehde_until[i] = level.time + 20000;
		helpers++;
	}
}


// v2.32: dialog commands "kaiser X" (the exiled Jedi meets the Emperor) and "nemesis X" (the nemesis gave up)
void OW_KaiserCmd(const char* what, const int npc)
{
	const gentity_t* player = &g_entities[0];
	if (!Q_stricmp(what, "vader") || !Q_stricmp(what, "kampf"))
	{
		ow_kaiser_ruhe = false;
		OWS_PutWert("kaiser_szene", 1);
		OW_FixGroupHostile("kaiser");
		if (npc >= MAX_CLIENTS && npc < MAX_GENTITIES)
		{
			ow_hostile_until[npc] = 0;
			OW_SetTeam(&g_entities[npc], TEAM_NEUTRAL, false);
			G_ClearEnemy(&g_entities[npc]);
			OW_SendAway(npc);
			ow_kaiser_weg = true;
		}
		ow_kaiser_vader = OW_KaiserVader(player);
		OW_Holonetz(ow_kaiser_vader >= 0
			? "CORUSCANT: Der Imperator hebt eine Hand. \"Lord Vader. Zeigt unserem Gast, was aus seinem Orden geworden ist.\" Schwere Schritte. Ein Atemzug, den jeder Jedi kennt."
			: "CORUSCANT: \"Wachen.\" Die Rotgardisten greifen an.");
	}
	else if (!Q_stricmp(what, "inquisitor"))
	{
		gi.cvar_set("ow_fraktion", "6");
		// moral per faction (v2.32): the fall counts for the Inquisitorius you join now
		const int m = (OWS_GetWert("moral_f6_da") ? OWS_GetWert("moral_f6") : 0) - 40;
		OWS_PutWert("moral_f6", m < -100 ? -100 : m);
		OWS_PutWert("moral_f6_da", 1);
		OWS_PutWert("kaiser_szene", 2);
		OW_Holonetz("CORUSCANT: Du kniest. Etwas in dir wird still und kalt. Du bist jetzt Inquisitor. Der Grossinquisitor erwartet dich in der Festung auf Nur (Holonetz, [Reisen], Hauptquartiere).");
	}
	else if (!Q_stricmp(what, "gehen"))
	{
		OWS_PutWert("kaiser_szene", 3);
		OW_Holonetz("CORUSCANT: Er laesst dich gehen. Warum? Vielleicht, weil er weiss, dass du wiederkommst.");
	}
}

void OW_NemesisCmd(const char* what, const int npc)
{
	if (npc < MAX_CLIENTS || npc != ow_nem_kapitul)
	{
		return;
	}
	gentity_t* e = &g_entities[npc];
	const char* name = ow_nem_name[0] ? ow_nem_name : "Die Nemesis";
	if (!Q_stricmp(what, "gefangen"))
	{
		OWS_AddDing("Gefangener_Nemesis", 1);
		OW_NemChronik(va("%s wird dein Gefangener.", name));
		OW_Holonetz(va("NEMESIS: %s ergibt sich. Bring den Gefangenen zu einem Auftraggeber deiner Wahl.", name));
		OW_NemEnde(false);
		ow_leaving[npc] = level.time + 1500;
		ow_next_roam[npc] = 0x7fffffff;
	}
	else if (!Q_stricmp(what, "verschont"))
	{
		OW_NemChronik(va("Du verschonst %s. Er geht.", name));
		OW_NemEnde(false);
		OW_SendAway(npc);
	}
	else if (!Q_stricmp(what, "begleiter"))
	{
		OW_NemChronik(va("%s schliesst sich dir an.", name));
		OW_NemEnde(false);
	}
	else if (!Q_stricmp(what, "ende"))
	{
		OW_NemChronik(va("Du beendest es. %s faellt.", name));
		OW_NemEnde(false);
		G_Damage(e, &g_entities[0], &g_entities[0], nullptr, e->currentOrigin, e->health + 100, DAMAGE_NO_PROTECTION, MOD_SABER);
	}
}

// v2.32: NPC_Pain hook: how the player hurt the nemesis (scar), and an attack ends the Emperor's truce
void OW_NemesisTreffer(const gentity_t* self, const gentity_t* other, const int mod)
{
	if (!ow_aktiv || !ow_aktiv->integer || !self || !other || other->s.number != 0)
	{
		return;
	}
	if (self->s.number == ow_nem_any)
	{
		ow_nem_mod = mod;
	}
	if (ow_kaiser_ruhe && OW_IsOurs(self))
	{
		ow_kaiser_ruhe = false;
		OW_Holonetz("CORUSCANT: Die Rotgardisten heben ihre Lanzen. Die Audienz ist vorbei.");
	}
}

// v2.32 (Joel 9.12.: "wenn NPCs in Panik geraten, kann man nicht mehr mit ihnen interagieren"):
// a citizen who flees from a fight nearby (not from an attack by the player) calms down when the player
// talks to him. The flee logic had made the player his "enemy", which closed every dialogue.
bool OW_PanikBeruhigen(const int entnum, const bool calm)
{
	if (entnum < MAX_CLIENTS || entnum >= MAX_GENTITIES)
	{
		return false;
	}
	gentity_t* e = &g_entities[entnum];
	if (!OW_IsOurs(e) || e->health <= 0 || !e->NPC || e->client->playerTeam == TEAM_ENEMY)
	{
		return false;
	}
	const int r = ow_role_of[entnum];
	if (r != OW_BUERGER && r != OW_GRUPPE)
	{
		return false; // soldiers and guards keep their own rules
	}
	if (ow_player_hurt[entnum] && level.time - ow_player_hurt[entnum] < 60000)
	{
		return false; // the player hurt him: he is really afraid of the player
	}
	if (calm)
	{
		if (e->enemy)
		{
			G_ClearEnemy(e);
		}
		e->NPC->tempBehavior = BS_DEFAULT;
		TIMER_Set(e, "flee", 0);
		VectorClear(e->client->ps.velocity);
		e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 0;
	}
	return true;
}

void OW_FeedPush(const char* text); // g_openworld_dialog.cpp
// ------------------------------------------------------------------
// v2.32 Funkruf (Joel 9.12.: "ich will beides": companions stay, and a radio call for reinforcements with its own
// key). Key: +button17 (Sternkarte -> "Taste fuer Funkruf", or "bind TASTE +button17" in the console).
// Two soldiers of your faction arrive (out of sight, close by), follow you and fight for 60 seconds, then they
// leave. Again after 5 minutes. Bounty hunters (no faction) hire two mercenaries for 200 Credits.
// ------------------------------------------------------------------
namespace
{
	int ow_funk_until[MAX_GENTITIES];
	int ow_funk_next = 0;
	bool ow_funk_prev = false;

	const char* OW_FunkTypen(int& seite)
	{
		const int a = ow_aera ? ow_aera->integer : 1; // 1 Klonkriege, 2 Imperium, 3 nach Order 66
		if (OW_Klasse())
		{
			seite = a == 1 ? OW_SEITE_REPUBLIK : OW_SEITE_IMPERIUM;
			const int l = OW_Legion();
			return l > 0 && ow_legionen[l].types[0] ? ow_legionen[l].types : "md_clo_212th|md_clo1_jt";
		}
		switch (OW_Fraktion())
		{
		case 1: seite = OW_SEITE_IMPERIUM; return a == 3 ? "md_clo1_jt|md_clo_212th" : "stormtrooper|stormtrooper";
		case 2: seite = OW_SEITE_REBELLEN; return "rebel2|rebel";
		case 3: seite = OW_SEITE_REBELLEN; return "rebel2|human_merc"; // the Hidden Path: helpers, no army
		case 4: seite = OW_SEITE_REPUBLIK; return "md_clo_212th|md_clo1_jt"; // Joel 9.12.: only phase 2 clones
		case 5: seite = a == 1 ? OW_SEITE_SEPARATISTEN : OW_SEITE_IMPERIUM;
			// v2.37 (Joel 9.12.): after Order 66 the clones obey the Sith
			return a == 1 ? "battledroid|md_sbd_am" : a == 3 ? "md_clo1_jt|md_clo_212th" : "stormtrooper|stormtrooper";
		case 6: seite = OW_SEITE_IMPERIUM; return "purge_trooper|purge_trooper";
		case 7: seite = OW_SEITE_SEPARATISTEN; return "battledroid|md_sbd_am";
		default: seite = OW_SEITE_BANDE; return "human_merc|Weequay";
		}
	}

	void OW_FunkrufStart(gentity_t* player)
	{
		if (level.time < ow_funk_next)
		{
			OW_FeedPush(va("FUNK: Noch keine Verstaerkung frei (%d s).", (ow_funk_next - level.time + 999) / 1000));
			return;
		}
		if (!Q_stricmp(level.mapname, "duel_jabba"))
		{
			OW_FeedPush("FUNK: Hier drin kommt kein Signal durch.");
			return;
		}
		int seite = OW_SEITE_KEINE;
		const char* types = OW_FunkTypen(seite);
		const bool soeldner = seite == OW_SEITE_BANDE;
		if (soeldner && gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer < 200)
		{
			OW_FeedPush("FUNK: Soeldner kosten 200 Credits. Du hast nicht genug.");
			return;
		}
		char list[4][48];
		int nt = 0;
		char buf[192];
		Q_strncpyz(buf, types, sizeof buf);
		for (char* t = strtok(buf, "|"); t && nt < 4; t = strtok(nullptr, "|"))
		{
			if (OW_NpcExists(t))
			{
				Q_strncpyz(list[nt++], t, sizeof list[0]);
			}
		}
		vec3_t at;
		if (!nt || !OW_EventSpot(player, at))
		{
			OW_FeedPush("FUNK: Keine Antwort. Versuch es an einem anderen Ort.");
			return;
		}
		vec3_t dir;
		VectorSubtract(player->currentOrigin, at, dir);
		dir[2] = 0;
		VectorNormalize(dir);
		const float yaw = vectoyaw(dir);
		const vec3_t right = { dir[1], -dir[0], 0 };
		int got = 0;
		for (int m = 0; m < 2; m++)
		{
			vec3_t c, fl;
			VectorMA(at, m ? 60.0f : 0.0f, right, c);
			c[2] += 24;
			if (m && !(OW_SpotFits(c) && OW_DropToFloor(c, fl) && fabs(fl[2] - at[2]) < 64.0f))
			{
				VectorCopy(at, fl);
				fl[0] -= 50.0f * dir[0];
				fl[1] -= 50.0f * dir[1];
			}
			else if (!m)
			{
				VectorCopy(at, fl);
			}
			const int ti = OW_EventType(list[m % nt], false, seite);
			if (ti < 0)
			{
				continue;
			}
			gentity_t* e = OW_SpawnAt(&ow_types[ti], fl, yaw);
			if (!e)
			{
				continue;
			}
			const int n = e->s.number;
			ow_kadett[n] = true; // the spawner leaves them alone
			ow_role_of[n] = OW_TRUPP;
			ow_next_roam[n] = 0x7fffffff;
			ow_leader_of[n] = 0;
			ow_event_npc[n] = 0;
			ow_fix_of[n] = -1;
			e->client->leader = player;
			OW_SetTeam(e, TEAM_PLAYER, true);
			e->NPC->scriptFlags &= ~SCF_WALKING;
			e->NPC->followDist = m ? 170.0f : 120.0f;
			e->NPC->behaviorState = e->NPC->defaultBehavior = BS_FOLLOW_LEADER;
			e->NPC->goalEntity = nullptr;
			ow_funk_until[n] = level.time + 60000;
			got++;
		}
		if (!got)
		{
			OW_FeedPush("FUNK: Keine Antwort. Versuch es an einem anderen Ort.");
			return;
		}
		if (soeldner)
		{
			gi.cvar_set("ow_credits", va("%d", gi.cvar("ow_credits", "0", CVAR_ARCHIVE)->integer - 200));
		}
		ow_funk_next = level.time + 300000;
		OW_FeedPush(soeldner ? "FUNK: Zwei Soeldner sind unterwegs (60 s, 200 Credits)."
			: "FUNK: Verstaerkung ist unterwegs. Sie bleibt 60 Sekunden.");
	}
}

// Prototyp Runde 10 (15.12.): a hologram figure in front of the player. Not one of ours (no ow_role/type), so
// the open world leaves it alone (guards: OW_HoloIs). types = "a|b|c", the first NPC file that exists is used.
extern bool OW_HoloIs(int entnum);
// Prototyp (Joel 15.12.): who sends the holonet broadcast here. A syndicate's turf has its own pirate channel,
// otherwise the ruling power of the era (Republic in the Clone Wars, Empire after Order 66 and in the Empire era).
const char* OW_HoloSender()
{
	if (ow_syn_herr >= 0)
	{
		return va("UNTERWELT-SENDER: %s", ow_syn[ow_syn_herr].kurz);
	}
	const int a = gi.cvar("ow_aera", "1", CVAR_ARCHIVE)->integer;
	return a == 1 ? "REPUBLIK - HoloNet News" : a == 2 || a == 3 ? "IMPERIALES HOLONETZ" : a == 5 ? "NEUE REPUBLIK - HoloNet" : "HOLONETZ";
}

// Prototyp: after a peaceful end of a surrender (bribe, prison): troops forget the fight
void OW_ErgebenFrieden()
{
	for (int i = 0; i < MAX_GENTITIES; i++)
	{
		ow_hostile_until[i] = 0;
		ow_player_hurt[i] = 0;
	}
	for (int k = 0; k < 16; k++)
	{
		ow_alarm[k] = 0;
	}
	ow_law_seen = 0;
}

gentity_t* OW_HoloSpawnNpc(const char* types, const gentity_t* player)
{
	char buf[160];
	Q_strncpyz(buf, OW_Aufloesen(types), sizeof buf); // v2.47 "~teil"
	const char* pick = nullptr;
	for (char* t = strtok(buf, "|"); t; t = strtok(nullptr, "|"))
	{
		if (OW_NpcExists(t))
		{
			pick = t;
			break;
		}
	}
	if (!pick)
	{
		gi.Printf(S_COLOR_YELLOW "[Holonetz] Keine Figur gefunden fuer '%s'\n", types);
		return nullptr;
	}
	vec3_t fwd, at, fl;
	// v2.45 (Joel 16.12.: der Imperator fehlte in der Zwischensequenz): the spot straight ahead can hold a living
	// figure (the beaten Fifth Brother still kneels there after "abgang"). The engine then does not finish the spawn
	// (NPC_Begin waits for a free spot) and this function gave up: no hologram, every "kamera holo" shot fell out.
	// Now: try spots ahead, then to the sides, and take the first one with floor, free of living bodies and seen from
	// the player's eyes. The spawn is non-solid (spawnflag 64: no telefrag wait, no kill box).
	bool ok = false;
	static const float winkel[] = { 0, 35, -35, 70, -70, 110, -110, 180 };
	static const float abstand[] = { 90, 70, 110, 55 };
	vec3_t peye;
	VectorCopy(player->currentOrigin, peye);
	peye[2] += 40.0f;
	for (const float w : winkel)
	{
		const vec3_t ya = { 0, player->client->ps.viewangles[YAW] + w, 0 };
		AngleVectors(ya, fwd, nullptr, nullptr);
		for (const float d : abstand)
		{
			if (ok)
			{
				break;
			}
			VectorMA(player->currentOrigin, d, fwd, at);
			at[2] += 24;
			if (!OW_DropToFloor(at, fl) || fabs(fl[2] - player->currentOrigin[2]) >= 80.0f)
			{
				continue;
			}
			// nobody alive stands there
			gentity_t* touch[64];
			vec3_t mins, maxs;
			VectorSet(mins, fl[0] - 24, fl[1] - 24, fl[2] - 24);
			VectorSet(maxs, fl[0] + 24, fl[1] + 24, fl[2] + 64);
			const int num = gi.EntitiesInBox(mins, maxs, touch, 64);
			bool besetzt = false;
			for (int k = 0; k < num && !besetzt; k++)
			{
				besetzt = touch[k] != player && touch[k]->client && touch[k]->health > 0;
			}
			if (besetzt)
			{
				continue;
			}
			// the player can see it (no wall between)
			trace_t tr;
			vec3_t top;
			VectorCopy(fl, top);
			top[2] += 40.0f;
			gi.trace(&tr, peye, nullptr, nullptr, top, player->s.number, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
			ok = tr.fraction >= 0.95f && !tr.startsolid;
		}
		if (ok)
		{
			break;
		}
	}
	if (!ok)
	{
		const vec3_t ya = { 0, player->client->ps.viewangles[YAW], 0 };
		AngleVectors(ya, fwd, nullptr, nullptr);
		VectorMA(player->currentOrigin, 70.0f, fwd, fl);
		gi.Printf(S_COLOR_YELLOW "[Holonetz] kein freier Platz fuer '%s', nehme 70 vor dem Spieler\n", pick);
	}
	gentity_t* spawner = G_Spawn();
	if (!spawner)
	{
		return nullptr;
	}
	G_SetOrigin(spawner, fl);
	VectorCopy(fl, spawner->s.origin);
	spawner->s.angles[YAW] = AngleNormalize360(player->client->ps.viewangles[YAW] + 180.0f);
	spawner->NPC_type = G_NewString(pick);
	spawner->NPC_targetname = G_NewString("ow_holo");
	spawner->count = 1;
	spawner->delay = 0;
	spawner->wait = 500;
	spawner->NPC_overrideTeam = TEAM_NEUTRAL;
	spawner->spawnflags |= 64; // SFB_NOTSOLID: a hologram, no telefrag wait, no kill box (v2.45)
	gentity_t* npc = NPC_Spawn_Do(spawner, qtrue);
	if (!npc)
	{
		if (spawner->inuse)
		{
			G_FreeEntity(spawner);
		}
		gi.Printf(S_COLOR_RED "[Holonetz] '%s' konnte nicht erscheinen\n", pick);
		return nullptr;
	}
	if (!npc->client || !npc->NPC || npc->health <= 0 || npc->e_ThinkFunc == thinkF_NPC_Begin)
	{
		if (npc->NPC && npc->NPC->tempGoal)
		{
			G_FreeEntity(npc->NPC->tempGoal);
			npc->NPC->tempGoal = nullptr;
		}
		G_FreeEntity(npc);
		return nullptr;
	}
	return npc;
}

// called every player frame from OW_DialogInput (g_openworld_dialog.cpp)
void OW_FunkrufFrame(gentity_t* player, const int buttons, const bool blocked)
{
	static int last_time = 0;
	if (level.time < last_time)
	{
		// new map: forget the reinforcements of the last one
		memset(ow_funk_until, 0, sizeof ow_funk_until);
		ow_funk_next = 0;
	}
	last_time = level.time;
	const bool down = (buttons & BUTTON_17) != 0;
	if (down && !ow_funk_prev && !blocked && player->health > 0 && ow_aktiv && ow_aktiv->integer)
	{
		OW_FunkrufStart(player);
	}
	ow_funk_prev = down;
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		if (!ow_funk_until[i])
		{
			continue;
		}
		gentity_t* e = &g_entities[i];
		if (!e->inuse || !e->client || e->health <= 0)
		{
			ow_funk_until[i] = 0;
			continue;
		}
		if (level.time >= ow_funk_until[i] && !e->enemy)
		{
			ow_funk_until[i] = 0;
			e->client->leader = nullptr;
			OW_SendAway(i);
			OW_FeedPush(va("FUNK: %s zieht sich zurueck.", e->fullName && e->fullName[0] ? e->fullName : "Die Verstaerkung"));
		}
	}
}

// v2.34: a named fixed figure's entity for g_openworld_quest.cpp (informant targets), -1 if not alive here
int OW_FixEntPub(const char* name)
{
	return OW_FixEnt(name);
}

// ---------------------------------------------------------------------------------------------
// v2.35 story duels (Separatist chapters 5-8): Grievous' test, Ventress, Vader on Mustafar.
// Nobody dies here: at "bruch" % of his health the enemy breaks off. The player is kept alive against NPC hits
// (FL_UNDYING, only while the duel runs) and the duel ends when he is down to his last breath.
// ---------------------------------------------------------------------------------------------
int OW_DuellStartEnt(int n, int hp, int bruch, bool flieht); // v2.50
static int ow_duell_phase = 1; // v2.50 boss phases
static int ow_duell_ent = -1;
bool OW_DuellLaeuft() { return ow_duell_ent >= 0; } // v2.49 boss music
static int ow_duell_bruch = 35;
static bool ow_duell_flieht = false;


// ---------------------------------------------------------------------------------------------
// v2.36 kyber crystals (Joel 9.12.): bought in shops or found in the Ilum mine, set in with the dialog command
// "kyber FARBE". Uses Movie Duels' own "saberColor" command, which also sets g_saber_color / g_saber2_color,
// so the colour stays like a colour picked in the Movie Duels menu.
// ---------------------------------------------------------------------------------------------
static const char* ow_kyber_farben[][2] = { { "blau", "blue" }, { "gruen", "green" }, { "gelb", "yellow" },
	{ "lila", "purple" }, { "orange", "orange" }, { "rot", "red" }, { "weiss", "white" }, { "schwarz", "black" },
	{ "instabil", "unstable_red" } };

const char* OW_KyberEng(const char* farbe)
{
	for (const auto& k : ow_kyber_farben)
	{
		if (!Q_stricmp(farbe, k[0]) || !Q_stricmp(farbe, k[1]))
		{
			return k[1];
		}
	}
	return nullptr;
}

bool OW_KyberEinsetzen(const char* farbe)
{
	const char* c = OW_KyberEng(farbe);
	const gentity_t* pl = &g_entities[0];
	if (!c || !pl->inuse || !pl->client)
	{
		return false;
	}
	gi.SendConsoleCommand(va("saberColor 1 %s %s %s %s\n", c, c, c, c));
	if (pl->client->ps.dualSabers)
	{
		gi.SendConsoleCommand(va("saberColor 2 %s %s %s %s\n", c, c, c, c));
	}
	return true;
}

// the Ilum mine: every enemy the player kills there carries a crystal with a 20 % chance (natural colours only,
// lore: red crystals are bled, not found)
static void OW_KyberBeute()
{
	if (!Q_stristr(level.mapname, "ffa_ilum") || Q_irand(1, 100) > 20)
	{
		return;
	}
	static const char* natur[] = { "blau", "gruen", "gelb", "lila", "orange" };
	const char* f = natur[Q_irand(0, 4)];
	OWS_AddDing(va("Kyber_%s", f), 1);
	OW_Holonetz(va("BEUTE: Ein Kyber-Kristall (%s)! Einsetzen an der Werkbank im Versteck oder beim Haendler.", f));
}

bool OW_TodDurchSpieler()
{
	return ow_tod_spieler;
}

static void OW_DuellSchutz(const bool an)
{
	gentity_t* pl = &g_entities[0];
	if (!pl->inuse || !pl->client)
	{
		return;
	}
	if (an)
	{
		pl->flags |= FL_UNDYING;
		OWS_PutWert("duell_schutz", 1);
	}
	else if (OWS_GetWert("duell_schutz"))
	{
		pl->flags &= ~FL_UNDYING;
		OWS_PutWert("duell_schutz", 0);
	}
}

// map start: a duel never survives a map change (a save in the middle keeps no protection)
void OW_DuellReset()
{
	ow_duell_ent = -1;
	ow_besiegt_ent = -1;
	ow_kein_knie = -1;
	OW_DuellSchutz(false);
}

static void OW_DuellFeind(const int n)
{
	gentity_t* e = &g_entities[n];
	OW_MakeHostile(n);
	e->client->playerTeam = TEAM_ENEMY;
	e->client->enemyTeam = TEAM_PLAYER;
	e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
	e->NPC->scriptFlags &= ~SCF_WALKING;
	G_SetEnemy(e, &g_entities[0]);
}

// fix: a named figure standing here (Grievous, Ventress). typ: else spawn this type close by (Vader).
int OW_DuellStart(const char* fix, const char* typ, const int hp, const int bruch, const bool flieht)
{
	const gentity_t* player = &g_entities[0];
	int n = fix && fix[0] ? OW_FixEnt(fix) : -1;
	if (n < 0 && typ && typ[0])
	{
		char buf[128];
		Q_strncpyz(buf, typ, sizeof buf);
		const char* use = nullptr;
		for (char* t = strtok(buf, "|"); t && !use; t = strtok(nullptr, "|"))
		{
			if (OW_NpcExists(t))
			{
				use = t;
			}
		}
		if (use)
		{
			static bool vorher[MAX_GENTITIES];
			for (int i = 0; i < globals.num_entities; i++)
			{
				vorher[i] = g_entities[i].inuse;
			}
			ow_event_near = true;
			const int got = OW_EventAttack(player, use, 1, false, 4);
			ow_event_near = false;
			for (int i = MAX_CLIENTS; got > 0 && i < globals.num_entities && n < 0; i++)
			{
				const gentity_t* e = &g_entities[i];
				if (e->inuse && !vorher[i] && e->client && e->NPC)
				{
					n = i;
				}
			}
		}
	}
	return OW_DuellStartEnt(n, hp, bruch, flieht);
}

// v2.50: the duel with one figure that stands here already (honour duel of a world scene)
int OW_DuellStartEnt(const int n, const int hp, const int bruch, const bool flieht)
{
	if (n < MAX_CLIENTS || n >= MAX_GENTITIES)
	{
		return -1;
	}
	gentity_t* e = &g_entities[n];
	if (!e->inuse || !e->client || !e->NPC || e->health <= 0)
	{
		return -1;
	}
	e->health = e->max_health = hp;
	e->client->ps.stats[STAT_HEALTH] = e->client->ps.stats[STAT_MAX_HEALTH] = hp;
	OW_DuellFeind(n);
	ow_duell_ent = n;
	ow_duell_bruch = bruch;
	ow_duell_flieht = flieht;
	ow_duell_knien = false;
	ow_duell_phase = 1;
	OW_DuellSchutz(true);
	OWI_Duellfeld(n, true); // v2.62b: in the fortress a duel is fought behind the red barrier
	return n;
}

// every frame: 0 = no duel or still running, 1 = the enemy broke off (or died), 2 = the player is down
static void OW_BesiegtLos()
{
	if (ow_besiegt_ent >= 0)
	{
		gentity_t* e = &g_entities[ow_besiegt_ent];
		if (e->inuse && e->client)
		{
			e->svFlags &= ~SVF_ICARUS_FREEZE;
			e->flags &= ~(FL_UNDYING | FL_GODMODE);
			e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 0;
		}
	}
	ow_besiegt_ent = -1;
}

// v2.62b: a late hit (escort, crew, rival) must not make the beaten one an enemy again, and nobody goes on fighting him
void OW_BesiegtRuhig(const int n)
{
	if (n < MAX_CLIENTS || n != ow_besiegt_ent || !g_entities[n].client)
	{
		return;
	}
	gentity_t* e = &g_entities[n];
	ow_hostile_until[n] = 0;
	ow_player_hurt[n] = 0;
	if (e->enemy)
	{
		G_ClearEnemy(e);
	}
	if (e->client->playerTeam != TEAM_NEUTRAL)
	{
		OW_SetTeam(e, TEAM_NEUTRAL, false);
	}
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		gentity_t* o = &g_entities[i];
		if (o->inuse && o->client && o->NPC && o->health > 0 && o->enemy == e)
		{
			G_ClearEnemy(o);
		}
	}
}

// the beaten enemy stays on his knees (every half second, from OW_DuellFrame)
static void OW_BesiegtFrame()
{
	if (ow_besiegt_ent < 0)
	{
		return;
	}
	gentity_t* e = &g_entities[ow_besiegt_ent];
	if (level.time > ow_besiegt_bis - 60000)
	{
		// v2.62b: as long as a mission waits for the talk with him he does not get up on his own
		const int fi = ow_fix_of[ow_besiegt_ent];
		if (fi >= 0 && fi < ow_num_fix && ow_fix[fi].quest >= 0 && OWQ_FigureWanted(ow_fix[fi].quest, ow_fix[fi].ab, ow_fix[fi].bis))
		{
			ow_besiegt_bis = level.time + 300000;
		}
	}
	if (!e->inuse || !e->client || e->health <= 0 || level.time > ow_besiegt_bis)
	{
		OW_BesiegtLos();
		return;
	}
	OW_BesiegtRuhig(ow_besiegt_ent);
	if (e->client->ps.weapon == WP_SABER)
	{
		e->client->ps.SaberDeactivate();
	}
	VectorClear(e->client->ps.velocity);
	if (e->NPC)
	{
		e->NPC->goalEntity = nullptr;
	}
	NPC_SetAnim(e, SETANIM_BOTH, BOTH_KNEES1, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
	e->client->ps.legsAnimTimer = e->client->ps.torsoAnimTimer = 1500;
}

// v2.60: he gets up again, without his protection
void OW_BesiegtAufstehen()
{
	OW_BesiegtLos();
}

// v2.45: the beaten duel enemy (on his knees, alive), or -1
int OW_BesiegtEnt()
{
	return ow_besiegt_ent >= MAX_CLIENTS && g_entities[ow_besiegt_ent].inuse ? ow_besiegt_ent : -1;
}

// v2.43: beaten, alive, on his knees: nobody hits him any more, he does not walk away
void OW_KnienJetzt(const int n)
{
	if (n < MAX_CLIENTS || n >= MAX_GENTITIES)
	{
		return;
	}
	gentity_t* e = &g_entities[n];
	if (!e->inuse || !e->client || e->health <= 0)
	{
		return;
	}
	if (ow_besiegt_ent != n)
	{
		OW_BesiegtLos();
	}
	ow_hostile_until[n] = 0;
	ow_player_hurt[n] = 0;
	ow_event_npc[n] = 0;
	OW_SetTeam(e, TEAM_NEUTRAL, false);
	G_ClearEnemy(e);
	if (e->NPC)
	{
		e->NPC->surrenderTime = 0; // who surrenders dies with one hit (g_combat.cpp)
	}
	ow_besiegt_ent = n;
	ow_besiegt_bis = level.time + 300000;
	e->flags |= FL_GODMODE | FL_NOTARGET | FL_UNDYING;
	e->svFlags |= SVF_ICARUS_FREEZE;
	OW_BesiegtFrame();
}

// v2.56 (proven in g_combat.cpp: FL_UNDYING does not stop the player's own hits, one hard blow took the duel enemy from
// 30 percent to dead, and the mission could never go on): these figures keep 1 health point
bool OW_FigurGeschuetzt(const gentity_t* e)
{
	const int n = e->s.number;
	if (n < MAX_CLIENTS || n >= MAX_GENTITIES || !e->client || e->health <= 0)
	{
		return false;
	}
	if (n == ow_besiegt_ent || (n == ow_duell_ent && ow_duell_knien))
	{
		return true;
	}
	const int fi = ow_fix_of[n];
	if (fi < 0 || fi >= ow_num_fix || !ow_fix[fi].name[0] || ow_fix[fi].quest < 0)
	{
		return false;
	}
	// v2.62b: orders too (hunt, capture, mercy), not only the authored missions. The rival even while he withdraws
	const int schutz = n == ow_kein_knie ? 0 : OWE_FigurSchutz(ow_fix[fi].quest, ow_fix[fi].name);
	return schutz == 2 || (!ow_leaving[n] && (schutz == 1 || OWQ_FigurBraucht(ow_fix[fi].quest, ow_fix[fi].name)));
}

// v2.56 (Joel, 1.5: "nach ein paar Schlaegen am Boden"): one blow takes at most 8 percent of a story duel enemy, so the
// fight has its phases (two thirds, one third) instead of ending after three hits
int OW_DuellTreffer(const gentity_t* e, const int take)
{
	if (e->s.number != ow_duell_ent || !ow_duell_knien || e->max_health <= 0)
	{
		return take;
	}
	const int hoch = e->max_health * 8 / 100 > 1 ? e->max_health * 8 / 100 : 1;
	return take > hoch ? hoch : take;
}

// twice a second: a figure who still has to talk and was beaten without a duel goes on his knees, the talk goes on
static void OW_GeschuetztFrame()
{
	if (level.time < ow_knie_naechst)
	{
		return;
	}
	ow_knie_naechst = level.time + 250;
	if (ow_besiegt_ent >= MAX_CLIENTS)
	{
		// the talk decided for a fight to the end: he may not kneel there out of reach
		const int n = ow_besiegt_ent;
		const int fi = ow_fix_of[n];
		if (fi >= 0 && fi < ow_num_fix && ow_fix[fi].quest >= 0 && OWQ_FigurTod(ow_fix[fi].quest, ow_fix[fi].name))
		{
			OW_MakeHostile(n); // gets up
			OW_SetTeam(&g_entities[n], TEAM_ENEMY, true);
			G_SetEnemy(&g_entities[n], &g_entities[0]);
		}
	}
	for (int i = 0; i < ow_num_fix; i++)
	{
		const int n = ow_fix[i].ent;
		if (n < MAX_CLIENTS || n >= MAX_GENTITIES || n == ow_duell_ent || n == ow_besiegt_ent)
		{
			continue;
		}
		gentity_t* e = &g_entities[n];
		if (!e->inuse || !e->client || e->health <= 0 || e->health > e->max_health / 4 || !OW_FigurGeschuetzt(e))
		{
			continue;
		}
		if (ow_leaving[n])
		{
			continue;
		}
		const int schutz = OWE_FigurSchutz(ow_fix[i].quest, ow_fix[i].name);
		if (schutz == 2)
		{
			// v2.62b: the rival belongs to the career, he does not end in somebody else's hunt
			OW_FixFlieht(ow_fix[i].name);
			e->health = e->client->ps.stats[STAT_HEALTH] = e->max_health / 2;
			OW_Holonetz(va("^3%s:^7 (Haelt sich die Seite und weicht zurueck.) Nimm ihn dir. Diesmal. Wir sehen uns auf Nur.",
				!Q_stricmpn(ow_fix[i].show, "Rivale: ", 8) ? ow_fix[i].show + 8 : ow_fix[i].show));
			continue;
		}
		if (ow_besiegt_ent >= MAX_CLIENTS)
		{
			continue; // one after the other: he keeps his last point until the first talk is over
		}
		OWQ_FigurZurueck(ow_fix[i].quest, ow_fix[i].name, false);
		OW_KnienJetzt(n);
		OW_Holonetz(va("^3EINSATZ:^7 %s ist geschlagen. Sprich mit ihm (Benutzen).", ow_fix[i].show));
	}
}

// v2.43: the scene duel (duellmit) ends with the enemy on his knees
void OW_DuellKnien()
{
	if (ow_duell_ent >= 0 && !ow_duell_flieht)
	{
		ow_duell_knien = true;
		g_entities[ow_duell_ent].flags |= FL_UNDYING; // a big hit must not kill him before he breaks
	}
}

int OW_DuellFrame()
{
	OW_BesiegtFrame();
	OW_GeschuetztFrame();
	if (ow_duell_ent < 0)
	{
		return 0;
	}
	gentity_t* e = &g_entities[ow_duell_ent];
	const gentity_t* pl = &g_entities[0];
	int r = 0;
	if (!e->inuse || !e->client || e->health <= e->max_health * ow_duell_bruch / 100)
	{
		r = 1;
	}
	else if (pl->client && pl->health <= 5)
	{
		r = 2;
	}
	if (!r)
	{
		// v2.50 (Expertenrunde 14, P2): boss phases. At two thirds and one third of the way to his break point the enemy
		// changes: a short taunt, one line, then he fights harder (more aggressive, force refilled). No effects.
		const int voll = e->max_health > 0 ? e->max_health : 1;
		const int rest = e->health * 100 / voll;
		const int b = ow_duell_bruch;
		const int grenze = ow_duell_phase == 1 ? b + (100 - b) * 2 / 3 : ow_duell_phase == 2 ? b + (100 - b) / 3 : -1;
		if (grenze >= 0 && rest <= grenze && e->NPC)
		{
			ow_duell_phase++;
			const char* typ = e->NPC_type ? e->NPC_type : "";
			const char* wer = e->fullName && e->fullName[0] ? e->fullName : "Der Gegner";
			static const char* p2[] = { "(tritt zurueck und wechselt die Haltung) Genug gespielt.",
				"(laechelt kalt) Du bist besser, als man mir gesagt hat. Das aendert nichts.",
				"(atmet tief ein) Jetzt kaempfe ich ernst." };
			static const char* p3[] = { "(blutend, wuetend) Ich falle nicht. Nicht gegen dich!",
				"(die Klinge zittert) Dann eben alles oder nichts.",
				"(schreit) Die Macht gehoert MIR!" };
			const char* zeile = ow_duell_phase == 2 ? p2[Q_irand(0, 2)] : p3[Q_irand(0, 2)];
			if (Q_stristr(typ, "vader"))
			{
				zeile = ow_duell_phase == 2 ? "(atmet schwer, hebt die Klinge) Beeindruckend. Aber du bist noch kein Jedi." 
					: "(die Klinge wird schneller) Du unterschaetzt die Macht der dunklen Seite.";
			}
			else if (Q_stristr(typ, "sidious") || Q_stristr(typ, "palpatine"))
			{
				zeile = ow_duell_phase == 2 ? "(gackert) Gut! Lass deinen Hass fliessen!" : "(kreischt) Unbegrenzte MACHT!";
			}
			gi.SendServerCommand(0, va("cp \"^1%s:^7 %s\"", wer, zeile));
			if (PM_HasAnimation(e, BOTH_ENGAGETAUNT))
			{
				NPC_SetAnim(e, SETANIM_TORSO, BOTH_ENGAGETAUNT, SETANIM_FLAG_OVERRIDE | SETANIM_FLAG_HOLD);
				e->client->ps.torsoAnimTimer = 1200;
			}
			G_AddVoiceEvent(e, Q_irand(EV_ANGER1, EV_ANGER3), 2000);
			e->NPC->stats.aggression = e->NPC->stats.aggression + 2 > 5 ? 5 : e->NPC->stats.aggression + 2;
			e->client->ps.forcePower = e->client->ps.forcePowerMax;
		}
		if (!e->enemy && pl->health > 0)
		{
			G_SetEnemy(e, const_cast<gentity_t*>(pl)); // he does not give up the duel
		}
		return 0;
	}
	const int n = ow_duell_ent;
	ow_duell_ent = -1;
	OWI_Duellfeld(n, false);
	if (!ow_duell_knien && e->inuse && e->client)
	{
		e->flags &= ~FL_UNDYING;
	}
	if (e->inuse && e->client && e->health > 0)
	{
		ow_hostile_until[n] = 0;
		ow_player_hurt[n] = 0;
		ow_event_npc[n] = 0;
		OW_SetTeam(e, TEAM_NEUTRAL, false);
		G_ClearEnemy(e);
		if (ow_duell_knien && r == 1)
		{
			OW_KnienJetzt(n);
		}
		else if (ow_duell_knien)
		{
			// v2.56: YOU are down. Before, the winner went on his knees too and the mission ended as "entkommen"
			// (Joel: Trilla kneels, "Mission gescheitert"). Now he lets go of you and waits, rested, for the next try.
			e->flags &= ~FL_UNDYING;
			e->health = e->client->ps.stats[STAT_HEALTH] = e->max_health;
		}
		else if (ow_duell_flieht)
		{
			if (ow_fix_of[n] >= 0)
			{
				ow_fix_fluechtig[ow_fix_of[n]] = true; // gone from this map only
			}
			OW_SendAway(n);
		}
	}
	// the enemies of the player around him stop too (Magnaguards, droids)
	for (int i = MAX_CLIENTS; i < globals.num_entities; i++)
	{
		gentity_t* o = &g_entities[i];
		if (o->inuse && o->client && o->enemy == pl && OW_IsOurs(o) && ow_hostile_until[i] == 0x7fffffff)
		{
			ow_hostile_until[i] = 0;
			ow_player_hurt[i] = 0;
			OW_SetTeam(o, TEAM_NEUTRAL, false);
			G_ClearEnemy(o);
		}
	}
	OW_DuellSchutz(false);
	if (r == 2)
	{
		gentity_t* p = &g_entities[0];
		const int hp = ow_duell_knien && p->client->ps.stats[STAT_MAX_HEALTH] > 50 ? p->client->ps.stats[STAT_MAX_HEALTH] / 2 : 25;
		p->health = p->client->ps.stats[STAT_HEALTH] = hp; // v2.56: a scene duel gives you half of it back
	}
	return r;
}

// v2.35 Jedi hunt: a named figure flees from this map only (he comes back on another map of the planet)
void OW_FixFlieht(const char* name)
{
	const int n = OW_FixEnt(name);
	if (n < 0)
	{
		return;
	}
	if (ow_fix_of[n] >= 0)
	{
		ow_fix_fluechtig[ow_fix_of[n]] = true;
	}
	ow_hostile_until[n] = 0;
	ow_player_hurt[n] = 0;
	OW_SetTeam(&g_entities[n], TEAM_NEUTRAL, false);
	G_ClearEnemy(&g_entities[n]);
	OW_SendAway(n);
}

// v2.35: a rival goes for the target (the rival inquisitor hunts the same Jedi)
void OW_FixJagt(const char* jaeger, const char* ziel)
{
	const int a = OW_FixEnt(jaeger);
	const int b = OW_FixEnt(ziel);
	if (a < 0 || b < 0 || g_entities[b].health <= 0 || b == ow_besiegt_ent || ow_leaving[a])
	{
		return;
	}
	gentity_t* e = &g_entities[a];
	if (e->enemy != &g_entities[b] && e->NPC)
	{
		e->NPC->scriptFlags |= SCF_LOOK_FOR_ENEMIES;
		e->NPC->scriptFlags &= ~SCF_WALKING;
		G_SetEnemy(e, &g_entities[b]);
	}
}


// ======================================================================
// v2.37 (Joel 9.12.): Order 66 from every view. Helpers for the scenes in quests_o66.txt
// ======================================================================

// a quest figure with "nahe KURZ": stands with KURZ (same group: "feind" and "kampf" take them all)
void OW_AddFixedQ(const char* types, const char* name, const char* show, const vec3_t pos, const float yaw,
	const bool autopos, const char* role, const char* seite, const bool einzig, const int quest, const int ab,
	const int bis, const char* near)
{
	OW_AddFixedImpl(types, name, show, pos, yaw, autopos, role, seite, einzig, quest, ab, bis, near);
}

// "kampf KURZ": how many of the group are still standing. -1 = the group is not on this map.
// Followers of the player (a clone who refused the order and joined you) do not count.
int OW_FixGroupLeft(const char* lead)
{
	int li = -1;
	for (int i = 0; i < ow_num_fix; i++)
	{
		if (lead && lead[0] && !Q_stricmp(ow_fix[i].name, lead))
		{
			li = i;
		}
	}
	if (li < 0)
	{
		return -1;
	}
	int n = 0;
	for (int i = 0; i < ow_num_fix; i++)
	{
		const ow_fix_t& f = ow_fix[i];
		if ((i != li && f.near != li) || f.broken || ow_fix_tot[i] || ow_fix_weg[i])
		{
			continue;
		}
		if (!OWQ_FigureWanted(f.quest, f.ab, f.bis))
		{
			continue;
		}
		if (f.ent >= 0)
		{
			const gentity_t* e = &g_entities[f.ent];
			if (!e->inuse || e->health <= 0)
			{
				continue;
			}
			if (e->client && e->client->leader == &g_entities[0])
			{
				continue;
			}
		}
		n++;
	}
	return n;
}

// is the group there at all (somebody of it spawned)? A fight goal only counts once the fight was seen.
bool OW_FixGroupDa(const char* lead)
{
	int li = -1;
	for (int i = 0; i < ow_num_fix; i++)
	{
		if (lead && lead[0] && !Q_stricmp(ow_fix[i].name, lead))
		{
			li = i;
		}
	}
	if (li < 0)
	{
		return false;
	}
	for (int i = 0; i < ow_num_fix; i++)
	{
		if ((i == li || ow_fix[i].near == li) && (ow_fix[i].ent >= 0 || ow_fix_tot[i]))
		{
			return true;
		}
	}
	return false;
}

// "stirbt KURZ": a known figure falls in the story (Ki-Adi-Mundi on Mygeeto, the Separatist Council)
bool OW_FixStirbt(const char* name)
{
	for (int i = 0; i < ow_num_fix; i++)
	{
		ow_fix_t& f = ow_fix[i];
		if (Q_stricmp(f.name, name) || f.ent < 0)
		{
			continue;
		}
		gentity_t* e = &g_entities[f.ent];
		if (!e->inuse || e->health <= 0)
		{
			return false;
		}
		ow_fix_tot[i] = true;
		if (f.ent == ow_besiegt_ent)
		{
			OW_BesiegtLos(); // v2.43: the beaten enemy is released from his knees and his protection
		}
		e->flags &= ~(FL_GODMODE | FL_UNDYING);
		G_Damage(e, nullptr, nullptr, nullptr, e->currentOrigin, e->health + 1000, DAMAGE_NO_PROTECTION, MOD_UNKNOWN);
		return true;
	}
	return false;
}

// the figure stays out of the fight (Mundi watches, the council cowers) until "feind" or "stirbt"
void OW_FixFriedlich(const char* name)
{
	const int n = OW_FixEnt(name);
	if (n >= 0 && g_entities[n].client && g_entities[n].NPC)
	{
		ow_hostile_until[n] = 0;
	}
}

// "trupp TYPEN N": soldiers that come with the player for this map (Anakin with the 501st on Mustafar)
int OW_TruppRuf(const char* types, int anzahl, const char* seite_wort)
{
	gentity_t* player = &g_entities[0];
	if (!player->inuse || !player->client || !ow_aktiv || !ow_aktiv->integer)
	{
		return 0;
	}
	char list[6][48];
	int nt = 0;
	char buf[256];
	Q_strncpyz(buf, types, sizeof buf);
	for (char* t = strtok(buf, "|"); t && nt < 6; t = strtok(nullptr, "|"))
	{
		if (OW_NpcExists(t))
		{
			Q_strncpyz(list[nt++], t, sizeof list[0]);
		}
	}
	vec3_t at;
	if (!nt || !OW_EventSpot(player, at))
	{
		return 0;
	}
	const int seite = OW_SeiteFromWord(seite_wort) > 0 ? OW_SeiteFromWord(seite_wort) : OW_SEITE_REPUBLIK;
	vec3_t dir;
	VectorSubtract(player->currentOrigin, at, dir);
	dir[2] = 0;
	VectorNormalize(dir);
	const float yaw = vectoyaw(dir);
	const vec3_t right = { dir[1], -dir[0], 0 };
	anzahl = anzahl < 1 ? 1 : anzahl > 6 ? 6 : anzahl;
	int got = 0;
	for (int m = 0; m < anzahl; m++)
	{
		vec3_t c, fl;
		const float side = (m % 2 ? 1.0f : -1.0f) * 55.0f * ((m + 1) / 2);
		VectorMA(at, side, right, c);
		c[0] -= 40.0f * dir[0] * (m / 2);
		c[1] -= 40.0f * dir[1] * (m / 2);
		c[2] += 24;
		if (!(m && OW_SpotFits(c) && OW_DropToFloor(c, fl) && fabs(fl[2] - at[2]) < 64.0f))
		{
			VectorCopy(at, fl);
			fl[0] -= 50.0f * m * dir[0];
			fl[1] -= 50.0f * m * dir[1];
		}
		const int ti = OW_EventType(list[m % nt], false, seite);
		if (ti < 0)
		{
			continue;
		}
		gentity_t* e = OW_SpawnAt(&ow_types[ti], fl, yaw);
		if (!e)
		{
			continue;
		}
		const int n = e->s.number;
		ow_kadett[n] = true; // the spawner leaves them alone
		ow_role_of[n] = OW_TRUPP;
		ow_next_roam[n] = 0x7fffffff;
		ow_leader_of[n] = 0;
		ow_event_npc[n] = 0;
		ow_fix_of[n] = -1;
		e->client->leader = player;
		OW_SetTeam(e, TEAM_PLAYER, true);
		e->NPC->scriptFlags &= ~SCF_WALKING;
		e->NPC->followDist = 110.0f + 45.0f * m;
		e->NPC->behaviorState = e->NPC->defaultBehavior = BS_FOLLOW_LEADER;
		e->NPC->goalEntity = nullptr;
		got++;
	}
	return got;
}

#include "g_openworld_level.inc"
#include "g_openworld_szene.inc"
#include "g_openworld_welt.inc" // v2.43 Weltszenen (Festnahme, Raub, ruhige Momente)
#include "g_openworld_gefaengnis.inc" // v2.46 Gefaengnis (Build B Unterwelt)
#include "g_openworld_schueler.inc" // v2.47 Schueler (Holonetz-Ruf)
#include "g_openworld_p2.inc" // v2.50 Uhr, dunkle Seite, Vision
#include "g_openworld_pruefung.inc" // v2.51 Macht-Pruefungen (Sith-Akademie, Jedi-Tempel)
#include "g_openworld_grab.inc" // v2.61 Weg der Macht: Pruefungsgraeber, Geister, Holocrons
#include "g_openworld_regie.inc" // v2.52 Welt-Regisseur (Mega-Report der KI-Analysen)
#include "g_openworld_landung.inc" // v2.53 Landung, Landewache, Revier-Stimmen, Hitze, Schiff
#include "g_openworld_sternkarte.inc" // v2.54 Sternkarte v29 (Galaxie-Ansicht)
#include "g_openworld_karte.inc" // v2.56 Karten-Aufnahme (openworld/karten/KARTE.txt)
#include "g_openworld_zeit.inc" // v2.58 Uhr, Warten, Lebenslinien
#include "g_openworld_ensemble.inc" // v2.57 stille Szenen (Posen-Ensembles)
#include "g_openworld_raumhafen.inc" // v2.55 Raumhafen-Reise, Check-in, Garderobe auf der YT-2000
#include "g_openworld_bacta.inc" // v2.62 Bacta-Tank in jeder Krankenstation
#include "g_openworld_kontrollpunkt.inc" // v2.59 Kontrollpunkte, Krankenstation, Einmal-Regel fuer bekannte Figuren
#include "g_openworld_festung.inc" // v2.60 Festung der Inquisitoren als Hub
#include "g_openworld_crew.inc" // v2.61 die Crew auf der YT-2000
#include "g_openworld_raumschlacht.inc" // v2.62 Venator, Bruecke, Raumschlacht, Moff
#include "g_openworld_gespraech.inc" // v2.62b kleine Gespraeche ueber den Koepfen
#include "g_openworld_gedanken.inc" // v2.63 Charaktere und Gedanken
#include "g_openworld_meister.inc" // v2.63 der Jedi-Meister
#include "g_openworld_leben.inc" // v2.63 Leben an Orten, Schiff, Ila, Spuren
#include "g_openworld_rollen.inc" // v2.64 Leben je Rolle
#include "g_openworld_laden.inc" // v2.65 Laeden, Dienste, Gegenstaende
#include "g_openworld_crush.inc" // v2.65b Force Crush
#include "g_openworld_schwarzerstern.inc" // Projekt Schwarzer Stern (own map and pk3)



bool OWT_Test(const char* cmd)
{
	if (!Q_stricmp(cmd, "ow_tens"))
	{
		char a[64], b[64]; Q_strncpyz(a, gi.argv(1), 64); Q_strncpyz(b, gi.argv(2), 64);
		gi.Printf("[T] %s %s -> %s\n", a, b, OWES_Befehl(a, b));
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tlist"))
	{
		int n = 0; for (int i = 1; i < globals.num_entities; i++) if (g_entities[i].inuse && g_entities[i].NPC) n++;
		gi.Printf("[T] typen %d ", ow_num_types); gi.Printf("[T] npcs %d ents %d scenes %d prefabs %d t=%d\n", n, globals.num_entities, owes_ns, owes_np, level.time);
		for (int i = 0; i < owes_ns; i++)
		{
			const owes_szene_t& s = owes_s[i];
			gi.Printf("[T]  %s eigen%d stand%d fehlt%d @%.0f %.0f %.0f:", owes_p[s.prefab].name, s.eigen, s.stand, s.fehlt, s.ort[0], s.ort[1], s.ort[2]);
			for (int f = 0; f < owes_p[s.prefab].nfig; f++)
			{
				const int e = s.ent[f];
				if (e > 0 && g_entities[e].inuse && g_entities[e].client)
				{
					const gentity_t* g = &g_entities[e];
					vec3_t so, u; OWES_Lokal(s.ort, s.yaw, owes_p[s.prefab].fig[f].x, owes_p[s.prefab].fig[f].y, so);
					VectorCopy(g->currentOrigin, u); u[2] -= 200;
					trace_t t; gi.trace(&t, g->currentOrigin, nullptr, nullptr, u, e, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
					{ vec3_t b_; const char* g_ = ""; gi.Printf(" z%.0f/%.0f %d", s.fpos[f][2], g->currentOrigin[2], OWES_Stand(s.fpos[f], s.fpos[f][2], 12, b_, g_)); } gi.Printf(" [%s luft%.0f weg%.0f a%d]", g->NPC_type ? g->NPC_type : "?", g->currentOrigin[2] + g->mins[2] - t.endpos[2],
						sqrtf((so[0] - g->currentOrigin[0]) * (so[0] - g->currentOrigin[0]) + (so[1] - g->currentOrigin[1]) * (so[1] - g->currentOrigin[1])), g->client->ps.legsAnim);
				}
				else gi.Printf(" [-]");
			}
			gi.Printf("\n");
		}
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tszene")) // camera in front of scene N of the counters (or any)
	{
		int k = atoi(gi.argv(1)); const float weit = atof(gi.argv(2)) > 1 ? atof(gi.argv(2)) : 250;
		if (k >= owes_ns) return true;
		if (owes_s[k].stand == OWES_LEER) owes_s[k].warte = -1;
		const owes_szene_t& s = owes_s[k];
		vec3_t best = {}, ang = {}; float bd = -1;
		vec3_t ziel; OWES_Lokal(s.ort, s.yaw, 50, 0, ziel); ziel[2] += 26;
		for (int w = -60; w <= 60; w += 20)
		{
			vec3_t q; OWES_Lokal(ziel, s.yaw + w, weit, 0, q); q[2] += 60;
			trace_t t; gi.trace(&t, ziel, nullptr, nullptr, q, 0, MASK_SOLID, static_cast<EG2_Collision>(0), 0);
			const float d = t.fraction * weit - (abs(w) == 40 ? 0 : 8);
			if (d > bd) { bd = d; for (int z = 0; z < 3; z++) best[z] = ziel[z] + (q[z] - ziel[z]) * t.fraction * 0.93f; }
		}
		vec3_t dir; VectorSubtract(ziel, best, dir); vectoangles(dir, ang);
		gentity_t* pl = &g_entities[0]; pl->client->noclip = qtrue;
		best[2] -= pl->client->ps.viewheight;
		G_SetOrigin(pl, best); VectorCopy(best, pl->client->ps.origin); pl->s.eFlags |= EF_NODRAW; pl->client->ps.eFlags |= EF_NODRAW; if (atoi(gi.argv(3))) ang[YAW] += 180; SetClientViewAngle(pl, ang); gi.linkentity(pl);
		gi.Printf("[T] szene %d %s\n", k, owes_p[s.prefab].name);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tkam"))
	{
		gentity_t* pl = &g_entities[0];
		vec3_t o = { static_cast<float>(atof(gi.argv(1))), static_cast<float>(atof(gi.argv(2))), static_cast<float>(atof(gi.argv(3))) };
		vec3_t a = { static_cast<float>(atof(gi.argv(4))), static_cast<float>(atof(gi.argv(5))), 0 };
		pl->client->noclip = qtrue;
		G_SetOrigin(pl, o); VectorCopy(o, pl->client->ps.origin); VectorClear(pl->client->ps.velocity);
		SetClientViewAngle(pl, a); gi.linkentity(pl);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tcmd"))
	{
		char z[500]; z[0] = 0;
		for (int i = 1; i < gi.argc(); i++) { Q_strcat(z, sizeof z, gi.argv(i)); Q_strcat(z, sizeof z, " "); }
		gi.Printf("[T] cmd %s\n", z);
		OW_RunCommandString(z, -1);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tkill"))
	{
		int n = 0;
		for (int i = 1; i < globals.num_entities; i++)
		{
			gentity_t* e = &g_entities[i];
			if (e->inuse && e->NPC && e->client && e->health > 0 && e->client->playerTeam == TEAM_ENEMY && Distance(e->currentOrigin, g_entities[0].currentOrigin) < 3000)
			{
				G_Damage(e, &g_entities[0], &g_entities[0], vec3_origin, e->currentOrigin, 99999, DAMAGE_NO_PROTECTION, MOD_UNKNOWN); n++;
			}
		}
		gi.Printf("[T] kill %d\n", n);
		return true;
	}
	if (!Q_stricmp(cmd, "ow_treden"))
	{
		for (int i = 1; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && e->NPC && e->client && e->fullName && !Q_stricmp(e->fullName, gi.argv(1)))
			{
				OW_RunCommandString(gi.argv(2), i); gi.Printf("[T] reden %s %s\n", gi.argv(1), gi.argv(2));
			}
		}
		return true;
	}
	if (!Q_stricmp(cmd, "ow_tmenu")) { char a[64], b[64]; Q_strncpyz(a, gi.argv(1), 64); Q_strncpyz(b, gi.argv(2), 64); OWT_Menue(a, b); return true; }
	if (!Q_stricmp(cmd, "ow_twer"))
	{
		for (int i = 1; i < globals.num_entities; i++)
		{
			const gentity_t* e = &g_entities[i];
			if (e->inuse && e->NPC && e->client && e->fullName && true)
				gi.Printf("[T] %d %s '%s' hp%d d%.0f\n", i, e->NPC_type ? e->NPC_type : "?", e->fullName, e->health, Distance(e->currentOrigin, g_entities[0].currentOrigin));
		}
		return true;
	}
	return false;
}
#include "g_openworld_funk.inc" // v2.66 Funk, Nachrichten, Legenden
#include "g_openworld_reise.inc" // v2.66 Zwischen den Sternen, Raumhafen-Szenen
#include "g_openworld_beute.inc" // v2.66 Gefangene, Kopfgeld auf dich
