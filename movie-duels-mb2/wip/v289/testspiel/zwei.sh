#!/bin/bash
# zwei.sh SEK A B : zwei Laeufe nebeneinander (cfg-Namen ohne Endung), Boegen /tmp/t/1.jpg und 2.jpg
S=$(readlink -f $(dirname $0)); T=$S/../../v276/tools/t.sh; Z=$1; shift; i=1
for n in "$@"; do T=${T_:-3} GEO=${GEO:-640x360} bash $T $i ${K:-ffa_bespin_city} $S/$n.cfg $Z 2>&1 | grep -v "Killed\|ego visier\|spawn NPC" & i=$((i+1)); done; wait
