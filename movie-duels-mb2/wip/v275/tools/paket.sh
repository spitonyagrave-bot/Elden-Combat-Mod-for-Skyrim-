#!/bin/bash
# paket.sh DLL: Paket v2.73 aus dem Paket v2.72. Daten aus /tmp/neu.pk3 (mach.sh). Liesmich nennt die Dateien gegen v2.72 und gegen v2.70
set -e
DLL=$(readlink -f $1); for w in openworld/zweige.txt zw_stimmung openworld/separatisten.txt ku_wette "kein Platz" fw_teil openworld/wege.txt dialoge_trakt.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; T=$D/../..; P=/mnt/project-files; N=OpenWorld-v2.73-Ersatz-und-Kurs; S=$(mktemp -d); DAT=zzz_OpenWorld-v2.73.pk3
for v in OpenWorld-v2.72-Die-Rechnung OpenWorld-v2.70-Akte-Nachbar; do unzip -q $P/pakete/$v.zip -d $S; done
cp -r $S/OpenWorld-v2.72-Die-Rechnung $S/$N; cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3
liste() { for f in $S/$N/*.dll $S/$N/*.pk3; do b=$(basename $f); cmp -s $f $S/$1/$b || echo "    $b"; done; }
liste OpenWorld-v2.72-Die-Rechnung > $S/a; liste OpenWorld-v2.70-Akte-Nachbar > $S/b
{ sed -e "/@DATEIEN72@/{r $S/a" -e 'd}' -e "/@DATEIEN70@/{r $S/b" -e 'd}' $D/paket/LIESMICH-gesamt.txt; echo "------------------------------------------------------------------------------------"; echo "AUS DEN VERSIONEN DAVOR"
  tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^WAS NEU IST/,$p'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt; head -26 $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/$DAT
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/$DAT; ls -la $P/pakete/$N.zip; rm -rf $S
