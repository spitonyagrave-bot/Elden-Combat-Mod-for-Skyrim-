#include <strings.h>
#include "bsp.h"
int main(int c,char**v){loadbsp(v[1]);static float mn[3]={-15,-15,-24},mx[3]={15,15,40};
 // rays: x y ztop zbottom : list floors
 for(int a=2;a+3<c;a+=4){float s[3]={(float)atof(v[a]),(float)atof(v[a+1]),(float)atof(v[a+2])};float end=atof(v[a+3]);float n0[3]={0,0,0};
  while(s[2]>end){float e[3]={s[0],s[1],end};TR t;trace(&t,s,n0,n0,e,1|0x10|0x1000);if(t.startsolid){s[2]-=8;continue;}if(t.fraction>=1)break;printf("%.0f,%.0f floor %.1f\n",s[0],s[1],t.endpos[2]);s[2]=t.endpos[2]-8;}}
}
