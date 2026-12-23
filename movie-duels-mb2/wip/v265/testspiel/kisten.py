import struct,os,sys
def md3(w,h):
    v=[(x*w,y*w,z*h) for x in(-.5,.5) for y in(-.5,.5) for z in(0,1)]
    q=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    vs=[];st=[];tr=[]
    for f in q:
        b=len(vs); vs+=[v[i] for i in f]; st+=[(0,0),(0,1),(1,1),(1,0)]; tr+=[(b,b+1,b+2),(b,b+2,b+3),(b,b+2,b+1),(b,b+3,b+2)]
    sh=b'models/map_objects/ow/bactatank'.ljust(64,b'\0')+struct.pack('<i',0)
    t=b''.join(struct.pack('<3i',*a) for a in tr); s=b''.join(struct.pack('<2f',*a) for a in st); x=b''.join(struct.pack('<4h',*[int(c*64) for c in a],0) for a in vs)
    H=108; oT=H; oSh=oT+len(t); oS=oSh+len(sh); oX=oS+len(s); oE=oX+len(x)
    surf=b'IDP3'+b'box'.ljust(64,b'\0')+struct.pack('<10i',0,1,1,len(vs),len(tr),oT,oSh,oS,oX,oE)+t+sh+s+x
    fr=struct.pack('<10f',-w/2,-w/2,0,w/2,w/2,h,0,0,0,w)+b'f'.ljust(16,b'\0')
    HH=108; oF=HH;oTg=oF+len(fr);oSu=oTg;oEn=oSu+len(surf)
    return b'IDP3'+struct.pack('<i',15)+b'm'.ljust(64,b'\0')+struct.pack('<9i',0,1,0,1,0,oF,oTg,oSu,oEn)+fr+surf
for r in ('rmdc','rmdd'):
    for m,w,h in (('kejim/cargo_small',30,28),('kejim/weaponsrack',40,60),('kejim/sec_panel',24,40),('cairn/controlpanel',40,50),('wedge/beacon',20,60),('imp_mine/tank',40,70),('nar_shaddar/crate_xplode',32,32),('cairn/welder',30,40),('factory/bomb_new_deact',20,20)):
        p='/home/user/work/%s/MD/models/map_objects/%s.md3'%(r,m); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(md3(w,h))
