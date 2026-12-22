#include <strings.h>
#include "bsp.h"
// sl map z_eye out.ppm scale : each pixel: at height zeye, solid? else floor height below
int main(int c,char**v){loadbsp(v[1]);float z=atof(v[2]);float sc=atof(v[4]);float x0=atof(v[5]),y0=atof(v[6]),x1=atof(v[7]),y1=atof(v[8]);int w=(x1-x0)/sc,h=(y1-y0)/sc;std::vector<unsigned char>I(w*h*3);
for(int j=0;j<h;j++)for(int i=0;i<w;i++){float p[3]={x0+(i+.5f)*sc,y1-(j+.5f)*sc,z},e[3]={p[0],p[1],z-600};unsigned char*q=&I[(j*w+i)*3];if(pcont(p)&(1|0x10|0x20)){q[0]=q[1]=q[2]=30;continue;}TR t;trace(&t,p,0,0,e,1|0x20);if(t.fraction>=1){q[2]=120;continue;}float d=(z-t.endpos[2]);float u[3]={p[0],p[1],z+1500};TR o;trace(&o,p,0,0,u,1);bool in=o.fraction<1&&!(o.surfaceFlags&0x2000);float s=1-std::min(d/600.f,1.f)*.8f;if(t.plane.normal[2]<0.7f)s*=.5;q[0]=(in?255:120)*s;q[1]=(in?200:230)*s;q[2]=(in?120:120)*s;}
FILE*f=fopen(v[3],"wb");fprintf(f,"P6\n%d %d\n255\n",w,h);fwrite(I.data(),1,I.size(),f);fclose(f);}
