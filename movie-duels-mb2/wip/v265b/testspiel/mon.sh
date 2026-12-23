cd /home/user/work/rmd/home/MD/screenshots; ls; montage -label '%f' *.jpg -tile ${1:-3}x -geometry ${2:-640x360}+2+2 /tmp/m.jpg
