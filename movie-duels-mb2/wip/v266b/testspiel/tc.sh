# tc.sh : /tmp/g_ow.cpp als neue Testbasis
cd /home/user/work/mdt/src; T=$(cat /tmp/testc); B=$(git hash-object -w /tmp/g_ow.cpp); export GIT_INDEX_FILE=/tmp/idx_t; git read-tree $T; git update-index --cacheinfo 100644,$B,code/game/g_openworld.cpp; git -c user.name=x -c user.email=x@x commit-tree $(git write-tree) -p $T -m t > /tmp/testc.n && mv /tmp/testc.n /tmp/testc; unset GIT_INDEX_FILE
