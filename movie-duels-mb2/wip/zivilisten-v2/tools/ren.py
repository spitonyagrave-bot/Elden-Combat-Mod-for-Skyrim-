import sys; sys.path.insert(0,'/tmp/z')
from glm import *; import ctypes,glob,os
from PIL import Image
R=ctypes.CDLL('/tmp/z/r.so'); G=Gla(glob.glob('/tmp/ex/Darth*/t/models/players/_humanoid/talon_face.gla')[0])
P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
_t={}
def tex(p,sz=512):
    if p not in _t:
        _t[p]=np.array(Image.open(p).convert('RGB').resize((sz,sz)),np.uint8,copy=True,order='C')
    return _t[p]
def flat(c): return np.full((4,4,3),c,np.uint8)
def draw(g,skin,frame=0,ov={},yaw=0,W=260,H=420,box=None,lod=0,pose=None,bg=(70,74,82)):
    """skin: surfname-> (texarray, mul)"""
    M=pose if pose is not None else G.pose(frame,ov)
    Z=np.full(W*H,-1e9,np.float32); O=np.empty((H*W,3),np.uint8); O[:]=bg
    a=np.radians(yaw); rot=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
    for i,h in enumerate(g.h):
        k=skin.get(h['name'].lower())
        if k is None or h['name'].startswith('*'): continue
        sf=g.lods[lod][i]
        if sf['nv']<4: continue
        n,v,w,b=vert(sf); vh=np.c_[v,np.ones(len(v))]
        X=np.einsum('vi,vijk,vk->vj',w,M[b],vh)[:,:3]; Nn=np.einsum('vi,vijk,vk->vj',w,M[b][:,:,:3,:3],n)
        X=X@rot.T; Nn=Nn@rot.T
        cx,cz,s=box or (0,0,6.0)
        # look along +? : front is seen from -y
        S=np.c_[W/2+(X[:,0]-cx)*s,H/2-(X[:,2]-cz)*s,-X[:,1]].astype(np.float32)
        Nv=np.c_[Nn[:,0],Nn[:,2],-Nn[:,1]]; Nv[:,1]*=-1
        t,m=k; R.ras(len(sf['tri']),P(sf['tri'].astype(np.int32).copy()),P(S.copy()),P(sf['uv'].astype(np.float32).copy()),P(Nv.astype(np.float32).copy()),W,H,P(Z),P(O),P(t),t.shape[1],t.shape[0],P(np.array(m,np.float32)),1)
    return Image.fromarray(O.reshape(H,W,3))
