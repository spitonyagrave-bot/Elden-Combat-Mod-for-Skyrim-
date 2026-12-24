#!/bin/bash
# run.sh INST NAME SEK: ein Ablauf aus /tmp/g im Testspiel, Ergebnis nach /tmp/g/NAME.log/.jpg/.txt
N=5 T=3 GEO=600x338 /home/user/work/t.sh $1 $(cat /tmp/g/$2.karte) /tmp/g/$2.cfg ${3:-170} > /tmp/g/$2.out 2>&1; cp /tmp/t/$1.log /tmp/g/$2.log; cp /tmp/t/$1.jpg /tmp/g/$2.jpg 2>/dev/null
grep -a "\[T\]\|Mission '\|Spielstand\|ERROR\|unable\|Reise\|loading map\|Szene\|Einsatz\|Quest\|Rebell\|WERT" /tmp/g/$2.log | grep -v "Ghoul\|Waypoint" | cut -c1-230 > /tmp/g/$2.txt
