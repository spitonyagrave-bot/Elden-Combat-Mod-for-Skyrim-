"""Malt Uniformen nach dem Ort am Koerper statt nach dem Texturbild: so passt derselbe Schnitt auf jedes Modell.
x > 0 ist die linke Seite des Traegers, y < 0 vorne, z oben. python3 uniform.py vorschau"""
import sys; sys.path[:0]=['/tmp/z']
from uv import *
from PIL import ImageFilter
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def f(*c): return np.array(c,np.float32)
#        Name                Tuch           Hose            Leder(Guertel,Stiefel)  Besatz       Art
SAETZE={
 'imperium':dict(t=f(96,101,84),  h=f(88,93,78),   l=f(26,26,28), b=None,          abzeichen=((190,40,34),(40,80,170)), klappe=1,zylinder=1,schnalle=f(176,178,180)),
 'isb':     dict(t=f(206,204,196),h=f(38,38,42),   l=f(22,22,25), b=None,          abzeichen=((196,40,34),(214,168,50)),klappe=1,zylinder=1,schnalle=f(186,188,190)),
 'flotte':  dict(t=f(46,47,52),   h=f(42,43,48),   l=f(20,20,22), b=None,          abzeichen=((40,84,176),(196,44,36)),klappe=1,zylinder=1,schnalle=f(170,172,176)),
 'rebell':  dict(t=f(132,116,84), h=f(74,70,62),   l=f(74,50,32), b=f(88,78,58),   abzeichen=((196,60,40),None),klappe=0,zylinder=0,schnalle=f(150,140,120),joch=f(92,82,62)),
 'sith':    dict(t=f(36,34,38),   h=f(30,29,33),   l=f(18,17,19), b=f(150,22,24),  abzeichen=None,klappe=1,zylinder=0,schnalle=f(150,140,136),joch=f(58,56,62)),
 'separat': dict(t=f(66,80,102),  h=f(56,62,76),   l=f(52,40,32), b=f(172,128,62), abzeichen=((172,128,62),(172,128,62)),klappe=0,zylinder=0,schnalle=f(176,134,70),joch=f(46,56,74)),
}
_r=np.random.default_rng(5); _w=_r.normal(size=(26,3))*f(.55,.55,.16); _p=_r.uniform(0,6.28,26)
def falten(P):
    s=0
    for w,p in zip(_w,_p): s=s+np.sin(P@(w*1.0).astype(np.float32)*2.2+p)
    return s/np.sqrt(13)
def tuch(c,P,Nv,rn,rau=1.):
    k=falten(P); l=.80+.16*Nv[...,2]+.055*k*rau+.030*np.maximum(k-1,0)+rn*.035*rau
    return c*l[...,None]
def leder(c,P,Nv,rn):
    k=falten(P*1.6); g=np.clip(-Nv[...,1]*.55+Nv[...,2]*.55+.35,0,1)**5
    return c*(.85+.08*k+.05*rn)[...,None]+(f(120,122,130)*(g*(.55+.12*k))[...,None])*.55
def linie(o,d,b=.16,t=.5): # Naht: dunkle Rille, daneben Lichtkante
    o*=(1-t*sm(b,b*.25,abs(d)))[...,None]; o+=((255-o)*.13*sm(b,0,abs(d-b*1.7))[...,None]); return o
def misch(o,c,m): o+=(c-o)*np.clip(m,0,1)[...,None]
def kasten(x,z,x0,x1,z0,z1,w=.08): return sm(x0-w,x0+w,x)*sm(x1+w,x1-w,x)*sm(z0-w,z0+w,z)*sm(z1+w,z1-w,z)
def malen_uni(teil,pos,da,wer,S,M,seed=1):
    """M: Masse des Modells (guertel, kragen, brust, saum)"""
    P,Nv=pos[...,:3],pos[...,3:]; x,y,z=P[...,0],P[...,1],P[...,2]
    r=np.random.default_rng(seed).normal(size=da.shape).astype(np.float32); rn=r*.6+np.roll(r,1,1)*.4
    vorn=sm(M['mitte']+.3,M['mitte']-.3,y); q=M.get('m',1.); b=S['b']
    if teil=='torso':
        o=tuch(S['t'],P,Nv,rn)
        if S.get('joch') is not None:
            zj=M['schulter']-3.2*q-.10*(x/q)**2*.4; m=sm(zj-.08,zj+.08,z); misch(o,tuch(S['joch'],P,Nv,rn,.8),m); linie(o,z-zj)
        unten=sm(M['guertel'],M['saum'],z)
        o*=(1-.20*unten)[...,None]; o*=(1-.35*sm(2.6*q,.9*q,abs(z-M['guertel'])))[...,None]
        kr=wer==1
        # Klappe: vom Kragen schraeg zur rechten Brust, dann senkrecht
        if S['klappe']:
            xk=np.where(z>M['schulter']-1.5*q,-3.4*q*sm(M['kragen'],M['schulter']-1.5*q,z),-3.4*q); d=x-xk
            if b is not None: misch(o,tuch(b,P,Nv,rn,.6),vorn*(~kr)*sm(.55*q,.45*q,abs(d-.45*q)))
            t=linie(o.copy(),d); misch(o,t,vorn*(~kr))
            o*=(1-.22*vorn*(~kr)*sm(-1.1*q,0,d)*(d<0))[...,None]
        else:
            t=linie(o.copy(),x,.14); misch(o,t,vorn*(~kr))
            if b is not None: misch(o,tuch(b,P,Nv,rn,.5),vorn*(~kr)*sm(.62*q,.54*q,abs(x))*(abs(x)>.3*q))
        # Rueckennaht
        t=linie(o.copy(),x,.12,.35); misch(o,t,(1-vorn)*(~kr)*(z>M['guertel']))
        # Kragen
        if kr.any():
            k=tuch(S['t']*.94,P,Nv,rn,.6); zk=M['kragen_o']
            if b is not None: misch(k,b,sm(zk-1.0*q,zk-.8*q,z-.35*(y)))
            t=linie(k.copy(),x+0*z,.14); misch(k,t,vorn*S['klappe']); o=np.where(kr[...,None],k,o)
        # Rangabzeichen links auf der Brust
        za=M['brust']
        if S['abzeichen']:
            zwei=S['abzeichen'][1] is not None; h=1.05*q if zwei else .62*q; x0,x1=1.5*q,4.5*q
            misch(o,o*.45,vorn*kasten(x,z,x0-.2*q,x1+.2*q,za-.3*q,za+h+.12*q,.12)); misch(o,f(168,170,172),vorn*kasten(x,z,x0-.08*q,x1+.08*q,za-.08*q,za+h+.08*q,.05))
            for j,c in enumerate(S['abzeichen']):
                if c is None: continue
                for i in range(4):
                    a=x0+i*.76*q; m=kasten(x,z,a+.06*q,a+.68*q,za+h-(j+1)*.52*q+.03,za+h-j*.52*q-.03,.04); misch(o,f(*c)*(1.05+.25*sm(-.2,.3,z-za-.5*h))[...,None],vorn*m)
        if S['zylinder']:
            for sx in(-1,1):
                cx=sx*5.35*q; m=kasten(x,z,cx-.24*q,cx+.24*q,za-.3*q,za+1.75*q,.06); gl=np.exp(-((x-cx+.07*q)/(.10*q))**2)
                misch(o,o*.5,vorn*kasten(x,z,cx-.4*q,cx+.4*q,za-.5*q,za+1.85*q,.12)); misch(o,f(120,122,126)*(.75+.9*gl)[...,None],vorn*m); misch(o,f(30,30,34),vorn*kasten(x,z,cx-.24*q,cx+.24*q,za+1.1*q,za+1.25*q,.03))
        # Guertel
        g=(~kr)*sm(1.12*q,1.02*q,abs(z-M['guertel'])); L=leder(S['l'],P,Nv,rn); L*=(1-.3*sm(.7*q,1.05*q,abs(z-M['guertel'])))[...,None]; misch(o,L,g)
        rk=np.maximum(abs(x)/1.45,abs(z-M['guertel'])/1.0)/q; sch=S['schnalle']*(.72+.25*sm(-1,1,(z-M['guertel'])/q)+.05*rn)[...,None]
        misch(o,sch,g*vorn*sm(1.0,.94,rk)); rr=np.hypot(x,z-M['guertel'])/q
        misch(o,sch*.45,g*vorn*sm(.62,.56,rr)*sm(.40,.46,rr)); misch(o,sch*1.25,g*vorn*sm(.34,.28,rr))
        # Saum
        if b is not None: misch(o,b*(.8+.06*falten(P))[...,None],(~kr)*sm(M['saum']+1.0*q,M['saum']+.85*q,z))
        linie(o,np.where(kr,9,z-M['saum']-(1.0*q if b is not None else .7*q)),.12,.4)
    elif teil=='arm':
        o=tuch(S['t'],P,Nv,rn); ax=abs(x)
        if S.get('joch') is not None: misch(o,tuch(S['joch'],P,Nv,rn,.7),sm(M['arm']+2.6*q,M['arm']+2.4*q,ax)); linie(o,ax-M['arm']-2.5*q)
        o*=(1-.25*sm(.0,-1,Nv[...,2]))[...,None]
        o=np.where((wer==1)[...,None],leder(S['l'],P,Nv,rn),o)
        if b is not None: misch(o,b*.9,(wer==0)*kasten(ax,ax*0,M['arm']+6.2*q,M['arm']+6.8*q,-1,1,.05))
    elif teil=='hand': o=leder(S['l'],P,Nv,rn); 
    else:
        o=tuch(S['h'],P,Nv,rn); o*=(1-.25*sm(M['guertel']-3,M['guertel'],z))[...,None]
        if M.get('bund'): # offene Jacke: der Guertel laeuft vorne auf der Hose weiter
            g=(wer==0)*sm(1.12*q,1.02*q,abs(z-M['guertel'])); misch(o,leder(S['l'],P,Nv,rn),g)
            rk=np.maximum(abs(x)/1.45,abs(z-M['guertel'])/1.0)/q; sch=S['schnalle']*(.72+.25*sm(-1,1,(z-M['guertel'])/q)+.05*rn)[...,None]; rr=np.hypot(x,z-M['guertel'])/q
            misch(o,sch,g*vorn*sm(1.0,.94,rk)); misch(o,sch*.45,g*vorn*sm(.62,.56,rr)*sm(.40,.46,rr))
        naht=linie(o.copy(),y-.2,.14,.35); misch(o,naht,sm(.6,.9,abs(Nv[...,0])))
        if b is not None: misch(o,b*.85,sm(.55,.75,abs(Nv[...,0]))*sm(.34*q,.26*q,abs(y-.2))*(wer==0))
        st=leder(S['l'],P,Nv,rn); st*=(1-.35*sm(4.6,3.2,z))[...,None]; linie(st,z-4.4*q,.12,.5); linie(st,z-M['stiefel']+.9*q,.12,.4)
        o=np.where((wer>0)[...,None],st,o)
    o=np.clip(o,0,255)
    # Farbe ueber den Rand der UV-Flaechen ziehen, sonst schwarze Saeume
    img=o.astype(np.uint8); m=da.copy()
    for _ in range(6):
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=np.roll(m,(dy,dx),(0,1))&~m; img[n]=np.roll(img,(dy,dx),(0,1))[n]; m|=n
    img[~m]=S['t']*.8 if teil in('torso','arm') else S['l']
    return img
TEILE={'torso':(['torsog','torsog_collar'],1024),'arm':(['l_armg','l_armg_cuff'],512),'hand':(['l_handg'],256),'bein':(['hipse','l_lege','r_lege'],1024)}
HM=dict(guertel=41.0,kragen=54.5,kragen_o=59.6,schulter=54.0,brust=49.2,saum=34.9,arm=6.2,mitte=0.,stiefel=19.5)
HF=dict(guertel=42.2,kragen=53.4,kragen_o=58.6,schulter=52.6,brust=49.0,saum=38.6,arm=6.5,mitte=0.,stiefel=19.5,m=.92,bund=1)
Z=__file__.rsplit('/',1)[0]+'/../daten'
#      Art: (Quelle, Modell, Oberteil, Hose, Kopf, Teile, Masse, Bildausschnitt oben/unten)
ARTEN={'hm':('/tmp/hm','jedi_hm','torso_g1','lower_e1','head_c1',TEILE,HM,(0,48,5.0),(0,20,5.0))}
for _a,_m,_k in(('tf',HF,'head_a1'),('zf',HF,'head_a1'),('hf',HF,'head_c1'),('rm',HM,'head_a1'),('kdm',HM,'head_a1')): ARTEN[_a]=('/tmp/f/t1','jedi_'+_a,'torso_g1','lower_e1',_k,TEILE,_m,(0,48,5.0),(0,20,5.0))
# Gleiche Koerper teilen sich die Bilder: Frauen alle, Rodianer und Kel Dor bis auf die Hand
VON={('zf',t):'tf' for t in TEILE}|{('hf',t):'tf' for t in TEILE}|{('kdm',t):'rm' for t in TEILE if t!='hand'}
def bauen(art):
    import os
    q,mod,ob,un,kopf,teile,M,bo,bu=ARTEN[art]; d=f'{q}/models/players/{mod}'; g=Glm(d+'/model.glm'); K={t:karte(g,*v) for t,v in teile.items()}
    zu={n:t for t,v in teile.items() for n in v[0]}; zu.update({n.replace('l_','r_',1):t for n,t in list(zu.items()) if t in('arm','hand')})
    os.makedirs(f'{Z}/models/players/k/t',exist_ok=True); os.makedirs(f'{Z}/models/players/{mod}',exist_ok=True); sh=f'// Gesichter der Macht: Uniformen fuer {mod} (tools/uniform.py)\n'
    for i,(n,S) in enumerate(SAETZE.items(),1):
        T={t:np.ascontiguousarray(malen_uni(t,*K[t],S,M)) for t in teile}
        for t,b in T.items():
            if (art,t) in VON: continue
            Image.fromarray(b).save(f'{Z}/models/players/k/t/{art}_u{i}_{t}.jpg',quality=90)
            sh+=f'k/{art}_u{i}_{t}\n{{\n\t{{\n\t\tmap models/players/k/t/{art}_u{i}_{t}\n\t\trgbGen lightingDiffuse\n\t}}\n}}\n'
        for was,quelle,box in(('torso',ob,bo),('lower',un,bu)):
            o=[]
            for z in open(f'{d}/{quelle}.skin',encoding='latin-1'):
                z=z.strip(); a,k,b=z.partition(','); t=zu.get(a.lower())
                if k: o.append(f'{a},k/{VON.get((art,t),art)}_u{i}_{t}' if t and not b.startswith('*') else z)
            open(f'{Z}/models/players/{mod}/{was}_u{i}.skin','w',newline='').write('\r\n'.join(o)+'\r\n')
            s={a:zu[a] for a in skin(d,quelle) if a in zu}
            b=bild(g,s,[q],256,256,(box[0],box[1],box[2]*2),yaw=12,bg=(18,22,28),ers=T); b.point(lambda v:min(255,int(v*1.5))).resize((128,128),Image.LANCZOS).save(f'{Z}/models/players/{mod}/icon_{was}_u{i}.jpg',quality=92)
    if sh.count('{'): open(f'{Z}/shaders/ow_k_{art}_uniform.shader','w').write(sh)
if __name__=='__main__':
  if sys.argv[1:]!=['vorschau']:
    for a in sys.argv[1:]: bauen(a)
  else:
      d='/tmp/hm/models/players/jedi_hm'; g=Glm(d+'/model.glm'); K={t:karte(g,*v) for t,v in TEILE.items()}
      p=K['torso'][0]; print('Guertel z',p[int(.72*1024),int(.76*1024),:3],p[int(.68*1024),int(.76*1024),:3],p[int(.76*1024),int(.76*1024),:3])
      W=200; B=Image.new('RGB',(len(SAETZE)*W*2,430+430)); s=skin(d,'head_c1','torso_g1','lower_e1')
      for i,(n,S) in enumerate(SAETZE.items()):
          T={t:malen_uni(t,*K[t],S,HM) for t in TEILE}; e={}
          for a,b in s.items():
              q='torso' if a.startswith('torsog') else 'arm' if 'armg' in a else 'hand' if 'handg' in a else 'bein' if a.endswith('lege') or a=='hipse' else None
              if q: s[a]=q
          for j,(y,box) in enumerate(((0,(0,34,6.4)),(155,(0,34,6.4)),(0,(0,50,15)),(25,(0,50,15)))):
              B.paste(bild(g,s,['/tmp/hm'],W,430,box,yaw=y,ers={k:np.ascontiguousarray(v) for k,v in T.items()}),((i*2+j%2)*W,j//2*430))
      B.point(lambda v:min(255,int(v*1.45))).save('/tmp/s.png')
  