# Welche Flaeche der echten Figuren landet in welchem Slot? Joels Figuren (ruestungen.zip) vorher nach /tmp/w/ruest auspacken. python3 -I tools/slots.py
import struct,glob,re,sys,os,numpy as np
from collections import Counter
S='/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v281/openworld/ruestungen.txt'
um="cape cloak robe mantle poncho jetpack jet_pack backpack wings".split(); sch="shoulder shoulda shldr pauldron spaulder torso_pads".split()
ko="helm hair horn eyes eye_ face mouth teeth visor antenna goggle mask tongue lekku beard brow tentacle".split()
ar="gaunt glove elbow forearm wrist vambrace bracer finger hand".split(); be="leg foot feet boot knee thigh holster belt skirt calf shin pouch kama tunic".split(); to="torso chest armor armour neck collar".split()
W=lambda n,w:any(x in n for x in w)
def gr(n):
    if n[0]=='*' or '_cap_' in n or n.endswith('_off'): return -2
    if n[:4]=='head' or '_head_' in n: return 0
    if n in('l_pad','r_pad','robe_shoulders'): return 1
    if n.endswith('l_shoulder') or n.endswith('r_shoulder') or n[1:14]=='_shoulder_tcw': return 2
    if W(n,um) or ('hood' in n and n[:6]!='hood_h'): return 5
    if W(n,sch): return 1
    if n[0] in 'lr' and (n[1:5]=='_arm' or n[1:6]=='_hand'): return 3
    if n[:5]=='torso': return 2
    if n[:4]=='hips': return 4
    return 0 if W(n,ko) else 3 if W(n,ar) else 4 if W(n,be) else 2 if W(n,to) else -1
FL={}
for l in open(S,encoding='latin-1'):
    if l.startswith('flaeche '):
        w=l.split(); FL[w[1]]={x.split('=')[0]:x.split('=')[1] for x in w[2:] if '=' in x}
T=['kopf','schulter','torso','arme','beine','umhang']
def lade(m,skin,key=''):
    d=open(f'/tmp/w/ruest/models/players/{m}/model.glm','rb').read(); i=lambda o:struct.unpack_from('<i',d,o)[0]
    st=lambda o,k=64:d[o:o+k].split(b'\0')[0].decode('latin-1').lower()
    n=i(152);H=[164+i(164+4*k) for k in range(n)]; name=[st(h) for h in H]; aus=[bool(i(h+64)&2) for h in H]; el=[i(h+132) for h in H]
    t=[gr(x) for x in name]
    for k in range(n):
        e=el[k];g=0
        while t[k]==-1 and g<40:
            if not 0<=e<n: t[k]=2;break
            t[k]=-1 if t[e]==-2 else t[e]; e=el[e]; g+=1
        if t[k]==-1:t[k]=2
    for k in range(n):
        x=FL.get(key,{}).get(name[k]); t[k]=t[k] if x is None else T.index(x) if x in T else -2
    sk={}
    fehlt=False
    for s in skin.split('+'):
        p=f'/tmp/w/ruest/models/players/{m}/'+(s if '+' in skin else 'model_'+s)+'.skin'
        if not os.path.exists(p): fehlt=True;continue
        for l in open(p,encoding='latin-1'):
            q=l.lower().strip().split(',')
            if len(q)>1: sk[q[0].strip()]=q[1].strip()
    V={}
    ol=i(148); 
    for s in range(n):
        o=ol+4+i(ol+4+4*s); nr,nv,ov,nt,ot=[i(o+4+4*k) for k in(0,2,3,4,5)]
        a=np.frombuffer(d,'<f4',nv*8,o+ov).reshape(-1,8)[:,3:6] if nv else np.zeros((0,3))
        tr=np.frombuffer(d,'<i4',nt*3,o+ot).reshape(-1,3) if nt else np.zeros((0,3),int)
        V[nr]=(a,tr)
    return dict(anim=st(72),bones=i(140),name=name,aus=aus,t=t,el=el,sk=sk,V=V,fehlt=fehlt)
def saetze():
    for l in open(S,encoding='latin-1'):
        if l.startswith('satz '):
            q=[x.strip() for x in l.split('|')]; yield q[0][5:],q[1],[tuple(x.strip().split(':')) for x in q[3].split(',')],q[4].split(),q
T=['kopf','schulter','torso','arme','beine','umhang']
if __name__=='__main__':
    for k,nm,ms,teile,q in saetze():
        for m,s in ms[:1] if len(sys.argv)<2 else ms:
            try: L=lade(m,s,k)
            except FileNotFoundError: print('!!',k,m,'fehlt');continue
            print(f'== {k} {m}:{s} anim {L["anim"].split("/")[-2] if "/" in L["anim"] else L["anim"]} Knochen {L["bones"]} skin {"FEHLT" if L["fehlt"] else "da"} liste {" ".join(teile)}')
            G={x:[] for x in range(-2,6)}
            for j,n in enumerate(L['name']):
                if L['t'][j]<0 or not len(L['V'][j][0]): continue
                off=L['aus'][j] or L['sk'].get(n) in('*off','*nodraw')
                v=L['V'][j][0]; c=v.mean(0)
                if not off: G[L['t'][j]].append(f'{n}[{len(v)} z{v[:,2].min():.0f}..{v[:,2].max():.0f} y{v[:,1].min():.0f}..{v[:,1].max():.0f}]')
            da=[T[x] for x in range(6) if G[x]]
            print('   LISTE ohne Figur:',[x for x in teile if x not in da],'nicht gelistet:',[x for x in da if x not in teile])
            for x in range(6): print('  ',T[x],'|',' '.join(G[x]))
