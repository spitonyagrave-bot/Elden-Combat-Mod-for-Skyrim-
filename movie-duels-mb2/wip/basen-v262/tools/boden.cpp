#include <strings.h>
#include "bsp.h"
int main(int c,char**v){loadbsp(v[1]);float x,y,z;while(scanf("%f %f %f",&x,&y,&z)==3){float a[3]={x,y,z+30},b[3]={x,y,z-400},mn[3]={-15,-15,-24},mx[3]={15,15,40};TR t;trace(&t,a,mn,mx,b,1|0x10);printf("%.0f %.0f %.0f: %s -> stand z %.0f",x,y,z,t.startsolid?"FEST":"ok",t.endpos[2]);for(int k=0;k<8;k++){float an=k*M_PI/4;float e[3]={t.endpos[0]+cosf(an)*600,t.endpos[1]+sinf(an)*600,t.endpos[2]+4},s[3]={t.endpos[0],t.endpos[1],t.endpos[2]+4};TR u;trace(&u,s,mn,mx,e,1|0x10);printf(" %d:%.0f",k*45,u.fraction*600);}puts("");}}
