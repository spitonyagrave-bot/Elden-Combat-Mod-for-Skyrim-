#!/bin/bash
# paket.sh DLL: nur geaenderte Dateien (Regel Joel 30.12.): DLL, zzz_OpenWorld.pk3, zzz_MB2_Menue.pk3, LIESMICH, zwei .bat
set -e
DLL=$(readlink -f $1); for w in ow_ragdoll_an ow_rd_gewicht "Ragdolls: %s" quests_macht "Qual der Erinnerung" ow_galaxis openworld/netz.txt gx_brett KAMPF-WERKSTATT openworld/druck.txt ow_klammern openworld/ruestungen.txt ow_einschlag g_MB2Schwung ow_zweitschwert ow_buch openworld/tueren.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; N=OpenWorld-v2.83b-Lebende-Ragdolls; S=$(mktemp -d); mkdir $S/$N
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp /tmp/menue.pk3 $S/$N/zzz_MB2_Menue.pk3
cp $D/paket/*.bat $S/$N/; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -tq $f; [ $(unzip -Z1 $f | sort | uniq -d | wc -l) = 0 ]; done
[ "$(unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | tail -1)" = shaders/ow_schutz.shader ]
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]; [ $(grep -c zzz_MB2_Menue "$S/$N/1 - ZUERST Sicherung machen.bat") = 1 ]
(cd $S; zip -q -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.83b.pk3; cp /tmp/menue.pk3 $P/spieldateien/zzz_MB2_Menue-v2.83b.pk3
ls -la $S/$N $P/pakete/$N.zip; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; rm -rf $S
