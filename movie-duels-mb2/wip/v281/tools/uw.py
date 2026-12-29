# M58: aus UltimateWeapons nur Einschlaege und Explosionen, unter eigenen Pfaden (effects/ow_uw, gfx/ow_uw, models/ow_uw).
# Nichts vom Spiel wird ersetzt. Schuesse, Muendungsfeuer, Blut, Klaenge und Waffen bleiben draussen. python3 -I uw.py QUELLE ZIEL
import os,re,sys,shutil,struct
from PIL import Image
Q,Z=sys.argv[1:3]
EFX='''atst/wall_impact atst/droid_impact atst/side_main_impact atst/side_alt_explosion blaster/wall_impact blaster/droid_impact
bryar/wall_impact bryar/wall_impact2 bryar/wall_impact3 bryar/droid_impact bowcaster/explosion bowcaster/bounce_wall concussion/explosion
demp2/wall_impact demp2/altdetonate detpack/explosion disruptor/wall_impact disruptor/alt_miss emplaced/wall_impact eweb/wall_impact
flechette/wall_impact flechette/alt_blow flechette/ricochet repeater/wall_impact repeater/droid_impact repeater/concussion rocket/explosion
thermal/explosion thermal/shockwave tripmine/explosion turret/wall_impact turret/explode env/water_impact impacts/droid_impact1 impacts/droid_impact2'''.split()
KOPIE={'clone/wall_impact':'blaster/wall_impact','clone/wall_impact2':'bryar/wall_impact2','clone/wall_impact3':'bryar/wall_impact3','clone/droid_impact':'blaster/droid_impact'}
alle={}
for d,_,f in os.walk(Q):
    for x in f: p=os.path.relpath(os.path.join(d,x),Q); alle[p.lower().replace('\\','/')]=os.path.join(Q,p)
lies=lambda p:open(p,encoding='latin-1').read().replace('\r','')
def bloecke(t): # NAME { ... } auf oberster Ebene
    t=re.sub(r'//[^\n]*','',t); t=re.sub(r'/\*.*?\*/','',t,flags=re.S); i=0; aus=[]
    while True:
        j=t.find('{',i)
        if j<0: return aus
        k,n=j+1,1
        while n and k<len(t): n+=(t[k]=='{')-(t[k]=='}'); k+=1
        aus.append((t[i:j].strip(),t[j:k])); i=k
SH={}
for p,q in alle.items():
    if p.startswith('shaders/') and p.endswith('.shader'):
        for n,b in bloecke(lies(q)): SH.setdefault(n.lower(),b)
shader={}; bilder={}; modelle=set(); fertig=set(); fremd=set(); weg=[]
def bild(n): # Bilddatei mitnehmen? neuer Name oder None
    s=re.sub(r'\.(tga|jpg|png)$','',n.lower())
    for e in('.jpg','.tga','.png'):
        if s+e in alle:
            neu='gfx/ow_uw/'+s.split('/',1)[-1]; bilder[alle[s+e]]=neu+e; return neu+e
def sh(n):
    s=re.sub(r'\.(tga|jpg|png)$','',n.lower())
    neu='gfx/ow_uw/'+s.split('/',1)[-1]
    if s in SH:
        if neu not in shader:
            shader[neu]=''
            def f(m): b=bild(m.group(2)); return m.group(1)+(b or m.group(2))
            def fa(m): return m.group(1)+' '.join(bild(x) or x for x in m.group(2).split())
            t=re.sub(r'(?im)^(\s*(?:map|clampmap)\s+)([^\s$*]\S*)',f,SH[s]); t=re.sub(r'(?im)^(\s*(?:animmap|clampanimmap|oneshotanimmap)\s+\S+\s+)(.*)$',fa,t); shader[neu]=t
        return neu
    b=bild(s)
    if b: return neu
    fremd.add(n); return n
def modell(n):
    s=n.lower()
    if s not in alle: fremd.add(n); return n
    neu='models/ow_uw/'+os.path.basename(s)
    if neu not in modelle:
        modelle.add(neu); d=bytearray(open(alle[s],'rb').read()); z=struct.unpack_from('<i',d,84)[0]; o=struct.unpack_from('<i',d,100)[0]
        for _ in range(z):
            ns=struct.unpack_from('<i',d,o+76)[0]; os_=struct.unpack_from('<i',d,o+92)[0]; e=struct.unpack_from('<i',d,o+104)[0]
            for k in range(ns):
                a=d[o+os_+68*k:o+os_+68*k+64].split(b'\0')[0].decode('latin-1'); b=sh(a).encode()
                assert len(b)<64; d[o+os_+68*k:o+os_+68*k+64]=b.ljust(64,b'\0')
            o+=e
        os.makedirs(f'{Z}/models/ow_uw',exist_ok=True); open(f'{Z}/{neu}','wb').write(d)
    return neu
def efx(n,als=None):
    n=n.lower(); z='ow_uw/'+(als or n)
    if z in fertig: return z
    if 'flesh' in n or 'blood' in n or f'effects/{n}.efx' not in alle: fremd.add(n); return n
    fertig.add(z); aus=[]
    for name,b in bloecke(lies(alle[f'effects/{n}.efx'])):
        if name.split()[-1].lower()=='sound': weg.append(n); continue
        kopf=name.split()[-1]
        def liste(m):
            art=m.group(2).lower(); w=[x.strip() for x in m.group(3).split('\n') if x.strip()]
            w=[modell(x) if art=='models' else sh(x) if art=='shaders' else efx(re.sub(r'\.efx$','',x)) for x in w]
            return m.group(1)+m.group(2)+'\n\t[\n'+''.join('\t\t%s\n'%x for x in w)+'\t]'
        b=re.sub(r'(?im)^(\s*)(shaders?|models?|playfx|impactfx|deathfx|emitfx)\s*\n?\s*\[([^\]]*)\]',liste,b)
        # Funken mit Aufprall kosten Rechenzeit: hoechstens 120 auf einmal, hoechstens 4 s
        if re.search(r'expensivePhysics|usePhysics',b):
            b=re.sub(r'(?m)^(\tcount\s+)(.*)$',lambda m:m.group(1)+' '.join(str(min(120,int(float(x)))) for x in m.group(2).split()),b,1)
            b=re.sub(r'(?m)^(\tlife\s+)(.*)$',lambda m:m.group(1)+' '.join(str(min(4000,int(float(x)))) for x in m.group(2).split()),b,1)
        aus.append(kopf+'\n'+b+'\n')
    p=f'{Z}/effects/{z}.efx'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='latin-1',newline='\n').write('\n'.join(aus)); return z
for e in EFX: efx(e)
for a,b in KOPIE.items(): efx(b,a)
for q,n in bilder.items():
    im=Image.open(q); im.load(); g=tuple(max(1,1<<round(__import__('math').log2(k))) for k in im.size)
    os.makedirs(os.path.dirname(f'{Z}/{n}'),exist_ok=True)
    if g!=im.size: print('Groesse',n,im.size,'->',g); im.resize(g,Image.LANCZOS).save(f'{Z}/{n}',**({'quality':94} if n.endswith('jpg') else {}))
    else: shutil.copyfile(q,f'{Z}/{n}')
os.makedirs(f'{Z}/shaders',exist_ok=True)
open(f'{Z}/shaders/ow_uw.shader','w',newline='\n').write('// impacts and explosions of UltimateWeapons under names of their own (tools/uw.py)\n'+'\n'.join(f'{n}\n{t}\n' for n,t in sorted(shader.items())))
print(len(fertig),'Effekte',len(bilder),'Bilder',len(shader),'Shader',len(modelle),'Modelle, Klang weggelassen in',len(set(weg)))
print('aus dem Spiel:',' '.join(sorted(fremd)))
