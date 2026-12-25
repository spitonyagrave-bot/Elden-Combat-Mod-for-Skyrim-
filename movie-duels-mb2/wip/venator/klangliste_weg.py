import zipfile,struct,re,sys
q,z=sys.argv[1:]; a=zipfile.ZipFile(q); b=zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED)
for i in a.infolist():
    if i.filename.lower()=='sound/sound.txt': continue
    d=a.read(i)
    if i.filename.lower()=='maps/venator.bsp':
        o,l=struct.unpack('<ii',d[8:16]); e=d[o:o+l]; n=len(e)
        print({k:len(re.findall(rb'(?i)"'+k+rb'"',e)) for k in(b'repdoor1',b'repdoor2')}, set(re.findall(rb'(?i)"soundset"\s+"([^"]+)"',e)))
        e=re.sub(rb'(?i)("soundset"\s+")repdoor([12])"',rb'\1impdoor\2"',e); assert len(e)==n; d=d[:o]+e+d[o+l:]
        print(set(re.findall(rb'(?i)"soundset"\s+"([^"]+)"',e)))
    b.writestr(i,d)
b.close()
x=zipfile.ZipFile(z); assert x.testzip() is None; print(len(a.namelist()),len(x.namelist()),[n for n in a.namelist() if n not in x.namelist()])
