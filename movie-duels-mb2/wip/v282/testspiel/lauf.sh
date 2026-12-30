#!/bin/bash
# lauf.sh KARTE NAME... : vier zugleich, Ergebnis je Zeile
T=$(dirname $(dirname $(dirname $(readlink -f $0)))); K=$1; shift; printf '%s\n' "$@" | xargs -P 4 --process-slot-var=SL -I{} bash -c 'I=$((SL+1)); bash '$T'/v276/tools/t.sh $I '$K' /tmp/g/{}.cfg ${SEK:-170} >/dev/null 2>&1; cp /tmp/t/$I.log /tmp/g/{}.log; cp /tmp/t/$I.jpg /tmp/g/{}.jpg 2>/dev/null; echo "{} $(grep -a "\[Druck\]" /tmp/g/{}.log | tail -1 | cut -c1-150) | Takte $(grep -a "\[Druck\] rm" /tmp/g/{}.log | grep -o "Takt [0-9]*" | sort -u | wc -l) $(grep -a -c "unable to\|SIGSEGV\|ERR_DROP" /tmp/g/{}.log)"'
