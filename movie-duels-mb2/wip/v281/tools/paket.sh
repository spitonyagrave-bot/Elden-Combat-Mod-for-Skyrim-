#!/bin/bash
# paket.sh DLL: Paket v2.78 = Paket v2.77 + /tmp/neu.pk3 (mach.sh) + neue DLL
set -e
DLL=$(readlink -f $1); for w in g_MB2Schwung g_MB2Puffer ow_zweitschwert kampfart ow_buch openworld/lohn.txt openworld/tueren.txt ow_zuletzt "(Auftragsbuch)" gas_vorn openworld/grussworte.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; V=OpenWorld-v2.77-Auftragsbuch; N=OpenWorld-v2.78-Kampfgefuehl; S=$(mktemp -d); mkdir $S/x
unzip -q $P/pakete/$V.zip -d $S/x; mv $S/x/$V $S/$N
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
for w in openworld/tueren.txt openworld/duel_jt_library.txt openworld/lohn.txt; do unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | grep -q "^$w$" || { echo "fehlt $w"; exit 1; }; done
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]; cmp $S/$N/zzz_OpenWorld_Stimmen.pk3 $P/spieldateien/zzz_OpenWorld_Stimmen.pk3
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.78.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.78.pk3; rm -rf $S
