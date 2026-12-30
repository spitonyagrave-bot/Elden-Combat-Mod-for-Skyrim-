#!/bin/bash
# v2.82: Vorgaenger A (Daten-pk3) + wip/v284 -> /tmp/pk und /tmp/neu.pk3, dann pruefen. NUR=1: nur bauen
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.80b.pk3}; H=/tmp/a84_$(md5sum $A | cut -c1-8)
[ -d $H ] || { mkdir -p $H; (cd $H; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket82; cp -r $H /tmp/pk; mkdir -p /tmp/paket82/{openworld,shaders}
python3 $W/tools/galaxis.py $H/openworld /tmp/paket82/openworld || exit 1
python3 $W/tools/dinge84.py /tmp/paket82 > /dev/null || exit 1
cp $W/shaders/*.shader /tmp/paket82/shaders/; cp -r /tmp/paket82/. /tmp/pk/
python3 $W/../v282/tools/packen.py $A /tmp/neu.pk3
[ -n "$NUR" ] && exit 0
python3 $W/../v282/tools/balance.py | grep "!!\|Balance"
python3 $W/../v282/tools/check82.py
python3 $W/tools/check84.py /tmp/pk/openworld
cd /tmp/pk/openworld && python3 $W/../v276/tools/check76.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-8} | cut -c1-300
CODE=${CODE:-/home/user/work/ow/code/game/} python3 -I $W/../v270c/tools/checkwege.py | tail -5
