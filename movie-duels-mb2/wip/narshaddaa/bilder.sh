#!/bin/bash
# bilder.sh DATEI: Ansichten der Karte mit dem echten Zeichner, Bogen in /tmp/blatt.jpg
R=/home/user/work/ns/run; cp $1 $R/base/s.txt; cd $R; for f in $(find /home/user/work/mdt/b -name "MovieDuels*.so"); do for z in . base; do ln -sf $f $z/; done; done; ln -sf /home/user/work/mdt/b/MovieDuels-SP.x86_64 .
rm -rf home/*/screenshots; [ -e /tmp/.X11-unix/X70 ] || { Xvfb :70 -screen 0 1280x800x24 >/dev/null 2>&1 & sleep 1; }
SDL_VIDEODRIVER=x11 DISPLAY=:70 LIBGL_ALWAYS_SOFTWARE=1 SDL_AUDIODRIVER=dummy timeout -s KILL ${T:-55} ./MovieDuels-SP.x86_64 +set fs_basepath . +set fs_homepath home +set s_initsound 0 +set r_mode -1 +set r_customwidth ${W:-960} +set r_customheight ${H:-540} +set r_fullscreen 0 +set r_ext_multisample 0 +set r_DynamicGlow ${GLOW:-0} +set r_ext_compress_textures 0 +set r_picmip 0 +shots s.txt > /tmp/shots.log 2>&1; grep -aE "^shot|ould not|WARN.*shader|ERR|rror" /tmp/shots.log | sort | uniq -c | head -${Z:-14}
montage $(find home -name "*.jpg" | sort) -tile ${SP:-2}x -geometry ${GEO:-900x506}+3+3 -quality 86 /tmp/blatt.jpg
