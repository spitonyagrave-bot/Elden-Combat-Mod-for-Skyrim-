#include <math.h>
// persp-free ortho raster. P: n*3 screen(x,y,z bigger=closer), uv, shade; tex w,h,rgb ; mul 3 (already 2x), add
void ras(int nt,const int*T,const float*P,const float*UV,const float*N,int W,int H,float*Z,unsigned char*O,const unsigned char*tex,int tw,int th,const float*mul,int two){
 for(int t=0;t<nt;t++){const float*a=P+3*T[3*t],*b=P+3*T[3*t+1],*c=P+3*T[3*t+2];
  float A=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); if(fabsf(A)<1e-6)continue; if(!two&&A<0)continue;
  int x0=fmaxf(0,floorf(fminf(a[0],fminf(b[0],c[0])))),x1=fminf(W-1,ceilf(fmaxf(a[0],fmaxf(b[0],c[0]))));
  int y0=fmaxf(0,floorf(fminf(a[1],fminf(b[1],c[1])))),y1=fminf(H-1,ceilf(fmaxf(a[1],fmaxf(b[1],c[1]))));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float u=((b[0]-x)*(c[1]-y)-(b[1]-y)*(c[0]-x))/A,v=((c[0]-x)*(a[1]-y)-(c[1]-y)*(a[0]-x))/A,w=1-u-v;
   if(u<-1e-4||v<-1e-4||w<-1e-4)continue; float z=u*a[2]+v*b[2]+w*c[2]; int i=y*W+x; if(z<=Z[i])continue; Z[i]=z;
   int A0=T[3*t],B0=T[3*t+1],C0=T[3*t+2]; float s=u*UV[2*A0]+v*UV[2*B0]+w*UV[2*C0],q=u*UV[2*A0+1]+v*UV[2*B0+1]+w*UV[2*C0+1];
   s-=floorf(s);q-=floorf(q);int tx=(int)(s*tw)%tw,ty=(int)(q*th)%th;const unsigned char*p=tex+3*(ty*tw+tx);
   float n[3];for(int k=0;k<3;k++)n[k]=u*N[3*A0+k]+v*N[3*B0+k]+w*N[3*C0+k];
   float l=0.45f+0.75f*fmaxf(0,0.35f*n[0]+0.35f*n[1]*-1+0.85f*n[2]); for(int k=0;k<3;k++)O[3*i+k]=fminf(255,p[k]*l*mul[k]);}
 }}
