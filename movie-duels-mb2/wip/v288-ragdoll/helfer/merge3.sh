# merge3.sh BRANCH : ihren Patch in meinen Codebaum mischen, danach Repo-Merge
set -e
R=/home/user/elden-combat-mod-for-skyrim-; W=/home/user/work/ow; B=claude/project-thread-$1
cd $R; git fetch -q origin $B; T=$(git rev-parse FETCH_HEAD); M=$(git merge-base HEAD $T)
git show $M:movie-duels-mb2/openworld-u8.patch > /tmp/base.patch; git show $T:movie-duels-mb2/openworld-u8.patch > /tmp/their.patch
cd $W; git add -A; git -c user.name=x -c user.email=x@x commit -qm wip || true; ME=$(git rev-parse HEAD)
rm -rf /tmp/mw; git worktree prune; git worktree add -q --detach /tmp/mw mb2base; cd /tmp/mw
c="git -c user.name=x -c user.email=x@x"
git apply --whitespace=nowarn /tmp/base.patch; git add -A; $c commit -qm base; BA=$(git rev-parse HEAD)
git rm -rq --cached . ; git checkout -q -f mb2base -- .; git clean -fdq; git apply --whitespace=nowarn /tmp/their.patch; git add -A; $c commit -qm theirs; TH=$(git rev-parse HEAD)
MT=$($c commit-tree $ME^{tree} -p $BA -m mine); git checkout -q --detach $MT
$c merge --no-edit $TH 2>&1 | tail -15 || true
git status --short | grep -E "^(UU|AA|U|.U)" || echo sauber
