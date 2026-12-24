#!/bin/bash
# paket.sh DLL: Gesamtpaket v2.69c aus dem v2.69-Paket. Daten aus /tmp/neu.pk3 (mach.sh) und /tmp/zzz_OpenWorld_{Gesichter,NarShaddaa}.pk3 (zusatz.py)
set -e
DLL=$(readlink -f $1); grep -aq "Hocker" $DLL || { echo "DLL ist alt"; exit 1; }; D=$(dirname $(readlink -f $0))/..; T=$D/../..; P=/mnt/project-files; N=OpenWorld-v2.69c-Testnotizen; S=$(mktemp -d)
unzip -q $P/pakete/OpenWorld-v2.69-Dienst.zip -d $S/alt; mv $S/alt/* $S/$N; rm -r $S/alt
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3; cp /tmp/zzz_OpenWorld_Gesichter.pk3 /tmp/zzz_OpenWorld_NarShaddaa.pk3 $S/$N/
{ cat $D/paket/LIESMICH-v269c.txt; echo "AUS v2.69b"; sed -n '/^NEU: DER PLATZ/,/^WIEDER LOSWERDEN/p' $D/../v269b/paket/LIESMICH-v269b.txt | sed '$d'
  echo "------------------------------------------------------------------------------------"; echo "AUS v2.69"; tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^DER NEUE EINSTIEG/,$p' | sed '/^NOCH NICHT DRIN/,/^$/d'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.69c.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/zzz_OpenWorld-v2.69c.pk3; ls -la $P/pakete/$N.zip; rm -rf $S
