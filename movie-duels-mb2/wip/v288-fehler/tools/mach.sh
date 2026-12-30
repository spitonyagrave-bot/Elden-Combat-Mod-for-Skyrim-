#!/bin/bash
# v2.88: v2.87b-Daten + wip/v288-fehler -> /tmp/pk, /tmp/neu.pk3, dann pruefen. NUR=1: ohne Pruefung
W=$(readlink -f $(dirname $0)/..); export A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.87b.pk3}; H=/tmp/a88
[ -d $H ] || { mkdir -p $H; (cd $H; unzip -q $A); }
# zuerst v2.89 (Ragdolls Runde 2) und v2.90 (Selbst fliegen) auf die v2.87b-Daten legen
D=/tmp/a89; rm -rf $D; cp -r $H $D; mkdir -p /tmp/n89; python3 -I $W/../v288-ragdoll/runde2/bau89.py $H/openworld /tmp/n89 || exit 1; cp /tmp/n89/* $D/openworld/; rm -rf /tmp/n90; mkdir -p /tmp/n90; python3 -I $W/../v290-fliegen/tools/bau90.py $D/openworld /tmp/n90 $W/../v290-fliegen/quelle && cp /tmp/n90/* $D/openworld/ || exit 1
rm -rf /tmp/pk /tmp/paket82; cp -r $D /tmp/pk; mkdir -p /tmp/paket82/openworld
python3 -I $W/tools/daten.py $D/openworld /tmp/paket82/openworld || exit 1
cp -r $W/pk3/. /tmp/paket82/; cp -r /tmp/paket82/. /tmp/pk/
python3 $W/../v282/tools/packen.py $A /tmp/neu.pk3 | tail -2
[ -n "$NUR" ] && exit 0
python3 -I $W/tools/check88.py /tmp/pk/openworld
python3 $W/../v282/tools/balance.py | grep "!!\|Balance"
python3 $W/../v282/tools/check82.py | tail -4
python3 $W/../v284/tools/check84.py /tmp/pk/openworld | tail -4
(cd /tmp/pk/openworld && python3 $W/../v276/tools/check76.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -8 | cut -c1-300)
CODE=/home/user/work/ow/code/game/ python3 -I $W/../v270c/tools/checkwege.py | tail -3
