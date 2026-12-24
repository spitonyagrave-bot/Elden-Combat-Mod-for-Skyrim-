#!/bin/bash
# bau.sh ZIEL [Licht-Zusaetze]: Karte uebersetzen
B=$1; shift; Q=${Q3MAP2:-/home/user/work/netradiant-custom/install/q3map2.x86_64}; M=$B/maps/ow_narshaddaa.map; F=$(dirname $B); D=$(dirname $(readlink -f $0))
set -o pipefail
(cd $D && python3 karte.py $B) || exit 1
$Q -game ja -fs_basepath $F -meta -samplesize ${SAMPLE:-16} $M 2>&1 | tee /tmp/ns_bsp.log | grep -aiE "leak|warning|error|duplicate|seconds|degenerate" | sort | uniq -c | sort -rn | head -${LINES_:-14}
[ -e ${M%.map}.lin ] && echo "!!! LEAK" && tail -3 ${M%.map}.lin
$Q -game ja -fs_basepath $F -vis ${VIS:--fast} $M 2>&1 | grep -aiE "error|average|seconds" | tail -2
$Q -game ja -fs_basepath $F -light -pointscale ${HELL:-1.8} "$@" $M 2>&1 | tee /tmp/ns_light.log | grep -aiE "error|warning|seconds|lightmaps|Lights" | sort | uniq -c | tail -8
ls -la ${M%.map}.bsp
