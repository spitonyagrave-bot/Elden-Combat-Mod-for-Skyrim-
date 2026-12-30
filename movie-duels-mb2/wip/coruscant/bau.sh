#!/bin/bash
# bau.sh BASE [light options]
B=$1; shift; Q=${Q3MAP2:-/home/user/work/netradiant-custom/install/q3map2.x86_64}; M=$B/maps/ow_coruscant.map; F=$(dirname $B); D=$(dirname $(readlink -f $0)); set -o pipefail
(cd $D && python3 karte.py $B) || exit 1
$Q -game ja -fs_basepath $F -meta -mv 999 -mi 5900 $M 2>&1 | grep -aiE "leak|warning|error|duplicate|seconds|degenerate|MAX_" | sort | uniq -c | sort -rn | head -14
[ -e ${M%.map}.lin ] && echo "!!! LEAK"
$Q -game ja -fs_basepath $F -vis -fast $M 2>&1 | grep -aiE "error|average|seconds" | tail -2
$Q -game ja -fs_basepath $F -light "$@" $M 2>&1 | grep -aiE "error|warning|seconds|lightmaps|Lights" | sort | uniq -c | tail -8
ls -la ${M%.map}.bsp
