#!/bin/bash
# paket.sh DLL : v2.84 = alles Neue seit v2.82 (Regel Joel 30.12.: nur neue und geaenderte Dateien). Enthaelt v2.83 Crew, weil es nur EINE DLL gibt.
set -e
DLL=$(readlink -f $1); D=$(readlink -f $(dirname $0)/..); P=/mnt/project-files; A=$P/spieldateien/zzz_OpenWorld-v2.83.pk3; V=OpenWorld-v2.82-Neue-Machtkraefte; N=OpenWorld-v2.84-Parade
for w in g_MB2W_Rueckweg g_MB2W_Stand g_MB2Blendsprung "Meine davor" "Movie Battles" quests_legenden ow_legende crew_chronik quests_macht ow_galaxis openworld/netz.txt gx_brett g_MB2W_Sofort KAMPF-WERKSTATT openworld/druck.txt openworld/ruestungen.txt ow_zweitschwert openworld/lohn.txt openworld/tueren.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
rm -rf /tmp/a84p /tmp/paket82; mkdir -p /tmp/a84p; unzip -q $A -d /tmp/a84p; python3 -I $D/tools/daten.py /tmp/a84p/openworld /tmp/paket82/openworld
python3 $D/../v282/tools/packen.py $A /tmp/neu.pk3
S=$(mktemp -d); mkdir $S/x $S/$N; unzip -q $P/pakete/$V.zip -d $S/x; cp $S/x/$V/*Sicherung*.bat $S/$N/
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp $P/spieldateien/zzz_OpenWorld_Kopfgeld.pk3 $S/$N/; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
diff <(unzip -Z1 $A | sort) <(unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | sort) && echo "gleiche Dateiliste wie v2.83"
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]; [ "$(ls $S/$N | wc -l)" = 6 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.84.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.84.pk3; ls -la $P/pakete/$N.zip; rm -rf $S
