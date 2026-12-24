#include <strings.h>
#include "bsp.h"
// x y z ... : passt der Koerper, Boden, Decke, Abstand in 8 Richtungen
int main(int c,char**v){loadbsp(v[1]);static float mn[3]={-15,-15,-24},mx[3]={15,15,40},n0[3];
 for(int a=2;a+2<c;a+=3){float s[3]={(float)atof(v[a]),(float)atof(v[a+1]),(float)atof(v[a+2])},e[3]={s[0],s[1],s[2]-600};TR t;trace(&t,s,mn,mx,e,1|0x10|0x1000);if(t.startsolid){printf("%s %s %s IN WAND\n",v[a],v[a+1],v[a+2]);continue;}
 float p[3]={s[0],s[1],t.endpos[2]};float u[3]={p[0],p[1],p[2]+2000};trace(&t,p,n0,n0,u,1);printf("%.0f %.0f %.1f decke %.0f%s | ",p[0],p[1],p[2],t.endpos[2]-p[2],(t.surfaceFlags&0x2000)?" HIMMEL":"");
 for(int d=0;d<8;d++){float g[3]={p[0]+2000*cosf(d*M_PI/4),p[1]+2000*sinf(d*M_PI/4),p[2]};trace(&t,p,n0,n0,g,1);printf("%d:%.0f ",d*45,t.fraction*2000);}puts("");}}
