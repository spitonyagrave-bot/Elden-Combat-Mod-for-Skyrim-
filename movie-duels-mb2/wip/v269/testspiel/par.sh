#!/bin/bash
# par.sh SEK "INST KARTE CFG" ...
S=$1; shift; W=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip
for x in "$@"; do set -- $x; (W=${WW:-1280} H=${HH:-720} GEO=${GEO:-640x360} N=45 bash $W/v267/tools/t.sh $1 $2 $W/v269/testspiel/$3.cfg $S > /tmp/t$1.txt 2>&1)& done; wait
