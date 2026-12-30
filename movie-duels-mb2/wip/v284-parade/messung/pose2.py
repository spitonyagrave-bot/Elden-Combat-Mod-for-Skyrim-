import re,numpy as np,shutil
H=np.load('/tmp/gla/H.npy');P=(np.load('/tmp/gla/Q.npy')@H[:,:3,3:])[:,:,0];H=H[:,:3,:3]/np.linalg.norm(H[:,:3,:3],axis=1,keepdims=True)
b=(np.load('/tmp/gla/Q.npy')@H@np.load('/tmp/gla/C.npy'))[:,:,2]
q={'BR':(.7,-.7),'R':(1,0),'TR':(.7,.7),'T':(0,1),'TL':(-.7,.7),'L':(-1,0),'BL':(-.7,-.7),'B':(0,-1)}
n=lambda v:np.array(v)/np.linalg.norm(v)
D={k:n((.5,-x,z)) for k,(x,z) in q.items()}; D['S']=n((.75,.05,.65)); D['F']=n((1,0,.1))
ok=(P[:,0]>4)&(P[:,2]>8)  # Hand vor dem Koerper
step=np.degrees(np.arccos(np.clip((b[1:]*b[:-1]).sum(1),-1,1))); step=np.append(step,0)
cache={}
def win(a,c,lens):
    k=(a,c,tuple(lens))
    if k in cache: return cache[k]
    best=(9,)
    for L in lens:
        N=len(b)-L; e=(1-b[:N]@D[a])+(1-b[L-1:N+L-1]@D[c])
        ms=np.lib.stride_tricks.sliding_window_view(step,L-1)[:N].max(1); sm=np.lib.stride_tricks.sliding_window_view(step,L-1)[:N].sum(1)
        e=e+(ms>70)*3+sm/900+(~ok[:N])*.3+(~ok[L-1:N+L-1])*.3
        i=int(e.argmin()); best=min(best,(float(e[i]),i,L))
    cache[k]=best; return best
one=lambda a:int(((1-b@D[a])+(~ok)*.5).argmin())
Q=lambda s:s.strip('_') or None
a=open('/home/user/work/ow/code/game/anims.h',encoding='latin-1').read(); an=list(dict.fromkeys(re.findall(r'^\s*((?:BOTH|TORSO|LEGS|FACE)_\w+)',a,re.M)))
g=one('S'); out=[];z=0
for x in an:
    f,L,lo,sp=g,1,0,20
    m=re.match(r'BOTH_([ASTRBPDVHK])(\d)_(\w+)$',x)
    if m:
        k,st,r=m.groups(); r=re.sub(r'_(MD|GALEN)$','',r)
        qq=[t for t in re.findall(r'TL|TR|BL|BR|T|B|L|R',re.sub(r'S\d','',r))]
        w=None
        if k in 'AT' and len(qq)>=2: w=win(qq[0],qq[1],range(6,11) if k=='A' else range(5,9))
        elif k=='S' and qq: w=win('S',qq[-1],range(4,8))
        elif k=='R' and qq: w=win(qq[0],'S',range(4,8))
        elif k=='B' and qq: w=(0,one(qq[0]),1) if st=='1' else win('F',qq[0],range(4,7))
        elif k in 'PK' and qq: w=(0,one(qq[0]),2)
        elif qq: w=win('F',qq[0],range(4,7))
        if w: f,L=w[1],w[2]; z+=1; lo=-1
    out.append('%s %d %d %d %d'%(x,f,L,lo if L>1 else (0 if L==1 and not m else -1),sp))
B='/home/user/work/rmd/base/models/players/_humanoid/'; open(B+'animation.cfg','w').write('\n'.join(out)); shutil.copy('/tmp/gla/c/models/players/chag_male/_humanoid.gla',B)
print(z,'guard',g,b[g].round(2)); 
for k,v in list(cache.items())[:12]: print(k[:2],v)
for k in q: print(k,one(k),b[one(k)].round(2),D[k].round(2))
