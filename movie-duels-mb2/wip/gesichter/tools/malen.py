"""Malt die fuenf Stufen der Machtkorruption auf eine Kopf- oder Handtextur.
Ein Layout beschreibt, wo Augenhoehlen, Mund und Iris in der Textur liegen (Punkte in 1024er-Koordinaten)."""
import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter

def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def lum(c): return c@np.array([.3,.59,.11],np.float32)
def weich(m,r): return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255

#            1     2     3     4     5
BLASS =(0,  .0,  .36,  .55,  .78,  .92)   # wie weit die Farbe aus der Haut weicht
HELL  =(0,  .0,  .22,  .34,  .50,  .55)
HOEHLE=(0,  .12, .55,  .70,  .88,  1.0)   # dunkle Augenhoehlen
MUND  =(0,  .0,  .35,  .50,  .75,  .95)
ADER  =(0,  .0,  .45,  .70,  .90,  1.0)
RISS  =(0,  .0,  .0,   .0,   .55,  1.0)
# Iris: aussen, mitte, Rand um die Pupille
IRIS={1:((214,168,36),(238,206,70),(190,120,20)),2:((228,180,24),(255,222,60),(206,120,16)),3:((226,140,18),(255,196,40),(196,70,10)),
      4:((206,72,10),(255,128,24),(170,24,6)),5:((150,10,6),(232,34,14),(255,120,30))}
GLUT={1:0,2:.10,3:.22,4:.42,5:.65}

def adern(seed,starts,S,laenge,stufe,dichte=1.,hoehe=1024,breite=1024):
    """starts: (x,y,winkel,ab_stufe,dicke). Gibt (kern, hof) zurueck. Hoehere Stufen behalten die Linien der tieferen."""
    q=2; im=Image.new('L',(breite*q,hoehe*q)); d=ImageDraw.Draw(im)
    def ast(r,x,y,w,ab,dk,l,t):
        zust=ab<=stufe; w0=w
        st=min(1,(stufe-ab+1)*.55) if zust else 0
        n=int(l/(5*S)); px,py=x,y
        for i in range(n):
            w+=r.gauss(0,.24); w=w0+(w-w0)*.88
            nx,ny=px+math.cos(w)*5*S,py+math.sin(w)*5*S
            f=1-i/n
            if st: d.line((px*q,py*q,nx*q,ny*q),fill=int(255*st*(.45+.55*f)),width=max(1,round(dk*q*(.35+.65*f))))
            px,py=nx,ny
            if t<3 and r.random()<.13*dichte: ast(r,px,py,w+r.choice((-1,1))*r.uniform(.45,.95),ab+(1 if t else r.choice((0,1))),dk*.66*f+.25,l*(.55*f+.12),t+1)
    for k,(x,y,w,ab,dk) in enumerate(starts): ast(random.Random(seed*100+k),x,y,w,ab,dk*S,laenge*S,0)
    im=im.resize((breite,hoehe),Image.LANCZOS)
    k=np.asarray(im,np.float32)/255
    return np.asarray(im.filter(ImageFilter.GaussianBlur(.8*S)),np.float32)/255, np.asarray(im.filter(ImageFilter.GaussianBlur(5*S)),np.float32)/255

def risse(seed,starts,S,stufe,hoehe=1024,breite=1024):
    q=2; im=Image.new('L',(breite*q,hoehe*q)); d=ImageDraw.Draw(im)
    for k,(x,y,w,ab,l) in enumerate(starts):
        r=random.Random(seed*77+k)
        if ab>stufe: continue
        n=int(l/4); px,py=x,y
        for i in range(n):
            w+=r.gauss(0,.35); nx,ny=px+math.cos(w)*4*S,py+math.sin(w)*4*S; f=math.sin(math.pi*(i+1)/(n+1))
            d.line((px*q,py*q,nx*q,ny*q),fill=255,width=max(1,round((.6+2.6*f)*q*S))); px,py=nx,ny
            if r.random()<.22: 
                a=w+r.choice((-1,1))*r.uniform(.6,1.2); ll=r.uniform(8,22)*S*f
                d.line((px*q,py*q,(px+math.cos(a)*ll)*q,(py+math.sin(a)*ll)*q),fill=210,width=max(1,int(q*S*.8)))
    im=im.resize((breite,hoehe),Image.LANCZOS)
    return np.asarray(im,np.float32)/255, np.asarray(im.filter(ImageFilter.GaussianBlur(4*S)),np.float32)/255

def haut_mensch(a,dunkel=False):
    r,g,b=a[...,0],a[...,1],a[...,2]; L=lum(a)
    f=((r-g)-.6*(g-b))/(L+8)
    m=sm(.04,.16,f)*(sm(26,48,L) if dunkel else sm(48,86,L))
    return weich(m,2.2)

def malen(a,stufe,lay,maske,seed=1,ton=(.985,.955,.965)):
    """a: float32 RGB 0..255. Gibt (bild, glut) zurueck; glut ist das Leuchten der Augen."""
    H,W=a.shape[:2]; S=W/1024; Y,X=np.mgrid[0:H,0:W].astype(np.float32)/S
    o=a.copy(); L=lum(o); m=maske.copy(); g=np.zeros_like(a)
    iris=lay.get('iris',[]); augen=np.zeros((H,W),np.float32)
    for (x0,y0,x1,y1) in lay.get('augenfeld',[]): augen[int(y0*S):int(y1*S),int(x0*S):int(x1*S)]=1
    if lay.get('augenform'): augen=((Y<lay['augenform'][0]+abs(X-512)*lay['augenform'][1])&(Y<345)).astype(np.float32); augen=weich(augen,2)
    m*=1-augen
    # 1. blasse Haut. Dunkle Zeichnung bleibt dunkel.
    if BLASS[stufe]:
        k=HELL[stufe]*lay.get('hell',1); L2=L+k*sm(20,110,L)*(226-L)
        grau=(L2*lay.get('dunkler',1.))[...,None]*np.array(lay.get('ton',ton),np.float32)
        farbe=o*(L2/(L+1e-3))[...,None]
        c=farbe+(grau-farbe)*BLASS[stufe]*lay.get('entf',1)
        fein=np.clip(L-weich(L/255,3*S)*255,-34,34)      # Poren und Falten behalten
        c=c+(fein*(.9+.8*k)*lay.get('fein',1))[...,None]
        o=o+(c-o)*m[...,None]
    # fleckig und durchscheinend
    if stufe>=3:
        r=np.random.default_rng(seed); n=r.random((40,40)).astype(np.float32)
        n=np.asarray(Image.fromarray((n*255).astype(np.uint8)).resize((W,H),Image.BICUBIC),np.float32)/255
        o*=1-(m*(.05*stufe)*sm(.55,1.,n)*.3)[...,None]*np.array((.75,1,.8),np.float32)
    # 2. Augenhoehlen und Mund
    sch=np.array((38,24,36),np.float32)
    for (x,y,rx,ry) in lay.get('hoehle',[]):
        d=np.hypot((X-x)/rx,(Y-y)/ry); w=weich(sm(1.0,.22,d),3*S)*HOEHLE[stufe]*.93*np.maximum(m,.55*(1-augen))
        o+=(sch*(.45+.55*L/140)[...,None]-o)*w[...,None]
    for (x,y,rx,ry) in lay.get('mund',[]):
        d=np.hypot((X-x)/rx,(Y-y)/ry); w=sm(1.0,.35,d)*MUND[stufe]*.62*np.maximum(m,lay.get('mundm',0))
        o+=(np.array((58,40,58),np.float32)*(.5+.6*L/140)[...,None]-o)*w[...,None]
    if stufe>=4:
        for (x,y,rx,ry) in lay.get('wange',[]): o*=1-(sm(1.,.2,np.hypot((X-x)/rx,(Y-y)/ry))*m*(.20 if stufe==4 else .32))[...,None]
    # 3. Adern: dunkelblau, tiefer liegend mit weichem Hof
    if ADER[stufe] and lay.get('adern'):
        kern,hof=adern(seed,lay['adern'],S*lay.get('strich',1),lay.get('laenge',150),stufe,hoehe=H,breite=W)
        hf=np.clip(hof*1.5,0,1)*m*ADER[stufe]*.55; o+=(np.array((52,56,112),np.float32)*(.55+.5*L/150)[...,None]-o)*hf[...,None]
        kn=kern*m*ADER[stufe]*(.62 if stufe<4 else .82); o+=(np.array((26,24,62),np.float32)-o)*kn[...,None]
    # 4. Risse und Narben
    if RISS[stufe] and lay.get('risse'):
        k,h=risse(seed,lay['risse'],S*lay.get('strich',1),stufe,H,W)
        o+=(np.array((120,34,40),np.float32)*(.5+.4*L/150)[...,None]-o)*(np.clip(h*1.7,0,1)*m*RISS[stufe]*.6)[...,None]
        hl=np.roll(k,(-2,-1),(0,1)); o+=(255-o)*(np.clip(hl-k,0,1)*m*.18*RISS[stufe])[...,None]
        o+=(np.array((38,8,14),np.float32)-o)*(k*m*(.6+.35*RISS[stufe]))[...,None]
    # 5. Augen
    for (x,y,r0) in iris:
        d=np.hypot(X-x,Y-y)/r0; w=np.degrees(np.arctan2(Y-y,X-x)); au,mi,inn=(np.array(c,np.float32) for c in IRIS[stufe])
        faser=.82+.18*np.sin(np.radians(w)*23+2.2*np.sin(np.radians(w)*7)+d*5)
        c=mi+(au-mi)*sm(.50,.86,d)[...,None]+(inn-mi)*sm(.60,.36,d)[...,None]
        c=c*faser[...,None]*(1-.75*sm(.84,1.0,d))[...,None]
        pup=lay.get('pupille',.33); c=c*sm(pup-.05,pup+.07,d)[...,None]
        w2=sm(1.05,.94,d)[...,None]; hell=(sm(195,235,L)*sm(.8,.6,d)*lay.get('spiegel',1))[...,None]
        o=o+(c*(1-hell)+235*hell-o)*w2
        g+=c*w2*GLUT[stufe]
        # Augapfel: ab Stufe 3 blutunterlaufen
        if stufe>=3:
            q=sm(1.0,1.1,d)*sm(2.6,2.0,d)*(stufe-2)/3*augen; o+=(o*np.array((1.02,.66,.62),np.float32)-o)*q[...,None]
            r=random.Random(seed+int(y)); im=Image.new('L',(W,H)); dr=ImageDraw.Draw(im)
            for _ in range(5*stufe):
                a0=r.uniform(0,6.283); p=2.5*r0; px,py=x+math.cos(a0)*p,y+math.sin(a0)*p
                for _ in range(9):
                    a0+=r.gauss(0,.35); p-=r0*.14; nx,ny=x+math.cos(a0+0)*p,y+math.sin(a0)*p; dr.line((px*S,py*S,nx*S,ny*S),fill=200); px,py=nx,ny
                    a0-=0
            k=np.asarray(im.filter(ImageFilter.GaussianBlur(.7)),np.float32)/255*augen*sm(1.05,1.2,d)*(stufe-1)/4
            o+=(np.array((120,18,16),np.float32)-o)*k[...,None]
    return np.clip(o,0,255),np.clip(g,0,255)
