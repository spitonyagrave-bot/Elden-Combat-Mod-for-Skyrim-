#!/bin/bash
# inst.sh BASE INST...: Karten, Texturen, Shader in die Testspiele legen
B=$1; shift; D=$(dirname $(readlink -f $0))
for i in "$@"; do W=/home/user/work/r$i/MD; mkdir -p $W/{maps,textures,shaders,openworld,models/map_objects}
cp $B/maps/ow_{1313,hideout}.bsp $W/maps/; cp -ru $B/textures/ow_13 $B/textures/ow_13_himmel $W/textures/; cp $B/shaders/ow_13.shader $B/schutz/ow_13_schutz.shader $W/shaders/; cp -ru $B/models/map_objects/ow_13 $W/models/map_objects/
[ -d $D/daten/openworld ] && cp $D/daten/openworld/* $W/openworld/; for z in sound music; do [ -d $B/../klang/$z ] && cp -ru $B/../klang/$z $W/; done; done
