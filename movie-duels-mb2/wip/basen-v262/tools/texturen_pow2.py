import zipfile,io,sys,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
p2=lambda n:n&(n-1)==0
for f in sys.argv[2:]:
    z=zipfile.ZipFile(f)
    for n in z.namelist():
        if n.lower().endswith(('.jpg','.tga','.png','.jpeg')):
            try: im=Image.open(io.BytesIO(z.read(n)))
            except Exception as e: print('?',f,n,e); continue
            w,h=im.size
            if not(p2(w) and p2(h)):
                nw=max(1,1<<round(__import__('math').log2(w))); nh=1<<round(__import__('math').log2(h)); print(f,n,(w,h),im.mode,'->',nw,nh)
                if n.startswith(('levelshots','/','..')) or '..' in n: pass
                im.load(); im=im.resize((nw,nh),Image.LANCZOS); o=os.path.join(sys.argv[1],n); assert os.path.realpath(o).startswith(os.path.realpath(sys.argv[1])); os.makedirs(os.path.dirname(o),exist_ok=True)
                im.save(o,**({'quality':92} if n.lower().endswith('jpg') else {}))
