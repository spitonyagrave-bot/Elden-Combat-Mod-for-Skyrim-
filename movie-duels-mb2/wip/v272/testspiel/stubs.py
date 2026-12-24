import sys,re,struct,os
D=sys.argv[1]; src=open(sys.argv[2],'rb').read() if len(sys.argv)>2 and os.path.exists(sys.argv[2]) else None
def md3():
    # one frame, one surface, one triangle
    sh=b'gfx/2d/white'.ljust(64,b'\0')
    tri=struct.pack('<3i',0,1,2); st=struct.pack('<6f',0,0,1,0,0,1); v=struct.pack('<4h',0,0,0,0)+struct.pack('<4h',64,0,0,0)+struct.pack('<4h',0,64,0,0)
    hs=108; o_sh=hs; o_tri=o_sh+68; o_st=o_tri+12; o_v=o_st+24; e=o_v+24
    s=b'IDP3'+b'stub'.ljust(64,b'\0')+struct.pack('<10i',0,1,1,3,1,o_tri,o_sh,o_st,o_v,e)+sh+struct.pack('<i',0)+tri+st+v
    fr=struct.pack('<10f',0,0,0,1,1,1,0,0,0,2)+b'f'.ljust(16,b'\0')
    h=108
    return b'IDP3'+struct.pack('<i',15)+b'stub'.ljust(64,b'\0')+struct.pack('<9i',0,1,0,1,0,h,h+56,h+56,h+56+len(s))+fr+s
m=src or md3(); n=0
for f in os.listdir(D+'/maps'):
    b=open(D+'/maps/'+f,'rb').read(); o,l=struct.unpack('<2i',b[8:16]); 
    for p in set(re.findall(rb'"(?:model|model2)"\s+"([^"*]+\.md3)"',b[o:o+l],re.I)):
        q=os.path.join(D,p.decode('latin-1').lstrip('/'))
        if not os.path.exists(q): os.makedirs(os.path.dirname(q),exist_ok=True); open(q,'wb').write(m); n+=1
print(n,'stubs')
