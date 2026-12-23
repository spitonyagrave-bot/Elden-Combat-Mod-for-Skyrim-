import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
D='/tmp/w/pk3/zzz_OpenWorld-v2.62/gfx/ow/'
S=512
def save(im,n,sz):
    im=im.resize((sz,sz),Image.LANCZOS); im.save(D+n+'.tga')
# Zifferblatt
im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.ellipse((60,60,452,452),fill=(18,28,52,235))
d.pieslice((60,60,452,452),180,360,fill=(96,160,205,235))
d.rectangle((60,250,452,262),fill=(214,160,70,255))
for x,y,r in((180,330,9),(250,390,7),(330,330,10),(290,300,6),(210,400,6),(370,300,6)): d.ellipse((x-r,y-r,x+r,y+r),fill=(225,232,245,255))
d.pieslice((226,176,286,336),180,360,fill=(250,214,120,255))
d.ellipse((56,56,456,456),outline=(204,153,61,255),width=22)
save(im,'hud_tag',64)
im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.ellipse((60,60,452,452),fill=(20,16,8,255)); d.ellipse((96,96,416,416),fill=(255,205,80,255)); save(im,'hud_sonne',32)
im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.ellipse((60,60,452,452),fill=(12,16,28,255)); d.ellipse((96,96,416,416),fill=(222,232,250,255)); m=Image.new('L',(S,S),0); ImageDraw.Draw(m).ellipse((60,60,452,452),fill=255); d.ellipse((190,60,470,340),fill=(12,16,28,255)); im.putalpha(m); save(im,'hud_mond',32)
# Echo: Raute mit Ring, weiss (Farbe kommt vom Code)
im=Image.new('RGBA',(S,S),(255,255,255,0)); d=ImageDraw.Draw(im)
d.polygon([(256,40),(400,256),(256,472),(112,256)],outline=(255,255,255,255),width=40)
d.polygon([(256,170),(314,256),(256,342),(198,256)],fill=(255,255,255,255)); save(im,'hud_echo',32)
s=Image.new('RGB',(560,150),(40,50,60)); x=5
for n in('hud_tag','hud_sonne','hud_mond','hud_echo'):
    a=Image.open(D+n+'.tga').resize((130,130)); s.paste(a,(x,10),a); x+=138
s.save('/tmp/w/icons.png')
