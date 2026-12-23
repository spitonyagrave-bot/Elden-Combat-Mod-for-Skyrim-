# ents.sh: new entities into the test map
cd /home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/schwarzerstern; B=/home/user/work/entt/base
python3 karte.py $B | grep "points\|small"; /home/user/work/netradiant-custom/install/q3map2.x86_64 -game ja -fs_basepath /home/user/work/entt -onlyents $B/maps/ow_schwarzerstern.map 2>&1 | grep -i "wrote\|error"
cp $B/maps/ow_schwarzerstern.bsp /home/user/work/rmd/MD/maps/
