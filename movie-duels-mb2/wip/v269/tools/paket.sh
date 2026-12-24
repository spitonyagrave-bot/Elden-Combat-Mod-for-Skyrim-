#!/bin/bash
# paket.sh DLL: Paket fuer Joel aus dem v2.68b-Paket, Daten aus /tmp/neu.pk3 (mach.sh)
set -e
DLL=$(readlink -f $1); D=$(dirname $(readlink -f $0))/..; T=$D/../..; P=/mnt/project-files; N=OpenWorld-v2.69-Dienst; S=$(mktemp -d)
unzip -q $P/pakete/OpenWorld-v2.68b-Neue-Sternkarte.zip -d $S/alt; mv $S/alt/* $S/$N
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cmp $S/$N/zzz_OpenWorld_Gesichter.pk3 $P/spieldateien/zzz_OpenWorld_Gesichter.pk3
{ cat $D/paket/LIESMICH-v269.txt; tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^DIE NEUE STERNKARTE/,$p'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N; (cd $S; zip -q -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.69.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; ls -la $P/pakete/$N.zip; rm -rf $S
