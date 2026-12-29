#!/bin/bash
# foto.sh INST KARTE "x y z pitch yaw; ..." OUT.jpg : pictures from given places in the test game
C=/tmp/g/foto$1.cfg; { echo "wait ${VOR:-60}"; echo "cg_draw2D 0"; echo "cg_thirdPersonRange 1"; echo "cg_thirdPersonVertOffset 0"; echo "cg_thirdPersonAlpha 0"; echo "cg_thirdPersonCameraDamp 1"; echo "cg_thirdPersonTargetDamp 1"; echo "r_drawentities ${ENT:-1}"; IFS=';'; n=0; for p in $3; do echo "ow_tkam $p"; echo "wait 20"; echo "screenshot b$((++n+100))"; echo "wait 4"; done; echo quit; } > $C
T=${T:-3} GEO=640x360 W=640 H=360 bash /home/user/repo/movie-duels-mb2/wip/v276/tools/t.sh $1 $2 $C ${S:-55} +set r_gamma 1.6 +set ow_aktiv ${OW:-0} 2>&1 | grep -v "GL_ARB\|Killed" | grep -i 'exit\|unable' | cut -c1-200
cp /tmp/t/$1.jpg $4
