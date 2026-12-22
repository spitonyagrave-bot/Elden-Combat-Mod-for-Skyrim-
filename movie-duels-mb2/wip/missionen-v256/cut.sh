G=/home/user/movieduels/movieduels-sje-sp-rend2/code/game/g_openworld.cpp
a=$(grep -n 'bool OW_InKillZone(const vec3_t pos)' $G|cut -d: -f1); b=$(grep -n 'walking distance (in steps) of every spot' $G|cut -d: -f1); sed -n "$a,$((b-1))p" $G > netz.inc
g++ -O2 -w -o netz netz.cpp
