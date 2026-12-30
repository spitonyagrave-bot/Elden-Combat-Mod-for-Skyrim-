#!/bin/bash
# nav.sh BASE INST [rounds]: let the game test every link between waypoints, leave out what it refuses, until it takes all of them
B=$1; I=$2; D=$(dirname $(readlink -f $0)); printf 'wait 20\nquit\n' > /tmp/nav$I.cfg
for r in $(seq ${3:-6}); do
  $D/ents.sh $B; cp $B/maps/ow_schrein.bsp /home/user/work/r$I/MD/maps/
  timeout 60 /home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v276/tools/t.sh $I ow_schrein /tmp/nav$I.cfg 55 +set developer 1 </dev/null >/dev/null 2>&1
  grep -aE "Combat Point|in solid" /tmp/t/$I.log | cut -c1-140 | head -5
  n=$(grep -acE "Nav connect failed: w" /tmp/t/$I.log); echo "round $r: refused $n"; [ $n = 0 ] && break
  grep -aE "Nav connect failed: w" /tmp/t/$I.log | grep -oE "\(-?[0-9. -]+\)" | tr -d '()' | paste - - | awk '{printf "%d %d %d %d %d %d\n",$1,$2,$3-1,$4,$5,$6-1}' >> $D/nav_kaputt.txt; sort -u -o $D/nav_kaputt.txt $D/nav_kaputt.txt
done
