#include "/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/basen-v262/tools/bsp.h"
int main(int c,char**v){loadbsp(v[1]);float mn[3]={-24,-24,-24},mx[3]={24,24,40};
for(float x:{-32.f,0.f,16.f,-16.f})for(float y:{-2504.f,-2400.f,-2300.f}){float a[3]={x,y,40},d[3]={x,y,-200},u[3]={x,y+1700,40};TR t;trace(&t,a,mn,mx,d,0x11);printf("%.0f %.0f solid%d boden %.1f",x,y,t.startsolid,t.endpos[2]);trace(&t,a,mn,mx,u,0x11);printf(" vor %.0f\n",t.endpos[1]-y);}}
