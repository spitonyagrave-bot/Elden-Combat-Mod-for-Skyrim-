W=/home/user/work; mkdir -p $W/rmd/MD $W/rmd/base/fonts $W/rmd/home/MD/screenshots; cd $W/rmd
T=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/schwarzerstern/testspiel
B=$W/mdt/b; cp $(find $B -name "MovieDuels-SP.x86_64" -type f) .; for f in $(find $B -name "MovieDuels*.so"); do cp $f .; cp $f MD/; cp $f base/; done
cp $T/gog.sh .; chmod +x gog.sh
mkdir -p base/ext_data base/ui MD/ext_data; touch base/ext_data/weapons.dat base/ext_data/items.dat base/ui/{menus,ingame,jahud}.txt base/MovieDuels-SP-default.cfg MD/MovieDuels-SP-default.cfg
mkdir -p t; cp $T/{stub.py,font.py} t/; echo "jedi_hm stormtrooper kyle jedi_hf jedi_tf" > t/modelle.txt; (cd t; python3 stub.py; python3 font.py)
cp /mnt/project-files/spieldateien/zzz_OpenWorld_Zivilisten.pk3 /mnt/project-files/spieldateien/karten/ffa_bespin_city.pk3 /mnt/project-files/spieldateien/zzz_Sternkarte.pk3 MD/; cp /mnt/project-files/spieldateien/zzz_OpenWorld-v2.64b.pk3 MD/zzz_OpenWorld.pk3
mkdir -p MD/openworld; cp /mnt/project-files/spieldateien/openworld/{dialoge,quests}.txt MD/openworld/
