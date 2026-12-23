#!/bin/bash
# lauf.sh SECONDS SCRIPT: run a console script on the map; "wait 20" = one second of play. Pictures to /tmp/sp.jpg
cd /home/user/work/rmd; rm -f home/MD/screenshots/*; cp $2 MD/lauf.cfg
./gog.sh $1 +set fixedtime 50 +set com_maxfps 200 +set g_subtitles 1 ${X:-} +devmap ${KARTE:-ow_schwarzerstern} +exec lauf.cfg >/dev/null 2>&1
python3 - <<'P'
import glob,os
from PIL import Image
f=sorted(glob.glob('/home/user/work/rmd/home/MD/screenshots/*.jpg'),key=os.path.getmtime)[-12:]
if f:
    n=len(f);o=Image.new('RGB',(1280,360*((n+1)//2)))
    for i,x in enumerate(f): o.paste(Image.open(x).resize((640,360)),(640*(i%2),360*(i//2)))
    o.save('/tmp/sp.jpg',quality=85)
print(len(f),'pictures')
P
grep -v "^$\|^---" log.txt | sed -n '/SV_ClientEnterWorld/,$p' | grep -v "Can't find\|menu load\|Menus_Act\|chunk\|cs 1[0-9][0-9][0-9] \"[a-z]*\"\|no MDXM\|Cvar_Sort" | cut -c1-${B:-190} | tail -${N:-50}
