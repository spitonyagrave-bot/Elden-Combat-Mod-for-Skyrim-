import math
# Punkte in 1024er-Koordinaten der jeweiligen Textur
def gesicht(al,ar,m,iris,r=28,**k):
    """al/ar: Augenhoehlen links/rechts im Bild, m: Mund"""
    (lx,ly),(rx,ry),(mx,my)=al,ar,m; e=rx-lx; u=e/138; p=math.pi
    L=dict(iris=[(x,y,r) for x,y in iris],
      augenfeld=k.get('feld',[(790,0,1024,360)]),
      hoehle=[(lx,ly+4*u,66*u,54*u),(rx,ry+4*u,66*u,54*u)], mund=[(mx,my,66*u,34*u)],
      wange=[(lx-20*u,(ly+my)/2+18*u,46*u,58*u),(rx+20*u,(ry+my)/2+18*u,46*u,58*u)], laenge=130*u)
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
