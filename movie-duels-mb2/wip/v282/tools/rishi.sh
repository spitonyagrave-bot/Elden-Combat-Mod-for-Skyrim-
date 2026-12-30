#!/bin/bash
# rishi.sh QUELLE(entpacktes duel_rishi2.pk3) ZIEL.pk3: nur die Fassung mit Grube, Sternenhimmel von 4096 PNG auf 1024 JPG
S=$1; Z=$2; T=$(mktemp -d); mkdir -p $T/{maps,music,shaders,textures,levelshots,scripts}
cp $S/maps/duel_rishi2.bsp $T/maps/; cp -r $S/music/duel_rishi2 $T/music/; cp $S/shaders/duel_rishi2.shader $T/shaders/; cp $S/levelshots/duel_rishi2.jpg $T/levelshots/; cp $S/duel_rishi2_readme.txt $T/
cp -r $S/textures/duel_rishi2 $T/textures/; rm $T/textures/duel_rishi2/rs2starscape_*.png
for f in $S/textures/duel_rishi2/rs2starscape_*.png; do convert $f -resize 1024x1024! -quality 90 $T/textures/duel_rishi2/$(basename ${f%.png}).jpg; done
printf '{\n\tmap "duel_rishi2"\n\tlongname "^7Rishi Station 2 (Reepray)"\n\ttype "ffa team duel"\n}\n' > $T/scripts/duel_rishi2.arena
python3 - $T <<'P'
import sys,os,subprocess
for d,_,fs in os.walk(sys.argv[1]):
    for f in fs:
        if f.endswith(('.png','.jpg')):
            w,h=map(int,subprocess.check_output(['identify','-format','%w %h',d+'/'+f]).split())
            if w&(w-1) or h&(h-1): print('KEINE ZWEIERPOTENZ',f,w,h)
P
rm -f $Z; (cd $T; zip -q -r $Z .); rm -rf $T; ls -la $Z
