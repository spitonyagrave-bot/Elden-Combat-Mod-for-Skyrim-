# lauf.sh CFG [KARTE] [RUN]
R=${3:-rmdc}; cd /home/user/work/$R; ./sp.sh 100 $1 ${2:-ffa_bespin_city} | head -2; grep -a "\[T\]\|GELEG\|ERWISCH\|EINGEST\|FRACHT\|\[Dinge\]\|LEHRER\|GELERNT\|ARENA\|DUELL\|GEFUNDEN\|DUNKEL\|GELDB\|ATEM" log.txt |grep -v "ow_z.*hp50 d\|md_young" | cut -c1-${B:-300}
cd home/MD/screenshots; python3 -c "
from PIL import Image;import glob
f=sorted(glob.glob('*'));ims=[Image.open(x).convert('RGB') for x in f[:8]]
o=Image.new('RGB',(1280,360*((len(ims)+1)//2)))
for i,m in enumerate(ims):o.paste(m,(i%2*640,i//2*360))
o.save('/tmp/s.png')"
