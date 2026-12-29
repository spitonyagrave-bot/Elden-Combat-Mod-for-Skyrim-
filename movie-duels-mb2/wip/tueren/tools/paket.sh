#!/bin/bash
# paket.sh DLL: Paket v2.76 = Paket v2.75 + Tueren (wip/tueren/openworld) + neue DLL
set -e
DLL=$(readlink -f $1); for w in openworld/tueren.txt ow_tuer_an ow_schwertklang gas_vorn openworld/grussworte.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; N=OpenWorld-v2.76-Jedi-Tempel; S=$(mktemp -d); mkdir $S/x
unzip -q $P/pakete/OpenWorld-v2.75-Klare-Fehler.zip -d $S/x; mv $S/x/OpenWorld-v2.75-Klare-Fehler $S/$N
rm -rf /tmp/paket78; mkdir -p /tmp/paket78; cp -r $D/openworld /tmp/paket78/; python3 $D/../v278/tools/packen.py $S/$N/zzz_OpenWorld.pk3 $S/neu.pk3; mv $S/neu.pk3 $S/$N/zzz_OpenWorld.pk3
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../wip/tools/pow2check.py $S/$N
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp $S/$N/zzz_OpenWorld.pk3 $P/spieldateien/zzz_OpenWorld-v2.76.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; rm -rf $S
