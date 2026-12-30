#!/bin/bash
# v2.90: Vorgaenger A + bau90.py -> /tmp/pk, /tmp/neu.pk3, dann pruefen. NUR=1: ohne Pruefung
W=$(readlink -f $(dirname $0)/..); A=${A:-/mnt/project-files/spieldateien/zzz_OpenWorld-v2.87b.pk3}; H=${H:-/tmp/a87b}
[ -d $H/openworld ] || { mkdir -p $H; (cd $H; unzip -q $A); }
rm -rf /tmp/pk /tmp/paket82; cp -r $H /tmp/pk; mkdir -p /tmp/paket82/openworld; python3 -I $W/tools/bau90.py $H/openworld /tmp/paket82/openworld $W/quelle || exit 1; cp -r $W/pk3/. /tmp/paket82/ 2>/dev/null; cp -r /tmp/paket82/. /tmp/pk/
python3 $W/../v282/tools/packen.py $A /tmp/neu.pk3 | tail -4
[ -n "$NUR" ] && exit 0
python3 $W/../v282/tools/check82.py | tail -2; python3 $W/../v284/tools/check84.py /tmp/pk/openworld | tail -4
CODE=/home/user/work/ow/code/game/ python3 -I $W/../v270c/tools/checkwege.py | tail -2
diff -rq $H /tmp/pk
