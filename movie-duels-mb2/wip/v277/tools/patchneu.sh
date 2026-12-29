#!/bin/bash
# patchneu.sh QUELLE: schreibt openworld-u8.patch neu (QUELLE = MovieDuels 2ee6492 mit beiden Patches und Aenderungen im Arbeitsordner). Aendert dort nichts am Index.  Basis ist immer 2ee6492, nicht HEAD (dort hat wp_saber.cpp andere Leerzeilen, der Windows-Bau bricht dann ab).
P=$(readlink -f $(dirname $0)/../../..); cd $1 || exit 1; export GIT_INDEX_FILE=$(mktemp -u)
git read-tree 2ee6492 && git apply --cached --whitespace=nowarn $P/mb2-u8.patch && B=$(git write-tree) && git add -A -- code/game code/cgame && N=$(git write-tree) && git diff --binary $B $N -- code > /tmp/owneu.patch
rm -f $GIT_INDEX_FILE; diff <(grep ^diff $P/openworld-u8.patch) <(grep ^diff /tmp/owneu.patch); ls -l /tmp/owneu.patch; echo "Basis $B"
