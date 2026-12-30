# Mat Gaunts Kopfgeldjaeger (Dengar, IG-88, Zuckuss, 4-LOM), Noodles Kopfgeldjaeger, Kubaz -> zzz_OpenWorld_Kopfgeld.pk3. modelle.py ENTPACKT(mg bh kub) ZIEL
# Bossk und Boba bleiben draussen (Movie Duels hat eigene). IG-88: Ordner heisst ig88, Skin und Shader zeigten auf ig8t8 -> berichtigt
import os,sys,io,zipfile
from PIL import Image
Q,Z=sys.argv[1:3]; H=os.path.dirname(os.path.abspath(__file__)); d={}
for p in ('mg','bh'): # die Kubaz hat Movie Duels schon
    for r,_,fs in os.walk(f'{Q}/{p}'):
        for f in fs:
            n=os.path.relpath(os.path.join(r,f),f'{Q}/{p}').replace(os.sep,'/'); l=n.lower()
            if any(w in l for w in ('bossk','boba','bomvimdin','advozse','trandoshan','ext_data/')) and p!='bh' or l.endswith('.npc') or not l.startswith(('models/','sound/','shaders/')): continue
            b=open(os.path.join(r,f),'rb').read()
            if 'ig88' in l and l.endswith(('.skin','.shader')): b=b.replace(b'ig8t8',b'ig88')
            if '4lom' in l and l.endswith('.skin'): b=b.replace(b'textures/4lom/4lomwires',b'models/players/4lom/4lom_wires')
            if l.endswith(('.jpg','.png','.tga')):
                i=Image.open(io.BytesIO(b)); w,h=i.size
                assert not w&(w-1) and not h&(h-1),(n,w,h)
                if max(w,h)>1024: # 33 MB allein fuer IG-88
                    i=i.resize((w*1024//max(w,h),h*1024//max(w,h)),Image.LANCZOS); a=io.BytesIO(); i.save(a,'PNG',optimize=True) if l.endswith('.png') else i.convert('RGB').save(a,'JPEG',quality=93) if l.endswith('.jpg') else i.save(a,'TGA'); b=a.getvalue()
            if n in d: print('doppelt',n)
            d[n]=b
d['ext_data/npcs/ow_kopfgeld.npc']=open(H+'/../npc/ow_kopfgeld.npc','rb').read()
o=zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED)
for n in sorted(d): o.writestr(n,d[n],zipfile.ZIP_STORED if n.endswith(('.mp3','.jpg','.png')) else zipfile.ZIP_DEFLATED)
o.close(); print(len(d),os.path.getsize(Z))
for n,b in d.items():
    if n.endswith('.skin'):
        for z in b.decode('latin-1').split('\n'):
            t=z.split(',')[-1].strip().rsplit('.',1)[0]
            if t and t!='*off' and 'stormtrooper' not in t and not any(k.rsplit('.',1)[0].lower()==t.lower() for k in d): print('Textur fehlt?',n,t)
