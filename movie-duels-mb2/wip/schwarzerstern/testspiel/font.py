import struct
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22,layout_engine=ImageFont.Layout.BASIC)
im=Image.new('RGBA',(512,512),(255,255,255,0)); a=Image.new('L',(512,512),0); d=ImageDraw.Draw(a); g=b''; x=y=1
for c in range(256):
    ch=chr(c) if c>=32 else ' '; w=int(f.getlength(ch))+1; w=max(w,6)
    if x+w+2>511: x=1; y+=30
    if c>32: d.text((x,y),ch,font=f,fill=255)
    g+=struct.pack('<hhhhiffff',w,28,w,0,22,x/512,y/512,(x+w)/512,(y+28)/512); x+=w+2
im.putalpha(a)
for n in('ergoec','ocr_a','albertus_bold','anewhope','arialnb','aurabesh'):
    open(f'../base/fonts/{n}.fontdat','wb').write(g+struct.pack('<hhhhh',22,28,22,6,0)+b'\0\0'); im.save(f'../base/fonts/{n}.tga')
