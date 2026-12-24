#include <strings.h>
#include "bsp.h"
// alle stehbaren Flaechen: raster 32 ueber Weltkasten, Hoehenliste (Koerper passt)
int main(int c,char**v){loadbsp(v[1]);float x0=atof(v[2]),x1=atof(v[3]),y0=atof(v[4]),y1=atof(v[5]),zt=atof(v[6]),zb=atof(v[7]),G=atof(v[8]);static float mn[3]={-15,-15,-24},mx[3]={15,15,40},n0[3];
 for(float x=x0;x<=x1;x+=G)for(float y=y0;y<=y1;y+=G){float z=zt;while(z>zb){float s[3]={x,y,z},e[3]={x,y,zb};TR t;trace(&t,s,n0,n0,e,1|0x10|0x1000);if(t.startsolid){z-=8;continue;}if(t.fraction>=1)break;float f=t.endpos[2];if(t.plane.normal[2]>.7){float p[3]={x,y,f+25.f};trace(&t,p,mn,mx,p,1|0x10|0x1000);if(!t.startsolid)printf("%.0f %.0f %.0f\n",x,y,f+24);}z=f-8;}}}
