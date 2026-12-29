# Zeichen fuer die Leiste der Sternkarte (weiss, 64x64, viermal groesser gezeichnet). bilder.py ZIEL
import sys,os,math
from PIL import Image,ImageDraw
Z=sys.argv[1]; os.makedirs(Z+'/gfx/ow/nk',exist_ok=True); os.makedirs(Z+'/shaders',exist_ok=True)
S=256
def bild(name,f):
    m=Image.new('L',(S,S),0); f(ImageDraw.Draw(m)); m=m.resize((64,64),Image.LANCZOS)
    i=Image.new('RGBA',(64,64),(255,255,255,0)); i.putalpha(m); i.save(f'{Z}/gfx/ow/nk/{name}.tga')
def buch(d):
    d.rounded_rectangle((48,28,208,228),14,fill=255); d.rectangle((72,28,82,228),fill=0)
    d.polygon([(148,72),(184,112),(148,152),(112,112)],fill=0)
    for y in (174,196): d.rectangle((108,y,188,y+9),fill=0)
def leben(d): d.ellipse((86,30,170,114),fill=255); d.pieslice((40,126,216,310),180,360,fill=255)
def dienst(d):
    for k in range(3):
        y=52+k*52; d.polygon([(40,y+48),(128,y),(216,y+48),(216,y+78),(128,y+30),(40,y+78)],fill=255)
def schiff(d):
    d.polygon([(128,18),(158,92),(158,150),(226,206),(226,226),(158,204),(148,234),(108,234),(98,204),(30,226),(30,206),(98,150),(98,92)],fill=255); d.ellipse((114,80,142,120),fill=0)
def sitz(d):
    d.polygon([(100,226),(108,60),(128,22),(148,60),(156,226)],fill=255); d.polygon([(40,226),(52,130),(88,112),(88,226)],fill=255); d.polygon([(216,226),(204,130),(168,112),(168,226)],fill=255); d.rectangle((120,186,136,226),fill=0)
def senat(d):
    d.polygon([(28,92),(128,30),(228,92)],fill=255); d.rectangle((36,202,220,224),fill=255)
    for x in (52,96,140,184): d.rectangle((x,104,x+20,192),fill=255)
def front(d):
    for s in (1,-1):
        X=lambda x:128+s*(x-128)
        d.line([(X(52),40),(X(184),188)],fill=255,width=20); d.line([(X(146),204),(X(202),152)],fill=255,width=16); d.line([(X(184),188),(X(210),218)],fill=255,width=26)
def werkbank(d):
    d.line([(74,190),(208,46)],fill=255,width=18); d.line([(38,226),(92,170)],fill=255,width=36); d.line([(58,176),(90,208)],fill=0,width=8)
def crew(d):
    for x in (76,180): d.ellipse((x-28,56,x+28,112),fill=255); d.pieslice((x-58,122,x+58,250),180,360,fill=255)
    d.ellipse((90,68,166,144),fill=0); d.ellipse((98,76,158,136),fill=255); d.pieslice((56,146,200,310),180,360,fill=0); d.pieslice((64,154,192,310),180,360,fill=255); d.rectangle((0,232,256,256),fill=0)
def funk(d):
    d.polygon([(118,112),(138,112),(168,228),(88,228)],fill=255); d.ellipse((108,72,148,112),fill=255)
    for r in (62,96): 
        for a in (-42,138): d.arc((128-r,92-r,128+r,92+r),a,a+84,fill=255,width=16)
def holo(d):
    d.ellipse((58,196,198,232),fill=255); d.polygon([(100,192),(156,192),(208,84),(48,84)],fill=110); d.ellipse((104,24,152,72),fill=255); d.pieslice((76,80,180,196),180,360,fill=255)
def rad(d):
    for k in range(8):
        a=k*math.pi/4; c,s=math.cos(a),math.sin(a); p=[(70,-20),(108,-15),(108,15),(70,20)]
        d.polygon([(128+c*x-s*y,128+s*x+c*y) for x,y in p],fill=255)
    d.ellipse((50,50,206,206),fill=255); d.ellipse((92,92,164,164),fill=0)
N=dict(i_auftrag=buch,i_leben=leben,i_dienst=dienst,i_schiff=schiff,i_sitz=sitz,i_senat=senat,i_front=front,i_werkbank=werkbank,i_crew=crew,i_funk=funk,i_holo=holo,i_optionen=rad)
for n,f in N.items(): bild(n,f)
open(Z+'/shaders/ow_nk2.shader','w').write('// v2.77 Zeichen der Leiste (wip/v279/tools/bilder.py)\n'+''.join(f'''gfx/ow/nk/{n}
{{
	nopicmip
	{{
		clampmap gfx/ow/nk/{n}.tga
		blendFunc GL_SRC_ALPHA GL_ONE_MINUS_SRC_ALPHA
		rgbGen vertex
		alphaGen vertex
	}}
}}

''' for n in N))
