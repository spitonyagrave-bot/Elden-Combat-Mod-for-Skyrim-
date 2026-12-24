#!/bin/bash
# paket.sh DLL: Daten-pk3 v2.68b (v2.68 + gfx/ow/nk + ow_nk.shader) und das Paket fuer Joel (aus dem v2.68-Paket)
set -e
DLL=$(readlink -f $1); D=$(dirname $(readlink -f $0)); T=$D/../..; P=/mnt/project-files; N=OpenWorld-v2.68b-Neue-Sternkarte; S=$(mktemp -d)
python3 -I - $P/spieldateien/zzz_OpenWorld-v2.68.pk3 $S/d.pk3 $D <<'X'
import sys, zipfile, os
alt, neu, D = sys.argv[1:]; z = zipfile.ZipFile(alt); i = z.infolist(); assert i[-1].filename == 'shaders/ow_schutz.shader'
o = zipfile.ZipFile(neu, 'w', zipfile.ZIP_DEFLATED); da = {x.filename for x in i}
for x in i[:-1]: o.writestr(x.filename, z.read(x))
for w in ('gfx', 'shaders'):
    for r, _, fs in os.walk(os.path.join(D, w)):
        for f in sorted(fs):
            p = os.path.join(r, f); n = os.path.relpath(p, D); assert n not in da, n; o.write(p, n)
o.writestr(i[-1].filename, z.read(i[-1])); o.close(); print(len(i), '->', len(zipfile.ZipFile(neu).namelist()), zipfile.ZipFile(neu).testzip())
X
unzip -q $P/pakete/OpenWorld-v2.68-Deine-Crew.zip -d $S/alt; mv $S/alt/* $S/$N; cp $DLL $S/$N/MovieDuels-gamex86_64.dll; cp $S/d.pk3 $S/$N/zzz_OpenWorld.pk3; cp $P/spieldateien/zzz_OpenWorld_Gesichter.pk3 $S/$N/
cp -r $S/$N/Sternkarte-v34 $S/$N/Sternkarte-neu; cp $D/sternkarte.menu $S/$N/Sternkarte-neu/dateien/; sed 's/$/\r/' $D/paket/LIESMICH-Karte.txt > $S/$N/Sternkarte-neu/LIESMICH.txt
mkdir $S/$N/Schriften-Lizenz; cp $D/schrift/OFL-*.txt $S/$N/Schriften-Lizenz/
{ cat $D/paket/LIESMICH-v268b.txt; tr -d '\r' < $S/$N/LIESMICH.txt | sed -n '/^NAR SHADDAA: "ZUM/,$p'; } | sed 's/$/\r/' > $S/L; mv $S/L $S/$N/LIESMICH.txt
python3 $T/tools/pow2check.py $S/$N; (cd $S; zip -q -r p.zip $N); cp $S/p.zip $P/pakete/$N.zip; cp $S/d.pk3 $P/spieldateien/zzz_OpenWorld-v2.68b.pk3
ls -la $S/$N; sleep 10; cmp $S/p.zip $P/pakete/$N.zip && unzip -tq $P/pakete/$N.zip; rm -rf $S
