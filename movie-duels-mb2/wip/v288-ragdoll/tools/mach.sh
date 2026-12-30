#!/bin/bash
# v2.85: v2.84-Daten + wip/v288-ragdoll/daten -> /tmp/pk, /tmp/neu.pk3, /tmp/menue.pk3
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.84.pk3}; H=/tmp/a88_$(basename $A .pk3)
[ -d $H ] || { mkdir -p $H; (cd $H; unzip -q $A); }
MA=${MA:-/tmp/menue-v2.82.pk3}; [ -f $MA ] || unzip -p /mnt/project-files/pakete/OpenWorld-v2.82-Neue-Machtkraefte.zip '*zzz_MB2_Menue.pk3' > $MA
rm -rf /tmp/pk /tmp/paket82; cp -r $H /tmp/pk; mkdir -p /tmp/paket82/openworld
python3 -I $W/daten/bau.py $H/openworld /tmp/paket82/openworld $MA /tmp/menue.pk3 || exit 1
cp -r /tmp/paket82/. /tmp/pk/; python3 $W/../v282/tools/packen.py $A /tmp/neu.pk3
python3 $W/../v284/tools/check84.py /tmp/pk/openworld | tail -4
CODE=${CODE:-/home/user/work/ow/code/game/} python3 -I $W/../v270c/tools/checkwege.py | tail -3
