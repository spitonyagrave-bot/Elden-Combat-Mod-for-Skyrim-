import struct,numpy as np
g=open('/tmp/gla/c/models/players/chag_male/_humanoid.gla','rb').read()
scale,NF,oF,NB,oP,oS,end=struct.unpack('<fiiiiii',g[72:100])
off=struct.unpack('<%di'%NB,g[100:100+4*NB]);B=[]
for o in off:
    p=100+o;n=g[p:p+64].split(b'\0')[0].decode();fl,par=struct.unpack('<Ii',g[p+64:p+72]);bp=np.array(struct.unpack('<12f',g[p+72:p+120])).reshape(3,4);B.append((n,par,bp))
idx=np.frombuffer(g,np.uint8,NF*NB*3,oF).reshape(NF,NB,3).astype(np.int64);idx=idx[...,0]|idx[...,1]<<8|idx[...,2]<<16
pool=np.frombuffer(g,np.uint16,(end-oP)//14*7,oP).reshape(-1,7)
def mats(ix):
    c=pool[ix].astype(np.float64);w=c[...,0]/16383-2;x=c[...,1]/16383-2;y=c[...,2]/16383-2;z=c[...,3]/16383-2;t=c[...,4:7]/64-512
    M=np.zeros(ix.shape+(4,4));M[...,3,3]=1
    M[...,0,0]=1-2*(y*y+z*z);M[...,0,1]=2*(x*y-w*z);M[...,0,2]=2*(x*z+w*y)
    M[...,1,0]=2*(x*y+w*z);M[...,1,1]=1-2*(x*x+z*z);M[...,1,2]=2*(y*z-w*x)
    M[...,2,0]=2*(x*z-w*y);M[...,2,1]=2*(y*z+w*x);M[...,2,2]=1-2*(x*x+y*y);M[...,:3,3]=t
    return M
names=[b[0] for b in B]
