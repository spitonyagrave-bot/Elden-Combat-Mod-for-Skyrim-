#!/bin/bash
# baut die Daten: v2.69c (entpackt nach /tmp/a70) + wip/v271 -> /tmp/pk und /tmp/neu.pk3, dann pruefen
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.69c.pk3}
[ -d /tmp/a70 ] || { mkdir -p /tmp/a70; (cd /tmp/a70; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket71; cp -r /tmp/a70 /tmp/pk; mkdir -p /tmp/paket71/openworld
python3 $W/tools/daten.py /tmp/a70/openworld /tmp/paket71/openworld || exit 1
for v in openworld shaders models gfx effects textures sound music maps; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket71/; done
cp -r /tmp/paket71/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
cd /tmp/pk/openworld && python3 $W/tools/check71.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-20} | cut -c1-300
