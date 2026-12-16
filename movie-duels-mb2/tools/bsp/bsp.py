import struct,sys,re,collections
def load(p):
    d=open(p,'rb').read()
    ident,ver=d[:4],struct.unpack('<i',d[4:8])[0]
    lumps=[struct.unpack('<ii',d[8+i*8:16+i*8]) for i in range(18)]
    return d,ident,ver,lumps
def ents(d,l):
    o,n=l[0]; t=d[o:o+n].decode('latin1')
    out=[]
    for b in re.findall(r'\{([^{}]*)\}',t):
        out.append(dict(re.findall(r'"([^"]*)"\s+"([^"]*)"',b)))
    return out
if __name__=='__main__':
    for p in sys.argv[1:]:
        d,i,v,l=load(p); e=ents(d,l)
        o,n=l[7]; mins=struct.unpack('<3f',d[o:o+12]); maxs=struct.unpack('<3f',d[o+12:o+24])
        c=collections.Counter(x.get('classname') for x in e)
        print('==',p.split('/')[-1],i,v,'bounds',[round(x) for x in mins],[round(x) for x in maxs])
        print('  ',dict(c.most_common(40)))
