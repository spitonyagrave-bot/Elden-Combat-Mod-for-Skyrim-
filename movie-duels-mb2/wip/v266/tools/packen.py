# baut zzz_OpenWorld-v2.66.pk3 aus der von v2.65b und den Daten in /tmp/pk/openworld (ow_schutz.shader bleibt letzte Datei)
import zipfile,os,struct,io
from PIL import Image
alt='/mnt/project-files/spieldateien/zzz_OpenWorld-v2.65b.pk3'; neu='/tmp/zzz_OpenWorld-v2.66.pk3'; D='/tmp/pk/'
z=zipfile.ZipFile(alt); infos=z.infolist(); assert infos[-1].filename=='shaders/ow_schutz.shader'
o=zipfile.ZipFile(neu,'w',zipfile.ZIP_DEFLATED); da=set()
for i in infos[:-1]:
    d=z.read(i); da.add(i.filename)
    if i.filename.startswith('openworld/') and os.path.isfile(D+i.filename):
        n=open(D+i.filename,'rb').read()
        if n!=d: print('neu',i.filename,len(d),len(n)); d=n
    o.writestr(i.filename,d,zipfile.ZIP_DEFLATED if i.compress_type else 0)
for f in sorted(os.listdir(D+'openworld')):
    n='openworld/'+f
    if n not in da and os.path.isfile(D+n): print('dazu',n); o.write(D+n,n)
o.writestr(infos[-1].filename,z.read(infos[-1])); o.close()
n=zipfile.ZipFile(neu); print(n.testzip(),len(infos),len(n.namelist()),n.namelist()[-1],os.path.getsize(neu))
def pruef(name,b):
    w,h=Image.open(io.BytesIO(b)).size
    if w&(w-1) or h&(h-1): print('KEINE ZWEIERPOTENZ',name,w,h)
for x in n.namelist():
    if x.lower().endswith(('.tga','.jpg','.png')): pruef(x,n.read(x))
for f in os.listdir('/tmp/sk34/gfx/ow/sk'): pruef(f,open('/tmp/sk34/gfx/ow/sk/'+f,'rb').read())
