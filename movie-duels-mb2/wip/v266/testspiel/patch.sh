#!/bin/bash
# patch.sh QUELLE: openworld-u8.patch aus dem Arbeitsstand QUELLE (alles eingecheckt oder nicht) gegen 2ee6492 + mb2
set -e
R=/home/user/elden-combat-mod-for-skyrim-; Q=$1; V=/home/user/work/mb2basis
cd /home/user/md
if [ ! -d $V ]; then git worktree add -f --detach $V 2ee6492 >/dev/null; cd $V; git apply --whitespace=nowarn $R/movie-duels-mb2/mb2-u8.patch; git add -A; git -c user.name=x -c user.email=x@x commit -qm mb2; fi
cd $Q; git add -A -N; git diff --binary $(git -C $V rev-parse HEAD) > /tmp/neu.patch
P=/home/user/work/pruef; rm -rf $P; git -C /home/user/md worktree prune; git -C /home/user/md worktree add -f --detach $P $(git -C $V rev-parse HEAD) >/dev/null
cd $P; git apply --whitespace=nowarn /tmp/neu.patch; git add -A; diff -rq --exclude=.git $P $Q || true
cp /tmp/neu.patch $R/movie-duels-mb2/openworld-u8.patch; ls -la /tmp/neu.patch; rm -rf $P
