cp /home/user/w/md/code/game/g_openworld_*.inc /home/user/work/mdt/code/game/
cd /home/user/work/mdt/b && make -j4 MovieDuels-gamex86_64 > /tmp/make.log 2>&1; grep " error" /tmp/make.log; cp code/game/*.so /home/user/work/rmd/MD/; cp code/game/*.so /home/user/work/rmd/
rm -rf /home/user/work/rmd/MD/openworld; cp -r /home/user/w/n/openworld /home/user/work/rmd/MD/; cp /mnt/project-files/spieldateien/openworld/{dialoge,quests}.txt /home/user/work/rmd/MD/openworld/
rm -rf /home/user/work/rmd/home/MD/openworld
