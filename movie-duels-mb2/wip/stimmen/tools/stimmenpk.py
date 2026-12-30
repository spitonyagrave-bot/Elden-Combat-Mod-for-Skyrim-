# neue Clips in die bisherige Stimmen-pk3: stimmenpk.py bisher.pk3 neuer-Ordner-mit-sound AUSGABE.pk3 (Pruefung wie paket.py)
import os,sys,zipfile
alt,q,aus=sys.argv[1:4]; z=zipfile.ZipFile(alt); A={x:z.read(x) for x in z.namelist()}; vor=len(A); er=0
for o,_,fs in os.walk(q):
    for f in fs: p=os.path.join(o,f); r=os.path.relpath(p,q); er+=r in A; A[r]=open(p,'rb').read()
for r,d in A.items():
    assert r.startswith('sound/ow_stimme/') and r.endswith('.mp3'),r
    assert d[0]==0xff and d[1]&0xfe==0xfa and d[2]&0xfc==0x50 and d[3]>>6==3,r
with zipfile.ZipFile(aus,'w',zipfile.ZIP_DEFLATED) as z:
    for r in sorted(A): z.writestr(r,A[r])
print(vor,'vorher,',er,'ersetzt,',len(A),'jetzt',os.path.getsize(aus))
