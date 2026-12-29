# strahl.py KARTE.bsp "x y z yaw" ... : distance to the first surface that way, then a door place 46 before it with the floor height
import struct,sys,math
import numpy as np
d=open(sys.argv[1],'rb').read(); L=[struct.unpack('<ii',d[8+8*i:16+8*i]) for i in range(18)]
P=np.frombuffer(d,dtype=np.uint8,count=L[10][1],offset=L[10][0]).reshape(-1,80)[:,:12].copy().view('<f4').reshape(-1,3)
I=np.frombuffer(d,'<i4',L[11][1]//4,L[11][0]); T=[]
for i in range(L[13][1]//148):
    f=struct.unpack_from('<7i',d,L[13][0]+148*i)
    if f[2] in(1,3): T.append(I[f[5]:f[5]+f[6]].reshape(-1,3)+f[3])
A=P[np.concatenate(T)].astype(float)
def ray(o,v):
    e1=A[:,1]-A[:,0]; e2=A[:,2]-A[:,0]; h=np.cross(v,e2); a=(e1*h).sum(1); a[abs(a)<1e-9]=1e-9; s=o-A[:,0]; u=(s*h).sum(1)/a; q=np.cross(s,e1); w=(q*v).sum(1)/a; t=(e2*q).sum(1)/a
    m=(u>=-.001)&(w>=-.001)&(u+w<=1.001)&(t>1); return t[m].min() if m.any() else 9e9
for a in sys.argv[2:]:
    x,y,z,w=map(float,a.split()); v=np.array([math.cos(math.radians(w)),math.sin(math.radians(w)),0]); o=np.array([x,y,z]); t=ray(o,v); p=o+v*(t-46); fl=p[2]-ray(p,np.array([0,0,-1.]))
    print(a,'-> wall',round(t),'place %d %d %d %d'%(p[0],p[1],round(fl)+25,(w+180)%360))
