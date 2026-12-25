#!/bin/bash
# hol.sh ID_USER... : Vorschau in hoher Guete nach roh/, dazu Titel, Urheber, Lizenz von der Seite
cd /home/user/work/ton
eins(){ i=${1%%_*}; [ -s roh/$i.mp3 ] || curl -s -m 100 -A 'Mozilla/5.0' -o roh/$i.mp3 https://cdn.freesound.org/previews/$((i/1000))/$1-hq.mp3; [ -s roh/$i.html ] || curl -sL -m 60 -A 'Mozilla/5.0' -o roh/$i.html https://freesound.org/s/$i/
echo "$i $(ffprobe -v error -show_entries format=duration -of csv=p=0 roh/$i.mp3) $(grep -o '<title>[^<]*' roh/$i.html | head -1 | cut -c8-) $(grep -o 'creativecommons.org/[^"]*' roh/$i.html | head -1)"; }
export -f eins; printf '%s\n' "$@" | xargs -P6 -I{} bash -c 'eins {}'
