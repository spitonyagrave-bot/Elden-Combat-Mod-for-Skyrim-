# farben.py ZIELORDNER KARTE.bsp...: flat stand-in textures (colour by name) for the test game
import struct,sys,os,colorsys,zlib
from PIL import Image
for m in sys.argv[2:]:
    d=open(m,'rb').read(); a,n=struct.unpack('<ii',d[16:24])
    for i in range(n//72):
        s=d[a+72*i:a+72*i+64].split(b'\0')[0].decode('latin-1')
        if s.startswith(('*','noshader')) or 'system' in s or '..' in s or s.startswith('/'): continue
        h=zlib.crc32(s.encode())%1000/1000; l=s.lower()
        c=(255,130,20) if 'door' in l or 'gate' in l else (120,170,255) if any(w in l for w in('book','holocron','glow','light','archive_l')) else tuple(int(255*x) for x in colorsys.hsv_to_rgb(h,0.35,0.75))
        im=Image.new('RGB',(64,64),c)
        for k in range(64): im.putpixel((k,0),tuple(x//2 for x in c)); im.putpixel((0,k),tuple(x//2 for x in c))
        p=os.path.join(sys.argv[1],s+'.jpg'); os.makedirs(os.path.dirname(p),exist_ok=True); im.save(p)
