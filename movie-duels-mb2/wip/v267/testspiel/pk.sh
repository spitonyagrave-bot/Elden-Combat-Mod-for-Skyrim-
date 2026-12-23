#!/bin/bash
# aus /tmp/pk nur das Geaenderte nach wip/v267, packen, in die Testspiele legen
R=/home/user/elden-combat-mod-for-skyrim-/movie-duels-mb2/wip/v267; A=/mnt/project-files/spieldateien/zzz_OpenWorld-v2.66b.pk3
python3 -I - <<P
import zipfile,os
z=zipfile.ZipFile('$A'); a={i.filename for i in z.infolist()}
for r,_,fs in os.walk('/tmp/pk'):
    for f in fs:
        p=os.path.join(r,f); n=os.path.relpath(p,'/tmp/pk'); d=open(p,'rb').read()
        if n in a and z.read(n)==d: continue
        q='$R/'+n; os.makedirs(os.path.dirname(q),exist_ok=True)
        if not os.path.exists(q) or open(q,'rb').read()!=d: open(q,'wb').write(d)
P
python3 $R/tools/packen.py $A /tmp/neu.pk3
for i in 1 2 3 4 md; do [ -d /home/user/work/r$i/MD ] && cp --remove-destination /tmp/neu.pk3 /home/user/work/r$i/MD/zzz_OpenWorld.pk3; done
