#!/bin/bash
# ents.sh BASE: only the entities new (waypoints, sounds), light stays
B=$1; cd $(dirname $(readlink -f $0)); python3 karte.py $B | grep -E "points|small|rror"; ${Q3MAP2:-/home/user/work/netradiant-custom/install/q3map2.x86_64} -game ja -fs_basepath $(dirname $B) -onlyents $B/maps/ow_narshaddaa.map 2>&1 | grep -i "wrote\|error"
