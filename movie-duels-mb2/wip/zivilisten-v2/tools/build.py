import sys,shutil; sys.path.insert(0,'/tmp/z')
from mk import *; from bake import *
A='/tmp/ah/x/models/players/alien_heads/model.glm'
for d in('ow_z_a',): os.makedirs(OUT+'models/players/'+d,exist_ok=True)
for d in('shaders','ext_data/npcs'): os.makedirs(OUT+d,exist_ok=True)
import keldor
ga=Glm('/tmp/z/ow_z_merc.glm'); keldor.setzen(ga); keldor.texturen(); save(ga,OUT+'models/players/ow_z_a/model.glm','models/players/ow_z_a/model')
if os.path.exists(T+'snivhair.png'): Image.open(T+'snivhair.png').convert('RGB').save(T+'snivhair.jpg',quality=90); os.remove(T+'snivhair.png')
Zp='models/players/ow_z/'; WQ='models/players/weequay/'
SH={}  # tinted shaders over base game textures
def tint(name,base,rgb,mix=.75,gain=1.0):
    c=np.array(rgb,float); c=c/c.mean()*.5*gain; c=np.clip(.5*(1-mix)*gain+c*mix,.04,1); SH[name]=(base,c.round(3)); return Zp+name
HEAD={'aqualish':'aqualish','bith':'bith','trandoshan':'bossk','duros':'duros','keldor':'gotal2','advozse':'gruumpy','morseerian':'nabrun','snivvian':'snaggle','talz':'talz','arcona':'trihead'}
NAMEN={'aqualish':'Aqualish','bith':'Bith','trandoshan':'Trandoshaner','duros':'Duros','keldor':'Kel Dor','advozse':'Advozse','morseerian':'Morseerianer','snivvian':'Snivvianer','talz':'Talz','arcona':'Arcona','kubaz':'Kubaz'}
# jacket, trousers per species: plain | traveller (jacket, trousers, cape) | worker (jacket, legs) | wealthy (jacket, trousers, cape) | merc | thug
W={'aqualish':[('sand','braun'),('braun','grau','oliv'),('rost','braun'),('wein','schwarz','wein'),('oliv','schwarz'),'rost'],
 'bith':[('creme','grau'),('grau','braun','sand'),('petrol','grau'),('petrol','schwarz','sand'),('grau','schwarz'),'wein'],
 'trandoshan':[('ocker','braun'),('oliv','braun','braun'),('sand','braun'),('petrol','schwarz','gold'),('rost','schwarz'),'schwarz'],
 'duros':[('petrol','grau'),('nacht','grau','grau'),('ocker','grau'),('creme','nacht','nacht'),('nacht','schwarz'),'braun'],
 'keldor':[('rost','braun'),('sand','braun','rost'),('oliv','braun'),('nacht','schwarz','grau'),('braun','schwarz'),'oliv'],
 'advozse':[('oliv','braun'),('grau','schwarz','braun'),('braun','grau'),('gold','braun','wein'),('schwarz','grau'),'rost'],
 'morseerian':[('braun','oliv'),('ocker','braun','sand'),('grau','braun'),('petrol','grau','petrol'),('oliv','braun'),'braun'],
 'snivvian':[('nacht','braun'),('rost','sand','braun'),('sand','grau'),('wein','braun','gold'),('grau','braun'),'schwarz'],
 'talz':[('sand','sand'),('petrol','braun','grau'),('braun','braun'),('ocker','grau','creme'),('schwarz','schwarz'),'wein'],
 'arcona':[('grau','oliv'),('oliv','sand','ocker'),('rost','grau'),('gold','schwarz','schwarz'),('wein','schwarz'),'grau'],
 'kubaz':[('ocker','grau'),('sand','sand','ocker'),None,('nacht','grau','creme'),('braun','schwarz'),None]}
def headmap(sp,t,kind):
    s=HEAD.get(sp); tx=f'{Zp}{sp}{t}'
    if sp=='kubaz': return {'head_kubaz':tx,'head_goggs':tx}
    m={'head_'+s:tx,'face_'+s:tx}
    if sp=='keldor': m['mouth_gotal2']=Zp+'keldor_maske'
    if sp=='morseerian': m['nabrun_pipe']=Zp+'nabrunpipe'
    if sp=='snivvian': m['hair_snaggle']=Zp+'snivhair'
    return m
def bodyA(j,h,cape=None,hood=False,merc=False,leder=False):
    L='_leder' if leder else ''
    m={'torso':Zp+'jacke_'+j,'l_arm':Zp+'jacke_'+j,'r_arm':Zp+'jacke_'+j,'hips':Zp+'hose_'+h,'l_leg':Zp+'boots_hips'+L,'r_leg':Zp+'boots_hips'+L,'hips_belt':Zp+'boots_hips'+L}
    for n in('l_hand','r_hand','l_arm_glove','r_arm_glove'): m[n]=Zp+'hand'+L
    if cape: m['torso_cape_tlj']=Zp+'umhang_'+cape
    if hood: m['robe_hood_down']=Zp+'kapuze_'+cape
    if merc: m.update({'torso_padding':Zp+'things'+('_leder' if leder else ''),'hips_holster_empty':Zp+'holster_gun','l_arm_interface':Zp+'interface'})
    return m
def bodyB(j,h,skin,thug):
    tj=tint('wq_jacke_'+j,WQ+'torso',CL[j],.42,.95); th=tint('wq_bein_'+h,WQ+'l_leg',CL[h],.4,.9); tr=tint(('wq_ruest_' if thug else 'wq_weste_')+j,WQ+'chest_armor',CL[j],.35,.85 if thug else 1.0)
    ac=tint('wq_zub',WQ+'accessories',(110,88,64),.5); hd=tint('hand_%d_%d_%d'%skin,'models/players/kyle/basic_hand',skin,.95,min(1.3,np.mean(skin)/110))
    m={n:tj for n in('torso','hips_torso','l_arm','r_arm','l_hand_wrist','r_hand_wrist')}
    m['torso_armor']=tr
    m.update({'torso_l_shoulder':tj,'torso_r_shoulder':tj,'hips_lowerarmor':tr})
    m.update({'hips':th,'l_leg':th,'r_leg':th,'l_hand':hd,'r_hand':hd,'hips_belt':ac})
    if thug:
        m.update({'torso_armor':tr,'hips_lowerarmor':tr})
        for n in('hips_l_packlarge','hips_l_packwide','hips_r_packsmall','hips_r_strap','hips_l_strap_off'): m[n]=ac
    else: pass
    return m
def write(g,d,name,m):
    L=[]; low={k.lower():v for k,v in m.items()}; used=set()
    for h in g.h:
        n=h['name']; l=n.lower()
        if n.startswith('*') or l in('stupidtriangle_off','hips_off','torso_off','head_off'): continue
        if '_cap_' in l: 
            if l not in used: L.append(n+',models/players/stormtrooper/caps.tga')
        else: L.append(n+','+low.pop(l,'*off'))
        used.add(l)
    assert not low,(name,low)
    open(f'{OUT}models/players/{d}/model_{name}.skin','w',newline='\n').write('\n'.join(L)+'\n'); return len(L)
FIG=[]  # npc, model, skin, map
def skincol(sp,t):
    im=np.asarray(Image.open(f'{T}{sp}{t}.jpg').resize((64,64))).reshape(-1,3).astype(int); im=im[im.sum(1)>90]; return tuple(int(x) for x in np.median(im,0)//8*8)
ARB=[('sand','braun'),('grau','oliv'),('oliv','sand'),('braun','grau'),('ocker','braun'),('petrol','grau'),('rost','grau'),('creme','braun'),('nacht','sand'),('sand','grau'),('grau','braun')]
for q,(sp,w) in enumerate(W.items()):
    for i in range(5):
        suf='1234s'[i]; t=[1,2,3,4,2][i]
        if i==0: m=bodyA(*w[0])
        elif i==1: m=bodyA(*w[1],hood=True,leder=True)
        elif i==2: m=bodyA(*ARB[q],leder=True); m['l_arm_interface']=Zp+'interface'
        elif i==3: m=bodyA(*w[3])
        else: m=bodyA(*w[4],merc=True,leder=len(FIG)%2==0)
        m.update(headmap(sp,t,'a')); n=write(ga,'ow_z_a',f'{sp}_{suf}',m); assert n<=120,n
        FIG.append((f'ow_z_{sp}_{suf}','ow_z_a',f'{sp}_{suf}',m,sp,suf))
s='// Zivilisten-Pack: Grundspiel-Kleidung eingefaerbt (0.5 = unveraendert)\n'
for n,(b,c) in SH.items():
    s+=f'{Zp}{n}\n{{\n\t{{\n\t\tmap {b}\n\t\trgbGen lightingDiffuse\n\t}}\n\t{{\n\t\tmap $whiteimage\n\t\tblendFunc GL_DST_COLOR GL_SRC_COLOR\n\t\trgbGen const ( {c[0]} {c[1]} {c[2]} )\n\t}}\n}}\n\n'
for n in('umhang','kapuze'):
    for c in CL: s+=f'{Zp}{n}_{c}\n{{\n\tcull twosided\n\t{{\n\t\tmap {Zp}{n}_{c}\n\t\trgbGen lightingDiffuse\n\t}}\n}}\n\n'
open(OUT+'shaders/ow_zivil.shader','w',newline='\n').write(s)
import pickle; pickle.dump((FIG,SH),open('/tmp/z/fig.pkl','wb')); print(len(FIG),len(SH))
