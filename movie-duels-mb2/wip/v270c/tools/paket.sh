#!/bin/bash
# paket.sh DLL: Gesamtpaket v2.70b + c + d aus dem Paket davor (ALT). Daten aus /tmp/neu.pk3 (kette.sh)
set -e
DLL=$(readlink -f $1); for w in openworld/wege.txt weg_ruf_ dialoge_trakt.txt ow_sterntrakt held_platz; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; T=$D/../..; P=/mnt/project-files; N=OpenWorld-v2.70d-Gesamtpaket; S=$(mktemp -d); K=zzz_OpenWorld_TraktSieben.pk3; DAT=zzz_OpenWorld-v2.70d.pk3
grep -q "@TESTNOTIZEN@" $D/paket/LIESMICH-gesamt.txt && { echo "Liesmich: Teil 2 fehlt"; exit 1; }
unzip -q $P/pakete/${ALT:=OpenWorld-v2.70-Akte-Nachbar}.zip -d $S/alt; mv $S/alt/* $S/$N; rm -r $S/alt; cp -r $S/$N $S/v70
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp $P/spieldateien/$K $S/$N/
L=""; for f in $S/$N/*.dll $S/$N/*.pk3; do b=$(basename $f); cmp -s $f $S/v70/$b || L="$L    $b\n"; done; rm -r $S/v70
{ awk -v l="$L" '/@DATEIEN@/{printf l; next} {print}' $D/paket/LIESMICH-gesamt.txt; echo "------------------------------------------------------------------------------------"; echo "AUS DEN VERSIONEN DAVOR"
  tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^WAS NEU IST/,$p'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt; head -24 $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/$DAT
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/$DAT; ls -la $P/pakete/$N.zip; rm -rf $S
