#!/bin/bash
# paket.sh DLL: Paket v2.82 = VORGAENGER (Name in pakete/ ohne .zip) + /tmp/neu.pk3 (mach.sh) + Rishi (rishi.sh) + Stimmen + neue DLL
set -e
DLL=$(readlink -f $1); for w in quests_macht "Qual der Erinnerung" gfx/ow_macht ow_galaxis openworld/netz.txt gx_brett weltgast g_MB2W_Sofort KAMPF-WERKSTATT gfx/ow/geist_weg gfx/ow/warn_rand openworld/druck.txt ow_klammern duel_rishi2 openworld/ruestungen.txt ow_einschlag models/ow/aufsatz "ky_dunkel" g_MB2Schwung ow_zweitschwert kampfart ow_buch openworld/lohn.txt openworld/tueren.txt "(Auftragsbuch)" gas_vorn openworld/grussworte.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; V=${V:-OpenWorld-v2.81-Lebendige-Galaxis}; N=OpenWorld-v2.82-Neue-Machtkraefte; S=$(mktemp -d); mkdir $S/x
unzip -q $P/pakete/$V.zip -d $S/x; mv $S/x/* $S/$N
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp $P/spieldateien/zzz_OpenWorld_Einschlaege.pk3 $P/spieldateien/zzz_OpenWorld_Rishi.pk3 $S/$N/; cp $P/spieldateien/zzz_Sternkarte-neu.pk3 $S/$N/zzz_Sternkarte.pk3; cp $P/spieldateien/zzz_OpenWorld_Stimmen.pk3 $S/$N/; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
for w in openworld/quests_macht.txt shaders/ow_macht.shader openworld/netz.txt openworld/ensembles_galaxis.txt openworld/quests_galaxis.txt models/map_objects/ow/brett.md3 models/map_objects/ow/gitter.md3 shaders/ow_vergehen.shader shaders/ow_warnung.shader gfx/ow/warn_rand.jpg openworld/tueren.txt openworld/duel_jt_library.txt openworld/lohn.txt openworld/ruestungen.txt openworld/druck.txt openworld/duel_rishi2.txt models/ow/aufsatz/fernrohr.md3 gfx/ow/rt_kopf.tga shaders/ow_v279.shader; do unzip -Z1 $S/$N/zzz_OpenWorld.pk3 | grep -q "^$w$" || { echo "fehlt $w"; exit 1; }; done
unzip -p $S/$N/zzz_OpenWorld.pk3 openworld/ruestungen.txt | grep -q "satz t_" && { echo "Testsaetze im Paket"; exit 1; }
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]; [ $(stat -c %s $S/$N/zzz_OpenWorld_Stimmen.pk3) -ge 50184526 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.82.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.82.pk3; rm -rf $S
