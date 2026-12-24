#!/bin/bash
# paket.sh: nur Daten, braucht die gemalten Texturen in daten/ (bauen.py hm, arten.py, uniform.py hm tf zf hf rm kdm, hyperraum.py)
set -e
M=$(cd "$(dirname "$0")/../../.."; pwd); N=Gesichter-der-Macht-Teil-2; T=$(mktemp -d); mkdir $T/$N; cd $M/wip/gesichter/daten
zip -qr9 $T/$N/zzz_OpenWorld_Gesichter.pk3 . -x '.gitignore'
sed 's/$/\r/' $M/wip/gesichter/paket/LIESMICH.txt > $T/$N/LIESMICH.txt
python3 - $T/$N <<'P'
import zipfile,sys
z=zipfile.ZipFile('/mnt/project-files/pakete/OpenWorld-v2.69-Dienst.zip')
for i in z.namelist():
    if i.count('/')==1 and i.endswith('.bat'): open(sys.argv[1]+'/'+i.split('/')[1],'wb').write(z.read(i))
P
cd $T; rm -f $N.zip; zip -qr $N.zip $N; cp $N.zip /mnt/project-files/pakete/; cp $N/zzz_OpenWorld_Gesichter.pk3 /mnt/project-files/spieldateien/; unzip -l $N.zip
