#!/bin/bash
# go.sh SECONDS args: run the real MD engine + game headless
cd /home/user/work/rmd; export LIBGL_ALWAYS_SOFTWARE=1 SDL_AUDIODRIVER=dummy; D=78
[ -e /tmp/.X11-unix/X$D ] || { Xvfb :$D -screen 0 1280x800x24 >/dev/null 2>&1 & sleep 1; }
export DISPLAY=:$D; S=$1; shift
timeout -s KILL $S gdb -q -batch -ex "handle SIGUSR1 nostop" -ex run -ex bt -ex "info locals" --args ./MovieDuels-SP.x86_64 +set fs_basepath . +set fs_homepath home +set fs_game MD +set s_initsound 0 +set r_mode -1 +set r_customwidth 640 +set r_customheight 360 +set r_fullscreen 0 +set r_ext_multisample 0 +set r_DynamicGlow 0 +set r_fullbright 1 +set r_ext_texture_filter_anisotropic 1 +set r_ext_compress_textures 0 +set developer 1 +set logfile 2 "$@" > log.txt 2>&1
echo "exit $?"
