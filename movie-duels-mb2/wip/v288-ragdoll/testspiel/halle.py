# Testhalle fuer die Ragdolls: Boden, Grube, Treppe, Rampe, Kiste. halle.py BASE (ordner mit maps/ textures/ shaders/)
import sys,os
from PIL import Image,ImageDraw
B=sys.argv[1]
for d in('maps','textures/ow_test','shaders'): os.makedirs(B+'/'+d,exist_ok=True)
for n,a,b in(('boden',(120,124,130),(96,100,106)),('wand',(92,104,122),(80,90,106)),('kante',(190,120,50),(160,96,36))):
    im=Image.new('RGB',(128,128),a); d=ImageDraw.Draw(im); d.rectangle((0,0,63,63),fill=b); d.rectangle((64,64,127,127),fill=b); im.save(B+'/textures/ow_test/%s.jpg'%n,quality=92)
o=[]
def box(x0,y0,z0,x1,y1,z1,t='boden'):
    f=[((x0,y0,z0),(x0,y0,z1),(x0,y1,z0)),((x1,y0,z0),(x1,y1,z0),(x1,y0,z1)),((x0,y0,z0),(x1,y0,z0),(x0,y0,z1)),((x0,y1,z0),(x0,y1,z1),(x1,y1,z0)),((x0,y0,z0),(x0,y1,z0),(x1,y0,z0)),((x0,y0,z1),(x1,y0,z1),(x0,y1,z1))]
    o.append('{\n'+''.join('( %g %g %g ) ( %g %g %g ) ( %g %g %g ) ow_test/%s 0 0 0 0.5 0.5 0 0 0\n'%(*a,*c,*b,t) for a,b,c in f)+'}\n')
box(-1000,-600,-340,400,600,0); box(700,-600,-340,1000,600,0); box(400,-600,-340,700,600,-300)
box(396,-600,0,400,600,.5,'kante')
for i in range(8): box(-600+i*24,250,i*12,-600+i*24+24,600,i*12+12,'kante' if i%2 else 'wand')
box(-408,250,0,-200,600,96,'wand')
box(-120,-260,0,-56,-196,40,'kante'); box(-1000,-600,0,-900,-300,120,'wand')
for w in((-1016,-616,-356,1016,-600,500),(-1016,600,-356,1016,616,500),(-1016,-600,-356,-1000,600,500),(1000,-600,-356,1016,600,500),(-1016,-616,-356,1016,616,-340),(-1016,-616,500,1016,616,516)): box(*w,'wand')
s='{\n"classname" "worldspawn"\n"_ambient" "110"\n'+''.join(o)+'}\n'
def e(**k): return '{\n'+''.join('"%s" "%s"\n'%x for x in k.items())+'}\n'
s+=e(classname='info_player_start',origin='-300 0 32',angle='0')
for x in(-800,-300,100,550,850):
    for y in(-350,250): s+=e(classname='light',origin='%d %d 420'%(x,y),light='800')
s+=e(classname='light',origin='550 0 -100',light='260')
open(B+'/maps/ow_test.map','w').write(s)
