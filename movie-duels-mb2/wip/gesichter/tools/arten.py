"""Teil 2: Twi'lek, Zabrak, Menschen-Frauen, Rodianer, Kel Dor und Bastila. python3 arten.py [ART ...]
Wie bauen.py, aber eine Figur darf viele Bilder haben und nackte Haut am Oberteil bekommt eigene Skins (k/tf3t_a1).
Twi'lek: das Spiel faerbt ihre Haut (lightingDiffuseEntity). Das Original bleibt darum unten liegen, darueber kommt ein
halb durchsichtiges Bild mit grauer Haut, Adern und Augenhoehlen. Ihre Farbe scheint mit jeder Stufe weniger durch."""
import sys, os, re, glob, pickle, copy, numpy as np
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from malen import *; import malen as MM, layouts as LL
from PIL import Image
Z=H+'/../daten'; K='models/players/k/t'; Q='/tmp/f'
RUHE=(0,0,.34,.52,.70,.84)    # wie viel graue Haut ueber ihrer Farbe liegt
def gesichtshaut(a): # gelbliche Haut ganz, Zeichnung des Zabrak zum Teil
    L=lum(a); return weich(sm(34,62,L)*(1-.6*sm(.74,.92,a[...,2]/(a[...,1]+4))),2.2)
def stoffhaut(a): # nackte Haut in einem Bild, auf dem auch Kleidung ist
    r,g,b=a[...,0],a[...,1],a[...,2]; return weich(sm(40,70,lum(a))*sm(.10,.22,(r-b)/(r+8)),2)
def halshaut(a): # Hals und Ohren, das Haar bleibt: Haut ist glatt, Haar nicht
    L=lum(a)/255; rau=weich(np.abs(L-weich(L,3))*12,7); return weich(stoffhaut(a)*sm(40,66,L*255)*sm(.34,.20,rau),2)
mensch=lambda a: haut_mensch(a,True)
mensch_hell=lambda a: haut_mensch(a,False)
def alles(a): return weich((lum(a)>14).astype(np.float32),1.2)
def orange(a):
    r,g,b=a[...,0],a[...,1],a[...,2]; return weich(sm(.12,.30,(r-b)/(r+12))*sm(16,40,lum(a)),1.6)
def bastila_haut(a):
    r,g,b=a[...,0],a[...,1],a[...,2]; L=lum(a); return weich(sm(70,115,L)*sm(.03,.12,(r-b)/(r+8)),2)
def koerper(a):
    r,g,b=a[...,0],a[...,1],a[...,2]; L=lum(a); return weich(sm(66,92,L)*sm(.18,.30,(r-b)/(r+8))*sm(.55,.62,g/(r+1)),2)
# Bild -> (Layout, Hautmaske, Groesse, erste Stufe)
def F(l,m,gr=1024,ab=1): return (l,m,gr,ab)
ARTEN={
 'tf':dict(q='t1',mod='jedi_tf',seed=4,farbe=1,bild={**{t:F('TF_G',alles,1024,2) for t in('face','face_01','face_02','face_03')},'mouth_eyes':F('TF_AUGE',alles,512),
    **{t:F('TF_KOPF',alles,512,2) for t in('head','head_01','head_02','head_03')},**{t:F('TF_LEKKU',alles,512,2) for t in('tentacles','tentacles_01','tentacles_02','tentacles_03')},
    **{t:F('TF_HAND',alles,512,2) for t in('torso_01_hands',)},**{t:F('TF_ARM',alles,512,2) for t in('torso_01_arms','torso_02_arms')},
    **{t:F('TF_RUMPF',alles,1024,2) for t in('torso_01_skin','torso_02_skin','torso_03_skin','torso_06_skin','torso_04','torso_05')}},narbe=('face',)),
 'zf':dict(q='t1',mod='jedi_zf',seed=5,bild={**{t:F('ZF_G',gesichtshaut) for t in('face_01','face_02','face_03')},**{t:F('HALS_ZF',halshaut,1024,2) for t in('head_01','head_02','head_03')},
    **{t:F('FRAUEN_HAND',mensch,512,2) for t in('hands','hands_02','hands_03','hands_04','hands_05','hands_06')},**{t:F('RUMPF',stoffhaut,1024,2) for t in('torso_03','torso_04','torso_05','arms_06')},**{t:F('ARM',mensch,512,2) for t in('arms_01','arms_02','arms_03','arms_04','arms_05')}},narbe=('face',)),
 'hf':dict(q='t1',mod='jedi_hf',seed=6,bild={**{t:F('HF_G',gesichtshaut) for t in('face','face_a','face_b')},**{t:F('HALS_HF',halshaut,1024,2) for t in('hair_01','hair_02','hair_03')},
    **{t:F('FRAUEN_HAND',mensch,512,2) for t in('hands_01','hands_02','hands_03','hands_04','hands_05','hands_06')},'torso_03':F('RUMPF',stoffhaut,1024,2)},narbe=('face',)),
 'rm':dict(q='t1',mod='jedi_rm',seed=7,bild={'head01':F('RM_1',alles),'head02':F('RM_2',alles),'head03':F('RM_3',alles),'hand':F('RM_HAND',alles,512,2),**{t:F('RM_ARM',alles,512,2) for t in('arms_03','arms_05')}},narbe=('head',)),
 'kdm':dict(q='t1',mod='jedi_kdm',seed=8,bild={'head_1':F('KDM_1',orange),'head_2':F('KDM_2',orange),'head_3':F('KDM_3',orange),'hands_1':F('KDM_H',orange,512,2)},narbe=('head',)),
 'bastila':dict(q='t6',mod='bastila',seed=9,bild={'head':F('BASTILA',bastila_haut),'headr':F('BASTILA',bastila_haut),'body':F('RUMPF',koerper,1024,2),'bodyr':F('RUMPF',koerper,1024,2)},narbe=()),
}
NUR_HAUT=('zf/arms_06','zf/torso_03','zf/torso_04','zf/torso_05','hf/torso_03','rm/arms_03','rm/arms_05') # diese Bilder nur auf den Flaechen, die im Modell _skin heissen
SCH=pickle.load(open('/tmp/z/shader.pkl','rb'))
def datei(ordner,t):
    for e in('.png','.tga','.jpg'):
        if os.path.exists(f'{ordner}/{t}{e}'): return f'{ordner}/{t}{e}'
def original(t): return t[:-5] if t.endswith('_skin') else t # der Shader heisst torso_01_skin, das Bild torso_01
def lay(n): return copy.deepcopy(getattr(LL,n))
def speichern(p,a,gr,q=88):
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); h=im.height*gr//im.width
    (im if im.width==gr else im.resize((gr,h),Image.LANCZOS)).save(p,**(dict(quality=q) if p.endswith('jpg') else dict(compress_level=6)))
def einer(w):
    art,t=w; A=ARTEN[art]; l,mf,gr,ab=A['bild'][t]; im=Image.open(datei(f"{Q}/{A['q']}/models/players/{A['mod']}",original(t))); al=None
    if A.get('farbe') and im.mode in('RGBA','LA','P'): al=np.asarray(im.convert('RGBA').split()[3].resize((1024,1024*im.height//im.width),Image.LANCZOS),np.float32)/255
    a=np.asarray(im.convert('RGB').resize((1024,1024*im.height//im.width),Image.LANCZOS),np.float32); aus=f'{Z}/{K}'; L=lay(l); g0=None
    farbe=A.get('farbe') and t!='mouth_eyes'; m=mf(a)
    if farbe and al is not None: m=m*(1-al)
    for s in range(ab,6):
        if farbe:
            L['entf']=1/BLASS[s]; o,_=malen(a,s,L,m,seed=A['seed']); L2={k:v for k,v in L.items() if k not in('adern','risse','hoehle','mund')}
            p,_=malen(a,s,L2,m,seed=A['seed']); f=np.clip(np.abs(lum(o)-lum(p))/46,0,1)
            d=np.clip(np.maximum(np.maximum(RUHE[s]*m,f),al if al is not None and t.startswith('face') else 0),0,1)
            if al is not None and not t.startswith('face'): d*=1-al
            o=np.where(d[...,None]>.02,o,128); speichern(f'{aus}/{art}_{t}_{s}.png',np.dstack([o//5*5+2,np.round(d*51)*5]),gr)
        else:
            o,g=malen(a,s,L,m,seed=A['seed'])
            if L.get('schein'):   # Augen hinter Glas: nur Licht, das Glas bleibt
                Y,X=np.mgrid[0:a.shape[0],0:1024].astype(np.float32); g=g*0
                for(x,y,rx,ry) in L['schein']: g+=(np.exp(-1.6*(((X-x)/rx)**2+((Y-y)/ry)**2)))[...,None]*np.array(IRIS[s][1],np.float32)*(.35+.6*GLUT[s])*(.25+lum(a)[...,None]/110).clip(0,1.2)
            speichern(f'{aus}/{art}_{t}_{s}.jpg',o,gr); 
            if L.get('iris') or L.get('schein'): speichern(f'{aus}/{art}_g_{t}_{s}.jpg',g*.8,512,85)
    if any(t.startswith(n) for n in A['narbe']) and L.get('risse'):
        k,h=risse(A['seed'],L['risse'],L.get('strich',1),4,a.shape[0],1024); q=1-0*k
        c=np.array((150,96,90),np.float32)+(np.array((226,196,186),np.float32)-np.array((150,96,90),np.float32))*np.clip(k*1.3,0,1)[...,None]
        speichern(f'{aus}/{art}_n_{t}.png',np.dstack([c,np.clip(k*.75+h*.55,0,.8)*255*(m>.3)]),512)
    return t
def stufe(p,b='',gen='lightingDiffuse'): return f'\t{{\n\t\tmap {p}\n{b}\t\trgbGen {gen}\n\t}}\n'
UEBER='\t\tblendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA\n'
def shader(art,A,t,s,narbe):
    o=f"models/players/{A['mod']}/{original(t)}"; b=f'{K}/{art}_{t}_{s}'; ab=A['bild'][t][3]; x=''; roh=SCH.get(f"models/players/{A['mod']}/{t}",[('','')])[0][1]
    if A.get('farbe') and t!='mouth_eyes':
        x=stufe(o,'\t\tblendFunc GL_ONE GL_ZERO\n','lightingDiffuseEntity')
        if s>=ab: x+=stufe(b,UEBER)
        if 'GL_SRC_ALPHA' in roh and (s<ab or not t.startswith('face')): x+=stufe(o,UEBER)
    else: x=stufe(b if s>=ab else o)
    if art=='bastila' and t.startswith('body'): x+='\t{\n\t\tmap models/players/bastila/body_spec\n\t\tblendFunc GL_SRC_ALPHA GL_ONE\n\t\tdetail\n\t\talphaGen lightingSpecular\n\t}\n' if t=='body' else ''
    if narbe: x+=stufe(f'{K}/{art}_n_{t}',UEBER)
    if s and os.path.exists(f'{Z}/{K}/{art}_g_{t}_{s}.jpg'): x+=f'\t{{\n\t\tmap {K}/{art}_g_{t}_{s}\n\t\tblendFunc GL_ONE GL_ONE\n\t\trgbGen wave sin 0.85 0.15 0 0.35\n\t}}\n'
    return f"k/{art}_{t}_{s}{'n' if narbe else ''}\n{{\n"+('\tcull twosided\n' if 'cull' in roh else '')+x+'}\n'
def skins(art,A):
    d=f"{Q}/{A['q']}/models/players/{A['mod']}"; sh=f"// Gesichter der Macht: {A['mod']} (geschrieben von tools/arten.py)\n"; da=set(); n=0
    for f in sorted(glob.glob(d+('/model_*.skin' if art=='bastila' else '/head_*.skin'))+glob.glob(d+'/torso_*.skin')):
        z=[x.strip() for x in open(f,encoding='latin-1') if ',' in x]; name=os.path.basename(f)[:-5]; kopf=name.startswith('head_'); ganz=name.startswith('model_'); rest=name.split('_',1)[1]
        for s in range(0 if A['narbe'] and kopf else 1,6):
            for nar in((True,) if not s else (False,True) if s<4 and kopf and A['narbe'] else (False,)):
                o=[]; anders=0
                for x in z:
                    a,b=x.split(',',1); t=os.path.splitext(b.split('/')[-1])[0]
                    if b.lower().startswith(f"models/players/{A['mod']}/") and t in A['bild'] and (a.endswith('_skin') or f'{art}/{t}' not in NUR_HAUT):
                        nn=nar and any(t.startswith(q) for q in A['narbe'])
                        if s>=A['bild'][t][3] or nn:
                            b=f"k/{art}_{t}_{s}{'n' if nn else ''}"; anders=1
                            if b not in da: da.add(b); sh+=shader(art,A,t,s,nn)
                    o.append(f'{a},{b}')
                if anders:
                    p=f"{Z}/models/players/k/{art}{s}{'n' if nar else ''}{'' if kopf or ganz else 't'}_{rest}.skin"; open(p,'w',newline='').write('\r\n'.join(o)+'\r\n'); n+=1
    open(f'{Z}/shaders/ow_k_{art}.shader','w').write(sh); print(art,n,'skins',len(da),'shader')
if __name__=='__main__':
    os.makedirs(f'{Z}/{K}',exist_ok=True); los=[x for x in sys.argv[1:] if x in ARTEN] or list(ARTEN)
    if 'nurskins' not in sys.argv:
        with Pool(4) as p: print(*p.imap_unordered(einer,[(a,t) for a in los for t in ARTEN[a]['bild']]))
    for a in los: skins(a,ARTEN[a])
