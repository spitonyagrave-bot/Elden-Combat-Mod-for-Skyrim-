import sys; sys.path.insert(0,'/tmp/z')
from glm import *; import ctypes,os,glob
from PIL import Image,ImageDraw
R=ctypes.CDLL('/tmp/z/r.so'); P=lambda a:a.ctypes.data_as(ctypes.c_void_p); _t={}
def skin(d,*n):
    r={}
    for x in n:
        for l in open(f'{d}/{x}.skin'):
            if ',' in l:
                a,b=l.strip().split(',',1)
                if b and not b.startswith('*'): r[a.lower()]=b
    return r
def finde(p,wurzeln):
    s=os.path.splitext(p)[0]
    for w in wurzeln:
        for e in('.png','.tga','.jpg'):
            if os.path.exists(f'{w}/{s}{e}'): return f'{w}/{s}{e}'
def tex(p):
    if p not in _t: _t[p]=np.array(Image.open(p).convert('RGB'),np.uint8,order='C') if p else np.full((4,4,3),120,np.uint8)
    return _t[p]
def bild(g,sk,wurzeln,W=400,H=520,box=(0,0,20),yaw=0,bg=(60,64,72),ers={}):
    Z=np.full(W*H,-1e9,np.float32); O=np.empty((H*W,3),np.uint8); O[:]=bg; a=np.radians(yaw)
    rot=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); cx,cz,s=box
    for i,h in enumerate(g.h):
        k=sk.get(h['name'].lower())
        if k is None or h['name'].startswith('*'): continue
        sf=g.lods[0][i]
        if sf['nv']<3: continue
        n,v,_,_=vert(sf); X=v@rot.T; N=n@rot.T
        S=np.c_[W/2+(X[:,0]-cx)*s,H/2-(X[:,2]-cz)*s,-X[:,1]].astype(np.float32)
        Nv=np.c_[N[:,0],-N[:,2],-N[:,1]].astype(np.float32); t=ers.get(k); t=tex(finde(k,wurzeln)) if t is None else t
        R.ras(len(sf['tri']),P(sf['tri'].astype(np.int32).copy()),P(S.copy()),P(sf['uv'].astype(np.float32).copy()),P(Nv.copy()),W,H,P(Z),P(O),P(t),t.shape[1],t.shape[0],P(np.ones(3,np.float32)),1)
    return Image.fromarray(O.reshape(H,W,3))
