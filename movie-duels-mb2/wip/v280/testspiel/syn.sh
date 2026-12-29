R=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2
which rsync >/dev/null && rsync -a --delete /home/user/w/md/code/ /home/user/work/ow/code/ || { rm -rf /home/user/work/ow/code; cp -r /home/user/w/md/code /home/user/work/ow/code; }
bash $R/wip/v280/testspiel/sync.sh
