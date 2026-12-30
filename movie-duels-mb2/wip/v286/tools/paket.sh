#!/bin/bash
# paket.sh DLL: Paket v2.83 = nur neue und geaenderte Dateien gegen v2.82 (Joel, 30.12.): DLL, zzz_OpenWorld.pk3 (/tmp/neu.pk3), Kopfgeld (/tmp/kopfgeld.pk3), zwei Sicherungs-.bat, LIESMICH
set -e
DLL=$(readlink -f $1); for w in quests_legenden ow_legende crew_chronik crew_bucht quests_macht "Qual der Erinnerung" gfx/ow_macht ow_galaxis openworld/netz.txt gx_brett weltgast g_MB2W_Sofort KAMPF-WERKSTATT gfx/ow/geist_weg openworld/druck.txt duel_rishi2 openworld/ruestungen.txt ow_einschlag "ky_dunkel" g_MB2Schwung ow_zweitschwert ow_buch openworld/lohn.txt openworld/tueren.txt "(Auftragsbuch)" openworld/grussworte.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; V=OpenWorld-v2.82-Neue-Machtkraefte; N=OpenWorld-v2.83-Crew-und-Kopfgeldjaeger; S=$(mktemp -d); mkdir $S/x $S/$N
unzip -q $P/pakete/$V.zip -d $S/x; cp $S/x/$V/*Sicherung*.bat $S/$N/
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp /tmp/kopfgeld.pk3 $S/$N/zzz_OpenWorld_Kopfgeld.pk3; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
# alles aus v2.82 noch da?
diff <(unzip -Z1 $S/x/$V/zzz_OpenWorld.pk3 | sort) <(unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | sort) || true
unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | grep -q "^openworld/quests_legenden.txt$"
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.83.pk3; cp /tmp/kopfgeld.pk3 $P/spieldateien/zzz_OpenWorld_Kopfgeld.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.83.pk3; ls -la $P/pakete/$N.zip; rm -rf $S
