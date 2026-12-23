#!/bin/bash
# paket.sh BASE DLL ZIEL: pk3 of the level + the package for Joel (v2.67 with the new DLL and one file more). Power-of-two check at the end.
set -e
B=$(readlink -f $1); DLL=$2; Z=$3; D=$(dirname $(readlink -f $0)); N=OpenWorld-v2.67b-Die-Kammer-unter-Ossus; S=$(mktemp -d)
mkdir -p $S/pk/{maps,shaders,textures}; cp $B/maps/ow_ossus.bsp $S/pk/maps/; cp $B/shaders/ow_os.shader $B/schutz/ow_os_schutz.shader $S/pk/shaders/
cp -r $B/textures/ow_os $B/textures/ow_os_himmel $S/pk/textures/; cp -r $D/daten/. $S/pk/
unzip -q /mnt/project-files/pakete/OpenWorld-v2.67-Klinge-und-Erbe.zip -d $S/alt; mv $S/alt/* $S/$N; cp $DLL $S/$N/MovieDuels-gamex86_64.dll
{ cat $D/paket/LIESMICH-ossus.txt; tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^NEU IN v2.67: WERKBANK/,$p'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt
(cd $S/pk; zip -q -9 -r $S/$N/zzz_OpenWorld_Ossus.pk3 .)
python3 $D/../../tools/pow2check.py $S/$N
rm -f $Z; (cd $S; zip -q -r $S/p.zip $N); cp $S/p.zip $Z; cp $S/$N/zzz_OpenWorld_Ossus.pk3 /mnt/project-files/spieldateien/
ls -la $S/$N; rm -rf $S
