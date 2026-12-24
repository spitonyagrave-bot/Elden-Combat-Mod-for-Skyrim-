#!/bin/bash
# baut die Daten: v2.70 (entpackt nach /tmp/a70b) + wip/v270c -> /tmp/pk und /tmp/neu.pk3, dann pruefen
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.70b.pk3}
[ -d /tmp/a70b ] || { mkdir -p /tmp/a70b; (cd /tmp/a70b; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket70c; cp -r /tmp/a70b /tmp/pk; mkdir -p /tmp/paket70c/openworld
python3 $W/tools/daten.py /tmp/a70b/openworld /tmp/paket70c/openworld || exit 1
for v in openworld shaders models gfx effects textures sound music maps; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket70c/; done
cp -r /tmp/paket70c/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
cd /tmp/pk/openworld && python3 $W/tools/check70c.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-20} | cut -c1-300
