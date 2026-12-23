#!/bin/bash
# bilder.sh FILE: pictures of the map with the real renderer, joined into one contact sheet
python3 $(dirname $(readlink -f $0))/shots.py $1 > /home/user/work/run/base/s.txt; rm -f /home/user/work/run/home/base/screenshots/*; cd /home/user/work/run; T=${T:-60} N=400 ./go.sh +shots s.txt | grep -a "shot\|ould not\|WARN.*shader\|ERR" | sort | uniq -c | grep -v Menus | head -${Z:-14}
python3 - <<'P'
import glob
from PIL import Image,ImageDraw
F=sorted(glob.glob('/home/user/work/run/home/base/screenshots/*.jpg')); 
B=[Image.open(f).convert('RGB').resize((960,540)) for f in F]; n=len(B); S=2 if n>1 else 1
o=Image.new('RGB',(960*S,540*((n+S-1)//S)))
for i,(f,b) in enumerate(zip(F,B)): ImageDraw.Draw(b).text((8,6),f.split('/')[-1][:-4],fill=(255,255,0)); o.paste(b,(960*(i%S),540*(i//S)))
o.save('/tmp/blatt.jpg',quality=88)
P
