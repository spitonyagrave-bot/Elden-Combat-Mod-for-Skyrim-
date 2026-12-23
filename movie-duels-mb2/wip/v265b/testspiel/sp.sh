#!/bin/bash
# sp.sh SEK CFG KARTE : bricht ab, sobald das Spiel haengt oder faellt
cd /home/user/work/rmd; rm -f home/MD/screenshots/* log.txt; cp $2 MD/lauf.cfg
./gog.sh $1 +set fixedtime 50 +set com_maxfps 200 +set g_subtitles 1 +set g_char_model ${M:-stormie} +set g_char_skin_head ${K:-model_default} +set g_char_skin_torso ${T:-model_default} +set g_char_skin_legs ${B:-model_default} +devmap $3 +exec lauf.cfg >/dev/null 2>&1 &
P=$!
for i in $(seq $1); do sleep 1; if grep -q "unable to continue\|messagebox\|^ERROR: \|SIGSEGV\|SIGABRT" log.txt 2>/dev/null; then sleep 3; break; fi; pgrep -f MovieDuels-SP.x86 >/dev/null || [ $i -lt 3 ] || break; done
pkill -9 -P $P; pgrep -f "rmd MovieDuels-SP.x86_64" | xargs -r kill -9
echo "nach $i s"; ls home/MD/screenshots | wc -l; tail -n ${N:-15} log.txt | cut -c1-250
