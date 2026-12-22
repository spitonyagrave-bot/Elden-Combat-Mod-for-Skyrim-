#include <strings.h>
#include "bsp.h"
#include <unordered_map>
#include <queue>
// reach map x y z up out [nodoors] : 32-grid flood; up=max climb. prints reached at entity origins, writes points
static float mn[3]={-15,-15,-24},mx[3]={15,15,40};
#define M (1|0x10|0x1000)
struct N{float p[3];int prev;float d;};
int main(int c,char**v){loadbsp(v[1]);float up=atof(v[5]);float G=32;bool doors=c>7;
 if(doors)for(auto&e:W.e){auto&cn=e.k["classname"];if(cn=="func_door"||(cn=="func_static"&&e.k.count("script_targetname"))||cn=="func_plat"||cn=="func_usable"||cn=="func_breakable")for(auto&b:W.b)if(b.model==e.model&&e.model>0)b.on=false;}
 std::vector<N>n;std::unordered_map<long,int>H;auto key=[&](float*p){return ((long)lroundf(p[0]/G)+5000)*100000000L+((long)lroundf(p[1]/G)+5000)*10000L+(long)floorf((p[2]+3000)/40);};
 float s[3]={(float)atof(v[2]),(float)atof(v[3]),(float)atof(v[4])+20};float dn[3]={s[0],s[1],s[2]-500};TR t;trace(&t,s,mn,mx,dn,M);N a;for(int i=0;i<3;i++)a.p[i]=t.endpos[i];a.prev=-1;a.d=0;n.push_back(a);H[key(a.p)]=0;
 for(size_t h=0;h<n.size()&&n.size()<400000;h++)for(int d=0;d<4;d++){float dx=d==0?G:d==1?-G:0,dy=d==2?G:d==3?-G:0;float u[3]={n[h].p[0],n[h].p[1],n[h].p[2]+up};trace(&t,n[h].p,mn,mx,u,M);if(t.startsolid)continue;float top=t.endpos[2];bool ok=false;float e[3];
  for(float z:{std::min(top,n[h].p[2]+18.f),top}){float f[3]={n[h].p[0],n[h].p[1],z},g[3]={f[0]+dx,f[1]+dy,z};trace(&t,f,mn,mx,g,M);if(t.startsolid||t.fraction<1)continue;float dd[3]={g[0],g[1],g[2]-400-up};trace(&t,g,mn,mx,dd,M);if(t.startsolid||t.fraction>=1||t.plane.normal[2]<.7f)continue;if(t.surfaceFlags&0x2000)continue;for(int i=0;i<3;i++)e[i]=t.endpos[i];e[2]+=.1f;ok=true;break;}
  if(!ok)continue;long k=key(e);if(H.count(k))continue;H[k]=n.size();N b;for(int i=0;i<3;i++)b.p[i]=e[i];b.prev=h;b.d=n[h].d+G;n.push_back(b);}
 FILE*f=fopen(v[6],"w");for(auto&q:n)fprintf(f,"%.0f %.0f %.0f 0 0 %d\n",q.p[0],q.p[1],q.p[2],(int)(q.d/1000));fclose(f);printf("%zu nodes\n",n.size());
 for(auto&e:W.e){auto&cn=e.k["classname"];if(cn.rfind("info_player",0)&&cn.rfind("trigger_tele",0)&&cn.rfind("misc_model",0))continue;float o[3];for(int i=0;i<3;i++)o[i]=e.model>0?(e.mn[i]+e.mx[i])/2:e.o[i];float b=1e9;float dd=0;for(auto&q:n){float r=0;for(int i=0;i<3;i++)r+=(q.p[i]-o[i])*(q.p[i]-o[i]);if(r<b)b=r,dd=q.d;}if(cn.rfind("misc_model",0)||c>8)printf("%s %.0f %.0f %.0f  near %.0f walk %.0f %s\n",cn.c_str(),o[0],o[1],o[2],sqrtf(b),dd,e.k["target"].c_str());}
}
