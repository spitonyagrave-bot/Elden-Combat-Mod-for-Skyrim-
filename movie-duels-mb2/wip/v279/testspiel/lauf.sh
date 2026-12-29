# lauf.sh INST NAME KARTE SEK [extra]: /tmp/g/NAME.cfg im Testspiel; Bilder /tmp/g/NAME.jpg
I=$1; N=$2; K=$3; S=$4; shift 4; cd $(dirname $(readlink -f $0))
W=${W:-1600} H=${H:-900} GEO=${GEO:-1066x600} T=${T:-2} bash ../../v276/tools/t.sh $I $K /tmp/g/$N.cfg $S +set ow_aktiv 1 "$@" | cut -c1-200 | tail -${Z:-8}; cp /tmp/t/$I.jpg /tmp/g/$N.jpg; cp /tmp/t/$I.log /tmp/g/$N.log
