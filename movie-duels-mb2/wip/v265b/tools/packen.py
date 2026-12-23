import zipfile,glob,os
alt='/mnt/project-files/spieldateien/zzz_OpenWorld-v2.65.pk3'; neu='/tmp/zzz_OpenWorld-v2.65b.pk3'
z=zipfile.ZipFile(alt); o=zipfile.ZipFile(neu,'w',zipfile.ZIP_DEFLATED)
namen=[i for i in z.infolist()]
assert namen[-1].filename=='shaders/ow_schutz.shader'
for i in namen[:-1]:
    d=z.read(i)
    if i.filename=='openworld/dialoge_dienste.txt': d=open('/tmp/pk/openworld/dialoge_dienste.txt','rb').read()
    o.writestr(i.filename,d,zipfile.ZIP_DEFLATED if i.compress_type else 0)
for w in sorted(glob.glob('/tmp/snd/crush_*.wav')): o.write(w,'sound/openworld/'+os.path.basename(w))
o.writestr(namen[-1].filename,z.read(namen[-1])); o.close()
n=zipfile.ZipFile(neu); print(n.testzip(),len(namen),len(n.namelist()),n.namelist()[-7:],os.path.getsize(neu),os.path.getsize(alt))
