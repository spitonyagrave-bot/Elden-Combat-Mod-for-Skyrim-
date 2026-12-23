#!/bin/bash
# paket.sh BASE DLL DATEN.pk3 ZIEL: pk3 of the station + the package for Joel. Pictures are checked for power-of-two sizes.
set -e
B=$(readlink -f $1); DLL=$2; DATEN=$3; Z=$4; D=$(dirname $(readlink -f $0)); T=$D/../../tools; N=OpenWorld-Schwarzer-Stern; S=$(mktemp -d)
mkdir -p $S/pk/{maps,shaders,openworld,textures} $S/$N/Sternkarte-v33/dateien
cp $B/maps/ow_schwarzerstern.bsp $S/pk/maps/; cp $B/shaders/ow_ss.shader $S/pk/shaders/
cp $B/shaders/ow_ss_schutz.shader $S/pk/shaders/ && cp -r $B/textures/ow_ss $B/textures/ow_ss_himmel $S/pk/textures/; cp $D/daten/openworld/dialoge_stern.txt $S/pk/openworld/
(cd $S/pk; zip -q -9 -r $S/$N/zzz_OpenWorld_SchwarzerStern.pk3 .)
cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp $DATEN $S/$N/zzz_OpenWorld.pk3
cp $T/*.bat $S/$N/; sed 's/\r*$/\r/' $D/paket/LIESMICH.txt > $S/$N/LIESMICH.txt
A=/mnt/project-files/pakete/OpenWorld-v2.62b-Testnotizen.zip; unzip -q $A '*/Sternkarte-v32/*' '*/zzz_OpenWorld_Zivilisten.pk3' -d $S/alt; cp -r $S/alt/*/Sternkarte-v32/. $S/$N/Sternkarte-v33/; cp $S/alt/*/zzz_OpenWorld_Zivilisten.pk3 $S/$N/
cp $D/../sternkarte-v33/sternkarte.menu $S/$N/Sternkarte-v33/dateien/; python3 $D/../sternkarte-v33/bilder.py $S/sk >/dev/null
cp $S/sk/gfx/ow/sk/p_schlund.tga $S/$N/Sternkarte-v33/dateien/gfx/ow/sk/
printf "STERNKARTE v33 = v32 (aus v2.62b) mit dem Ort DER SCHLUND.\r\nInstallieren: \"Sternkarte-Installieren.bat\" doppelklicken (baut zzz_Sternkarte.pk3 neu).\r\n" > $S/$N/Sternkarte-v33/LIESMICH.txt
python3 $T/pow2check.py $S/$N
rm -f $Z; (cd $S; zip -q -r $S/p.zip $N); cp $S/p.zip $Z
cp $S/$N/zzz_OpenWorld_SchwarzerStern.pk3 /mnt/project-files/spieldateien/
ls -la $S/$N; rm -rf $S
