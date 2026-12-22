# Banner der Festung: aus dem Tuch der Karte wbsc, Widderwappen weg, imperiales Rad in Blutrot (Zweierpotenz 256x1024 bleibt)
import sys,math
from PIL import Image,ImageDraw,ImageChops
im=Image.open(sys.argv[1]).convert('RGBA'); a=im.split()[3]
im.paste(im.crop((18,600,238,870)),(18,300))              # Tuch ueber das alte Wappen
S=4;N=208*S;m=Image.new('L',(N,N),0);d=ImageDraw.Draw(m);c=N/2
def ring(r,f):d.ellipse((c-r,c-r,c+r,c+r),fill=f)
def poly(r0,r1,w0,w1,ang,f):
    p=[(r0,-w0),(r1,-w1),(r1,w1),(r0,w0)];s,k=math.sin(ang),math.cos(ang);d.polygon([(c+x*k-y*s,c+x*s+y*k) for x,y in p],fill=f)
R=c*.98
ring(R,255);ring(R*.90,0);ring(R*.80,255)
for i in range(6):poly(R*.26,R*.84,R*.075,R*.20,math.radians(60*i+30),0)   # sechs Ausschnitte
ring(R*.30,255);ring(R*.17,0)
for i in range(6):poly(R*.76,R*.92,R*.09,R*.09,math.radians(60*i),255)      # Stege zum Ring
m=m.resize((208,208),Image.LANCZOS)
tuch=im.crop((24,309,232,517)).convert('L').point(lambda v:min(255,int(v*2.2)+70))
rot=Image.merge('RGB',(tuch.point(lambda v:int(v*1.25)),tuch.point(lambda v:int(v*.10)),tuch.point(lambda v:int(v*.10))))
im.paste(rot,(24,309),m)
px=im.convert('RGB').convert('L').point(lambda v:255 if v>105 else 0)     # grauer Rand -> dunkles Rot
g=im.convert('RGB').convert('L');rand=Image.merge('RGB',(g.point(lambda v:int(v*.62)),g.point(lambda v:int(v*.07)),g.point(lambda v:int(v*.07))))
r,gg,b=im.convert('RGB').split();grau=ImageChops.difference(r,gg).point(lambda v:255 if v<14 else 0)
out=im.convert('RGB');out.paste(rand,(0,0),ImageChops.multiply(px,grau));out=out.convert('RGBA');out.putalpha(a);out.save(sys.argv[2])
