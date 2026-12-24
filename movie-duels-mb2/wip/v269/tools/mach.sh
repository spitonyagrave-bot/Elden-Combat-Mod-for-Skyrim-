#!/bin/bash
# baut die Daten: /tmp/pk68b (v2.68b entpackt) + wip/v269 -> /tmp/pk und /tmp/neu.pk3, dann pruefen
W=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v269; A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.68b.pk3}
rm -rf /tmp/pk; cp -r /tmp/pk68b /tmp/pk; rm -rf /tmp/paket69; mkdir -p /tmp/paket69/openworld
python3 $W/tools/daten.py /tmp/pk68b/openworld /tmp/paket69/openworld
for v in shaders models gfx effects textures sound music maps; do [ -d $W/$v ] && cp -r $W/$v /tmp/paket69/; done
cp -r /tmp/paket69/. /tmp/pk/
python3 $W/tools/packen.py $A /tmp/neu.pk3 | grep -v "^neu\|^dazu"
cd /tmp/pk/openworld && python3 $W/tools/check69.py /mnt/project-files/spieldateien/openworld/dialoge.txt /mnt/project-files/spieldateien/openworld/quests.txt 2>&1 | grep -v "x_tanz\|x_band\|z_bith\|z_band" | tail -${N:-30} | cut -c1-300
for i in 1 2 3 4 md; do [ -d /home/user/work/r$i/MD ] && cp --remove-destination /tmp/neu.pk3 /home/user/work/r$i/MD/zzz_OpenWorld.pk3; done; true
