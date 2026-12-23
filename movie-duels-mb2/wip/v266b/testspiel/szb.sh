#!/bin/bash
# szb.sh INST KARTE... : je Karte die ersten 5 Szenen im Bild
cd /tmp/w; I=$1; shift
for m in "$@"; do { printf 'con_notifytime 0\ncg_draw2D 0\ncg_thirdPerson 0\ncg_drawGun 0\nr_fullbright 1\nwait 440\ngod\now_debug 1\nnotarget\n'; for k in 0 1 2 3 4; do printf "ow_tszene $k 250 1\nwait 50\now_tszene $k 250\nwait 14\nscreenshot th$k\nwait 4\n"; done; echo "ow_tlist"; echo quit; } > s_$m.cfg; ./los.sh $m /tmp/w/s_$m.cfg $I 60; done
