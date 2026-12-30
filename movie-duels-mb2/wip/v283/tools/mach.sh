#!/bin/bash
# v2.80b: Vorgaenger A (Daten-pk3 v2.80) + wip/v283 -> /tmp/pk und /tmp/neu.pk3, dann pruefen
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.80.pk3}; H=/tmp/a83_$(md5sum $A | cut -c1-8)
[ -d $H ] || { mkdir -p $H; (cd $H; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket82; cp -r $H /tmp/pk; mkdir -p /tmp/paket82/{openworld,shaders,gfx/ow}
python3 -I - $H/openworld/dialoge_dienste.txt /tmp/paket82/openworld/dialoge_dienste.txt <<'P' || exit 1
import sys
s=open(sys.argv[1],encoding='latin-1',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'
a='einfuegen holo_droide start antwort m_kampf | Rueckprall: stark | kampfart schwung 2'
assert s.count(a)==1
open(sys.argv[2],'w',encoding='latin-1',newline='').write(s.replace(a,'einfuegen holo_droide start antwort ende | [Kampf-Werkstatt] Alles einzeln einstellen und anschauen | kampfwerkstatt'+nl+a))
P
cp $W/shaders/*.shader /tmp/paket82/shaders/; cp $W/bilder/*.jpg /tmp/paket82/gfx/ow/; cp -r /tmp/paket82/. /tmp/pk/
python3 $W/../v282/tools/packen.py $A /tmp/neu.pk3
[ -n "$NUR" ] && exit 0
python3 $W/../v282/tools/balance.py | grep "!!\|Balance"
python3 $W/../v282/tools/check82.py
cd /tmp/pk/openworld && python3 $W/../v276/tools/check76.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-8} | cut -c1-300
CODE=${CODE:-/home/user/work/ow/code/game/} python3 -I $W/../v270c/tools/checkwege.py | tail -5
