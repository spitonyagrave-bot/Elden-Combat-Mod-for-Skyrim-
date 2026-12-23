from PIL import Image,ImageDraw
import math
S=512
def neu(): 
    i=Image.new('L',(S,S),0); return i,ImageDraw.Draw(i)
def ab(i,n):
    a=i.resize((64,64),Image.LANCZOS); o=Image.merge('RGBA',[Image.new('L',(64,64),255)]*3+[a]); o.save('/tmp/pk/gfx/ow/wb_%s.tga'%n)
W=26
i,d=neu(); d.polygon([(256,40),(360,150),(330,460),(182,460),(152,150)],fill=165); d.polygon([(256,40),(360,150),(330,460),(262,460),(270,170)],fill=255); d.line([(152,150),(270,170),(360,150)],fill=60,width=8); d.line([(270,170),(262,460)],fill=60,width=8); ab(i,'kristall')
i,d=neu()
for k,h in enumerate([90,220,380,150,300,240,110]): x=70+k*62; d.rounded_rectangle([x-14,256-h/2,x+14,256+h/2],14,fill=255)
ab(i,'klang')
i,d=neu(); d.ellipse([50,50,462,462],outline=255,width=30); d.ellipse([140,140,372,372],outline=255,width=24); d.pieslice([205,205,307,307],150,300,fill=255); ab(i,'linse')
i,d=neu(); d.rounded_rectangle([170,90,342,440],50,outline=255,width=28); d.rectangle([215,40,297,90],fill=255); d.rectangle([200,250,312,410],fill=200); ab(i,'gas')
i,d=neu(); d.rectangle([40,215,380,297],outline=255,width=22); d.rectangle([380,185,472,327],fill=255)
for x in (110,180,250,320): d.line([(x,215),(x,297)],fill=255,width=16)
ab(i,'lauf')
i,d=neu(); d.ellipse([96,96,416,416],outline=255,width=26)
for a in ((256,30,256,190),(256,322,256,482),(30,256,190,256),(322,256,482,256)): d.line(a,fill=255,width=22)
d.ellipse([240,240,272,272],fill=255); ab(i,'visier')
i,d=neu(); d.rectangle([20,200,492,312],outline=255,width=24); d.rectangle([190,150,322,362],outline=255,width=28); d.rectangle([60,240,120,350],fill=255); d.rectangle([392,240,452,350],fill=255); ab(i,'guertel')
i,d=neu(); P=[(256+200*math.cos(math.radians(a)),256+200*math.sin(math.radians(a))) for a in range(-90,270,60)]
d.line(P+[P[0]],fill=255,width=24,joint='curve')
for k in (1,3,5): d.line([(256,256),P[k]],fill=255,width=24)
ab(i,'relikt')
