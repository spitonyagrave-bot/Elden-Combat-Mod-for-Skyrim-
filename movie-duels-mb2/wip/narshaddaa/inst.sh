#!/bin/bash
# inst.sh BASE INST...: put map, textures, shaders and dialogues into the test games
B=$1; shift; D=$(dirname $(readlink -f $0))
for i in "$@"; do W=/home/user/work/r$i/MD; mkdir -p $W/maps $W/textures $W/shaders $W/openworld
cp $B/maps/ow_narshaddaa.bsp $W/maps/; cp -ru $B/textures/ow_ns $B/textures/ow_ns_himmel $W/textures/; cp $B/shaders/ow_ns.shader $W/shaders/; cp $B/schutz/ow_ns_schutz.shader $W/shaders/; cp $D/daten/openworld/* $W/openworld/; cp -ru $B/../klang/{sound,music} $W/; done
