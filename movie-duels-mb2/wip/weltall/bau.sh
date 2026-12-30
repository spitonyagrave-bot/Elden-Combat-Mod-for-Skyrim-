#!/bin/bash
# bau.sh BASE: die leere Karte ow_weltall (Himmel ringsum, der Spieler in der Mitte), Himmel und Shader
B=$1; F=$(dirname $B); D=$(dirname $(readlink -f $0)); Q=${Q3MAP2:-/home/user/work/netradiant-custom/install/q3map2.x86_64}; P=$B/textures/ow_wa; mkdir -p $P $B/maps $B/shaders
[ -f $P/all_up.jpg ] || python3 $D/himmel.py $P || exit 1
cat > $B/shaders/ow_wa.shader <<'S'
textures/ow_wa/all
{
	qer_editorimage textures/ow_wa/all_up
	surfaceparm sky
	surfaceparm noimpact
	surfaceparm nomarks
	surfaceparm nolightmap
	q3map_sunExt 1 .93 .82 300 205 24 1 1
	q3map_skylight 60 2
	q3map_lightimage textures/ow_wa/all_up.jpg
	skyParms textures/ow_wa/all 1024 -
}
S
python3 - $B/maps/ow_weltall.map <<'P'
import sys
S,t=62000,64; o=['{','"classname" "worldspawn"','"message" "Weltraum"','"music" "cinematic_1"','"distancecull" "230000"','"gridsize" "4096 4096 4096"','"_mingridlight" "26"','"ambient" "16"','"_color" ".62 .74 1"','"_blocksize" "0 0 0"']
def box(x0,y0,z0,x1,y1,z1):
    f=[((x0,y0,z1),(x0,y1,z1),(x1,y1,z1)),((x0,y1,z0),(x0,y0,z0),(x1,y0,z0)),((x0,y0,z0),(x0,y0,z1),(x1,y0,z1)),((x1,y1,z0),(x1,y1,z1),(x0,y1,z1)),((x0,y1,z0),(x0,y1,z1),(x0,y0,z1)),((x1,y0,z0),(x1,y0,z1),(x1,y1,z1))]
    o.append('{'); o.extend(' '.join('( %d %d %d )'%p for p in q)+' ow_wa/all 0 0 0 64 64 0 0 0' for q in f); o.append('}')
A=S+t
box(-A,-A,-A,A,A,-S); box(-A,-A,S,A,A,A); box(-A,-A,-S,-S,A,S); box(S,-A,-S,A,A,S); box(-S,-A,-S,S,-S,S); box(-S,S,-S,S,A,S)
o+=['}','{','"classname" "info_player_start"','"origin" "0 0 0"','"angle" "0"','}']; open(sys.argv[1],'w').write('\n'.join(o)+'\n')
P
M=$B/maps/ow_weltall.map
$Q -game ja -fs_basepath $F -meta -mv 999 -mi 5900 $M 2>&1 | grep -aiE "leak|warning|error|MAX_" | sort | uniq -c | head; [ -e ${M%.map}.lin ] && echo "!!! LEAK"
$Q -game ja -fs_basepath $F -vis -fast $M 2>&1 | grep -aiE "error" ; $Q -game ja -fs_basepath $F -light -fast $M 2>&1 | grep -aiE "error|grid" | tail -3; ls -la ${M%.map}.bsp
