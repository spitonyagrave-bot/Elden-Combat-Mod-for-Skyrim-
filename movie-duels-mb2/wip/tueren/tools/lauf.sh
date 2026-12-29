# lauf.sh INST STARTKARTE SEK "id id id" [extra]: walks through the doors one after the other, picture after each arrival
I=$1; K=$2; S=$3; n=0; D=/home/user/work/r$I/MD; mkdir -p $D
for id in $4 ENDE; do { echo "ow_tuer"; echo "ow_uhr"; [ $n = 0 ] && cat /tmp/x$I.txt 2>/dev/null; echo "set ow_verfolgt ${VF}"; echo "ow_crew"; echo "ow_tlist"; echo "wait ${WT:-40}"; echo "screenshot a$((100+n))"; echo "wait 6"; [ $id = ENDE ] && echo "quit" || { [ $id = USE ] && { echo "+use"; echo "wait 10"; echo "-use"; } || echo "ow_tuer geh $id"; }; } > $D/tt$n.cfg; n=$((n+1)); done
echo "wait 5" > /tmp/g/l$I.cfg; shift 4
T=3 GEO=640x360 W=${W:-640} H=${H:-360} bash /home/user/repo/movie-duels-mb2/wip/v276/tools/t.sh $I $K /tmp/g/l$I.cfg $S +set tt_an 1 +set r_gamma 1.6 +set ow_aktiv 1 "$@" 2>&1 | grep -i exit
grep -a -A9 "\[Tueren\]" /tmp/t/$I.log | grep -a "Tueren\|fest\|gesucht\|FEHLT\|ERROR" | cut -c1-170
