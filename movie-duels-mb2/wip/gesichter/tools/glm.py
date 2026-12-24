import struct, numpy as np
def cs(b): return b.split(b'\0')[0].decode('latin1')
class Glm:
    def __init__(s, path):
        d=s.d=open(path,'rb').read()
        s.ident,s.ver=struct.unpack_from('<4si',d,0)
        s.name=cs(d[8:72]); s.anim=cs(d[72:136])
        s.animIndex,s.nb,s.nl,s.oL,s.ns,s.oS,s.oE=struct.unpack_from('<7i',d,136)
        off=struct.unpack_from('<%di'%s.ns,d,164)
        s.h=[]
        for o in off:
            p=164+o
            nm=cs(d[p:p+64]); fl,=struct.unpack_from('<I',d,p+64); sh=cs(d[p+68:p+132])
            si,par,nc=struct.unpack_from('<3i',d,p+132)
            ch=list(struct.unpack_from('<%di'%nc,d,p+144))
            s.h.append(dict(name=nm,flags=fl,shader=sh,parent=par,ch=ch))
        s.lods=[]; p=s.oL
        for l in range(s.nl):
            end,=struct.unpack_from('<i',d,p)
            so=struct.unpack_from('<%di'%s.ns,d,p+4); L=[]
            for o in so:
                q=p+4+o
                _,idx,_,nv,ov,nt,ot,nr,orr,oe=struct.unpack_from('<10i',d,q)
                L.append(dict(idx=idx,nv=nv,nt=nt,
                    tri=np.frombuffer(d,'<i4',nt*3,q+ot).reshape(-1,3).copy(),
                    v=np.frombuffer(d,np.uint8,nv*32,q+ov).reshape(-1,32).copy(),
                    uv=np.frombuffer(d,'<f4',nv*2,q+ov+nv*32).reshape(-1,2).copy(),
                    refs=list(struct.unpack_from('<%di'%nr,d,q+orr))))
            s.lods.append(L); p+=end
def vert(sf):
    v=sf['v']; f=v[:,:24].copy().view('<f4').reshape(-1,6); u=v[:,24:28].copy().view('<u4')[:,0]; w=v[:,28:32].astype(np.uint32)
    n=(u>>30)+1; W=np.zeros((len(u),4)); B=np.zeros((len(u),4),int); refs=np.array(sf['refs'] or [0])
    tot=np.zeros(len(u))
    for i in range(4):
        B[:,i]=refs[np.minimum((u>>(5*i))&31,len(refs)-1)]
        x=(w[:,i]|((u>>(12+2*i))&0x300))/1023.
        last=(n-1)==i; act=i<n
        W[:,i]=np.where(last,1-tot,np.where(act,x,0)); tot+=np.where(act&~last,x,0)
    return f[:,:3],f[:,3:],W,B
class Gla:
    def __init__(s,path):
        d=s.d=np.memmap(path,np.uint8,'r'); b=bytes(d[:100])
        s.name=cs(b[8:72]); s.scale,s.nf,s.oF,s.nb,s.oP,s.oS,s.oE=struct.unpack_from('<f6i',b,72)
        off=np.frombuffer(bytes(d[100:100+4*s.nb]),'<i4'); s.b=[]
        for o in off:
            p=100+o; c=bytes(d[p:p+64+8+96+4])
            s.b.append(dict(name=cs(c[:64]),parent=struct.unpack_from('<i',c,68)[0],
              base=np.frombuffer(c,'<f4',12,72).reshape(3,4),inv=np.frombuffer(c,'<f4',12,120).reshape(3,4)))
        s.ix={x['name'].lower():i for i,x in enumerate(s.b)}
    def local(s,f):
        o=s.oF+f*s.nb*3; r=np.asarray(s.d[o:o+s.nb*3]).reshape(-1,3).astype(int); i=r[:,0]|r[:,1]<<8|r[:,2]<<16
        M=np.zeros((s.nb,4,4)); M[:,3,3]=1
        for k,j in enumerate(i):
            q=np.frombuffer(bytes(s.d[s.oP+j*14:s.oP+j*14+14]),'<u2').astype(float)
            w,x,y,z=q[:4]/16383-2; t=q[4:]/64-512
            M[k,:3,:3]=[[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]]
            M[k,:3,3]=t
        return M
    def order(s):
        d=[]
        while len(d)<s.nb: d+=[k for k,b in enumerate(s.b) if k not in d and (b['parent']<0 or b['parent'] in d)]
        return d
    def pose(s,f,ov={}):
        """ov: bone->(3x4) generated postmult matrix"""
        L=s.local(f); W=np.zeros_like(L)
        for k in s.order():
            b=s.b[k]
            W[k]=L[k] if b['parent']<0 else W[b['parent']]@L[k]
            n=b['name'].lower()
            if n in ov: W[k]=W[k]@ov[n]
        return W
def h4(m): r=np.eye(4); r[:3]=m; return r
