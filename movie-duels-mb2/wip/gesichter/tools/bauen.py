"""Baut alle Stufen einer Art: Texturen, Augenleuchten, Narben-Auflage, .skin und Shader.
python3 bauen.py ART [KOPF ...]    ART siehe ARTEN. Quelle: entpackte Originaldateien (nicht im Repo)."""
import sys, os, glob, numpy as np
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from malen import *; import layouts
from PIL import Image
Z=H+'/../daten'
# kopf: Textur -> (Layout, Hautmaske dunkel). Hand: Texturen
ARTEN={'hm':dict(quelle='/tmp/hm',modell='jedi_hm',seed=3,maske=haut_mensch,
  kopf={**{t:('HM_A',1) for t in('heada','heada2','heada3','heada4','head1')},**{t:('HM_B',0) for t in('heade','heade1','heade2','heade3','heade4','head3','headd','headd1','headd2','headd3','headd4','head2')}},
  hand=('handsa','handsa2','handsb','handsc'))}
def datei(ordner,t):
    for e in('.png','.tga','.jpg'):
        if os.path.exists(f'{ordner}/{t}{e}'): return f'{ordner}/{t}{e}'
def speichern(p,a,q=88): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p,quality=q)
def einer(w):
    art,t=w; A=ARTEN[art]; d=f"{A['quelle']}/models/players/{A['modell']}"
    a=np.array(Image.open(datei(d,t)).convert('RGB'),np.float32); aus=f'{Z}/models/players/k/t'
    hand=t in A['hand']; lay=layouts.HAND if hand else getattr(layouts,A['kopf'][t][0])
    m=np.ones(a.shape[:2],np.float32) if hand else A['maske'](a,A['kopf'][t][1])
    for s in range(2 if hand else 1,6):
        o,g=malen(a,s,lay,m,seed=A['seed']); speichern(f'{aus}/{art}_{t}_{s}.jpg',o)
    return t
def leuchten(art,name,lay,gr=1024):  # nur die Augen, je Layout und Stufe einmal
    for s in range(1,6):
        o,g=malen(np.full((gr,gr,3),120,np.float32),s,lay,np.zeros((gr,gr),np.float32)); speichern(f'{Z}/models/players/k/t/{art}_g{name}_{s}.jpg',g*.8,85)
    k,h=risse(ARTEN[art]['seed'],lay['risse'],1,4,1024,1024)   # verheilt: helle Naht mit roetlichem Rand
    al=np.clip(k*.75+h*.55,0,.8); c=np.array((150,96,90),np.float32)+(np.array((226,196,186),np.float32)-np.array((150,96,90),np.float32))*np.clip(k*1.3,0,1)[...,None]
    Image.fromarray(np.dstack([c,al*255]).astype(np.uint8)).resize((512,512),Image.LANCZOS).save(f'{Z}/models/players/k/t/{art}_n{name}.png')
def shader(name,bild,glut,narbe):
    s=f'{name}\n{{\n\t{{\n\t\tmap {bild}\n\t\trgbGen lightingDiffuse\n\t}}\n'
    if narbe: s+=f'\t{{\n\t\tmap {narbe}\n\t\tblendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA\n\t\trgbGen lightingDiffuse\n\t}}\n'
    if glut: s+=f'\t{{\n\t\tmap {glut}\n\t\tblendFunc GL_ONE GL_ONE\n\t\trgbGen wave sin 0.85 0.15 0 0.35\n\t}}\n'
    return s+'}\n'
if __name__=='__main__':
    art=sys.argv[1]; A=ARTEN[art]; os.makedirs(Z+'/models/players/k/t',exist_ok=True); os.makedirs(Z+'/shaders',exist_ok=True)
    T=list(A['kopf'])+list(A['hand']); K='models/players/k/t'
    with Pool(4) as p: print(*p.imap_unordered(einer,[(art,t) for t in T]))
    for l in {v[0] for v in A['kopf'].values()}: leuchten(art,l.split('_')[-1].lower(),getattr(layouts,l))
    sh=f'// Gesichter der Macht: {A["modell"]} (geschrieben von tools/bauen.py)\n'
    d=f"{A['quelle']}/models/players/{A['modell']}"
    orig=f"models/players/{A['modell']}"
    for t,(l,_) in A['kopf'].items():
        l=l.split('_')[-1].lower()
        for s in range(6):
            b=f'{K}/{art}_{t}_{s}' if s else f'{orig}/{t}'
            if s: sh+=shader(f'k/{art}_{t}_{s}',b,f'{K}/{art}_g{l}_{s}',None)
            if s<4: sh+=shader(f'k/{art}_{t}_{s}n',b,f'{K}/{art}_g{l}_{s}' if s else None,f'{K}/{art}_n{l}')
    for t in A['hand']:
        for s in range(2,6): sh+=shader(f'k/{art}_{t}_{s}',f'{K}/{art}_{t}_{s}',None,None)
    open(f'{Z}/shaders/ow_k_{art}.shader','w').write(sh)
    n=0
    for f in sorted(glob.glob(d+'/head_*.skin')):
        z=[x.strip() for x in open(f,encoding='latin-1') if ',' in x]; rest=os.path.basename(f)[5:-5]
        if not any(os.path.splitext(x.split('/')[-1])[0] in A['kopf'] for x in z): continue
        for s in range(6):
            for nar in((True,) if not s else (False,True) if s<4 else (False,)):
                o=[]
                for x in z:
                    a,b=x.split(',',1); t=os.path.splitext(b.split('/')[-1])[0]
                    if b.lower().startswith(orig):
                        if t in A['kopf']: b=f"k/{art}_{t}_{s}{'n' if nar else ''}"
                        elif t in A['hand'] and s>=2: b=f'k/{art}_{t}_{s}'
                    o.append(f'{a},{b}')
                open(f"{Z}/models/players/k/{art}{s}{'n' if nar else ''}_{rest}.skin",'w',newline='').write('\r\n'.join(o)+'\r\n'); n+=1
    print(n,'skins')
