#!/bin/bash
# v2.87: Vorgaenger A (Daten-pk3 v2.86) + wip/v287-tempel -> /tmp/pk und /tmp/neu.pk3, dann pruefen. NUR=1: ohne Pruefung
W=$(readlink -f $(dirname $0)/..); export A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.86.pk3}; H=/tmp/a86_$(md5sum $A | cut -c1-8)
[ -d $H ] || { mkdir -p $H; (cd $H; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket82; cp -r $H /tmp/pk; mkdir -p /tmp/paket82/openworld
python3 -I $W/tools/daten.py $H/openworld /tmp/paket82/openworld $W/quelle || exit 1
cp -r $W/pk3/. /tmp/paket82/; cp -r /tmp/paket82/. /tmp/pk/
python3 $W/../v282/tools/packen.py $A /tmp/neu.pk3
[ -n "$NUR" ] && exit 0
python3 $W/../v282/tools/balance.py | grep "!!\|Balance"
python3 $W/../v282/tools/check82.py
python3 $W/../v284/tools/check84.py /tmp/pk/openworld
cd /tmp/pk/openworld && python3 $W/../v276/tools/check76.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-8} | cut -c1-300
CODE=${CODE:-/home/user/work/ow/code/game/} python3 -I $W/../v270c/tools/checkwege.py | tail -5
