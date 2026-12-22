#include <strings.h>
#include "bsp.h"
int main(int c,char**v){loadbsp(v[1]);float x,y,z,X,Y,Z,h;while(scanf("%f %f %f %f %f %f %f",&x,&y,&z,&X,&Y,&Z,&h)==7){float a[3]={x,y,z},b[3]={X,Y,Z},mn[3]={-h,-h,-h},mx[3]={h,h,h};TR t;trace(&t,a,mn,mx,b,1);printf("%.0f %.0f %.0f -> %.0f %.0f %.0f h%.0f: solid %d frac %.2f end %.0f %.0f %.0f surf %x\n",x,y,z,X,Y,Z,h,t.startsolid,t.fraction,t.endpos[0],t.endpos[1],t.endpos[2],t.surfaceFlags);}}
