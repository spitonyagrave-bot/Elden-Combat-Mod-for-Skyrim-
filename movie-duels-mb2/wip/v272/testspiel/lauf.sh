#!/bin/bash
# lauf.sh INST CFG SEK [KARTE]
N=120 /home/user/work/t.sh $1 ${4:-duel_dantooine_enclave} $2 ${3:-400} > /tmp/g/$1.out 2>&1
grep -a "\[T\]\|Mission '\|Spielstand\|ERROR\|unable\|Reise\|loading map\|Szene" /tmp/t/$1.log | cut -c1-230 > /tmp/g/$1.txt
