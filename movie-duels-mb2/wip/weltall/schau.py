# schau.py ZIEL AUS.jpg name... : einfache Vorschau der MD3 ohne Spiel (Malerverfahren)
import sys,struct,numpy as np
from PIL import Image,ImageDraw
Z,aus,*N=sys.argv[1:]
FA={}
def tex(sh):
    if sh not in FA:
        try: FA[sh]=np.asarray(Image.open(f'{Z}/{sh}.jpg').convert('RGB')).reshape(-1,3).mean(0)
        except Exception: FA[sh]=np.array((40,50,70)) if 'glas' in sh else np.array((255,60,40))
    return FA[sh]
def lies(n):
    b=open(f'{Z}/models/ow/weltall/{n}.md3','rb').read(); nf=struct.unpack_from('<i',b,84)[0]; o=164; T=[]
    for _ in range(nf):
        v=struct.unpack_from('<10i',b,o+68); nv,nt,oT,oS,oU,oX,oE=v[3],v[4],v[5],v[6],v[7],v[8],v[9]
        t=np.frombuffer(b,'<i4',nt*3,o+oT).reshape(-1,3); s=b[o+oS:o+oS+64].split(b'\0')[0].decode(); X=np.frombuffer(b,np.dtype([('p','<i2',3),('n','<u2')]),nv,o+oX)['p']/64.
        T+=[(X[q[::-1]],s) for q in t]; o+=oE
    return T
W=640; B=Image.new('RGB',(W*3,400*((len(N)+2)//3)),(12,14,22))
for i,n in enumerate(N):
    T=lies(n); a,e=np.radians(35 if n!='kanzel' else 200),np.radians(28); f=np.array((np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e))); r=np.cross((0,0,1),f); r/=np.linalg.norm(r); u=np.cross(f,r); L=np.array((.3,.75,.6)); L=L/np.linalg.norm(L)
    m=max(np.abs(p).max() for p,_ in T); k=230/m; d=ImageDraw.Draw(B); ox,oy=(i%3)*W+W//2,(i//3)*400+200
    for p,s in sorted(T,key=lambda q:(q[0]@f).mean()):
        nn=np.cross(p[1]-p[0],p[2]-p[0]); l=np.linalg.norm(nn)
        if l<1e-6: continue
        nn/=l
        if nn@f<0 and 'solar' not in s: continue
        c=tex(s)*(1 if any(w in s for w in('glut','licht','fenster')) else .25+.85*max(0,nn@L)); d.polygon([(ox+q@r*k,oy-q@u*k) for q in p],fill=tuple(int(min(255,x)) for x in c))
    d.text((ox-300,oy-190),n,fill=(255,255,255))
B.save(aus,quality=88)
