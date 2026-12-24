#!/bin/bash
# lauf.sh KARTE SEK cfg1 [cfg2 ...]: parallele Testlaeufe, Bild /tmp/t/s.jpg
K=$1; S=$2; shift 2; T=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v268/testspiel; i=0
for c in "$@"; do i=$((i+1)); (W=1280 H=720 GEO=480x270 N=${N:-3} bash $T/../../v267/tools/t.sh $i $K $T/$c.cfg $S >/dev/null 2>&1) & done; wait
l=(); for j in $(seq $i); do l+=(/tmp/t/$j.jpg); done; montage "${l[@]}" -tile 1x -geometry +2+6 /tmp/t/s.jpg
