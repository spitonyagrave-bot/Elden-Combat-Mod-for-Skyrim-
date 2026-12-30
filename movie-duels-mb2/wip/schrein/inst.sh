#!/bin/bash
# inst.sh BASE INST: put map, textures, shaders, dialogues and hilt into the test game
B=$1; D=$(dirname $(readlink -f $0)); W=/home/user/work/r$2/MD; mkdir -p $W/maps $W/textures $W/shaders $W/openworld $W/ext_data/sabers
cp $B/maps/ow_schrein.bsp $W/maps/; cp -ru $B/textures/ow_sr $B/textures/ow_sr_himmel $W/textures/; cp $B/shaders/ow_sr.shader $W/shaders/; cp $D/daten/openworld/* $W/openworld/; cp $D/daten/ext_data/sabers/* $W/ext_data/sabers/
