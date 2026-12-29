#!/bin/bash
# baut die Daten: Vorgaenger A (Daten-pk3 mit v2.78) + wip/v281 -> /tmp/pk und /tmp/neu.pk3, dann pruefen.
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.78.pk3}; H=/tmp/a81_$(md5sum $A | cut -c1-8)
[ -d $H ] || { mkdir -p $H; (cd $H; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket81; cp -r $H /tmp/pk; mkdir -p /tmp/paket81/openworld
python3 $W/tools/daten.py $H/openworld /tmp/paket81/openworld || exit 1
for v in openworld shaders models gfx effects textures sound music maps ext_data; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket81/; done
cp -r /tmp/paket81/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
python3 $W/tools/balance.py | grep "!!\|Balance"
cd /tmp/pk/openworld && python3 $W/../v276/tools/check76.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-20} | cut -c1-300
CODE=${CODE:-/home/user/work/ow/code/game/} python3 -I $W/../v270c/tools/checkwege.py | tail -5
