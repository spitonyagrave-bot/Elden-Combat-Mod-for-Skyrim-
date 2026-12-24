#!/bin/bash
# baut die Daten: Vorgaenger A (Daten-pk3 mit v2.70c darin) + wip/v273 -> /tmp/pk und /tmp/neu.pk3, dann pruefen.
W=$(readlink -f $(dirname $0)/..); A=${A:-/tmp/basis270d.pk3}; H=/tmp/a73_$(md5sum $A | cut -c1-8)
[ -d $H ] || { mkdir -p $H; (cd $H; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket72; cp -r $H /tmp/pk; mkdir -p /tmp/paket72/openworld
python3 $W/tools/daten.py $H/openworld /tmp/paket72/openworld || exit 1
for v in openworld shaders models gfx effects textures sound music maps; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket72/; done
cp -r /tmp/paket72/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
cd /tmp/pk/openworld && python3 $W/tools/check73.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-20} | cut -c1-300
CODE=${CODE:-/home/user/work/ow/code/game/} python3 -I $W/../v270c/tools/checkwege.py | tail -5
