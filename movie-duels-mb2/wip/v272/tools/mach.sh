#!/bin/bash
# baut die Daten: Vorgaenger A (entpackt nach /tmp/a72) + wip/v272 -> /tmp/pk und /tmp/neu.pk3, dann pruefen. A=... anderer Vorgaenger (dann /tmp/a72 loeschen)
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.70.pk3}
[ -d /tmp/a72 ] || { mkdir -p /tmp/a72; (cd /tmp/a72; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket72; cp -r /tmp/a72 /tmp/pk; mkdir -p /tmp/paket72/openworld
python3 $W/tools/daten.py /tmp/a72/openworld /tmp/paket72/openworld || exit 1
for v in openworld shaders models gfx effects textures sound music maps; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket72/; done
cp -r /tmp/paket72/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
cd /tmp/pk/openworld && python3 $W/tools/check72.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-20} | cut -c1-300
