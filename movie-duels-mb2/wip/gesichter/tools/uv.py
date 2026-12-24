import sys; sys.path[:0]=['/tmp/z']
from ansicht import *
def karte(g,namen,N=1024):
    """UV -> Koerperort und Normale; -1 wo nichts liegt"""
    pos=np.zeros((N,N,6),np.float32); da=np.zeros((N,N),bool); wer=np.zeros((N,N),np.int8)
    for q,nm in enumerate(namen):
        i=[h['name'].lower() for h in g.h].index(nm); sf=g.lods[0][i]; n,v,_,_=vert(sf); A=np.c_[v,n]; uv=sf['uv']*N
        for t in sf['tri']:
            u=uv[t]; u=u-np.floor(u.min(0)/N)*N if (u.max()>N or u.min()<0) else u
            x0,y0=np.floor(u.min(0)).astype(int); x1,y1=np.ceil(u.max(0)).astype(int); x1=min(x1,N-1);y1=min(y1,N-1);x0=max(x0,0);y0=max(y0,0)
            if x1<x0 or y1<y0: continue
            Y,X=np.mgrid[y0:y1+1,x0:x1+1]+.5; a,b,c=u
            D=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
            if abs(D)<1e-6: continue
            l0=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/D; l1=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/D; l2=1-l0-l1
            m=(l0>-.02)&(l1>-.02)&(l2>-.02); p=l0[...,None]*A[t[0]]+l1[...,None]*A[t[1]]+l2[...,None]*A[t[2]]
            pos[y0:y1+1,x0:x1+1][m]=p[m]; da[y0:y1+1,x0:x1+1]|=m; wer[y0:y1+1,x0:x1+1][m]=q
    return pos,da,wer
if __name__=='__main__':
    d='/tmp/hm/models/players/jedi_hm'; g=Glm(d+'/model.glm')
    for gr in (['torsog','torsog_collar'],['l_armg','l_armg_cuff'],['r_armg','r_armg_cuff'],['l_handg'],['hipse','l_lege','r_lege'],['l_lege'],['r_lege']):
        for n in gr:
            p,m,w=karte(g,[n],512); print(n,m.mean().round(3),p[m][:,:3].min(0).round(1),p[m][:,:3].max(0).round(1),'uv',np.argwhere(m).min(0)*2,np.argwhere(m).max(0)*2)
