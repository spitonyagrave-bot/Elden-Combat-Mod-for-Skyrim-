import sys, io, zipfile, os
from PIL import Image
IMG=('.tga','.png','.jpg','.jpeg','.bmp','.dds')
bad=[];n=0
def p2(v): return v>0 and v&(v-1)==0
def chk(name,data):
    global n
    low=name.lower()
    if low.endswith(IMG):
        n+=1
        try:
            w,h=Image.open(io.BytesIO(data)).size
        except Exception as e:
            bad.append((name,'unlesbar '+str(e)));return
        if not(p2(w) and p2(h)): bad.append((name,f'{w}x{h}'))
    elif low.endswith(('.zip','.pk3')):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for i in z.namelist():
                if not i.endswith('/'): chk(name+'!'+i,z.read(i))
for a in sys.argv[1:]:
    if os.path.isdir(a):
        for r,_,fs in os.walk(a):
            for f in fs: p=os.path.join(r,f); chk(p,open(p,'rb').read())
    else: chk(a,open(a,'rb').read())
print('Bilder geprueft:',n,'Fehler:',len(bad))
for b in bad: print('NICHT ZWEIERPOTENZ:',*b)
sys.exit(1 if bad else 0)
