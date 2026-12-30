import re,numpy as np,itertools
H=np.load('/tmp/gla/H.npy')[:,:3,:3]; H=H/np.linalg.norm(H,axis=1,keepdims=True)
L=[l.split() for l in open('/tmp/t/1.log',errors='ignore') if l.startswith('[K]')]
L=[x for x in L if x[2]=='0']; E=np.array([[float(v) for v in x[7:16]] for x in L]).reshape(-1,3,3).transpose(0,2,1)
T=np.array([int(x[1]) for x in L]); print(len(L))
S=slice(40,70); e=E[S]
best=[]
for p in itertools.permutations(range(3)):
    for s in itertools.product((1,-1),repeat=3):
        Q=np.zeros((3,3)); 
        for i in range(3): Q[i,p[i]]=s[i]
        if np.linalg.det(Q)<0: continue
        for o in range(1000,1200):
            f=H[o:o+30]; C=np.einsum('nji,jk,nkl->nil',f,Q.T,e) if 0 else np.array([ (Q@a).T@b for a,b in zip(f,e)])
            m=C.mean(0); u,_,v=np.linalg.svd(m); best.append((np.abs(C-m).mean(),o,p,s,u@v))
best.sort(key=lambda x:x[0]); 
for b in best[:4]: print(round(b[0],4),b[1:4])
print(best[0][4]); np.save('/tmp/gla/C.npy',best[0][4]); 
Q=np.zeros((3,3)); 
for i in range(3): Q[i,best[0][2][i]]=best[0][3][i]
np.save('/tmp/gla/Q.npy',Q)
