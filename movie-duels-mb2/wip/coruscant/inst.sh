#!/bin/bash
# inst.sh BASE N: Karte, Schiffe und Daten in das Testspiel rN
B=$1; W=/home/user/work/r$2/MD; mkdir -p $W/maps $W/textures $W/shaders $W/openworld $W/models/ow; cp $B/maps/ow_coruscant.bsp $W/maps/; cp -ru $B/textures/ow_co $W/textures/; cp $B/shaders/ow_co.shader $B/shaders/ow_jaeger.shader $W/shaders/; cp -r $B/models/ow/jaeger $W/models/ow/; cp $B/coruscant.txt $W/openworld/
