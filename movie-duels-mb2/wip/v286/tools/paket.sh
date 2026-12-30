#!/bin/bash
# paket.sh DLL: Paket v2.86b = Paket v2.86 (alles seit v2.82) mit neuer DLL, neuem zzz_OpenWorld.pk3 (/tmp/neu.pk3 aus mach86b.sh) und LIESMICH
set -e
DLL=$(readlink -f $1); for w in "Kopfgeldjaeger" "KURS GESETZT" "Nachzuegler %d" ow_ragdoll_an ow_rd_gewicht quests_macht "Qual der Erinnerung" ow_galaxis KAMPF-WERKSTATT g_MB2W_Rueckweg quests_legenden crew_chronik crew_bucht openworld/druck.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; V=OpenWorld-v2.86-Reisen-und-Testfehler; N=OpenWorld-v2.86b-Crew-und-Kopfgeldjaeger; S=$(mktemp -d); mkdir $S/x
unzip -q $P/pakete/$V.zip -d $S/x; mv $S/x/$V $S/$N; cp $S/$N/zzz_OpenWorld.pk3 $S/alt.pk3
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -tq $f; [ $(unzip -Z1 $f | sort | uniq -d | wc -l) = 0 ]; done
[ "$(unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | tail -1)" = shaders/ow_schutz.shader ]; cmp $S/$N/zzz_OpenWorld_Kopfgeld.pk3 $P/spieldateien/zzz_OpenWorld_Kopfgeld.pk3
diff <(unzip -Z1 $S/alt.pk3 | sort) <(unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | sort)
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.86b.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; rm -rf $S
