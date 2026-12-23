#!/bin/bash
# run.sh SECONDS CFG MAP
cd /home/user/work/rmd; mkdir -p home/MD/screenshots; rm -f home/MD/screenshots/*; cp $2 MD/lauf.cfg
./gog.sh $1 +set fixedtime 50 +set com_maxfps 200 +set g_subtitles 1 +devmap $3 +exec lauf.cfg >/dev/null 2>&1
grep -n "\[T\]\|\[OpenWorld\].*\(viele\|max\)\|SIG\|^#\|ERROR\|\[Leben" log.txt | cut -c1-330 | tail -${N:-60}
