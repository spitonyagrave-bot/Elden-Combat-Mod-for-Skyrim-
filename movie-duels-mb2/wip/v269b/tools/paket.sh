#!/bin/bash
# paket.sh DLL: kleines Paket v2.69b (nur geaenderte Dateien + die zwei .bat aus v2.69), Daten aus /tmp/neu.pk3 (mach.sh)
set -e
DLL=$(readlink -f $1); D=$(dirname $(readlink -f $0))/..; T=$D/../..; P=/mnt/project-files; N=OpenWorld-v2.69b-Kostuem-und-Plaetze; S=$(mktemp -d)
mkdir $S/$N; unzip -q -j $P/pakete/OpenWorld-v2.69-Dienst.zip '*.bat' -x '*Sternkarte*' -d $S/$N
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3
sed 's/$/\r/' $D/paket/LIESMICH-v269b.txt > $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N; (cd $S; zip -q -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.69b.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.69b.pk3; ls -la $P/pakete/$N.zip; rm -rf $S
