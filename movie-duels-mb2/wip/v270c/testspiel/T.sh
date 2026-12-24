#!/bin/bash
# T.sh I KARTE CFG
bash /home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v271/tools/t.sh $1 $2 $3 ${4:-58} +set fixedtime 100 > /tmp/t/$1.aus 2>&1; tail -3 /tmp/t/$1.aus | cut -c1-200
