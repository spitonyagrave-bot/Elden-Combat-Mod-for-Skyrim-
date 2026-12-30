#!/bin/bash
# paket.sh DLL: v2.87 = nur neue und geaenderte Dateien gegen v2.86: DLL, zzz_OpenWorld.pk3 (/tmp/neu.pk3), Schrein, Coruscant (/tmp/karten, tools/karten.py), LIESMICH, zwei .bat
set -e
DLL=$(readlink -f $1); for w in ow_schrein ow_coruscant "[Schrein] Akt" "[Coruscant]" "Schneidersitz" "ist belegt" "KURS GESETZT" "Nachzuegler %d" ow_ragdoll_an ow_rd_gewicht quests_macht "Qual der Erinnerung" ow_galaxis openworld/netz.txt gx_brett KAMPF-WERKSTATT openworld/druck.txt ow_klammern openworld/ruestungen.txt ow_einschlag g_MB2Schwung g_MB2W_Rueckweg "Meine davor" quests_legenden crew_chronik ow_zweitschwert ow_buch openworld/tueren.txt; do grep -aqF "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; N=OpenWorld-v2.87-Unter-dem-Tempel; S=$(mktemp -d); mkdir $S/$N
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp /tmp/karten/zzz_OpenWorld_{Schrein,Coruscant}.pk3 $S/$N/
cp $D/paket/*.bat $S/$N/; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -tq $f; [ $(unzip -Z1 $f | sort | uniq -d | wc -l) = 0 ]; done
[ "$(unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | tail -1)" = shaders/ow_schutz.shader ]
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]; [ $(ls $S/$N | wc -l) = 7 ]
(cd $S; zip -q -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.87.pk3; cp /tmp/karten/*.pk3 $P/spieldateien/
ls -la $S/$N $P/pakete/$N.zip; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.87.pk3; rm -rf $S
