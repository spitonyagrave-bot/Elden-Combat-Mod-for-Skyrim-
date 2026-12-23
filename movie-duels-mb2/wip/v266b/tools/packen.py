# baut zzz_OpenWorld-v2.66b.pk3 aus der von v2.66 und wip/v266b (ow_schutz.shader bleibt letzte Datei). packen.py ALT NEU
import zipfile,os,io,sys
from PIL import Image
alt,neu=sys.argv[1:3]; D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
z=zipfile.ZipFile(alt); infos=z.infolist(); assert infos[-1].filename=='shaders/ow_schutz.shader'
o=zipfile.ZipFile(neu,'w',zipfile.ZIP_DEFLATED); da=set()
for i in infos[:-1]:
    d=z.read(i); da.add(i.filename)
    if os.path.isfile(D+i.filename):
        n=open(D+i.filename,'rb').read()
        if n!=d: print('neu',i.filename,len(d),len(n)); d=n
    o.writestr(i.filename,d,zipfile.ZIP_DEFLATED if i.compress_type else 0)
for v in ('openworld','shaders'):
    for f in sorted(os.listdir(D+v)):
        n=v+'/'+f
        if n not in da: print('dazu',n); o.write(D+n,n)
o.writestr(infos[-1].filename,z.read(infos[-1])); o.close()
n=zipfile.ZipFile(neu); print(n.testzip(),len(infos),len(n.namelist()),n.namelist()[-1],os.path.getsize(neu))
schlecht=0
for x in n.namelist():
    if x.lower().endswith(('.tga','.jpg','.png')):
        w,h=Image.open(io.BytesIO(n.read(x))).size
        if w&(w-1) or h&(h-1): print('KEINE ZWEIERPOTENZ',x,w,h); schlecht+=1
print('Texturen falsch:',schlecht)
