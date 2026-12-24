#!/bin/bash
# paket.sh DLL: Gesamtpaket v2.70 aus dem v2.69c-Paket. Daten aus /tmp/neu.pk3 (mach.sh)
set -e
DLL=$(readlink -f $1); grep -aq "openworld/front.txt" $DLL && grep -aq "openworld/erholung.txt" $DLL || { echo "DLL ist alt"; exit 1; }
D=$(dirname $(readlink -f $0))/..; T=$D/../..; P=/mnt/project-files; N=OpenWorld-v2.70-Akte-Nachbar; S=$(mktemp -d)
unzip -q $P/pakete/OpenWorld-v2.69c-Testnotizen.zip -d $S/alt; mv $S/alt/* $S/$N; rm -r $S/alt $S/$N/Sternkarte-v34
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3
{ cat $D/paket/LIESMICH-v270.txt; echo "------------------------------------------------------------------------------------"; echo "AUS v2.69c"
  tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^WAS NEU IST/,$p' | grep -v "Toetest du den Achten Bruder"; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.70.pk3
ls $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.70.pk3; ls -la $P/pakete/$N.zip; rm -rf $S
