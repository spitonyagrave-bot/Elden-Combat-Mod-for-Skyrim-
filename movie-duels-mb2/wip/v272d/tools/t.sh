#!/bin/bash
# t.sh INST KARTE CFG SEK [extra] : Lauf in rI, Ausgabe /tmp/t/I.log, Bogen /tmp/t/I.jpg
I=$1; K=$2; C=$3; S=${4:-55}; shift 4; mkdir -p /tmp/t; D=/home/user/work/r$I
if [ ! -d $D ]; then mkdir -p $D/home/MD/screenshots; cp -a /home/user/work/rmd/base $D/; cp -a /home/user/work/rmd/MD $D/; fi
cp -u --remove-destination /tmp/neu.pk3 $D/MD/zzz_OpenWorld.pk3 2>/dev/null; cd $D; ln -sf /home/user/work/mdt/b/MovieDuels-SP.x86_64 .; B=/home/user/work/mdt/b
for f in $(find $B -name "MovieDuels*.so"); do for z in . MD base; do ln -sf $f $z/; done; done
for f in /tmp/pk/openworld/*; do [ -f "$f" ] && cp -u $f MD/openworld/; done 2>/dev/null
for z in gfx effects shaders models textures sound; do mkdir -p MD/$z; cp -ru /tmp/pk/$z/. MD/$z/; done 2>/dev/null
[ -n "$KEEP" ] || rm -rf home/MD; mkdir -p home/MD/screenshots; rm -f home/MD/screenshots/*; cp $C MD/lauf.cfg
[ -e /tmp/.X11-unix/X$((70+I)) ] || { Xvfb :$((70+I)) -screen 0 2600x1200x24 >/dev/null 2>&1 & sleep 1; }
G=""; [ -n "$GDB" ] && G="gdb -q -batch -ex run -ex bt --args"
(sleep 4; while sleep 1; do grep -aq "unable to continue\|Server fatal\|ERR_DROP\|Signal caught" /tmp/t/$I.log && { sleep 1; pkill -KILL -f "^./MovieDuels-SP.x86_64 +set fs_basepath . +set fs_homepath home +set inst $I "; break; }; done) & WP=$!
SDL_VIDEODRIVER=x11 DISPLAY=:$((70+I)) LIBGL_ALWAYS_SOFTWARE=1 SDL_AUDIODRIVER=dummy timeout -s KILL $S $G ./MovieDuels-SP.x86_64 +set fs_basepath . +set fs_homepath home +set inst $I +set fs_game MD +set s_initsound ${SND:-0} +set r_mode -1 +set r_customwidth ${W:-800} +set r_customheight ${H:-450} +set r_fullscreen 0 +set r_ext_multisample 0 +set r_DynamicGlow 0 +set r_ext_compress_textures 0 +set fixedtime 50 +set com_maxfps 200 +set r_picmip 0 "$@" +devmap $K +exec lauf.cfg > /tmp/t/$I.log 2>&1
R=$?; kill $WP 2>/dev/null; echo "I$I exit $R"; grep -E "\[T\]|unable to continue|SIGSEGV|ERROR|^#" /tmp/t/$I.log | tail -${N:-30} | cut -c1-260
ls home/MD/screenshots/*.jpg >/dev/null 2>&1 && montage home/MD/screenshots/*.jpg -tile ${T:-2}x -geometry ${GEO:-800x450}+2+2 -quality 85 /tmp/t/$I.jpg
