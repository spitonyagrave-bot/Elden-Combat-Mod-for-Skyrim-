#!/bin/bash
B=$1; W=/home/user/work/r$2/MD; mkdir -p $W/maps $W/textures $W/shaders; cp $B/maps/ow_coruscant.bsp $W/maps/; cp -ru $B/textures/ow_co $W/textures/; cp $B/shaders/ow_co.shader $W/shaders/
