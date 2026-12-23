cd /home/user/work/rmd
probe(){ rm -f MD/aa_kaputt.pk3; rm -rf /tmp/kap; mkdir -p /tmp/kap/shaders; if [ -n "$1" ]; then (cd /tmp/kap; printf "$1" > shaders/zz_kaputt.shader; zip -qr /home/user/work/rmd/MD/aa_kaputt.pk3 shaders); fi; X="+set ow_stern_erinnern 1" N=1 ./lauf.sh 45 n1.cfg >/dev/null; cp /tmp/sp.jpg /tmp/k_$2.jpg; }
probe 'textures/kaputt/a\n{\n\t{\n\t\tmap *white\n\t}\n' brace
probe 'textures/kaputt/a\n{\n\t{\n\t\tmap *white\n\t}\n}\n/* offen\n' komm
probe 'textures/kaputt/a\n{\n\t{\n\t\tmap "*white\n\t}\n}\n' quote
probe '' ganz
rm -f MD/aa_kaputt.pk3
python3 -c "
from PIL import Image
o=Image.new('RGB',(1280,720))
for i,n in enumerate(('brace','komm','quote','ganz')): o.paste(Image.open(f'/tmp/k_{n}.jpg').crop((0,0,640,360)),(640*(i%2),360*(i//2)))
o.save('/tmp/k.jpg')"
