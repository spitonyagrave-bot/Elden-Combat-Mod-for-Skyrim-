#!/bin/bash
# paket.sh BASE DLL DATEN-PK3: zzz_OpenWorld_NarShaddaa.pk3 and the package v2.68 for Joel (from the v2.67b package). Power-of-two check at the end.
set -e
B=$(readlink -f $1); DLL=$(readlink -f $2); O=$(readlink -f $3); D=$(dirname $(readlink -f $0)); N=OpenWorld-v2.68-Deine-Crew; S=$(mktemp -d); P=/mnt/project-files
mkdir -p $S/pk/{maps,shaders,textures}; cp $B/maps/ow_narshaddaa.bsp $S/pk/maps/; cp $B/shaders/ow_ns.shader $B/schutz/ow_ns_schutz.shader $S/pk/shaders/
cp -r $B/textures/ow_ns $B/textures/ow_ns_himmel $S/pk/textures/; cp -r $D/daten/. $S/pk/; cp -r $B/../klang/{sound,music} $S/pk/
unzip -q $P/pakete/OpenWorld-v2.67b-Die-Kammer-unter-Ossus.zip -d $S/alt; mv $S/alt/* $S/$N; cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp $O $S/$N/zzz_OpenWorld.pk3
{ cat $D/paket/LIESMICH-v268.txt; tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^NEU IN v2.67: WERKBANK/,$p'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt
(cd $S/pk; find . -type f | grep -v schutz | zip -q -9 $S/$N/zzz_OpenWorld_NarShaddaa.pk3 -@; zip -q -9 $S/$N/zzz_OpenWorld_NarShaddaa.pk3 shaders/ow_ns_schutz.shader)
python3 $D/../../tools/pow2check.py $S/$N
(cd $S; zip -q -r $S/p.zip $N; cp $S/p.zip $P/pakete/$N.zip); cp $S/$N/zzz_OpenWorld_NarShaddaa.pk3 $P/spieldateien/; cp $O $P/spieldateien/zzz_OpenWorld-v2.68.pk3
ls -la $S/$N; unzip -l $S/$N/zzz_OpenWorld_NarShaddaa.pk3 | awk '{print $4}' | cut -d/ -f1,2 | sort | uniq -c; rm -rf $S
