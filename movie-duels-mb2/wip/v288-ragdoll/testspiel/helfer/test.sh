# test.sh BREIT s1 s2 s3 s4 : bauen nicht, nur laufen und Boegen
C=$1; shift; SEK=${SEK:-40} bash /tmp/vier.sh "$@" 2>&1 | cut -c1-210; i=1; for s in "$@"; do bash /tmp/bogen.sh $i /tmp/t/x$i.jpg $C ${CR:-500x380+150+40} & i=$((i+1)); done; wait
