import sys
def ed(f, pairs):
    p='/home/user/md/code/game/'+f; s=open(p,'rb').read().decode('latin-1'); crlf='\r\n' in s; s=s.replace('\r\n','\n')
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(f,'TREFFER',n,':',a[:70]); sys.exit(1)
        s=s.replace(a,b)
    if crlf: s=s.replace('\n','\r\n')
    open(p,'wb').write(s.encode('latin-1')); print(f,'ok')
