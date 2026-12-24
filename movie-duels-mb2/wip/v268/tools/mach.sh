#!/bin/bash
# baut die Daten: /tmp/pk67 (v2.67 entpackt) + wip/v268 -> /tmp/pk und /tmp/neu.pk3, dann pruefen
W=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v268; A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.67.pk3}
rm -rf /tmp/pk; cp -r /tmp/pk67 /tmp/pk; rm -rf /tmp/paket68; mkdir -p /tmp/paket68/openworld
python3 $W/tools/daten.py /tmp/pk67/openworld /tmp/paket68/openworld
for v in shaders models gfx effects textures sound music maps; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket68/; done
cp -r /tmp/paket68/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
cd /tmp/pk/openworld && python3 $W/tools/check68.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-30} | cut -c1-300
for i in 1 2 3 4 md; do [ -d /home/user/work/r$i/MD ] && cp --remove-destination /tmp/neu.pk3 /home/user/work/r$i/MD/zzz_OpenWorld.pk3; done; true
