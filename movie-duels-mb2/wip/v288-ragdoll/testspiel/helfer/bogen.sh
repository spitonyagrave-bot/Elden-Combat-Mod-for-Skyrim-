# bogen.sh INST ZIEL SPALTEN [CROP] [GLOB]
cd /home/user/work/r$1/home/MD/screenshots; rm -rf /tmp/bo$1; mkdir /tmp/bo$1; mogrify -path /tmp/bo$1 ${4:+-crop $4 +repage} -level 0%,42% ${5:-*.jpg}; montage -label '%t' /tmp/bo$1/*.jpg -tile $3x -geometry 250x+2+2 -quality 85 $2
