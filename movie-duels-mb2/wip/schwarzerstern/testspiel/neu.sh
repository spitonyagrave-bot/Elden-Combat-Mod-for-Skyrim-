# re-base my game code on the newest v2.62b: neu.sh COMMIT
set -e
R=/home/user/elden-combat-mod-for-skyrim-; cd $R
git show $1:movie-duels-mb2/openworld-u8.patch > /tmp/ow.patch
cd /home/user/work/md
OLD=$(git log --format=%h --grep='^ow62b' -1)
git branch -f alt_$(date +%s) b62b
git checkout -q --detach mb2base; git apply --index /tmp/ow.patch; git commit -qm "ow62b $1"
git cherry-pick $OLD..b62b
git checkout -q -B b62b
git diff --binary mb2base HEAD -- code > /tmp/stern-voll.patch
git log --oneline -5; git diff --stat $OLD HEAD~2 | tail -8
