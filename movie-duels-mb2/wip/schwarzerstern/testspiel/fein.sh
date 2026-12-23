# fein.sh: the good light + the newest entities -> test map and shot base
F=/home/user/work/fein/base; cp /home/user/work/entt/base/maps/ow_schwarzerstern.map $F/maps/
/home/user/work/netradiant-custom/install/q3map2.x86_64 -game ja -fs_basepath /home/user/work/fein -onlyents $F/maps/ow_schwarzerstern.map 2>&1 | grep -i "wrote\|error"
cp $F/maps/ow_schwarzerstern.bsp /home/user/work/rmd/MD/maps/; cp $F/maps/ow_schwarzerstern.bsp /home/user/work/run/base/maps/
