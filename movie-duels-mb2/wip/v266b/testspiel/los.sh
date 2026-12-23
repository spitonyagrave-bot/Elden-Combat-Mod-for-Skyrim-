#!/bin/bash
# los.sh KARTE CFG INST SEK : ein Lauf, Bilder nach /tmp/w/b3/KARTE_*.jpg
mkdir -p /tmp/w/b3; cd /home/user/work/r$3; cp $2 MD/lauf.cfg
SDL_VIDEODRIVER=x11 DISPLAY=:$((50+$3)) LIBGL_ALWAYS_SOFTWARE=1 SDL_AUDIODRIVER=dummy timeout -s KILL ${4:-75} ./MovieDuels-SP.x86_64 +set fs_basepath . +set fs_homepath home +set fs_game MD +set s_initsound 0 +set r_mode -1 +set r_customwidth ${W:-640} +set r_customheight ${H:-360} +set r_fullscreen 0 +set r_DynamicGlow 0 +set r_ext_compress_textures 0 +set fixedtime 50 +set com_maxfps 200 +set g_char_model stormie +set g_char_skin_head model_default +set g_char_skin_torso model_default +set g_char_skin_legs model_default +set r_picmip 1 ${X} +devmap $1 +exec lauf.cfg > log.txt 2>&1
cp log.txt /tmp/w/log_$1.txt
for s in home/MD/screenshots/*; do [ -f "$s" ] && mv "$s" /tmp/w/b3/$1_$(basename "$s"); done
