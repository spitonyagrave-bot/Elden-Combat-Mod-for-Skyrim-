#!/bin/bash
# bilder.sh BASE FILTER INST: pictures of the map from the real engine (needs the test game: wip/v267/testspiel, ow_tblick)
B=$1; F=${2:-.}; I=${3:-2}; D=$(dirname $(readlink -f $0)); W=/home/user/work/r$I/MD; mkdir -p $W/maps $W/textures $W/shaders
cp $B/maps/ow_schrein.bsp $W/maps/; cp -ru $B/textures/ow_sr $B/textures/ow_sr_himmel $W/textures/; cp $B/shaders/ow_sr.shader $W/shaders/
{ echo "con_notifytime 0"; echo "wait ${WARTE:-120}"; [ -n "$VORHER" ] && printf "$VORHER\n"; k=10; grep -E "$F" $D/views.txt | while read n p; do echo "ow_tblick $p"; echo "wait 12"; echo "screenshot $((k++))_$n"; echo "wait 3"; done; echo quit; } > /tmp/b$I.cfg
/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v276/tools/t.sh $I ow_schrein /tmp/b$I.cfg ${SEK:-100} +set r_ambientScale 1
