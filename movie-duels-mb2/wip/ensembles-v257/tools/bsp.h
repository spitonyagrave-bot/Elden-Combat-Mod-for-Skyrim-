#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <map>
#include <algorithm>
typedef float vec3_t[3]; typedef float vec_t;
struct Plane{float n[3];float d;int sh;};
struct Brush{std::vector<Plane>p;unsigned cont;float mn[3],mx[3];int model;bool on=true;};
struct Ent{std::map<std::string,std::string>k;int model=-1;float o[3]={0,0,0};float mn[3],mx[3];};
struct World{std::vector<Brush>b;std::vector<unsigned>surf;std::vector<Ent>e;std::map<long,std::vector<int>>g;std::vector<int>seen;int stamp=0;};
static World W;
static long cellk(int x,int y){return (long)(x+4096)*65536+(y+4096);}
static void loadbsp(const char*f){FILE*fp=fopen(f,"rb");std::vector<char>d;fseek(fp,0,2);d.resize(ftell(fp));rewind(fp);fread(d.data(),1,d.size(),fp);fclose(fp);
 int*L=(int*)(d.data()+8);auto lp=[&](int i){return d.data()+L[i*2];};auto ln=[&](int i){return L[i*2+1];};
 std::string t(lp(0),ln(0));size_t p=0;while((p=t.find('{',p))!=std::string::npos){size_t q=t.find('}',p);std::string s=t.substr(p+1,q-p-1);p=q;Ent e;size_t a=0;std::vector<std::string>w;while((a=s.find('"',a))!=std::string::npos){size_t b=s.find('"',a+1);w.push_back(s.substr(a+1,b-a-1));a=b+1;}for(size_t i=0;i+1<w.size();i+=2)e.k[w[i]]=w[i+1];if(e.k.count("origin"))sscanf(e.k["origin"].c_str(),"%f %f %f",e.o,e.o+1,e.o+2);if(e.k.count("model")&&e.k["model"][0]=='*')e.model=atoi(e.k["model"].c_str()+1);W.e.push_back(e);}
 W.e[0].model=0;
 struct Sh{char n[64];unsigned s,c;};Sh*sh=(Sh*)lp(1);
 float*pl=(float*)lp(2);int*br=(int*)lp(8);int*bs=(int*)lp(9);float*mdf=(float*)lp(7);int nm=ln(7)/40;
 W.surf.resize(ln(1)/72);for(size_t i=0;i<W.surf.size();i++)W.surf[i]=sh[i].s;
 std::vector<Ent*>owner(nm,nullptr);for(auto&e:W.e)if(e.model>=0)owner[e.model]=&e;
 auto fin=[&](Brush&b){W.b.push_back(b);};
 for(int m=0;m<nm;m++){int*mi=(int*)(mdf+m*10);Ent*o=owner[m];if(!o)continue;for(int i=0;i<3;i++){o->mn[i]=mdf[m*10+i]+o->o[i];o->mx[i]=mdf[m*10+3+i]+o->o[i];}
  std::string cn=o->k["classname"];if(cn.rfind("trigger",0)==0||cn.rfind("target",0)==0)continue;
  float off[3]={m?o->o[0]:0,m?o->o[1]:0,m?o->o[2]:0};
  for(int k=0;k<mi[9];k++){int*q=br+(mi[8]+k)*3;Brush b;b.cont=sh[q[2]].c;b.model=m;for(int i=0;i<3;i++)b.mn[i]=-1e9,b.mx[i]=1e9;
   for(int j=0;j<q[1];j++){int*sd=bs+(q[0]+j)*3;Plane P;for(int i=0;i<3;i++)P.n[i]=pl[sd[0]*4+i];P.d=pl[sd[0]*4+3]+P.n[0]*off[0]+P.n[1]*off[1]+P.n[2]*off[2];P.sh=sd[1];b.p.push_back(P);
    for(int i=0;i<3;i++){if(P.n[i]>0.9999f)b.mx[i]=std::min(b.mx[i],P.d);if(P.n[i]<-0.9999f)b.mn[i]=std::max(b.mn[i],-P.d);}}
   fin(b);}
  // patches
  char*S=lp(13);char*V=lp(10);for(int k=0;k<mi[7];k++){char*s=S+(mi[6]+k)*148;int*si=(int*)s;if(si[2]!=2)continue;unsigned c=sh[si[0]].c;if(!(c&(1|0x10|0x20)))continue;int pw=*(int*)(s+140),ph=*(int*)(s+144);auto vv=[&](int i){return (float*)(V+(si[3]+i)*80);};
   // tessellate quadratic patch 4x4 per 3x3
   for(int py=0;py+2<ph;py+=2)for(int px=0;px+2<pw;px+=2){const int N=4;float G[N+1][N+1][3];for(int a=0;a<=N;a++)for(int bb=0;bb<=N;bb++){float u=a/(float)N,w=bb/(float)N;float Bu[3]={(1-u)*(1-u),2*u*(1-u),u*u},Bw[3]={(1-w)*(1-w),2*w*(1-w),w*w};for(int i=0;i<3;i++){G[a][bb][i]=off[i];for(int x=0;x<3;x++)for(int y=0;y<3;y++)G[a][bb][i]+=Bu[x]*Bw[y]*vv((py+y)*pw+px+x)[i];}}
    for(int a=0;a<N;a++)for(int bb=0;bb<N;bb++)for(int h=0;h<2;h++){float*T[3]={G[a][bb],h?G[a+1][bb+1]:G[a+1][bb],h?G[a][bb+1]:G[a+1][bb+1]};float u[3],w[3],n[3];for(int i=0;i<3;i++)u[i]=T[1][i]-T[0][i],w[i]=T[2][i]-T[0][i];n[0]=u[1]*w[2]-u[2]*w[1];n[1]=u[2]*w[0]-u[0]*w[2];n[2]=u[0]*w[1]-u[1]*w[0];float l=sqrtf(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]);if(l<0.5f)continue;for(int i=0;i<3;i++)n[i]/=l;Brush b;b.cont=c;b.model=m;Plane P;P.sh=si[0];auto add=[&](float x,float y,float z,float dd){P.n[0]=x;P.n[1]=y;P.n[2]=z;P.d=dd;b.p.push_back(P);};
      float d0=n[0]*T[0][0]+n[1]*T[0][1]+n[2]*T[0][2];add(n[0],n[1],n[2],d0+.5f);add(-n[0],-n[1],-n[2],-d0+.5f);
      for(int i=0;i<3;i++){float*A=T[i],*B=T[(i+1)%3];float e[3]={B[0]-A[0],B[1]-A[1],B[2]-A[2]};float m2[3]={e[1]*n[2]-e[2]*n[1],e[2]*n[0]-e[0]*n[2],e[0]*n[1]-e[1]*n[0]};float q=sqrtf(m2[0]*m2[0]+m2[1]*m2[1]+m2[2]*m2[2]);if(q<1e-3)continue;add(m2[0]/q,m2[1]/q,m2[2]/q,(m2[0]*A[0]+m2[1]*A[1]+m2[2]*A[2])/q);}
      for(int i=0;i<3;i++){b.mn[i]=std::min({T[0][i],T[1][i],T[2][i]})-.5f;b.mx[i]=std::max({T[0][i],T[1][i],T[2][i]})+.5f;float x[3]={0,0,0};x[i]=1;add(x[0],x[1],x[2],b.mx[i]);x[i]=-1;add(x[0],x[1],x[2],-b.mn[i]);}
      fin(b);}}
  }}
 for(size_t i=0;i<W.b.size();i++){auto&b=W.b[i];int x0=std::max(-400.f,floorf((b.mn[0]-32)/256)),x1=std::min(400.f,floorf((b.mx[0]+32)/256)),y0=std::max(-400.f,floorf((b.mn[1]-32)/256)),y1=std::min(400.f,floorf((b.mx[1]+32)/256));for(int x=x0;x<=x1;x++)for(int y=y0;y<=y1;y++)W.g[cellk(x,y)].push_back(i);}
 W.seen.assign(W.b.size(),0);
}
struct TR{bool allsolid,startsolid;float fraction;float endpos[3];struct{float normal[3];}plane;unsigned surfaceFlags;int ent;};
static void trace(TR*r,const float*s,const float*mn,const float*mx,const float*e,unsigned mask){static const float z[3]={0,0,0};if(!mn)mn=z;if(!mx)mx=z;memset(r,0,sizeof*r);r->fraction=1;W.stamp++;
 int x0=floorf(std::min(s[0],e[0])/256),x1=floorf(std::max(s[0],e[0])/256),y0=floorf(std::min(s[1],e[1])/256),y1=floorf(std::max(s[1],e[1])/256);float zl=std::min(s[2],e[2])+mn[2]-1,zh=std::max(s[2],e[2])+mx[2]+1;
 for(int x=x0;x<=x1;x++)for(int y=y0;y<=y1;y++){auto it=W.g.find(cellk(x,y));if(it==W.g.end())continue;for(int bi:it->second){if(W.seen[bi]==W.stamp)continue;W.seen[bi]=W.stamp;auto&b=W.b[bi];if(!b.on||!(b.cont&mask)||b.mn[2]>zh||b.mx[2]<zl)continue;
  float en=-1,lv=1;bool so=false,eo=false;const Plane*cp=nullptr;bool miss=false;for(auto&p:b.p){float dd=p.d;for(int i=0;i<3;i++)dd-=(p.n[i]<0?mx[i]:mn[i])*p.n[i];float d1=s[0]*p.n[0]+s[1]*p.n[1]+s[2]*p.n[2]-dd,d2=e[0]*p.n[0]+e[1]*p.n[1]+e[2]*p.n[2]-dd;if(d2>0)eo=true;if(d1>0)so=true;if(d1>0&&(d2>=0.125f||d2>=d1)){miss=true;break;}if(d1<=0&&d2<=0)continue;if(d1>d2){float f=(d1-0.125f)/(d1-d2);if(f<0)f=0;if(f>en){en=f;cp=&p;}}else{float f=(d1+0.125f)/(d1-d2);if(f>1)f=1;if(f<lv)lv=f;}}
  if(miss)continue;if(!so){r->startsolid=true;if(!eo){r->allsolid=true;r->fraction=0;r->ent=b.model;}continue;}
  if(en<lv&&en>-1&&en<r->fraction){r->fraction=std::max(0.f,en);if(cp){for(int i=0;i<3;i++)r->plane.normal[i]=cp->n[i];r->surfaceFlags=W.surf[cp->sh];}r->ent=b.model;}}}
 for(int i=0;i<3;i++)r->endpos[i]=s[i]+(e[i]-s[i])*r->fraction;}
static unsigned pcont(const float*p){unsigned c=0;auto it=W.g.find(cellk(floorf(p[0]/256),floorf(p[1]/256)));if(it==W.g.end())return 0;for(int bi:it->second){auto&b=W.b[bi];if(!b.on)continue;bool in=true;for(auto&q:b.p)if(p[0]*q.n[0]+p[1]*q.n[1]+p[2]*q.n[2]>q.d){in=false;break;}if(in)c|=b.cont;}return c;}
