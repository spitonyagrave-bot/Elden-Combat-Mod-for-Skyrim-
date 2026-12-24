import sys
from PIL import Image,ImageDraw
import colorsys
P=[tuple(map(float,l.split()[:3])) for l in open(sys.argv[1])]
zs=[p[2] for p in P]
lo=float(sys.argv[3]) if len(sys.argv)>3 else min(zs);hi=float(sys.argv[4]) if len(sys.argv)>4 else max(zs)
P=sorted([p for p in P if lo<=p[2]<=hi],key=lambda p:p[2])
x0=min(p[0] for p in P);x1=max(p[0] for p in P);y0=min(p[1] for p in P);y1=max(p[1] for p in P)
s=min(1400/(x1-x0+64),1400/(y1-y0+64))
im=Image.new('RGB',(int((x1-x0+64)*s)+60,int((y1-y0+64)*s)+20),(20,20,20));d=ImageDraw.Draw(im)
for x,y,z in P:
    c=tuple(int(255*v) for v in colorsys.hsv_to_rgb(0.7*(1-(z-lo)/max(1,hi-lo)),1,1))
    a=(x-x0+32)*s+50;b=(y1-y+32)*s
    d.rectangle([a-15*s,b-15*s,a+15*s,b+15*s],fill=c)
import math
st=max(256,2**math.ceil(math.log2((x1-x0)/12)))
g=math.ceil(x0/st)*st
while g<=x1:
    a=(g-x0+32)*s+50;d.line([a,0,a,im.height],fill=(90,90,90));d.text((a+2,im.height-12),str(int(g)),fill=(255,255,255));g+=st
g=math.ceil(y0/st)*st
while g<=y1:
    b=(y1-g+32)*s;d.line([50,b,im.width,b],fill=(90,90,90));d.text((2,b-6),str(int(g)),fill=(255,255,255));g+=st
im.save(sys.argv[2]);
from collections import Counter
print(Counter(round(p[2]/16)*16 for p in P).most_common(14),(x0,x1,y0,y1))
