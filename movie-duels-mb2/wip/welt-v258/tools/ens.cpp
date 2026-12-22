#include "shim.h"
#include "netz.inc"
#include "both.inc"
#define ENTITYNUM_WORLD 0
#define MAX_GENTITIES 1024
#define OWES_SIM
struct wegt{vec3_t p[16];int n;};static wegt ow_wege[16];struct fixt{vec3_t pos;bool autopos;};static fixt ow_fix[128];int ow_num_fix;
struct cvar_t{int integer;};static cvar_t aer{1};static cvar_t*ow_aera=&aer;struct{char mapname[64];}level;typedef FILE*fileHandle_t;enum{FS_APPEND,FS_WRITE};
static char*va(const char*f,...){static char b[8][2048];static int k;k=(k+1)%8;va_list a;va_start(a,f);vsnprintf(b[k],2048,f,a);va_end(a);return b[k];}
static void Q_strncpyz(char*d,const char*s,int n){strncpy(d,s,n-1);d[n-1]=0;}
static const char*Q_stristr(const char*a,const char*b){return strcasestr(a,b);}
#define S_COLOR_YELLOW ""
struct GI2:GI{long FS_ReadFile(const char*p,void**b){FILE*f=fopen(va("/tmp/ens/%s",strrchr(p,'/')+1),"rb");if(!f)return -1;fseek(f,0,2);long n=ftell(f);rewind(f);char*x=(char*)calloc(n+1,1);fread(x,1,n,f);fclose(f);*b=x;return n;}void FS_FreeFile(void*p){free(p);}
void FS_FOpenFile(const char*,FILE**f,int){*f=stdout;}void FS_Write(const char*s,int,FILE*){fputs(s,stdout);}void FS_FCloseFile(FILE*){}void Printf(const char*f,...){va_list a;va_start(a,f);vprintf(f,a);va_end(a);}}gi2;
#define gi gi2
enum{OW_SEITE_KEINE,OW_WACHE,OW_BUERGER};int OW_SeiteFromWord(const char*){return 1;}int OWL_Type(const char*,int,int){return 1;}bool OWL_Pick(const char*t,int,char*o,int n){Q_strncpyz(o,t,n);return t[0]!=0;}
#include "stub58.inc"
#include "ens_geo.inc"
bool OWES_InGruppe(const char*g){for(int i=0;i<owes_ngruppe;i++)if(!strcasecmp(owes_gruppe[i],g))return true;return false;}
static std::vector<std::string> keep;
void ents(){int n=1;g_entities[0].inuse=true;g_entities[0].classname="player";for(auto&e:W.e){auto&g=g_entities[n++];g.inuse=true;auto s=[&](const char*k)->const char*{auto i=e.k.find(k);return i==e.k.end()?nullptr:i->second.c_str();};g.classname=s("classname");g.targetname=s("targetname");g.target=s("target");g.model=s("model");g.spawnflags=s("spawnflags")?atoi(s("spawnflags")):0;g.bmodel=e.model>=0;g.mdl=e.model;VectorCopy(e.o,g.currentOrigin);if(e.model>=0){VectorCopy(e.mn,g.absmin);VectorCopy(e.mx,g.absmax);g.contents=1;}}g_entities[1].inuse=false;globals.num_entities=n;}
int main(int c,char**v){loadbsp(v[1]);strcpy(level.mapname,v[2]);aer.integer=atoi(v[6]);ents();g_entities[0].client=(void*)1;VectorSet(g_entities[0].currentOrigin,(float)atof(v[3]),(float)atof(v[4]),(float)atof(v[5]));OW_CollectSpots();printf("%d spots\n",ow_num_spots);
 if(c>7){FILE*f=fopen(v[7],"r");char l[512];while(fgets(l,512,f)){float x,y,z;int r;char t[200];if(sscanf(l,"platz %199s %f %f %f",t,&x,&y,&z)==4){VectorSet(ow_fix[ow_num_fix].pos,x,y,z);ow_num_fix++;}if(sscanf(l,"weg %d %f %f %f",&r,&x,&y,&z)==4){auto&w=ow_wege[r];VectorSet(w.p[w.n],x,y,z);w.n++;}}}
 VectorSet(ow_fix[ow_num_fix].pos,0,-740,64);if(!strcasecmp(level.mapname,"SpaceBoundSanctuary"))ow_num_fix++;
 OWES_Lade();printf("%d prefabs %d typen\n",owes_np,owes_nt);for(const char*c=level.mapname;*c;c++)owes_saat=owes_saat*31u+(unsigned char)tolower(*c);
 for(int i=0;i<owes_np;i++){auto&p=owes_p[i];for(int a=0;a<p.nfig;a++){for(int b=a+1;b<p.nfig;b++){float dx=fabsf(p.fig[a].x-p.fig[b].x),dy=fabsf(p.fig[a].y-p.fig[b].y);if(dx<34&&dy<34)printf("ZU NAH %s %d %d\n",p.name,a,b);}for(int b=0;b<p.nding;b++){float dx=fabsf(p.fig[a].x-p.ding[b].x),dy=fabsf(p.fig[a].y-p.ding[b].y);if(dx<34&&dy<50)printf("DING NAH %s fig%d ding%d dx%.0f dy%.0f\n",p.name,a,b,dx,dy);}}}
 if(c>8){for(int a=8;a+4<c;a+=5){int pi=OWES_Prefab(v[a]);auto&p=owes_p[pi];printf("== %s\n",v[a]);int n=0;for(int sp=0;sp<ow_num_spots;sp++){float*q=ow_spots[sp];if(q[0]<atof(v[a+1])||q[1]<atof(v[a+2])||q[0]>atof(v[a+3])||q[1]>atof(v[a+4])||q[2]<-100||OW_SpotGuete(sp)<1)continue;for(int d=0;d<8;d++){vec3_t o;float y;if(p.art&OWES_WAND){if(!OWES_WandBei(q,d,o,y))continue;}else{VectorCopy(q,o);y=d*45;}owes_szene_t s;const char*g="";if(!OWES_Rechne(p,o,y,s,true,g))continue;bool st=false;for(int i=0;i<p.nfig;i++)st|=OWES_Stoert(s.fpos[i]);if(!st&&n++<14)printf("  %.0f %.0f %.0f %.0f\n",o[0],o[1],o[2],y);}}}return 0;}
 OWES_Zeilen("openworld/ensemble_plaetze.txt",[](char*s){OWES_Setze(s,false);});int hand=owes_ns;OWES_Plan();
 for(int i=0;i<owes_ns;i++){auto&s=owes_s[i];auto&p=owes_p[s.prefab];printf("%s %s (%.0f %.0f %.0f) yaw %.0f:",i<hand?"HAND":"AUTO",p.name,s.ort[0],s.ort[1],s.ort[2],s.yaw);for(int k=0;k<p.nfig;k++)printf(" [%s %.0f %.0f %.0f%s]",s.fok[k]?"ok":"FEHLT",s.fpos[k][0],s.fpos[k][1],s.fpos[k][2],s.fok[k]&&OWES_Stoert(s.fpos[k])?" STOERT":"");for(int k=0;k<p.nding;k++)printf(" {%s}",s.dok[k]?"ding":"DING FEHLT");puts("");}
}
