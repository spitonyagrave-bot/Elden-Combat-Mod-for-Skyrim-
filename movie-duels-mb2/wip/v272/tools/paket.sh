#!/bin/bash
# paket.sh DLL BASE: Gesamtpaket v2.70d. ALT = Paket davor (Name ohne .zip), Daten aus /tmp/neu.pk3 (mach.sh), BASE = Bauordner des Trakts
set -e
DLL=$(readlink -f $1); B=$(readlink -f $2)
for w in dialoge_trakt.txt openworld/wege.txt ow_sterntrakt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
D=$(dirname $(readlink -f $0))/..; T=$D/../..; P=/mnt/project-files; Z=${ZIEL:-$P}; N=OpenWorld-v2.70d-Der-Verborgene-Pfad; S=$(mktemp -d); K=zzz_OpenWorld_TraktSieben.pk3
mkdir -p $S/pk/{maps,shaders,textures}; cp $B/maps/ow_sterntrakt.bsp $S/pk/maps/; cp $B/shaders/ow_tr.shader $B/schutz/ow_tr_schutz.shader $S/pk/shaders/
cp -r $B/textures/ow_tr $B/textures/ow_tr_himmel $S/pk/textures/; cp -r $D/../trakt/daten/. $S/pk/
unzip -q "$P/pakete/${ALT:?Name des Pakets davor}.zip" -d $S/alt; mv $S/alt/* $S/$N; rm -r $S/alt
(cd $S/pk; zip -q -9 -r $S/$N/$K .)
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3
# only what changed since v2.70, which is what Joel plays
rm -rf $S/v70; mkdir $S/v70; unzip -q $P/pakete/OpenWorld-v2.70-Akte-Nachbar.zip -d $S/v70
L="MovieDuels-gamex86_64.dll"; for f in $S/$N/*.pk3; do b=$(basename $f); cmp -s $f $S/v70/*/$b || L="$L|$b"; done; rm -r $S/v70
{ sed "/@DATEIEN@/{
s/.*/$(echo "$L" | sed 's/|/\\n/g; s/\(^\|\\n\)/\1    /g')/
}" $D/paket/LIESMICH-v270d.txt; echo "------------------------------------------------------------------------------------"; echo "AUS DEN VERSIONEN DAVOR"
  tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^WAS NEU IST/,$p'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt; head -20 $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
ls $S/$N/*Sicherung*.bat | wc -l
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $Z/pakete/$N.zip; cp /tmp/neu.pk3 $Z/spieldateien/zzz_OpenWorld-v2.70d.pk3; cp $S/$N/$K $Z/spieldateien/
ls $S/$N; sleep 10; cmp $S/p.zip $Z/pakete/$N.zip && unzip -tq $Z/pakete/$N.zip; cmp /tmp/neu.pk3 $Z/spieldateien/zzz_OpenWorld-v2.70d.pk3; ls -la $Z/pakete/$N.zip; rm -rf $S
