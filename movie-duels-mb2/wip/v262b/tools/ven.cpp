#include "/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/basen-v262/tools/bsp.h"
int main(int c,char**v){loadbsp(v[1]);
 struct S{const char*n;float p[3];float w,h;}s[]={{"t8 vwing",{-1842,4208,-7391},120,80},{"t26 arc",{-1816,3093,-7415},300,160},{"t37 v19",{-4473,3112,-7415},230,250},{"t38 jsf",{-1656,2808,-7013},230,128}};
 for(auto&q:s)for(float w:{q.w,90.f,80.f}){float mn[3]={-w,-w,-q.h/2},mx[3]={w,w,w==q.w?q.h/2:60};float z0=q.p[2]-24+q.h/2+.2f;
  for(unsigned M:{0x10021u,0x10001u|0x20u|0x10u}){float a[3]={q.p[0],q.p[1],z0},u[3]={q.p[0],q.p[1],z0+400};TR t;trace(&t,a,mn,mx,u,M);printf("%s w%.0f mask%x start %d hoch %.0f",q.n,w,M,t.startsolid,t.endpos[2]-z0);
   for(float hz:{60.f,120.f,200.f,300.f}){float f[3]={a[0],a[1],z0+hz},g[3]={a[0]-6000,a[1],z0+hz};TR r;trace(&r,f,mn,mx,g,M);printf(" | +%.0f: solid%d vor %.0f",hz,r.startsolid,f[0]-r.endpos[0]);}puts("");}}
}
