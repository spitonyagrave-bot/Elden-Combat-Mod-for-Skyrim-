#!/bin/bash
# paket.sh DLL STIMMEN-ORDNER(mit sound/): Paket v2.74b. Daten aus /tmp/neu.pk3 (mach.sh)
set -e
DLL=$(readlink -f $1); for w in openworld/grussworte.txt ow_tippen ow_leiser buergerm1 fratze openworld/gang.txt gr_stufe; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; N=OpenWorld-v2.74b-Stimmen; S=$(mktemp -d); mkdir $S/$N $S/x
unzip -q $P/pakete/OpenWorld-Stimmen-3-Ton-Reparatur.zip -d $S/x; cp $S/x/*/*.bat $S/$N/
python3 -I $D/../stimmen/tools/paket.py - $2 $S/x/OpenWorld-Stimmen-3-Ton-Reparatur $S/st.zip "v2.74b"; mv $S/zzz_OpenWorld_Stimmen.pk3 $S/$N/
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) sound.txt $(grep -c 'sound/sound.txt' $S/z || true) letzte: $(tail -1 $S/z)"; done
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.74b.pk3; cp $S/$N/zzz_OpenWorld_Stimmen.pk3 $P/spieldateien/
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.74b.pk3; cmp $S/$N/zzz_OpenWorld_Stimmen.pk3 $P/spieldateien/zzz_OpenWorld_Stimmen.pk3; rm -rf $S
