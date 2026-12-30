#!/bin/bash
# lauf.sh INST CFG SEK [KARTE]
E=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2
T=${T:-5} GEO=${GEO:-480x270} bash $E/wip/v276/tools/t.sh $1 ${4:-ffa_bespin_city} $E/wip/v288-ragdoll/testspiel/$2.cfg $3 +set fixedtime 16 +set r_fullbright 0 2>&1 | grep -v Killed | cut -c1-200 | tail -5; grep -av "ego visier" /tmp/t/$1.log | grep -a "RD\]\|\[T\]\|erworfen" | head -${Z:-30}
