#!/bin/bash
# baut die Daten: v2.69b (entpackt nach /tmp/a69) + wip/v270 -> /tmp/pk und /tmp/neu.pk3, dann pruefen
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.69b.pk3}
[ -d /tmp/a69 ] || { mkdir -p /tmp/a69; (cd /tmp/a69; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket70; cp -r /tmp/a69 /tmp/pk; mkdir -p /tmp/paket70/openworld
python3 $W/tools/daten.py /tmp/a69/openworld /tmp/paket70/openworld || exit 1
for v in openworld shaders models gfx effects textures sound music maps; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket70/; done
cp -r /tmp/paket70/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
cd /tmp/pk/openworld && python3 $W/../v269/tools/check69.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-20} | cut -c1-300
