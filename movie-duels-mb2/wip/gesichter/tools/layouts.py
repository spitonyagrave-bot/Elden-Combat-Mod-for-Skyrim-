import math
# Punkte in 1024er-Koordinaten der jeweiligen Textur
def gesicht(al,ar,m,iris,r=28,**k):
    """al/ar: Augenhoehlen links/rechts im Bild, m: Mund"""
    (lx,ly),(rx,ry),(mx,my)=al,ar,m; e=rx-lx; u=e/138; p=math.pi
    L=dict(iris=[(x,y,r) for x,y in iris],
      augenfeld=k.get('feld',[(790,0,1024,360)]),
      hoehle=[(lx,ly+4*u,66*u,54*u),(rx,ry+4*u,66*u,54*u)], mund=[(mx,my,66*u,34*u)],
      wange=[(lx-20*u,(ly+my)/2+18*u,46*u,58*u),(rx+20*u,(ry+my)/2+18*u,46*u,58*u)], laenge=130*u/k.get('strich',1), strich=k.get('strich',1), ton=k.get('ton',(.985,.955,.965)))
    A=[]
    for x,y,s in((lx,ly,-1),(rx,ry,1)):
        w=lambda g: math.radians(g) if s>0 else p-math.radians(g)
        A+=[(x+s*34*u,y-8*u,w(-28),2,2.3),(x+s*36*u,y+12*u,w(22),2,2.0),(x+s*16*u,y+30*u,w(68),3,2.0),(x+s*8*u,y-32*u,w(-74),3,1.9),
            (x-s*18*u,y+26*u,w(100),4,1.6),(x+s*30*u,y-24*u,w(-52),4,1.8)]
    A+=[(mx-40*u,my+10*u,p-.6,3,1.7),(mx+42*u,my+10*u,.6,3,1.7),(mx-18*u,my+22*u,p/2+.25,4,1.6),(mx+20*u,my+22*u,p/2-.25,4,1.6)]
    A+=k.get('adern',[]); L['adern']=A
    L['risse']=[(lx-34*u,ly+44*u,1.25,4,62*u),(rx+18*u,ry-78*u,1.9,4,70*u),(mx+34*u,my+4*u,.35,4,40*u),
                (rx+40*u,ry+34*u,1.5,5,84*u),(lx+8*u,ly-70*u,-.5,5,64*u),(mx-30*u,my+16*u,2.2,5,46*u),(mx-6*u,my-16*u,1.4,5,34*u)]+k.get('risse',[])
    return L
hals=lambda x0,x1,y,s=1: [(x0,y,-1.7,3,2.4),(x0-46,y+10,-1.75,4,2.0),(x1,y,-1.45,3,2.4),(x1+46,y+10,-1.4,4,2.0)]
HM_A=gesicht((448,669),(571,669),(510,789),[(926,100),(926,282)],29,adern=hals(330,690,960))
HM_B=gesicht((435,690),(573,690),(501,812),[(924,97),(924,281)],28,adern=hals(330,700,975))
def hand(p): return dict(adern=p,laenge=95)
_h=math.pi/2
HAND=dict(laenge=230,entf=1.0,adern=[(800,110,_h+.10,2,2.0),(860,100,_h-.05,2,2.3),(915,110,_h-.12,2,2.0),(960,150,_h,3,1.8),(840,300,_h+.2,3,1.8),(905,300,_h-.2,3,1.8),
    (560,20,_h,3,2.2),(640,30,_h+.1,3,2.2),(600,200,_h+.3,4,1.8),(680,220,_h-.1,4,1.8)],risse=[(870,240,1.3,4,90),(930,330,1.9,5,80),(820,360,1.2,5,70)])

# ---- Teil 2 ----
import random
def streu(seed,n,x0,y0,x1,y1,w=None,ab=(2,2,3,3,4),d=(1.6,2.6)):
    r=random.Random(seed); return [(r.uniform(x0,x1),r.uniform(y0,y1),(r.uniform(0,6.28) if w is None else w+r.gauss(0,.4)),r.choice(ab),r.uniform(*d)) for _ in range(n)]
def ohne_ecken(l): # Augen oben im Gesichtsbild (Frauen)
    l['augenfeld']=[(60,60,480,300),(520,60,960,310)]; return l
ZF_G=ohne_ecken(gesicht((355,548),(669,548),(515,831),[(294,177),(727,177)],74,strich=1.7))
HF_G=ohne_ecken(gesicht((355,550),(669,550),(512,829),[(294,170),(732,181)],74,strich=1.7))
TF_G=gesicht((330,405),(707,405),(512,730),[],1,strich=1.7,feld=[],ton=(.95,.965,1.))
TF_G['dunkler']=.80
TF_AUGE=dict(iris=[(433,157,98)],augenfeld=[(180,40,720,330)],pupille=.36)
_tf=dict(ton=(.95,.965,1.),dunkler=.80)
TF_KOPF=dict(_tf,strich=1.6,laenge=190,adern=streu(5,9,120,120,880,330,1.6)+streu(6,8,150,650,800,980,1.2))
TF_LEKKU=dict(_tf,strich=1.8,laenge=330,adern=streu(7,9,200,60,950,160,_h,ab=(2,2,3,3))+streu(8,9,330,350,900,800,_h,ab=(3,4,4)),risse=[(520,330,1.3,4,120),(700,620,1.8,5,130),(430,520,1.2,5,90)])
FRAUEN_HAND=dict(strich=1.5,laenge=170,adern=[(330,300,1.95,2,2.2),(395,290,1.6,2,2.4),(455,300,1.25,2,2.2),(425,60,_h,3,2.2),(360,70,_h,3,2.),(470,90,_h,4,1.9),(700,200,1.9,3,1.8),(760,260,2.1,4,1.7)],risse=[(400,420,1.4,4,110),(350,380,1.9,5,100)])
TF_HAND=dict(_tf,**FRAUEN_HAND)
ARM=dict(strich=1.6,laenge=300,adern=streu(11,7,300,60,750,300,_h)+streu(12,7,300,450,750,800,_h,ab=(3,4)),risse=[(500,500,1.4,4,130),(430,300,1.8,5,120)])
TF_ARM=dict(_tf,**ARM)
HALS_ZF=dict(strich=1.5,laenge=200,adern=[(620,960,-1.4,2,2.4),(690,980,-1.6,3,2.2),(760,980,-1.7,3,2.),(560,930,-1.2,4,2.),(700,330,.6,3,1.9)])
HALS_HF=dict(strich=1.4,laenge=170,adern=[(200,590,-1.4,2,2.4),(270,600,-1.6,3,2.2),(340,600,-1.7,3,2.),(800,250,-1.5,3,2.),(880,260,-1.6,4,2.)])
RUMPF=dict(strich=1.4,laenge=170,adern=streu(21,26,40,40,980,980))
# Rodianer: Bild 1024 x 512, grosse Facettenaugen
def rodianer(e1,e2,r,h1,h2,m):
    A=streu(31,8,40,140,340,230,_h)+streu(32,14,440,60,720,440)+streu(33,5,60,330,330,420,_h,ab=(3,4))
    return dict(iris=[(*e1,r),(*e2,r)],pupille=.16,augenfeld=[(e1[0]-70,0,e1[0]+70,135),(e2[0]-70,0,e2[0]+70,135)],hoehle=[(*h1,86,84),(*h2,86,84)],mund=[(*m,70,40)],strich=1.3,laenge=130,adern=A,
       ton=(.97,1.,.93),risse=[(190,300,1.5,4,80),(110,350,1.2,5,80),(560,150,1.1,4,130),(640,300,1.9,5,120),(260,360,1.9,5,70)])
RM_1=rodianer((66,78),(339,78),50,(125,250),(256,250),(192,470))
RM_2=rodianer((74,86),(396,86),50,(165,255),(290,255),(235,470))
RM_3=rodianer((71,116),(396,114),44,(180,262),(300,262),(240,470))
RM_HAND=dict(strich=1.4,laenge=150,adern=streu(41,14,60,80,980,900),ton=(.97,1.,.93))
KDM_H=dict(strich=1.4,laenge=110,adern=streu(45,16,40,40,700,450))

def kel_dor(e,r): return dict(schein=[(*p,*r) for p in e],strich=1.4,laenge=120,adern=streu(51,34,20,20,1000,500),ton=(1.,.97,.95),hell=.6,risse=[(150,200,1.5,4,150),(560,300,1.4,4,120),(800,330,1.8,5,120)])
KDM_1=kel_dor([(690,58)],(34,22))
KDM_2=kel_dor([(165,231),(380,231)],(52,30))
KDM_3=kel_dor([(140,256),(284,256)],(40,20))
# Bastila: halbes Gesicht, gespiegelt; Auge mit Iris unten links
BASTILA=dict(iris=[(113,936,46)],augenfeld=[(0,850,130,1024)],hoehle=[(198,300,98,82)],mund=[(20,533,130,62)],wange=[(235,430,66,80)],strich=1.25,laenge=150,ton=(.985,.955,.965),
  adern=[(262,285,-.5,2,2.4),(270,315,.35,2,2.1),(225,345,1.2,3,2.1),(205,238,-1.25,3,2.),(150,340,1.75,4,1.8),(250,255,-.95,4,1.9),(110,560,.6,3,1.9),(60,580,1.4,4,1.8),(250,800,-1.5,3,2.4),(330,810,-1.4,4,2.),(420,780,-1.6,3,2.2)],
  risse=[(240,370,1.2,4,110),(225,180,1.9,4,110),(80,545,.4,4,70),(270,340,1.5,5,140),(130,170,1.1,5,90),(60,570,1.9,5,70)])

RM_ARM=dict(strich=1.4,laenge=220,adern=streu(43,18,40,40,980,900),ton=(.97,1.,.93))
TF_RUMPF=dict(_tf,strich=1.4,laenge=180,adern=streu(23,18,40,40,980,980))
TF_G['mundm']=.8
for _l in(ZF_G,HF_G): _l['spiegel']=0

for _l in(ZF_G,HF_G): _l.update(augenform=(236,.42),dunkler=.86)
for _l in(HALS_ZF,HALS_HF,FRAUEN_HAND,ARM,RUMPF): _l['dunkler']=.86
TF_HAND['dunkler']=TF_ARM['dunkler']=.80
RUMPF['adern']=streu(21,70,40,40,980,480,ab=(2,3,3,4,4))

for _l in(RM_1,RM_2,RM_3): _l.update(pupille=.52,fein=.12,hell=.45,dunkler=.86,ton=(.95,1.,.90))
for _l in(RM_HAND,RM_ARM): _l.update(fein=.12,hell=.45,dunkler=.86,ton=(.95,1.,.90))
BASTILA.update(dunkler=.80,spiegel=0,mundm=.5,hoehle=[(198,300,128,112)])
RUMPF['adern']=streu(22,30,40,40,980,480,ab=(2,3,3,4,4)); RUMPF['laenge']=120
