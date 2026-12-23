# contact sheet: python3 blatt.py DIR OUT name...
import sys; from PIL import Image, ImageDraw
d,o,L=sys.argv[1],sys.argv[2],sys.argv[3:]; n=7; s=Image.new('RGB',(n*280,((len(L)+n-1)//n)*290)); dr=ImageDraw.Draw(s)
for i,k in enumerate(L):
    im=Image.open(f'{d}/{k}.tga'); im=im.convert('RGB'); im.thumbnail((274,270)); s.paste(im,(i%n*280,i//n*290)); dr.text((i%n*280+4,i//n*290+272),k,fill=(255,255,0))
s.save(o)
