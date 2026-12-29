#!/bin/bash
# paket.sh DLL: Paket v2.75. Daten aus /tmp/neu.pk3 (mach.sh), Menue aus /tmp/zzz_MB2_Menue.pk3 (menue.py)
set -e
DLL=$(readlink -f $1); for w in ow_schwertklang ow_schwertspur ow_lehnen ow_alarm/alarm.wav abfuehren gas_vorn openworld/grussworte.txt gr_stufe buergerm1; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; P=/mnt/project-files; N=OpenWorld-v2.75-Klare-Fehler; S=$(mktemp -d); mkdir $S/x
unzip -q $P/pakete/OpenWorld-v2.74b-Stimmen.zip -d $S/x; mv $S/x/OpenWorld-v2.74b-Stimmen $S/$N
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp /tmp/zzz_MB2_Menue.pk3 $S/$N/; sed 's/$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
python3 $D/../../tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) sound.txt $(grep -c 'sound/sound.txt' $S/z || true) letzte: $(tail -1 $S/z)"; done
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]; cmp $S/$N/zzz_OpenWorld_Stimmen.pk3 $P/spieldateien/zzz_OpenWorld_Stimmen.pk3
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.75.pk3; cp /tmp/zzz_MB2_Menue.pk3 $P/spieldateien/zzz_MB2_Menue-v2.75.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.75.pk3; cmp /tmp/zzz_MB2_Menue.pk3 $P/spieldateien/zzz_MB2_Menue-v2.75.pk3; rm -rf $S
