#!/bin/bash
# baut die Daten: Vorgaenger A (Daten-pk3 mit v2.79b) + wip/v282 -> /tmp/pk und /tmp/neu.pk3, dann pruefen.
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.79b.pk3}; H=/tmp/a82_$(md5sum $A | cut -c1-8)
[ -d $H ] || { mkdir -p $H; (cd $H; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket82; cp -r $H /tmp/pk; mkdir -p /tmp/paket82/openworld
python3 $W/tools/daten.py $H/openworld /tmp/paket82/openworld || exit 1
for v in openworld shaders models gfx effects textures sound music maps ext_data; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket82/; done
cp -r /tmp/paket82/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
python3 $W/tools/balance.py | grep "!!\|Balance"
python3 $W/tools/check82.py
cd /tmp/pk/openworld && python3 $W/../v276/tools/check76.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-20} | cut -c1-300
CODE=${CODE:-/home/user/work/ow/code/game/} python3 -I $W/../v270c/tools/checkwege.py | tail -5
