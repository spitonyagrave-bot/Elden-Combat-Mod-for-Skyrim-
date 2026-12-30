#!/bin/bash
# paket.sh DLL : Paket v2.91 gegen v2.87 = DLL, zzz_OpenWorld.pk3 (/tmp/neu.pk3 aus mach.sh), Coruscant (/tmp/kneu aus coruscant_pk3.py), Weltall (spieldateien), LIESMICH, zwei .bat. NURTEST=1: nur pruefen
set -e
DLL=$(readlink -f $1); for w in ow_bg begegnungen.txt Tutaminis "kommt ans Ende des Weges" ow_rd_stehen ow_rd_schuss "Fall-Animation" ow_weltall Morgenwind "Selbst fliegen" Kopfgeldjaeger "KURS GESETZT" "Nachzuegler %d" ow_ragdoll_an ow_rd_gewicht quests_macht "Qual der Erinnerung" ow_galaxis KAMPF-WERKSTATT g_MB2W_Rueckweg quests_legenden crew_chronik crew_bucht openworld/druck.txt ow_schrein ow_cf; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; N=OpenWorld-v2.91-Begegnungen-und-Tutaminis; S=$(mktemp -d); mkdir $S/$N
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp /tmp/kneu/zzz_OpenWorld_Coruscant.pk3 $P/spieldateien/zzz_OpenWorld_Weltall.pk3 $S/$N/; sed 's/\r*$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt; cp $D/paket/*.bat $S/$N/
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -tq $f; [ $(unzip -Z1 $f | sort | uniq -d | wc -l) = 0 ]; done
[ "$(unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | tail -1)" = shaders/ow_schutz.shader ]
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]; [ -z "$NURTEST" ] || { ls -la $S/$N; exit 0; }
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.91.pk3; cp /tmp/kneu/zzz_OpenWorld_Coruscant.pk3 $P/spieldateien/
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.91.pk3 && unzip -tq $P/pakete/$N.zip; rm -rf $S
