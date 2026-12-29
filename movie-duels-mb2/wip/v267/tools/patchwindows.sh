#!/bin/bash
# patchwindows.sh QUELLE BASIS PATCH: does the patch apply the way GitHub does it on Windows (CRLF source, CRLF patch)?
# A hunk that touches the last line of a file without a line break at its end fails there and only there (first DLL run of v2.67).
cd "$1" || exit 1; T=$(mktemp -d); git worktree add -q --no-checkout $T/md $2; cp "$3" $T/p; cd $T/md
[ "$(basename "$PWD")" = md ] && [ "$PWD" = "$T/md" ] || { echo "KEIN ARBEITSBAUM ($2 muss ein Commit sein)"; exit 1; }
F=$(grep '^diff' $T/p | sed 's/.* b\///'); for f in $F; do git cat-file -e $2:$f 2>/dev/null && git checkout -q $2 -- $f && file $f | grep -q text && { E=$(tail -c1 $f | wc -l); sed -i 's/$/\r/' $f; [ $E = 0 ] && sed -i '$ s/\r$//' $f; }; done
sed 's/$/\r/' $T/p > $T/c; git -c core.autocrlf=true apply --check --whitespace=nowarn $T/c && echo passt; cd /; git -C "$1" worktree remove --force $T/md; rm -rf $T
