import sys; sys.path[:0]=['/tmp/z']
from ansicht import *
import ansicht
K='/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/gesichter/daten/models/players/k'
art,mod,wur=sys.argv[1],sys.argv[2],sys.argv[3]; ks=sys.argv[4].split(','); st=[int(x) for x in sys.argv[5].split(',')]; box=eval(sys.argv[6]) if len(sys.argv)>6 else (0,62.3,24)
d=f'{wur}/models/players/{mod}'; g=Glm(d+'/model.glm'); w,h=(212,290); n=len(ks); sp=min(n,9); rz=-(-n//sp)
B=Image.new('RGB',(w*sp,h*rz*len(st)))
for i,k in enumerate(ks):
    for j,s in enumerate(st):
        S=skin(d,'head_'+k,'torso_a1','lower_a1'); e={}
        if s: 
            for a,b in skin(K,f'{art}{s}_{k}').items():
                if b.startswith('k/'): S[a]=b; e[b]=np.array(Image.open(f'{K}/t/{b[2:]}.jpg').convert('RGB'),np.uint8,order='C') if b not in e else e[b]
        B.paste(bild(g,S,[wur],w,h,box,ers=e),(i%sp*w,(i//sp*len(st)+j)*h))
B.point(lambda v:min(255,int(v*1.45))).save('/tmp/s.png'); print(B.size)
