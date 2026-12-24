#!/bin/bash
# baut die Daten: zzz_OpenWorld-v2.69.pk3 + wip/v269b -> /tmp/pk und /tmp/neu.pk3, dann pruefen
W=$(cd $(dirname $0)/..; pwd); V=$W/../v269; A=/mnt/project-files/spieldateien/zzz_OpenWorld-v2.69.pk3
rm -rf /tmp/pk /tmp/paket69; mkdir -p /tmp/pk /tmp/paket69/openworld; unzip -q $A -d /tmp/pk
python3 $W/tools/daten.py /tmp/pk/openworld /tmp/paket69/openworld || exit 1
cp -r /tmp/paket69/. /tmp/pk/
python3 $V/tools/packen.py $A /tmp/neu.pk3
cd /tmp/pk/openworld && python3 $V/tools/check69.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-30} | cut -c1-300
for i in 1 2 3 4 md; do [ -d /home/user/work/r$i/MD ] && cp --remove-destination /tmp/neu.pk3 /home/user/work/r$i/MD/zzz_OpenWorld.pk3; done; true
