#!/bin/bash
S=$1; shift; i=0; for a in "$@"; do i=$((i+1)); ( cd /home/user/work/rmd$i; rm -rf home/MD/openworld home/MD/*.cfg home/MD/saves; rm -f MD/z*.cfg; cp /tmp/z*.cfg MD/ 2>/dev/null; N=2 ./sp.sh $S ${a%%:*} ${a##*:} > /tmp/o$i; cp log.txt /tmp/l$i; cd home/MD/screenshots; ls *.jpg >/dev/null 2>&1 && montage -label '%f' *.jpg -tile 3x -geometry 640x360+2+2 /tmp/m$i.jpg ) & done; wait
