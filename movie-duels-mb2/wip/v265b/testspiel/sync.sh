#!/bin/bash
# bringt den Mod-Code in das Testspiel und baut es
T=$(cat /tmp/testc); S=/home/user/md; D=/home/user/work/mdt/src; cd $S
for f in $(git diff --name-only HEAD; git ls-files -o --exclude-standard); do
 if git cat-file -e $T:$f 2>/dev/null && ! git diff --quiet HEAD $T -- $f; then git show HEAD:$f >/tmp/b_; git show $T:$f >/tmp/t_; git merge-file -p $f /tmp/b_ /tmp/t_ >/tmp/n_ || echo KONFLIKT $f; else cp $f /tmp/n_; fi
 cmp -s /tmp/n_ $D/$f || { cp /tmp/n_ $D/$f; echo "neu $f"; }
done
cd ../work/mdt/b 2>/dev/null || cd /home/user/work/mdt/b
timeout 900 make -j4 MovieDuels-gamex86_64 2>&1 | grep -E "error|Error|Built|warning: unused" | head -30
so=code/game/MovieDuels-gamex86_64.so; for d in . MD base; do cp $so /home/user/work/rmd/$d/; done
