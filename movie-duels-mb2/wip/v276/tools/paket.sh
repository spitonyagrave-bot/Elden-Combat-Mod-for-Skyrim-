#!/bin/bash
# paket.sh DLL [KARTENBASIS] [KLANG]: Paket v2.74 aus dem Paket v2.73. Daten aus /tmp/neu.pk3 (mach.sh), Karten samt Klang in eigener pk3
set -e
DLL=$(readlink -f $1); for w in openworld/zweige.txt zw_stimmung openworld/gang.txt gr_stufe clan_mit openworld/wege.txt dialoge_trakt.txt; do grep -aq "$w" $DLL || { echo "DLL ist alt: $w fehlt"; exit 1; }; done
B=${2:-/home/user/work/l13/base}; K=${3:-/home/user/work/l13/klang}
D=$(dirname $(readlink -f $0))/..; T=$D/../..; P=/mnt/project-files; N=OpenWorld-v2.74-Unterwelt; S=$(mktemp -d); DAT=zzz_OpenWorld-v2.74.pk3; KA=zzz_OpenWorld_Level1313.pk3
for v in OpenWorld-v2.73-Ersatz-und-Kurs OpenWorld-v2.70-Akte-Nachbar; do unzip -q $P/pakete/$v.zip -d $S; done
cp -r $S/OpenWorld-v2.73-Ersatz-und-Kurs $S/$N; cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp /tmp/neu.pk3 $S/$N/zzz_OpenWorld.pk3
# Karten-pk3: der Schutz-Shader liegt als letzte Datei darin
mkdir -p $S/k/{maps,shaders,textures,models/map_objects}; cp $B/maps/ow_{1313,hideout}.bsp $S/k/maps/; cp -r $B/textures/ow_13 $B/textures/ow_13_himmel $S/k/textures/; cp -r $B/models/map_objects/ow_13 $S/k/models/map_objects/
cp $B/shaders/ow_13.shader $B/schutz/ow_13_schutz.shader $S/k/shaders/; for z in sound music; do [ -d $K/$z ] && cp -r $K/$z $S/k/; done
(cd $S/k; find . -name "*.obj" -delete; find . -name "*.mtl" -delete; find . -type d -empty -delete; zip -q -r $S/$N/$KA . -x shaders/ow_13_schutz.shader; zip -q $S/$N/$KA shaders/ow_13_schutz.shader)
[ -s $K/quellen.txt ] && sed 's/$/\r/' $K/quellen.txt > "$S/$N/Klang-Quellen.txt"
liste() { for f in $S/$N/*.dll $S/$N/*.pk3; do b=$(basename $f); cmp -s $f $S/$1/$b || echo "    $b"; done; }
liste OpenWorld-v2.73-Ersatz-und-Kurs > $S/a; liste OpenWorld-v2.70-Akte-Nachbar > $S/b
{ sed -e "/@DATEIEN73@/{r $S/a" -e 'd}' -e "/@DATEIEN70@/{r $S/b" -e 'd}' -e "/@KLANG@/{r $D/paket/klang.txt" -e 'd}' $D/paket/LIESMICH-gesamt.txt; echo "------------------------------------------------------------------------------------"; echo "AUS DEN VERSIONEN DAVOR"
  tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^WAS NEU IST/,$p'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt; head -26 $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N
for f in $S/$N/*.pk3; do unzip -Z1 $f > $S/z; echo "$(basename $f) $(wc -l < $S/z) doppelt $(sort $S/z | uniq -d | wc -l) letzte: $(tail -1 $S/z)"; done
[ $(ls $S/$N/*Sicherung*.bat | wc -l) = 2 ]
(cd $S; zip -q -1 -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp /tmp/neu.pk3 $P/spieldateien/$DAT; cp $S/$N/$KA $P/spieldateien/
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; cmp /tmp/neu.pk3 $P/spieldateien/$DAT; ls -la $P/pakete/$N.zip; rm -rf $S
