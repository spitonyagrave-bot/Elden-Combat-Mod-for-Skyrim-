#include <cstdarg>
#include <strings.h>
#include "bsp.h"
#include <vector>
typedef int qboolean;typedef TR trace_t;enum EG2_Collision{G2_X};
#define ENTITYNUM_NONE 1023
#define MAX_CLIENTS 1
#define SOLID_BMODEL 0xffffff
#define CONTENTS_SOLID 1u
#define CONTENTS_WATER 4u
#define CONTENTS_LAVA 2u
#define CONTENTS_SLIME 0x20000u
#define SURF_SKY 0x2000u
#define SURF_NODRAW 0x200000u
#define MASK_NPCSOLID (1u|0x20u|0x100u|0x1000u)
#define MASK_SOLID (1u|0x1000u)
#define MASK_PLAYERSOLID (1u|0x10u|0x1000u)
static inline void VectorCopy(const float*a,float*b){b[0]=a[0];b[1]=a[1];b[2]=a[2];}
#define VectorSet(v,x,y,z) ((v)[0]=(x),(v)[1]=(y),(v)[2]=(z))
static inline void VectorSubtract(const float*a,const float*b,float*c){for(int i=0;i<3;i++)c[i]=a[i]-b[i];}
#define Q_stricmp strcasecmp
#define Q_stricmpn strncasecmp
#define Q_strlwr(s) do{for(char*c_=s;*c_;c_++)*c_=tolower(*c_);}while(0)
static vec3_t vec3_origin={0,0,0};
static bool VectorCompare(const vec3_t a,const vec3_t b){return a[0]==b[0]&&a[1]==b[1]&&a[2]==b[2];}
static float Distance(const vec3_t a,const vec3_t b){float d=0;for(int i=0;i<3;i++)d+=(a[i]-b[i])*(a[i]-b[i]);return sqrtf(d);}
struct gentity_t{bool inuse;const char*classname;const char*targetname,*target,*model,*script_targetname;void*client;bool bmodel;struct{int solid;}s;vec3_t currentOrigin,absmin,absmax;int spawnflags;int contents;int mdl;};
static gentity_t g_entities[4096];static struct{int num_entities;}globals;
static void sync(){static std::map<int,int>o;for(int i=0;i<globals.num_entities;i++)if(g_entities[i].bmodel&&g_entities[i].mdl>0)o[g_entities[i].mdl]=g_entities[i].contents!=0;for(auto&b:W.b)if(o.count(b.model))b.on=o[b.model];}
struct GI{void trace(trace_t*t,const float*a,const float*mn,const float*mx,const float*b,int,unsigned m,EG2_Collision,int){::trace(t,a,mn,mx,b,m);}int pointcontents(const float*p,int){return pcont(p);}void Printf(const char*f,...){sync();va_list a;va_start(a,f);vprintf(f,a);va_end(a);}
 void linkentity(gentity_t*e){for(auto&b:W.b)if(b.model==e->mdl)b.on=true;}void unlinkentity(gentity_t*e){for(auto&b:W.b)if(b.model==e->mdl)b.on=false;}}gi;
#include <cstdarg>
constexpr int OW_MAX_SPOTS=4096;vec3_t ow_spots[OW_MAX_SPOTS];unsigned char ow_spot_open[OW_MAX_SPOTS];short ow_nb[OW_MAX_SPOTS][8],ow_rev[OW_MAX_SPOTS][8],ow_fdist[OW_MAX_SPOTS];int ow_num_spots,ow_fdist_time,ow_player_spot;
constexpr int OW_MAX_KILL=96;vec3_t ow_kill_min[96],ow_kill_max[96];int ow_num_kill;const vec3_t ow_mins={-16,-16,-24},ow_maxs={16,16,40};
static bool OW_InSperre(const vec3_t){return false;}
