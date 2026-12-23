# baut die Daten-pk3 aus einer alten und den Ordnern von wip/v267 (ow_schutz.shader bleibt letzte Datei). packen.py ALT NEU
import zipfile,os,io,sys
from PIL import Image
alt,neu=sys.argv[1:3]; D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
z=zipfile.ZipFile(alt); infos=z.infolist(); assert infos[-1].filename=='shaders/ow_schutz.shader'
eigen={}
for v in ('openworld','shaders','models','gfx','effects','textures','sound'):
    for r,_,fs in os.walk(D+v):
        for f in fs: p=os.path.join(r,f); eigen[os.path.relpath(p,D)]=open(p,'rb').read()
o=zipfile.ZipFile(neu,'w',zipfile.ZIP_DEFLATED)
for i in infos[:-1]:
    d=eigen.pop(i.filename,None)
    if d is not None: print('neu',i.filename,i.file_size,len(d))
    o.writestr(i.filename,z.read(i) if d is None else d,zipfile.ZIP_DEFLATED if i.compress_type else 0)
for n in sorted(eigen): print('dazu',n,len(eigen[n])); o.writestr(n,eigen[n])
o.writestr(infos[-1].filename,z.read(infos[-1])); o.close()
n=zipfile.ZipFile(neu); print(n.testzip(),len(infos),len(n.namelist()),n.namelist()[-1],os.path.getsize(neu))
schlecht=0
for x in n.namelist():
    if x.lower().endswith(('.tga','.jpg','.png')):
        w,h=Image.open(io.BytesIO(n.read(x))).size
        if w&(w-1) or h&(h-1): print('KEINE ZWEIERPOTENZ',x,w,h); schlecht+=1
print('Texturen falsch:',schlecht)
