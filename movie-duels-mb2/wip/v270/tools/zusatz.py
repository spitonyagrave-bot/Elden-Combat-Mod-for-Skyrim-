# zusatz.py ALT.pk3 NEU.pk3 ORDNER: ersetzt Dateien in einer Zusatz-pk3, Reihenfolge bleibt (Schutz-Shader bleibt letzte Datei)
import sys, os, zipfile, io
from PIL import Image
alt, neu, d = sys.argv[1:4]; z = zipfile.ZipFile(alt); e = {}
for r, _, fs in os.walk(d):
    for f in fs: p = os.path.join(r, f); e[os.path.relpath(p, d)] = open(p, 'rb').read()
o = zipfile.ZipFile(neu, 'w', zipfile.ZIP_DEFLATED)
for i in z.infolist():
    b = e.pop(i.filename, None)
    if b is not None:
        print('neu', i.filename)
        if i.filename.endswith(('.tga', '.jpg')): w, h = Image.open(io.BytesIO(b)).size; assert not (w & w - 1 or h & h - 1), i.filename
    o.writestr(i.filename, z.read(i) if b is None else b, zipfile.ZIP_DEFLATED if i.compress_type else 0)
o.close(); assert not e, e; assert zipfile.ZipFile(neu).testzip() is None; print(len(z.namelist()), os.path.getsize(neu))
