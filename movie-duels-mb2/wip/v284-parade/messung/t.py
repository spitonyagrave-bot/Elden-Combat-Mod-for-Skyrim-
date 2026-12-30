import sys;sys.path.insert(0,'/tmp/gla')
from fk import *
print(names);print([b[1] for b in B][:53])
ch=[];i=names.index('rhand')
while i>=0: ch.append(i);i=B[i][1]
print([names[c] for c in ch])
G=np.eye(4)[None].repeat(NF,0)
for c in reversed(ch): G=G@mats(idx[:,c])
bp=np.eye(4);bp[:3]=B[names.index('rhand')][2]
H=G@bp
np.save('/tmp/gla/H.npy',H)
for ax in range(3): print(ax,H[100,:3,ax])
r=mats(idx[:,ch[1:]].reshape(-1)).reshape(NF,-1,4,4)
rot=r[:,:,:3,:3].reshape(NF,-1)
d=np.abs(np.diff(rot,axis=0)).max(1)
cut=np.where(d>0.35)[0]+1
print(len(cut),cut[:200])
