# Kel Dor: Duros-Schaedel, dazu Schutzbrille und Atemmaske als eigenes Netz (Flaeche mouth_gotal2)
import sys; sys.path.insert(0,'/tmp/z')
from mk import *; from bake import T,D,tone
V=[];N=[];U=[];F=[]
def add(p,n,uv,tri):
    o=len(V); V.extend(p);N.extend(n);U.extend(uv);F.extend([[a+o,b+o,c+o] for a,b,c in tri])
def nrm(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-6)
def lathe(c,axis,prof,uvu,n):
    """rotates (radius, height, u) around axis at c; smooth normals per segment"""
    c=np.array(c,float); a=nrm(np.array(axis,float)); s=nrm(np.cross(a,[0,0,1.])); t=np.cross(a,s)
    for (r0,h0),(r1,h1) in zip(prof,prof[1:]):
        P=[];Nn=[];uv=[];tr=[]; sl=np.array([h1-h0,-(r1-r0)]); sl/=np.linalg.norm(sl)+1e-9
        for i in range(n+1):
            th=2*np.pi*i/n; d=np.cos(th)*s+np.sin(th)*t
            for r,h in((r0,h0),(r1,h1)): P.append(c+d*r+a*h); Nn.append(d*sl[0]+a*sl[1]); uv.append((uvu[0]+(uvu[1]-uvu[0])*(.5+.45*np.cos(th)*r/max(x[0] for x in prof)),.5+.45*np.sin(th)*r/max(x[0] for x in prof)))
        for i in range(n): k=i*2; tr+=[(k,k+2,k+1),(k+1,k+2,k+3)]
        add(P,Nn,uv,tr)
def tube(pts,rad,n):
    pts=np.array(pts,float)
    for (p,q),(r0,r1) in zip(zip(pts,pts[1:]),zip(rad,rad[1:])):
        L=np.linalg.norm(q-p); lathe(p,q-p,[(r0,0),(r1,L)],(0,.5),n)
def bau(n):
    V.clear();N.clear();U.clear();F.clear()
    for sx in(-1,1):
        ax=(sx*.42,-1,.05); c=(sx*1.9,-4.75,62.35)
        lathe(c,ax,[(1.1,-1.0),(1.22,.75),(1.05,1.0),(.86,.86)],(0,.5),n)         # Metallring
        lathe(c,ax,[(.87,.84),(.55,1.02),(.0,1.1)],(.5,1),n)                      # schwarze Linse
        lathe((sx*3.35,-1.2,62.6),(sx*1,-.25,0),[(.75,-.6),(.75,.35),(.0,.5)],(0,.5),n) # Filter an der Seite
        tube([(sx*3.4,-1.6,62.2),(sx*2.9,-3.6,60.6),(sx*1.3,-5.1,60.0)],[.26,.28,.34],max(5,n//2)) # Schlauch zur Maske
        tube([(sx*.95,-5.3,59.6),(sx*1.55,-5.9,58.3),(sx*1.45,-5.7,56.9),(sx*1.05,-5.2,56.2)],[.5,.42,.3,.12],max(5,n//2)) # Hauer
    lathe((0,-4.5,59.6),(0,-1,-.12),[(1.95,-.9),(1.9,.75),(1.2,1.35),(.55,1.5),(0,1.5)],(0,.5),n) # Maske
    lathe((0,-5.7,59.5),(0,-1,-.12),[(.62,.2),(.62,.45),(0,.5)],(.5,1),n)
    return np.array(V,'<f4'),np.array(N,'<f4'),np.array(U,'<f4'),np.array(F,'<i4')[:,::-1].copy()
def setzen(g):
    ix={h['name']:i for i,h in enumerate(g.h)}; cr=G.ix['cranium']
    for l in range(g.nl):
        for a,b in(('head_duros','head_gotal2'),('face_duros','face_gotal2')): g.lods[l][ix[b]]=copy.deepcopy(g.lods[l][ix[a]])
        s=g.lods[l][ix['mouth_gotal2']]; p,n,u,f=bau((14,9,6)[l]); m=len(p)
        # Dreiecke nach aussen drehen wie im Duros-Kopf
        v=np.zeros((m,32),np.uint8); v[:,:12]=n.view(np.uint8).reshape(m,12); v[:,12:24]=p.view(np.uint8).reshape(m,12)
        v[:,24:28]=np.full(m,0x300<<12,'<u4').view(np.uint8).reshape(m,4); v[:,28]=255
        s.update(nv=m,nt=len(f),tri=f,v=v,uv=u,refs=[cr])
def winding(tri,p,n):
    a=np.cross(p[tri[:,1]]-p[tri[:,0]],p[tri[:,2]]-p[tri[:,0]]); return np.mean(np.sum(a*n[tri[:,0]],1)>0)
def texturen():
    im=Image.new('RGB',(256,128)); y,x=np.mgrid[0:128,0:128]; r=np.random.RandomState(3).randint(-9,10,(128,128))
    d=np.hypot(x-64,y-64)/64; m=np.clip(150-30*np.abs(np.sin(d*14))+r+(64-y)*.35,40,215); l=np.clip(26+150*np.exp(-((x-44)**2+(y-40)**2)/160.)+20*(1-d),10,220)
    a=np.concatenate([np.stack([m*.96,m*.95,m*.9],-1),np.stack([l*.9,l*.95,l],-1)],1).clip(0,255).astype(np.uint8); Image.fromarray(a).save(T+'keldor_maske.jpg',quality=92)
    for i,t in enumerate([(33,1.0,85,1.6),(29,1.0,95,1.3),(38,.8,60,1.7),(30,1.0,85,1.05)]):
        b=Image.open(D+'durosb.png').convert('RGB').resize((1024,1024),Image.LANCZOS); tone(b,*t).save(f'{T}keldor{i+1}.jpg',quality=90,subsampling=0)
if __name__=='__main__':
    g=Glm('/tmp/z/ow_z_merc.glm'); i=[k for k,h in enumerate(g.h) if h['name']=='head_duros'][0]
    n,p,_,_=vert(g.lods[0][i]); print('duros winding',winding(g.lods[0][i]['tri'],p,n)); setzen(g)
    j=[k for k,h in enumerate(g.h) if h['name']=='mouth_gotal2'][0]; s=g.lods[0][j]; n,p,_,_=vert(s); print('maske',winding(s['tri'],p,n),s['nv'],s['nt'])
    texturen(); import bake
    im=Image.new('RGB',(1600,400))
    for k,(y,t) in enumerate(((0,1),(40,2),(90,3),(-30,4))):
        sk={a:(tex(T+f'keldor{t}.jpg'),(1.1,)*3) for a in('head_gotal2','face_gotal2')}; sk['mouth_gotal2']=(tex(T+'keldor_maske.jpg'),(1.1,)*3)
        im.paste(draw(g,sk,15460,yaw=y,W=400,H=400,box=(0,32,25)),(k*400,0))
    im.save('kd1.png')
