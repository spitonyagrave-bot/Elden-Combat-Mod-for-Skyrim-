import sys; sys.path.insert(0,'/tmp/z')
import numpy as np, os, json, colorsys
from PIL import Image
D='/tmp/ah/x/models/players/alien_heads/'; KH='/tmp/kub/x/models/players/alien_heads/'; K='/tmp/kub/x/models/players/alien_merc/'
OUT='/tmp/z/pk3/'; T=OUT+'models/players/ow_z/'
def hsv(im): return np.asarray(im.convert('HSV')).astype(np.int16)
def tone(im,h=None,sm=1,sa=0,vm=1):
    """recolours the skin only: pixels near the dominant hue (or nearly grey ones); eyes and mouths keep their colour"""
    a=hsv(im); H,S,V=a[...,0],a[...,1],a[...,2]
    w=S.astype(float)*(V>40); hist=np.bincount(H.ravel(),w.ravel(),256); hist=np.convolve(np.r_[hist[-8:],hist,hist[:8]],np.ones(17),'valid'); dom=int(hist.argmax())
    d=np.abs((H-dom+128)%256-128); m=np.clip((34-d)/12.,0,1); m=np.maximum(m,np.clip((50-S)/20.,0,1))
    if h is not None:
        t=round(h*256/360); rel=(H-dom+128)%256-128; nh=(t+np.where(d<34,rel*.6,0))%256
    else: nh=H
    n=np.stack([nh,np.clip(S*sm+sa,0,255),np.clip(V*vm,0,255)],-1).astype(np.uint8)
    n=np.asarray(Image.fromarray(n,'HSV').convert('RGB')).astype(np.float32); o=np.asarray(im.convert('RGB')).astype(np.float32); m=m[...,None]
    return Image.fromarray((o*(1-m)+n*m).round().astype(np.uint8))
def entpink(im):
    a=hsv(im).astype(np.uint8).copy(); H=a[...,0]; m=(H>205)|(H<3); a[...,0]=np.where(m,17,H); a[...,1]=np.where(m,(a[...,1]*.7).astype(np.uint8),a[...,1]); return Image.fromarray(a,'HSV').convert('RGB')
def cloth(im,rgb,gain=1.0):
    g=np.asarray(im.convert('L')).astype(np.float32); med=np.median(g[g>12]); g=np.clip(g/med,0,3)**.85
    c=np.array(rgb,np.float32); c=(c*.72+c.mean()*.28)*.78; c=c[None,None]; return Image.fromarray(np.clip(g[...,None]*c*gain,0,255).astype(np.uint8))
SPEC={ # file, tones 1..4 (h, sat*, sat+, val*)
 'aqualish':('Aqualishb.png',[(None,1,0,1),(26,.9,60,1.35),(120,.8,35,1.3),(None,.6,0,1.9)]),
 'bith':('bithb.png',[(30,.6,0,1),(38,.55,0,1.08),(75,.5,0,.95),(22,1.05,0,.8)]),
 'trandoshan':('bosskheadb.png',[(None,1,0,1),(95,.9,0,1),(20,1,15,1),(42,.75,0,1.35)]),
 'duros':('durosb.png',[(None,1,0,1),(208,1,20,1),(125,.75,0,.95),(200,.35,0,.85)]),
 'advozse':('Gruumpyb.png',[(None,1,0,1),(24,.8,0,.75),(34,.5,0,.85),(20,1,0,.6)]),
 'morseerian':('nabrunb.png',[(None,1,0,1),(100,.8,20,1.05),(205,.55,10,1),(8,1,25,.95)]),
 'snivvian':('Sniv.png',[(None,1,0,1),(30,.6,0,1.25),(24,.3,0,.9),(16,1,0,.68)]),
 'talz':('Talz.png',[(38,.6,10,1),(38,1,45,.97),(None,1,0,.62),(24,1,75,.7)]),
 'arcona':('triheadb.png',[(None,1,0,1),(80,.7,0,1.05),(None,.5,0,.7),(10,1.1,10,1.15)]),
 'kubaz':('kubaz_brown.jpg',[(None,1,0,1),(100,.6,0,.95),(215,.45,0,.9),(20,1,10,.7)])}
CL={'sand':(150,126,92),'ocker':(148,98,40),'oliv':(86,88,52),'wein':(104,30,36),'nacht':(36,46,84),'petrol':(28,84,88),'rost':(130,62,34),'violett':(80,46,98),'creme':(182,170,146),'grau':(92,94,98),'braun':(78,56,40),'schwarz':(40,40,44),'gold':(170,132,52)}
if __name__=='__main__':
    os.makedirs(T,exist_ok=True)
    for k,(f,tn) in SPEC.items():
        im=Image.open((KH if k=='kubaz' else D)+f).convert('RGB').resize((1024,1024),Image.LANCZOS)
        for i,t in enumerate(tn): entpink(tone(im,*t)).save(f'{T}{k}{i+1}.jpg',quality=90,subsampling=0)
    Image.open(D+'Nabrunpipe.png').convert('RGB').resize((256,256),Image.LANCZOS).save(T+'nabrunpipe.jpg',quality=90)
    a=Image.open(D+'Snivhair.png'); print('hair',a.mode,np.asarray(a)[...,3].min()); a.convert('RGBA').resize((512,512),Image.LANCZOS).save(T+'snivhair.png')
    for n,c in CL.items():
        for part,f,g in(('jacke','kub_torso_brown.jpg',1),('hose','kub_legs_brown.jpg',.8),('umhang','kub_cape.jpg',.8),('kapuze','kub_nohood.jpg',.8)):
            im=Image.open(K+f).convert('RGB'); 
            if part=='jacke': im=im.resize((1024,512))
            cloth(im,c,g).save(f'{T}{part}_{n}.jpg',quality=88)
    for f in('boots_hips','hand','things','holster_gun','interface'):
        im=Image.open(K+f+'.jpg').convert('RGB'); w,h=im.size; print(f,w,h); 
        if max(w,h)>512: im=im.resize((512,512*h//w),Image.LANCZOS)
        im.save(T+f+'.jpg',quality=90)
        if f in('boots_hips','hand','things'): cloth(im,(92,66,44)).save(T+f+'_leder.jpg',quality=88)
