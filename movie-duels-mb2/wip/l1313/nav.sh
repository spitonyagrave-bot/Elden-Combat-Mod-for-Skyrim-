#!/bin/bash
# nav.sh BASE INST strasse|hideout [Runden]: das Spiel prueft jede Verbindung der Wegpunkte, abgelehnte fallen weg (daten/kaputt_*.txt), bis keine mehr abgelehnt wird
B=$1; I=$2; T=$3; N=ow_1313; [ $T = hideout ] && N=ow_hideout; D=$(dirname $(readlink -f $0)); printf 'wait 20\nquit\n' > /tmp/nav$I.cfg; Q=${Q3MAP2:-/home/user/work/netradiant-custom/install/q3map2.x86_64}
for r in $(seq ${4:-6}); do
  (cd $D; python3.12 karte.py $B $T | grep -E "points|small|apart|rror"); $Q -game ja -fs_basepath $(dirname $B) -onlyents $B/maps/$N.map 2>&1 | grep -i "error"; cp $B/maps/$N.bsp /home/user/work/r$I/MD/maps/
  timeout 60 $D/../v274/tools/t.sh $I $N /tmp/nav$I.cfg 55 +set developer 1 </dev/null >/dev/null 2>&1
  grep -aE "Combat Point|in solid" /tmp/t/$I.log | cut -c1-140 | head -5
  n=$(grep -acE "Nav connect failed: w" /tmp/t/$I.log); echo "round $r: refused $n"; [ $n = 0 ] && break
  grep -aE "Nav connect failed: w" /tmp/t/$I.log | grep -oE "\(-?[0-9. -]+\)" | tr -d '()' | paste - - | awk '{printf "%d %d %d %d %d %d\n",$1,$2,$3-1,$4,$5,$6-1}' >> $D/daten/kaputt_$T.txt; sort -u -o $D/daten/kaputt_$T.txt $D/daten/kaputt_$T.txt
done
