# v2.79 Laeufe und Visiere als MD3 (Lauf laengs -Y, oben +Z, 1/64 Einheit), Textur und Shader. aufsatz.py ZIEL
# Laufteile: Ursprung an der Muendung. Visiere: Ursprung am Fuss, Mitte der Oeffnung auf Z 1.35 (OWAU_AUGE in cg_ego.inc)
import math,os,struct,sys,random
from PIL import Image,ImageDraw,ImageFilter
Z=sys.argv[1]; D=f'{Z}/models/ow/aufsatz'; os.makedirs(D,exist_ok=True); os.makedirs(f'{Z}/shaders',exist_ok=True)
FELD={'dunkel':(0,0),'hell':(.5,0),'gummi':(0,.5),'schwarz':(.5,.5)}   # vier Felder in metall.tga
class Netz:
    def __init__(s): s.t={'metall':([],[]),'punkt':([],[])}
    def flaeche(s,p,n,uv,sh='metall'):
        v,t=s.t[sh]; b=len(v)
        v+=[(a,m,u) for a,m,u in zip(p,n,uv)]; t+=[(b,b+i,b+i+1) for i in range(1,len(p)-1)]
    def uv(s,f,a,b): x,y=FELD[f]; return (x+.02+.46*(a%1.0001),y+.02+.46*(b%1.0001))
    def dreh(s,prof,f='dunkel',seg=14,z=0,x=0,yv=0):   # prof: (y, Radius, Feld|None) entlang der Laufachse
        for (y0,r0,*_),(y1,r1,*g) in zip(prof,prof[1:]):
            q=g[0] if g else f
            hy=r0-r1; ly=y0-y1; L=math.hypot(hy,ly) or 1
            for i in range(seg):
                a0,a1=[2*math.pi*k/seg for k in(i,i+1)]; c=lambda a,r,y:(x+math.cos(a)*r,yv+y,z+math.sin(a)*r)
                nn=lambda a:(math.cos(a)*ly/L,-hy/L if ly>=0 else hy/L,math.sin(a)*ly/L)
                s.flaeche([c(a0,r0,y0),c(a1,r0,y0),c(a1,r1,y1),c(a0,r1,y1)],[nn(a0),nn(a1),nn(a1),nn(a0)],[s.uv(q,i/seg,abs(y0)*.18),s.uv(q,(i+1)/seg,abs(y0)*.18),s.uv(q,(i+1)/seg,abs(y1)*.18),s.uv(q,i/seg,abs(y1)*.18)])
    def kasten(s,x0,x1,y0,y1,z0,z1,f='dunkel',sh='metall'):
        P=lambda a,b,c:((x0,x1)[a],(y0,y1)[b],(z0,z1)[c])
        for n,e in(((-1,0,0),[(0,0,0),(0,1,0),(0,1,1),(0,0,1)]),((1,0,0),[(1,0,0),(1,1,0),(1,1,1),(1,0,1)]),((0,-1,0),[(0,0,0),(1,0,0),(1,0,1),(0,0,1)]),((0,1,0),[(0,1,0),(1,1,0),(1,1,1),(0,1,1)]),((0,0,-1),[(0,0,0),(1,0,0),(1,1,0),(0,1,0)]),((0,0,1),[(0,0,1),(1,0,1),(1,1,1),(0,1,1)])):
            s.flaeche([P(*k) for k in e],[n]*4,[s.uv(f,.05,.05),s.uv(f,.9,.05),s.uv(f,.9,.6),s.uv(f,.05,.6)],sh)
    def schreib(s,name):
        fl=b'';nf=0;alle=[]
        for sh,(v,t) in s.t.items():
            if not v: continue
            assert len(v)<1000 and len(t)<2000,(name,len(v),len(t))
            alle+=[p for p,_,_ in v]; nf+=1
            def nrm(n):
                l=math.sqrt(sum(c*c for c in n)) or 1; x,y,z=[c/l for c in n]
                return (int(math.atan2(y,x)*255/(2*math.pi))&255)<<8|(int(math.acos(max(-1,min(1,z)))*255/(2*math.pi))&255)
            T=b''.join(struct.pack('<3i',*a) for a in t); S=('models/ow/aufsatz/'+sh).encode().ljust(64,b'\0')+struct.pack('<i',0)
            U=b''.join(struct.pack('<2f',*u) for _,_,u in v); X=b''.join(struct.pack('<3hH',*[round(c*64) for c in p],nrm(n)) for p,n,_ in v)
            o=108; oS=o+len(T); oU=oS+len(S); oX=oU+len(U)
            fl+=b'IDP3'+sh.encode().ljust(64,b'\0')+struct.pack('<10i',0,1,1,len(v),len(t),o,oS,oU,oX,oX+len(X))+T+S+U+X
        lo=[min(p[i] for p in alle) for i in range(3)]; hi=[max(p[i] for p in alle) for i in range(3)]
        fr=struct.pack('<10f',*lo,*hi,0,0,0,max(math.dist((0,0,0),p) for p in alle))+b'f'.ljust(16,b'\0')
        open(f'{D}/{name}.md3','wb').write(b'IDP3'+struct.pack('<i',15)+f'models/ow/aufsatz/{name}.md3'.encode().ljust(64,b'\0')+struct.pack('<9i',0,1,0,nf,0,108,164,164,164+len(fl))+fr+fl)
        print(name,sum(len(v) for v,_ in s.t.values()),'Punkte',[round(a,1) for a in lo+hi])
n=Netz() # Schalldaempfer
n.dreh([(.5,.42),(.2,.42),(.2,.78,'hell'),(-.3,.78,'hell'),(-.3,.7),(-4.9,.7,'gummi'),(-4.9,.78,'hell'),(-5.3,.78,'hell'),(-5.4,.62,'hell'),(-5.4,.28,'dunkel'),(-4.6,.26,'schwarz'),(-4.6,.01,'schwarz')]); n.schreib('daempfer')
n=Netz() # Muendungsbremse
n.dreh([(.35,.4),(.2,.62,'hell'),(-.1,.62),(-1.7,.62),(-1.85,.5,'hell'),(-1.85,.26,'hell'),(-1.2,.24,'schwarz'),(-1.2,.01,'schwarz')])
for y in(-.45,-.95,-1.4):
    for x in(-1,1): n.kasten(min(x*.5,x*.66),max(x*.5,x*.66),y-.13,y+.13,-.28,.28,'schwarz')
    n.kasten(-.25,.25,y-.13,y+.13,.5,.65,'schwarz')
n.schreib('bremse')
n=Netz() # langer Lauf
n.dreh([(.4,.45),(.1,.55,'hell'),(-.5,.55,'hell'),(-.6,.34),(-5.2,.32),(-5.2,.45,'hell'),(-5.7,.45,'hell'),(-5.7,.2,'hell'),(-5.0,.18,'schwarz'),(-5.0,.01,'schwarz')])
n.kasten(-.06,.06,-5.6,-5.25,.4,.95,'hell'); n.schreib('langlauf')
n=Netz() # Kuehlrippen
p=[(.3,.4),(0,.4)]
for i in range(5): y=-.2-i*.7; p+=[(y,.34),(y,.72,'hell'),(y-.2,.72,'hell'),(y-.2,.34,'dunkel')]
n.dreh(p+[(-3.9,.34),(-3.9,.5,'hell'),(-4.2,.5,'hell'),(-4.2,.22,'hell'),(-3.6,.2,'schwarz'),(-3.6,.01,'schwarz')],seg=9); n.schreib('rippen')
A=1.35
def sockel(): n.kasten(-.28,.28,-.7,.7,-.9,0,'gummi')   # reicht in die Waffe hinein, falls die Oberkante dort tiefer liegt
n=Netz() # Reflexvisier: offener Rahmen, roter Punkt
n.kasten(-.5,.5,-1.1,1.0,-.1,.35,'gummi'); n.kasten(-.62,.62,-.35,.35,.05,.42,'hell')
for x in(-1,1): n.kasten(min(x*.78,x*.92),max(x*.78,x*.92),-.55,.3,.35,2.3)
n.kasten(-.92,.92,-.55,.3,2.2,2.36); n.kasten(-.92,.92,-.55,.3,.35,.5,'dunkel'); n.kasten(.92,1.1,-.35,.1,1.0,1.4,'hell')
n.kasten(-.035,.035,-.42,-.4,A-.035,A+.035,sh='punkt'); sockel(); n.schreib('reflex')
n=Netz() # Zielfernrohr: hohles Rohr, Fadenkreuz
n.dreh([(2.3,.72,'hell'),(2.3,.86,'hell'),(1.7,.86,'gummi'),(1.4,.74),(-1.5,.74),(-1.9,.95,'dunkel'),(-2.7,.95),(-2.7,.8,'hell'),(-1.9,.74,'schwarz'),(2.3,.72,'schwarz')],z=A,seg=16)
for y in(-.9,.8): n.kasten(-.4,.4,y-.25,y+.25,-.1,.68,'hell')
n.dreh([(.35,.3),(.35,.0)],z=A+.8,seg=8); n.kasten(-.22,.22,-.22,.22,A+.7,A+1.1,'hell'); n.kasten(.7,1.05,-.2,.2,A-.2,A+.2,'hell')
n.kasten(-.72,.72,-1.62,-1.6,A-.012,A+.012,'schwarz'); n.kasten(-.012,.012,-1.62,-1.6,A-.72,A+.72,'schwarz'); sockel(); n.schreib('fernrohr')
n=Netz() # Kasten: umgebautes Fernglas, Waermebild
n.kasten(-.5,.5,-1.0,1.2,-.1,.4,'gummi')
for x in(-1,1): n.kasten(min(x*1.0,x*1.25),max(x*1.0,x*1.25),-1.7,1.3,.4,2.3)
n.kasten(-1.25,1.25,-1.7,1.3,2.15,2.4); n.kasten(-1.25,1.25,-1.7,1.3,.35,.55); n.kasten(-1.35,1.35,-1.95,-1.6,.3,.55,'hell'); n.kasten(-1.35,1.35,-1.95,-1.6,2.15,2.45,'hell')
n.kasten(1.25,1.75,-1.0,.6,.8,1.9,'gummi'); n.kasten(-1.42,-1.25,-.6,.4,1.0,1.7,'hell'); n.kasten(1.42,1.58,-1.04,-1.0,1.3,1.45,sh='punkt')
n.kasten(-.04,.04,-1.5,-1.48,A-.04,A+.04,sh='punkt'); sockel(); n.schreib('kasten')
random.seed(279); W=128; im=Image.new('RGB',(W,W))
for (fx,fy),c in(((0,0),58),((64,0),118),((0,64),34),((64,64),7)):
    t=Image.new('L',(64,64)); px=t.load()
    for y in range(64):
        zug=random.gauss(0,3 if c>40 else 1)
        for x in range(64): px[x,y]=max(0,min(255,int(c+zug+random.gauss(0,4 if c>10 else 1))))
    d=ImageDraw.Draw(t)
    for _ in range(26 if c>40 else 5): x,y=random.randrange(64),random.randrange(64); l=random.randrange(2,14); d.line((x,y,x+l,y+random.randrange(-1,2)),fill=min(255,int(c*random.uniform(1.25,1.7))))
    t=t.filter(ImageFilter.GaussianBlur(.5)); im.paste(Image.merge('RGB',(t,t.point(lambda v:int(v*1.01)),t.point(lambda v:min(255,int(v*1.06))))),(fx,fy))
im.save(f'{D}/metall.tga')
open(f'{Z}/shaders/ow_v279.shader','w',newline='\n').write('''// v2.79 what sits on barrel and rail (tools/aufsatz.py)
models/ow/aufsatz/metall
{
	cull disable
	{
		map models/ow/aufsatz/metall.tga
		rgbGen lightingDiffuse
	}
	{
		map models/ow/aufsatz/metall.tga
		blendFunc GL_SRC_ALPHA GL_ONE
		rgbGen lightingDiffuse
		alphaGen lightingSpecular
	}
}

models/ow/aufsatz/punkt
{
	cull disable
	{
		map $whiteimage
		rgbGen const ( 1.0 0.16 0.1 )
	}
}
''')
# Bilder fuer das Fenster: Koerperteile, weiss auf durchsichtig, wie die anderen wb_-Bilder
G=f'{Z}/gfx/ow'; os.makedirs(G,exist_ok=True); S=8
def bild(name,f):
    i=Image.new('L',(64*S,64*S),0); d=ImageDraw.Draw(i); q=lambda *p:[(x*S,y*S) for x,y in p]; f(d,q); a=i.resize((64,64),Image.LANCZOS)
    w=Image.new('L',(64,64),255); Image.merge('RGBA',(w,w,w,a)).save(f'{G}/{name}.tga')
def poly(d,q,p,v=255): d.polygon(q(*p),fill=v)
def sp(p): return [(64-x,y) for x,y in p]
def kopf(d,q): poly(d,q,[(18,14),(26,6),(38,6),(46,14),(48,34),(42,56),(22,56),(16,34)]); poly(d,q,[(20,26),(44,26),(43,33),(35,36),(35,50),(29,50),(29,36),(21,33)],0)
def schulter(d,q):
    for m in(lambda p:p,sp): poly(d,q,m([(4,34),(8,20),(20,12),(29,16),(27,30),(18,40),(6,42)])); d.line(q(*m([(9,31),(24,22)])),fill=0,width=2*S)
    poly(d,q,[(30,20),(34,20),(34,44),(30,44)],150)
def torso(d,q): poly(d,q,[(16,8),(26,12),(38,12),(48,8),(54,20),(48,30),(46,56),(18,56),(16,30),(10,20)]); d.line(q((32,14),(32,55)),fill=0,width=2*S); d.line(q((18,34),(46,34)),fill=0,width=2*S); d.line(q((20,45),(44,45)),fill=0,width=S)
def arme(d,q): poly(d,q,[(20,4),(44,4),(42,34),(22,34)]); poly(d,q,[(22,38),(42,38),(44,50),(38,60),(24,60),(18,50)]); d.line(q((26,10),(27,28)),fill=0,width=2*S); d.line(q((30,48),(30,60)),fill=0,width=S); d.line(q((35,48),(35,60)),fill=0,width=S)
def beine(d,q):
    for m in(lambda p:p,sp): poly(d,q,m([(14,4),(30,4),(29,30),(18,30)])); poly(d,q,m([(18,33),(29,33),(28,50),(30,60),(10,60),(18,50)]))
def umhang(d,q): poly(d,q,[(24,6),(40,6),(46,14),(56,58),(44,54),(38,59),(32,54),(26,59),(20,54),(8,58),(18,14)]); d.line(q((26,16),(21,52)),fill=0,width=S); d.line(q((38,16),(43,52)),fill=0,width=S); d.ellipse([28*S,8*S,36*S,16*S],fill=0)
for n_,f in(('kopf',kopf),('schulter',schulter),('torso',torso),('arme',arme),('beine',beine),('umhang',umhang)): bild('rt_'+n_,f)
